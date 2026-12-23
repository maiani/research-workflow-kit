#!/usr/bin/env python3
"""Initialize an empty research project using the bundled project files."""

import argparse
import importlib.util
import os
import re
import shutil
import subprocess
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

WORKFLOW = Path(__file__).resolve().parents[1]
TEMPLATE = WORKFLOW / "templates/project"
# Load the manager from this kit, including when a project uses a pinned copy.
spec = importlib.util.spec_from_file_location(
    "workflow", WORKFLOW / "tools/workflow.py"
)
workflow = importlib.util.module_from_spec(spec)
spec.loader.exec_module(workflow)
RESERVED = {".git", ".agents", ".codex", ".claude", ".gemini", ".aws"}


def git(path, *args):
    return subprocess.run(
        ["git", "-C", str(path), *args], check=True, text=True, stdout=subprocess.PIPE
    ).stdout.strip()


def overleaf_remote(value):
    """Normalize an Overleaf project ID or URL to a Git remote, preserving SSH."""
    value = value.strip()
    if value.startswith("git@git.overleaf.com:"):
        project = value.split(":", 1)[1].removesuffix(".git")
        if re.fullmatch(r"[A-Za-z0-9]{8,}", project):
            return f"git@git.overleaf.com:{project}"
    elif re.fullmatch(r"[A-Za-z0-9]{8,}", value):
        return f"https://git.overleaf.com/{value}"
    else:
        url = urlparse(value)
        if url.scheme == "https" and url.netloc in {
            "overleaf.com",
            "www.overleaf.com",
            "git.overleaf.com",
        }:
            project = url.path.removeprefix("/project/").strip("/").removesuffix(".git")
            if re.fullmatch(r"[A-Za-z0-9]{8,}", project):
                return f"https://git.overleaf.com/{project}"
    raise ValueError("expected an Overleaf project URL or project ID")


def check_templates():
    """Validate every template folder: required files, no development artifacts, known placeholders."""
    for name in ["AGENTS.md", "project.md", "journal/YYYY-MM-DD.md"]:
        if not (TEMPLATE / name).is_file():
            raise ValueError(f"missing template file: {name}")
    if not workflow.package_files(WORKFLOW)["workflow.py"].is_file():
        raise ValueError("missing workflow launcher")
    for name in [
        "conventions.md",
        "templates/agent-roles/agent-roles.md",
        "templates/manuscript/justfile",
        "templates/repository/pyproject.toml",
        "templates/data-only/README.md",
    ]:
        if not (WORKFLOW / name).is_file():
            raise ValueError(f"missing workflow file: {name}")
    for folder in sorted(p for p in (WORKFLOW / "templates").iterdir() if p.is_dir()):
        for path in folder.rglob("*"):
            if path.name in {".git", ".venv", "__pycache__"}:
                raise ValueError(f"development artifact in template: {path}")
        # Only init supplies the AGENTS.md block and project.md's frontmatter.
        keys = [
            k
            for k in workflow.PLACEHOLDERS
            if folder == TEMPLATE or k not in workflow.INIT_ONLY
        ]
        workflow.render(folder, dict.fromkeys(keys, "check"))


def initialize(args):
    """Prepare a scaffold off-target, copy it into place, then finish Git setup.

    Validation, template rendering and any Overleaf clone precede the target
    rename and copy. A failed initial commit leaves the files available locally.
    """
    check_templates()
    if args.check:
        print("Template check passed.")
        return
    if not args.target or not args.title or not args.author:
        raise ValueError("target, --title, and --author are required")
    if not shutil.which("git"):
        raise ValueError("Git is required for initialization")
    target = Path(args.target).resolve(strict=True)
    if not target.is_dir():
        raise ValueError("target must be an existing empty directory")
    for entry in target.iterdir():
        if (
            entry.name in RESERVED
            and entry.is_dir()
            and not entry.is_symlink()
            and not any(entry.iterdir())
        ):
            continue
        raise ValueError(f"target directory is not empty: {target}")
    slug = args.rename_to or target.name
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        raise ValueError("directory name must be lowercase kebab-case")
    destination = target.with_name(slug)
    if destination != target and destination.exists():
        raise ValueError(f"renamed target already exists: {destination}")
    day = date.fromisoformat(args.date).isoformat()
    remote = overleaf_remote(args.overleaf_url) if args.overleaf_url else None
    values = workflow.template_values(
        slug, args.title, args.author, args.desc or args.title, day
    )
    values.update(
        FRONTMATTER=workflow.format_frontmatter(
            args.title, slug, args.author, stage="exploration"
        ),
        WORKFLOW_BLOCK=workflow.BLOCK,
    )
    rendered = workflow.render(TEMPLATE, values)
    with tempfile.TemporaryDirectory(prefix="research-init-") as temporary:
        stage = Path(temporary) / "project"
        shutil.copytree(TEMPLATE, stage, symlinks=True)
        for name, text in rendered.items():
            (stage / name).write_text(text, encoding="utf-8")
        (stage / "journal/YYYY-MM-DD.md").rename(stage / f"journal/{day}.md")
        (stage / "bibliography").mkdir(exist_ok=True)
        (stage / f"bibliography/{slug}.bib").write_text(
            "% Project bibliography.\n", encoding="utf-8"
        )
        workflow.install(stage)
        if args.repository:
            workflow.add(stage, "repository")
        if remote or args.manuscript:
            workflow.add(stage, "manuscript")
        if remote:
            checkout = Path(temporary) / "overleaf"
            subprocess.run(
                ["git", "clone", "--origin", "overleaf", remote, str(checkout)],
                check=True,
            )
            # Preserve all remote files; supply only missing workflow configuration.
            for name in [
                ".latexmkrc",
                "justfile",
                ".gitattributes",
                ".gitignore",
                ".pre-commit-config.yaml",
                "badness.toml",
            ]:
                if not (checkout / name).exists():
                    shutil.copy2(stage / "manuscript" / name, checkout / name)
            shutil.rmtree(stage / "manuscript")
            shutil.move(str(checkout), stage / "manuscript")
        if destination != target:
            target.rename(destination)
            target = destination
        shutil.copytree(stage, target, dirs_exist_ok=True, symlinks=True)
    for name in ["repository", "manuscript", ""]:
        if name == "manuscript" and remote:
            continue  # Never commit into the authoritative Overleaf checkout.
        repo = target / name
        if not repo.exists():
            continue
        git(repo, "init", "-b", "main")
        # Attempt the private root commit by default. New nested repositories
        # get their own initial commits only when requested.
        if name and not args.commit:
            continue
        git(repo, "add", "-A")
        try:
            git(
                repo,
                "commit",
                "-m",
                f"Initialize {slug}" + (f" {name}" if name else ""),
            )
        except subprocess.CalledProcessError:
            print(
                f"Skipped the initial commit in {repo}; configure a Git identity, then commit."
            )
    print(f"Initialized {target}. Edit project.md; develop privately in workspace/.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "target", nargs="?", help="existing empty directory to initialize"
    )
    parser.add_argument(
        "--check", action="store_true", help="validate the bundled template only"
    )
    parser.add_argument(
        "--rename-to",
        metavar="SLUG",
        help="rename the target to this lowercase kebab-case name",
    )
    parser.add_argument("--title", help="project title (required for initialization)")
    parser.add_argument(
        "--author",
        action="append",
        help="project author (required for initialization); repeat for each author",
    )
    parser.add_argument("--desc", help="project description (defaults to the title)")
    parser.add_argument(
        "--overleaf-url", help="Overleaf project URL or ID to clone into manuscript/"
    )
    parser.add_argument(
        "--commit",
        action="store_true",
        help="also commit new nested repositories locally",
    )
    parser.add_argument(
        "--manuscript", action="store_true", help="create a manuscript repository now"
    )
    parser.add_argument(
        "--repository",
        action="store_true",
        help="create a shared artifact repository now",
    )
    parser.add_argument(
        "--date",
        metavar="YYYY-MM-DD",
        default=os.environ.get("BOOTSTRAP_DATE", date.today().isoformat()),
        help="date for project templates and the first journal entry (default: BOOTSTRAP_DATE or today)",
    )
    args = parser.parse_args()
    try:
        initialize(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
