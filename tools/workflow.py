#!/usr/bin/env python3
"""Manage a project's shared research method; never migrate its scientific files."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
# Installed updaters invoke this path in the revision they just checked out.
RELATIVE = Path("tools/workflow.py")
# Names inside a project snapshot, also used for editable installations.
CONTENTS = (
    "workflow.py",
    "conventions.md",
    "skills",
    "tools",
    "templates",
    ".gitignore",
    "LICENSE",
    "CHANGELOG.md",
)
# The kit's folder in a project. Releases before 4.0 used LEGACY; `migrate` replaces it.
FOLDER = ".research-workflow"
LEGACY = ".workflow"
# The kit's own record of the installed revision and update settings.
INSTALLED = Path(FOLDER) / "installed.json"
# Placeholders that templates may use; `init` fills all of them, `add` all but INIT_ONLY.
PLACEHOLDERS = (
    "PROJECT_SLUG",
    "PROJECT_TITLE",
    "PAPER_TITLE",
    "AUTHORS",
    "AUTHOR_TABLES",
    "DESCRIPTION",
    "DATE_ISO",
    "FRONTMATTER",
    "WORKFLOW_BLOCK",
)
INIT_ONLY = ("FRONTMATTER", "WORKFLOW_BLOCK")
TOKEN = re.compile(r"\{\{\s*([A-Z][A-Z0-9_]*)\s*\}\}")
DEFAULT_SOURCE = "https://github.com/maiani/research-workflow-kit.git"
VERSION = re.compile(r"v?(\d+)\.(\d+)\.(\d+)")
BEGIN = "<!-- BEGIN research-workflow -->"
END = "<!-- END research-workflow -->"
# Written once and never refreshed, so it names no skill, version number, or file
# but the owned conventions, which updates keep current.
BLOCK = (
    BEGIN
    + """
## Shared research workflow

This project uses the shared research workflow pinned in `.research-workflow/`,
which records its version and update settings. Change it only with
`python .research-workflow/workflow.py`. At the start of each session, read
`.research-workflow/conventions.md`: it sets the session routine and repository
rules and names the skill for the current task. Every rule there is a default:
this file and the author's instructions override any of them. Record lasting
overrides under `## Workflow overrides` in this file.
"""
    + END
)
MIGRATE = f"""This project uses `{LEGACY}/`, which version 4.0 renames to `{FOLDER}/`. \
Nothing was changed.
To migrate, run this from the project root, where KIT is a checkout of version 4.0 or later:
  python KIT/research_workflow.py migrate
To stay on 3.x instead:
  python {LEGACY}/workflow.py update --to v3.5.0"""


def git(path, *args):
    return subprocess.check_output(
        ["git", "-C", str(path), *args], text=True, stderr=subprocess.PIPE, timeout=90
    ).strip()


def read_json(path, default=None):
    return json.loads(path.read_text()) if path.exists() else (default or {})


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


def is_legacy(root):
    """Whether a release before 4.0 is attached, rather than another tool's folder."""
    return (root / LEGACY / RELATIVE).is_file() and not (root / FOLDER).exists()


def state(root, folder=FOLDER):
    """Return the installed version, source, revision, pin, and mode.

    Releases up to 3.4 kept these in workflow.json at the project root, which
    still answers for an installation they made.
    """
    record = read_json(root / folder / INSTALLED.name)
    return record if "mode" in record else record | read_json(root / "workflow.json")


QUOTED = re.compile(r"\"((?:[^\"\\]|\\.)*)\"|'((?:[^']|'')*)'")
# One item of a flow list such as ["A", B]: a quoted string, or text up to a comma.
FLOW_ITEM = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*'|[^,\s][^,]*")


def scalar(text):
    """Read a YAML string written plain, in single quotes, or in double quotes."""
    text = text.strip()
    if match := QUOTED.match(text):
        if match[2] is not None:
            return match[2].replace("''", "'")
        try:
            return json.loads(f'"{match[1]}"')
        except ValueError:
            return match[1]
    return re.split(r"\s#", text, maxsplit=1)[0].strip()


def read_frontmatter(path, *, check_authors=False):
    """Read the top-level strings and string lists of a Markdown file's frontmatter.

    The kit needs no packages, so this reads only the YAML it writes and its
    usual hand-written forms: plain or quoted strings, and block or flow lists.
    Repository creation checks for unsupported author mappings before the
    reader can mistake a mapping like "name: Ada" for a person's name.
    """
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    if not lines or lines[0].rstrip() != "---":
        return {}

    def read_value(key, text):
        if (
            check_authors
            and key == "authors"
            and re.match(r"\s*(?:[\[{]|[\w-]+:(?:\s|$))", text)
        ):
            raise ValueError("List authors in project.md as strings, one per name.")
        return scalar(text)

    data, key = {}, None
    for line in lines[1:]:
        if line.rstrip() in {"---", "..."}:
            return data
        if (item := re.match(r"\s*- (.*)", line)) and isinstance(data.get(key), list):
            data[key].append(read_value(key, item[1]))
        elif entry := re.match(r"([A-Za-z_][\w-]*):(?:\s+(.*))?$", line):
            key, value = entry[1], (entry[2] or "").strip()
            if not value or value.startswith("#"):
                data[key] = []  # a block list follows, or nothing
            elif value.startswith("["):
                if check_authors and key == "authors" and "]" not in value:
                    raise ValueError("Close the authors list in project.md with ].")
                inner = value[1 : value.rfind("]")]
                data[key] = [read_value(key, part) for part in FLOW_ITEM.findall(inner)]
            else:
                data[key] = read_value(key, value)
    return {}  # no closing line: not frontmatter


def format_frontmatter(title, slug, authors, stage=""):
    """Write the frontmatter of project.md. JSON strings are valid YAML strings."""
    lines = ["---"]
    if title:
        lines.append("title: " + json.dumps(title, ensure_ascii=False))
    lines.append("slug: " + json.dumps(slug))
    if authors:
        lines.append("authors:")
        lines += ["  - " + json.dumps(name, ensure_ascii=False) for name in authors]
    if stage:
        lines.append("stage: " + json.dumps(stage))
    return "\n".join(lines + ["---"])


def identity(root, *, check_authors=False):
    """Return the slug, title, and authors that project.md's frontmatter records."""
    meta = read_frontmatter(root / "project.md", check_authors=check_authors)
    title, authors = meta.get("title"), meta.get("authors", [])
    authors = [authors] if isinstance(authors, str) else authors
    return (
        meta.get("slug") if isinstance(meta.get("slug"), str) else slugify(root.name),
        title if isinstance(title, str) else "",
        [name for name in authors if name],
    )


class Fragment(str):
    """A placeholder value already written in its file's syntax: inserted unescaped."""


def template_values(slug, title, authors, description, day):
    """Placeholder values from the project's identity, for init and add alike."""
    return {
        "PROJECT_SLUG": slug,
        "PROJECT_TITLE": title,
        "PAPER_TITLE": title,
        "AUTHORS": ", ".join(authors),
        "AUTHOR_TABLES": Fragment(
            ", ".join(
                "{ name = " + json.dumps(name, ensure_ascii=False) + " }"
                for name in authors
            )
        ),
        "DESCRIPTION": description,
        "DATE_ISO": day,
    }


def package_files(package):
    """Map installed names to their sources in a checkout or another snapshot."""
    files = {name: package / name for name in CONTENTS}
    launcher = package / "research_workflow.py"
    if launcher.is_file():
        # Project instructions invoke the launcher as workflow.py in the kit's folder.
        files["workflow.py"] = launcher
    return files


def digest(package, selected=False):
    """Map relative filenames to content hashes for snapshot comparisons.

    A source checkout contributes only CONTENTS when selected=True. An
    installed snapshot is scanned in full so unexpected files count as edits.
    The manifest itself, Git metadata and Python caches are excluded.
    """
    roots = package_files(package).values() if selected else [package]
    files = [
        p for root in roots for p in ([root] if root.is_file() else root.rglob("*"))
    ]
    return {
        str(p.relative_to(package)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(files)
        if p.is_file()
        and not any(x in {"__pycache__", ".git"} for x in p.relative_to(package).parts)
        and p.name != "installed.json"
    }


def source_revision(package):
    """Return the commit of a clean kit checkout, else a hash of its contents."""
    try:
        # Only the kit's own repository counts, not a project repository around a snapshot.
        if Path(
            git(package, "rev-parse", "--show-toplevel")
        ).resolve() == package and not git(
            package,
            "status",
            "--porcelain",
            "--untracked-files=all",
            "--",
            *(path.name for path in package_files(package).values()),
        ):
            return git(package, "rev-parse", "HEAD")
    except (OSError, subprocess.SubprocessError):
        pass
    contents = json.dumps(digest(package, selected=True), sort_keys=True).encode()
    return "snapshot:" + hashlib.sha256(contents).hexdigest()


def version_label(package, revision):
    """Name a kit revision for people: its release tag, or the nearest tag plus commits."""
    try:
        if (
            Path(git(package, "rev-parse", "--show-toplevel")).resolve()
            == package.resolve()
        ):
            label = git(package, "describe", "--tags", "--always", "--match", "v[0-9]*")
            return label + ("+modified" if revision.startswith("snapshot:") else "")
    except (OSError, subprocess.SubprocessError):
        pass
    return "unreleased"


def render(template, values):
    """Return each text file of a template folder, relative to it, with placeholders filled."""
    rendered = {}
    for path in sorted(template.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(template)

        def replace(match):
            if match[1] not in values:
                raise ValueError(
                    f"unknown placeholder {match[1]} in {template.name}/{relative}"
                )
            value = values[match[1]]
            if not value:
                raise ValueError(
                    f"{relative} needs {match[1]}; record the project title and "
                    "authors in the frontmatter of project.md first."
                )
            # TOML strings need escaped quotes and backslashes.
            return (
                json.dumps(value, ensure_ascii=False)[1:-1]
                if path.suffix == ".toml" and not isinstance(value, Fragment)
                else value
            )

        rendered[relative] = TOKEN.sub(replace, path.read_text(encoding="utf-8"))
    return rendered


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "project"


def runtime(source):
    return Path(source).resolve()


def attach(root):
    path = root / "AGENTS.md"
    text = path.read_text() if path.exists() else "# Research project\n"
    # Adopt without replacing any existing local rules, even an earlier managed block.
    # New projects already place the block in their scaffold.
    if BEGIN not in text:
        path.write_text(text.rstrip() + "\n\n" + BLOCK + "\n")


def describe(root, title, authors):
    """Record a title and authors given at adoption in the frontmatter of project.md.

    Creates project.md or adds frontmatter to it, but never edits existing frontmatter.
    """
    if not title and not authors:
        return
    path = root / "project.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if text.split("\n", 1)[0].rstrip() == "---":
        print("project.md already has frontmatter; add the title and authors there.")
        return
    body = text or (f"# {title}\n" if title else "")
    path.write_text(
        format_frontmatter(title, slugify(root.name), authors)
        + "\n"
        + ("\n" + body if body else ""),
        encoding="utf-8",
    )


def ownership_problem(root, folder=FOLDER):
    """Why an update would refuse to replace the kit's folder, or None."""
    package = root / folder
    # A legacy workflow.json describes the old folder, not a fresh destination.
    if package.is_symlink() or (
        package.exists() and state(root, folder).get("mode") == "editable"
    ):
        return "Editable installation: manage the development checkout separately."
    if package.exists():
        metadata = read_json(package / "installed.json")
        if not metadata or metadata.get("hashes") != digest(package):
            return "Shared package has local changes or is not managed; preserve them before updating."
    return None


def ensure_owned(root):
    if problem := ownership_problem(root):
        raise ValueError(problem)


def status(root):
    """Describe the installed workflow without using the network."""
    record = state(root)
    pin = f", pinned to {record['pin']}" if record.get("pin") else ""
    print(
        f"Workflow {record.get('version', 'unknown')} ({record.get('mode', 'snapshot')}{pin})"
    )
    print(f"Source: {record.get('source', DEFAULT_SOURCE)}")
    print(ownership_problem(root) or f"{FOLDER}/ matches the installed revision.")
    if (root / "workflow.json").exists() and "mode" in read_json(root / INSTALLED):
        print(
            "workflow.json is no longer read. Check the frontmatter of project.md "
            "and transfer any missing project details before deleting workflow.json."
        )


def install(
    root,
    source_package=PACKAGE,
    origin=DEFAULT_SOURCE,
    revision="development",
    pin="",
    editable=False,
    verified=False,
):
    """Attach the kit or replace a managed snapshot in an existing project root.

    source_package supplies the files for this installation. origin is the Git
    source saved for future updates. The selected release's internal installer
    receives verified=True after the installed version has checked ownership.
    The snapshot carries its own record, so files and record change together.
    """
    root = root.resolve(strict=True)
    source_package = source_package.resolve(strict=True)
    files = package_files(source_package)
    if not files["workflow.py"].is_file():
        raise ValueError("Source is not a research workflow package")
    if not verified:
        # During an update the calling version already checked the package with the
        # rules that wrote installed.json; this version's rules may differ.
        ensure_owned(root)
    target = root / FOLDER
    attached = target.exists()
    if revision == "development":
        revision = source_revision(source_package)
    # An editable install follows its checkout, so any recorded label would go stale.
    version = "editable" if editable else version_label(source_package, revision)
    # Updates pass the project's source and pin on; the rest describes this revision.
    record = dict(
        version=version,
        source=origin,
        revision=revision,
        pin=pin,
        mode="editable" if editable else "snapshot",
    )
    # Stage on the target filesystem so the directory swap uses rename.
    with tempfile.TemporaryDirectory(
        prefix=f"{FOLDER}-install-", dir=root
    ) as temporary:
        stage = Path(temporary) / "package"
        stage.mkdir()
        if editable:
            # Link only the kit contents, so a pilot sees what a snapshot contains.
            for name, original in files.items():
                if original.exists():
                    (stage / name).symlink_to(original)
        else:
            for name, original in files.items():
                if original.is_dir():
                    shutil.copytree(
                        original,
                        stage / name,
                        ignore=shutil.ignore_patterns("__pycache__"),
                    )
                else:
                    shutil.copy2(original, stage / name)
            # The next update compares these hashes to detect local edits.
            record["hashes"] = digest(stage)
        write_json(stage / INSTALLED.name, record)
        backup = Path(temporary) / "previous"
        if target.exists():
            target.rename(backup)
        try:
            stage.rename(target)
        except Exception:
            if backup.exists():
                backup.rename(target)
            raise
    if not attached:
        attach(root)


def editable_entries(old):
    """Only kit links and the 3.5 manifest may be removed from an editable pilot."""
    targets = package_files(PACKAGE)
    # Early 3.x linked scaffold/ and the original launcher, now possibly dangling.
    targets["scaffold"] = PACKAGE / "scaffold"
    entries = list(old.iterdir())
    for path in entries:
        if path.is_symlink():
            target = old / path.readlink()
            if target == targets.get(path.name):
                continue
            if path.name == "workflow.py" and target == PACKAGE / "workflow.py":
                continue
        elif (
            path.name == INSTALLED.name
            and path.is_file()
            and read_json(path).get("mode") == "editable"
        ):
            continue
        raise ValueError(
            f"Unexpected editable entry {path}. Preserve it outside {LEGACY}/ "
            "before migrating."
        )
    return entries


def migrated_instructions(path):
    """Validate the block before installation and preserve bytes outside it."""
    text = path.read_bytes().decode("utf-8") if path.exists() else ""
    if BEGIN not in text and END not in text:
        return None  # install() will attach a new block.
    before, _, rest = text.partition(BEGIN)
    block, end, after = rest.partition(END)
    if not end or text.count(BEGIN) != 1 or text.count(END) != 1:
        raise ValueError(
            "Malformed research workflow block in AGENTS.md. Restore a single "
            "BEGIN and END pair in order before migrating."
        )
    block = re.sub(r"(?<![\w-])\.workflow\b", FOLDER, block)
    return (before + BEGIN + block + END + after).encode("utf-8")


def migrate(root):
    """Replace a project's `.workflow/` from before 4.0 with this kit in FOLDER.

    Refuses a snapshot with local edits. Updates paths only inside the kit's own
    AGENTS.md block, then lists other mentions for the author to review.
    """
    old = root / LEGACY
    if old.exists() and (root / FOLDER).exists():
        raise ValueError(
            f"Both {LEGACY}/ and {FOLDER}/ exist; compare them and remove the outdated one."
        )
    if not is_legacy(root):
        raise ValueError(f"No {LEGACY}/ from a release before 4.0 found in {root}.")
    record = state(root, LEGACY)
    editable = old.is_symlink() or record.get("mode") == "editable"
    if editable and (old / "conventions.md").resolve().parent != PACKAGE:
        raise ValueError("This pilot follows another checkout; run migrate from there.")
    if not editable and (problem := ownership_problem(root, LEGACY)):
        raise ValueError(problem)
    entries = editable_entries(old) if editable and not old.is_symlink() else []
    path = root / "AGENTS.md"
    instructions = migrated_instructions(path)
    install(root, origin=record.get("source", DEFAULT_SOURCE), editable=editable)
    if instructions is not None:
        path.write_bytes(instructions)
    if old.is_symlink():
        old.unlink()
    elif editable:
        # Never recursively delete an editable folder, even if a new file appeared.
        for entry in entries:
            entry.unlink()
        old.rmdir()
    else:
        shutil.rmtree(old)
    print(f"Moved the kit from {LEGACY}/ to {FOLDER}/; nothing staged or committed.")
    if record.get("pin"):
        print(f"The pin to {record['pin']} was dropped; pin again with update --to.")
    stale = re.compile(r"(?<![\w-])\.workflow\b|\bworkflow\.json\b")
    for name in ("AGENTS.md", "project.md"):
        file = root / name
        lines = file.read_text(encoding="utf-8").splitlines() if file.exists() else []
        for number, line in enumerate(lines, 1):
            if stale.search(line):
                print(f"Review {name}:{number}: {line.strip()}")


def release(tags):
    """Select the greatest numeric major.minor.patch tag, allowing a leading v."""
    versions = [
        (tuple(map(int, match.groups())), tag)
        for tag in tags
        if (match := VERSION.fullmatch(tag))
    ]
    if not versions:
        raise ValueError(
            "No stable release tags available; use update --to REF explicitly."
        )
    return max(versions)[1]


def update(root, to=None, unpin=False, source=None, dry_run=False):
    """Resolve the requested pin or latest release and run its installer.

    A dry run still checks local ownership and resolves the revision in a
    temporary clone. It returns before invoking the installer.
    """
    record = state(root)
    ensure_owned(root)
    origin = source or record.get("source", DEFAULT_SOURCE)
    pin = "" if unpin else record.get("pin", "")
    if to:
        pin = to
    with tempfile.TemporaryDirectory(prefix="research-update-") as temporary:
        checkout = Path(temporary) / "source"
        subprocess.run(
            ["git", "clone", "--quiet", "--no-checkout", "--", origin, str(checkout)],
            check=True,
            timeout=120,
        )
        selected = pin or release(git(checkout, "tag", "--list").splitlines())
        revision = git(
            checkout,
            "rev-parse",
            "--verify",
            "--end-of-options",
            selected + "^{commit}",
        )
        git(checkout, "checkout", "--quiet", "--detach", revision)
        script = checkout / RELATIVE
        if not script.is_file():
            raise ValueError(
                "Selected revision predates the updateable workflow package."
            )
        if FOLDER not in script.read_text(encoding="utf-8"):
            raise ValueError(
                f"{selected} predates 4.0 and installs into {LEGACY}/; nothing was "
                "changed. To return to it, restore the project from before the migration."
            )
        if dry_run:
            target = f"{selected}{' (pinned)' if pin else ''} ({revision[:12]})"
            installed = record.get("version", "unknown")
            if revision == record.get("revision"):
                print(f"Up to date: {target}.")
                return
            print(f"Would update from {installed} to {target}; nothing changed.")
            if not VERSION.fullmatch(installed):
                print(
                    "The installed revision is not a release; the selected one may be older."
                )
            return
        # Install using the selected version, never old logic against new assets.
        subprocess.run(
            [
                sys.executable,
                str(script),
                "_install",
                str(root),
                "--origin",
                origin,
                "--revision",
                revision,
                "--pin",
                pin,
            ],
            check=True,
        )
        # Name the selected revision even if its installer recorded no label.
        path = root / INSTALLED
        record = read_json(path)
        record["version"] = version_label(checkout, revision)
        write_json(path, record)
        print(
            f"Updated shared workflow to {selected} ({revision[:12]}). Project files preserved."
        )


def install_slide_edition(stage, slides, edition):
    """Keep the shared design and install a complete, separately editable talk."""
    if slides.is_symlink():
        raise ValueError(f"Use the existing talk location at {slides.resolve()}.")
    slides.mkdir(exist_ok=True)
    destination = slides / edition
    if destination.exists() or destination.is_symlink():
        raise ValueError(f"{destination} already exists; choose a new edition name.")
    guide = slides / "DESIGN.md"
    try:
        with guide.open("x", encoding="utf-8") as file:
            file.write((stage / "DESIGN.md").read_text(encoding="utf-8"))
    except FileExistsError:
        if not guide.is_file():
            raise ValueError(f"Expected a design guide at {guide}.")
    (stage / "draft").rename(destination)
    return destination


# Folders with a fixed meaning, which a named manuscript or repository cannot take.
PROJECT_FOLDERS = {"bibliography", "journal", "outreach", "slides", "workspace"}


def nested_folder(component, name):
    """Return the folder of a manuscript or repository: its name, or the default."""
    default = "repository" if component == "repository" else "manuscript"
    if name is None:
        return default
    # The name also ends up in file, package, and remote names, so keep it portable.
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?", name):
        raise ValueError(
            "--name takes a folder name of letters, digits, dots, underscores, and "
            "hyphens that starts and ends with a letter or digit."
        )
    taken = PROJECT_FOLDERS | {"manuscript", "repository"} - {default}
    if name.lower() in taken:
        raise ValueError(
            f"{name}/ has another purpose in a project; choose a new name."
        )
    return name


def ignore_nested(root, folder, *, linked):
    """Exclude the new path before creating it, preserving existing ignore rules."""
    ignore = root / ".gitignore"
    if ignore.is_symlink():
        raise ValueError(f"{ignore} is a symbolic link. Git requires a regular file.")
    pattern = f"/{folder.name}".encode()
    existing = ignore.read_bytes() if ignore.exists() else b""
    if (root / ".git").exists() and git(root, "ls-files", "--", folder.name):
        raise ValueError(f"Root Git already tracks files at {folder.name}.")
    # Only reuse a literal rule if no later negation could override it.
    # A trailing slash excludes a directory but leaves a symlink visible.
    for rule in reversed(existing.splitlines()):
        if rule.startswith(b"!"):
            break
        if rule == pattern or (not linked and rule == pattern + b"/"):
            return
    with ignore.open("ab") as file:
        if existing and not existing.endswith(b"\n"):
            file.write(b"\n")
        file.write(pattern + b"\n")


def is_checkout(path):
    """Ask Git to validate a checkout root, including a linked worktree."""
    if not (path / ".git").exists():
        return False
    try:
        return Path(git(path, "rev-parse", "--show-toplevel")).samefile(path)
    except subprocess.CalledProcessError:
        return False


def manuscript_folders(root):
    """Use the project's layout table for custom names, including linked papers."""
    folders = {"manuscript"}
    layout = root / "AGENTS.md"
    if layout.is_file():
        for line in layout.read_text(encoding="utf-8").splitlines():
            cells = line.strip().strip("|").split("|")
            if len(cells) >= 2 and re.match(r"manuscript\b", cells[1].strip(), re.I):
                folders.add(cells[0].strip().strip("`").rstrip("/"))
    return folders


def add(root, component, edition=None, name=None, link=None, *, data_only=False):
    """Render a component from project.md's frontmatter and this kit's templates.

    A new manuscript, shared repository, or slide edition needs a fresh directory.
    Response and outreach files can join existing folders if their paths are free.
    A name is the folder of a manuscript or repository, in place of the default
    one, so adding a second never moves the first. A link uses an existing checkout
    as it is instead of rendering a template.
    """
    nested = component in {"manuscript", "repository"}
    if data_only and (component != "repository" or link is not None):
        raise ValueError("--data-only is for a new repository only.")
    if link is not None and not nested:
        raise ValueError("--link takes a checkout for a manuscript or repository.")
    slug, title, authors = identity(
        root, check_authors=component == "repository" and link is None and not data_only
    )
    if (
        nested
        and link is None
        and not data_only
        and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
    ):
        raise ValueError("Use a lowercase, hyphen-separated slug in project.md.")
    if name is not None and not nested and component != "response":
        raise ValueError("--name is for a manuscript, repository, or response.")
    folder = nested_folder(component, name)
    destinations = {
        "agent-roles": "agent-roles.md",
        "manuscript": folder,
        "repository": folder,
        "outreach": "outreach",
        "slides": "slides",
        "response": f"{folder}/submission",
    }
    destination = root / destinations[component]
    if component == "outreach" and not destination.exists():
        legacy = root / "manuscript/outreach"
        if not legacy.parent.is_symlink() and legacy.is_dir():
            destination = legacy
    if component == "response":
        papers = manuscript_folders(root)
        if folder not in papers:
            raise ValueError(
                f"{folder}/ is not listed as a manuscript. Check the paper name "
                "and the layout table in AGENTS.md."
            )
        if not is_checkout(root / folder):
            others = sorted(
                p.name for p in root.iterdir() if p.name in papers and is_checkout(p)
            )
            raise ValueError(
                f"No manuscript repository at {folder}/. "
                + (
                    f"Manuscripts here: {', '.join(others)}. Select the paper with --name."
                    if others
                    else "Set up the authoritative manuscript repository first."
                )
            )
    if edition is not None and (
        component != "slides" or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", edition)
    ):
        raise ValueError(
            "--edition takes a lowercase, hyphen-separated name for slides."
        )
    # A link whose checkout is missing does not "exist", but still holds the place.
    if nested and (destination.exists() or destination.is_symlink()):
        raise ValueError(
            f"{destination} already exists; preserve it rather than creating a new repository."
        )
    reminder = (
        f"Record {destination.name}/ as a {component} in the layout table in AGENTS.md. "
        f"Start the Contents cell with {component.capitalize()}."
    )
    if link is not None:
        checkout = link.expanduser().resolve()
        if not is_checkout(checkout):
            raise ValueError(f"{checkout} is not the top folder of a Git checkout.")
        if root.is_relative_to(checkout) or checkout.is_relative_to(root):
            raise ValueError("Link a separate checkout outside the project.")
        ignore_nested(root, destination, linked=True)
        destination.symlink_to(checkout, target_is_directory=True)
        print(
            f"Linked {destination} to {destination.resolve()}; its files are unchanged."
        )
        print(reminder)
        return
    day = datetime.now(timezone.utc).date().isoformat()
    # A named component's files and package need names distinct from the default one's.
    named = nested and folder != component
    values = template_values(
        f"{slug}-{folder}" if named else slug, title, authors, title, day
    )
    with tempfile.TemporaryDirectory(
        prefix="research-component-", dir=root if component == "slides" else None
    ) as temporary:
        stage = Path(temporary) / component
        template = PACKAGE / "templates" / ("data-only" if data_only else component)
        shutil.copytree(template, stage)
        for relative, text in render(template, values).items():
            (stage / relative).write_text(text, encoding="utf-8")
        if nested:
            git(stage, "init", "-b", "main")
        if component == "slides":
            destination = install_slide_edition(stage, destination, edition or "draft")
        elif nested:
            ignore_nested(root, destination, linked=False)
            shutil.copytree(stage, destination)
        elif component == "agent-roles":
            roster = (stage / "agent-roles.md").read_text(encoding="utf-8")
            try:
                with destination.open("x", encoding="utf-8") as file:
                    file.write(roster)
            except FileExistsError:
                raise ValueError(
                    f"{destination} already exists; edit it rather than adding a new roster."
                ) from None
        else:
            # Optional files may join an existing folder, but never replace a file.
            if destination.is_symlink():
                raise ValueError(
                    f"Refusing to write through the link at {destination}."
                )
            clashes = [
                str(path.relative_to(stage))
                for path in stage.rglob("*")
                if (target := destination / path.relative_to(stage)).is_symlink()
                or (path.is_file() and target.exists())
            ]
            if clashes:
                raise ValueError(
                    f"{destination} already has {', '.join(clashes)}; compare the template manually."
                )
            shutil.copytree(stage, destination, dirs_exist_ok=True)
    print(f"Added {component} in {destination}; no files staged or committed.")
    if named:
        print(reminder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="project directory (default: current directory)",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    adopt = commands.add_parser(
        "adopt", help="Attach to an existing project without restructuring it"
    )
    adopt.add_argument(
        "--editable",
        type=Path,
        help="Link a pilot project to a development checkout or runtime folder",
    )
    adopt.add_argument(
        "--source",
        default=DEFAULT_SOURCE,
        help="Git URL or local repository to record for future updates",
    )
    adopt.add_argument(
        "--title", help="project title, recorded in project.md for later components"
    )
    adopt.add_argument(
        "--author",
        action="append",
        help="project author, recorded in project.md; repeat for each author",
    )
    commands.add_parser(
        "status", help="Show the installed version and local changes, offline"
    )
    commands.add_parser(
        "migrate", help=f"Move a project from {LEGACY}/ (before 4.0) to {FOLDER}/"
    )
    upgrade = commands.add_parser(
        "update", help="Install the latest release or a selected version"
    )
    group = upgrade.add_mutually_exclusive_group()
    group.add_argument(
        "--to", metavar="REF", help="install and pin a release tag or commit"
    )
    group.add_argument(
        "--unpin", action="store_true", help="follow the latest release again"
    )
    upgrade.add_argument(
        "--source",
        metavar="URL",
        help="use another repository URL or local Git repository",
    )
    upgrade.add_argument(
        "--dry-run",
        action="store_true",
        help="report what would be installed; change nothing",
    )
    create = commands.add_parser(
        "add", help="Create an optional component only when needed"
    )
    create.add_argument(
        "component",
        choices=[
            "agent-roles",
            "manuscript",
            "repository",
            "outreach",
            "response",
            "slides",
        ],
    )
    create.add_argument(
        "--edition",
        help="slides only: occasion directory, e.g. 2027-03-12-seminar (default: draft)",
    )
    create.add_argument(
        "--name",
        help="manuscript, repository, or response only: folder of that manuscript or "
        "repository (default: manuscript or repository)",
    )
    create.add_argument(
        "--data-only",
        action="store_true",
        help="start a repository with a dataset README and no code scaffold",
    )
    create.add_argument(
        "--link",
        metavar="CHECKOUT",
        type=Path,
        help="manuscript or repository only: link this existing Git checkout "
        "instead of creating a new one",
    )
    internal = commands.add_parser("_install", help=argparse.SUPPRESS)
    internal.add_argument("target", type=Path)
    internal.add_argument("--origin", required=True)
    internal.add_argument("--revision", required=True)
    internal.add_argument("--pin", default="")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == "migrate":
            migrate(root)
        elif is_legacy(args.target if args.command == "_install" else root):
            # Updaters before 4.0 call _install and report this message.
            raise ValueError(MIGRATE)
        elif args.command == "adopt":
            if (root / "workflow.json").exists() or (root / FOLDER).exists():
                raise ValueError(
                    "Workflow already attached; use update or preserve it before switching modes."
                )
            install(
                root,
                runtime(args.editable) if args.editable else PACKAGE,
                origin=args.source,
                editable=bool(args.editable),
            )
            describe(root, args.title, args.author or [])
        elif args.command == "_install":
            install(
                args.target,
                origin=args.origin,
                revision=args.revision,
                pin=args.pin,
                verified=True,
            )
        elif not (root / FOLDER).is_dir():
            raise ValueError(
                f"No {FOLDER}/ found; run from the project root or use --root."
            )
        elif args.command == "status":
            status(root)
        elif args.command == "update":
            update(root, args.to, args.unpin, args.source, args.dry_run)
        elif args.command == "add":
            add(
                root,
                args.component,
                args.edition,
                args.name,
                args.link,
                data_only=args.data_only,
            )
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
