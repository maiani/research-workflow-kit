"""Offline lifecycle tests using local synthetic releases and real project files."""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
PACKAGE = SKILL
SCRIPT = PACKAGE / "tools/workflow.py"
RELATIVE = "."
spec = importlib.util.spec_from_file_location("workflow", SCRIPT)
workflow = importlib.util.module_from_spec(spec)
spec.loader.exec_module(workflow)


def has_revision(ref):
    """Whether this checkout's history includes a release, for migration tests."""
    return (
        subprocess.run(
            ["git", "-C", str(SKILL), "rev-parse", "--verify", "--quiet", ref],
            capture_output=True,
        ).returncode
        == 0
    )


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.project = self.base / "paper"
        self.project.mkdir()
        self.env = dict(
            os.environ,
            GIT_AUTHOR_NAME="Test",
            GIT_AUTHOR_EMAIL="test@example.invalid",
            GIT_COMMITTER_NAME="Test",
            GIT_COMMITTER_EMAIL="test@example.invalid",
        )

    def run_cli(self, *args, script=SCRIPT, ok=True):
        result = subprocess.run(
            [sys.executable, str(script), "--root", str(self.project), *args],
            text=True,
            capture_output=True,
            env=self.env,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def git(self, path, *args):
        return subprocess.check_output(
            ["git", "-C", str(path), *args],
            text=True,
            stderr=subprocess.PIPE,
            env=self.env,
        ).strip()

    def state(self, **values):
        path = self.project / ".research-workflow/installed.json"
        record = json.loads(path.read_text())
        record.update(values)
        path.write_text(json.dumps(record))
        return record

    def releases(self):
        repo = self.base / "upstream"
        shutil.copytree(
            PACKAGE,
            repo / RELATIVE,
            ignore=shutil.ignore_patterns(".git", "__pycache__"),
        )
        self.git(repo, "init", "-b", "main")
        revisions = []
        script = repo / "tools/workflow.py"

        def patch(old, new):
            text = script.read_text()
            self.assertEqual(text.count(old), 1, old)
            script.write_text(text.replace(old, new))

        for version in ["3.0.0", "3.1.0"]:
            (repo / RELATIVE / "release.txt").write_text(version)
            if version == "3.0.0":
                # Like the real 3.0.0, this installer records no version label.
                patch("version=version,", "")
            # The second release adds new installer behavior, proving re-execution.
            if version == "3.1.0":
                patch("pin=pin,", "pin=pin, new_installer_ran=True,")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-m", version)
            self.git(repo, "tag", "v" + version)
            revisions.append(self.git(repo, "rev-parse", "HEAD"))
        return repo, revisions

    def test_adoption_from_checkout(self):
        entry = SKILL / "research_workflow.py"
        subprocess.run(
            [sys.executable, str(entry), "adopt"],
            cwd=self.project,
            check=True,
            capture_output=True,
        )
        self.assertEqual(self.state()["mode"], "snapshot")
        self.assertFalse((self.project / "workflow.json").exists())
        self.assertFalse((self.project / "repository").exists())
        self.assertFalse((self.project / ".agents").exists())

    def test_minimal_initialization_and_on_demand_components(self):
        subprocess.run(
            [
                sys.executable,
                str(SKILL / "tools/init_project.py"),
                str(self.project),
                "--title",
                "Paper",
                "--author",
                'A "quoted" author',
            ],
            check=True,
            env=self.env,
            stdout=subprocess.PIPE,
        )
        for absent in [
            "agent-roles.md",
            "manuscript",
            "repository",
            "outreach",
            "guides",
            "slides",
        ]:
            self.assertFalse((self.project / absent).exists())
        # Objectives and the index appear only as reusable work accumulates.
        workspace = self.project / "workspace"
        self.assertEqual(list(workspace.iterdir()), [workspace / ".gitkeep"])
        # The private root starts with a clean local commit.
        self.git(self.project, "rev-parse", "--verify", "HEAD")
        self.assertFalse(self.git(self.project, "status", "--porcelain"))
        # The shared-workflow block sits once under the title, ahead of the project map.
        agents = (self.project / "AGENTS.md").read_text()
        self.assertEqual(agents.count("<!-- BEGIN research-workflow -->"), 1)
        self.assertLess(
            agents.index("<!-- BEGIN research-workflow -->"),
            agents.index("## Project layout"),
        )
        self.assertIn("`paper-manuscript`", agents)
        self.assertNotIn("{{", agents)
        # Overrides have one recorded home, which the block names.
        end = agents.index("<!-- END research-workflow -->")
        self.assertIn("`## Workflow overrides`", agents[:end])
        self.assertLess(end, agents.index("\n## Workflow overrides\n"))
        # The snapshot carries the changelog, to check overrides after an update.
        self.assertEqual(
            (self.project / ".research-workflow/CHANGELOG.md").read_text(),
            (SKILL / "CHANGELOG.md").read_text(),
        )
        # One file records the project's identity; the kit keeps its state in .research-workflow/.
        self.assertEqual(
            workflow.identity(self.project), ("paper", "Paper", ['A "quoted" author'])
        )
        self.assertIn("\n# Paper\n", (self.project / "project.md").read_text())
        meta = workflow.read_frontmatter(self.project / "project.md")
        self.assertEqual(meta["stage"], "exploration")
        self.assertFalse((self.project / "workflow.json").exists())
        self.assertTrue(self.state()["version"])
        launcher = self.project / ".research-workflow/workflow.py"
        self.assertTrue(
            (launcher.parent / "skills/research-outreach/SKILL.md").is_file()
        )
        subprocess.run(
            [sys.executable, str(launcher), "add", "outreach"],
            cwd=self.project,
            env=self.env,
            check=True,
            capture_output=True,
        )
        outreach = self.project / "outreach"
        self.assertEqual(list(outreach.iterdir()), [outreach / "README.md"])
        self.assertEqual(
            self.git(outreach, "rev-parse", "--show-toplevel"), str(self.project)
        )
        self.assertEqual(
            self.git(
                self.project, "ls-files", "--others", "--exclude-standard", "outreach"
            ),
            "outreach/README.md",
        )
        self.run_cli("add", "response", ok=False)
        for component in ["manuscript", "repository", "response"]:
            self.run_cli("add", component)
        self.assertTrue((self.project / "manuscript/submission/response.tex").exists())
        self.assertFalse((self.project / "manuscript/outreach").exists())
        self.assertNotIn("{{", (self.project / "repository/pyproject.toml").read_text())
        for name in ["manuscript", "repository"]:
            self.assertEqual(
                self.git(self.project / name, "rev-parse", "--show-toplevel"),
                str(self.project / name),
            )
            self.assertFalse(self.git(self.project / name, "ls-files"))
        self.run_cli("add", "manuscript", ok=False)

    def test_several_manuscripts_and_repositories(self):
        self.run_cli("adopt", "--title", "Project", "--author", "A. Author")
        (self.project / ".gitignore").write_text("*.log\n")
        self.run_cli("add", "manuscript")
        self.run_cli("add", "repository")
        first = self.project / "manuscript/.latexmkrc"
        original = first.read_bytes()
        for component, name in [("manuscript", "Paper_2"), ("repository", "solver")]:
            output = self.run_cli("add", component, "--name", name).stdout
            # The name alone does not say which role the folder has.
            self.assertIn(f"Record {name}/ as a {component}", output)
            folder = self.project / name
            self.assertEqual(
                self.git(folder, "rev-parse", "--show-toplevel"), str(folder)
            )
            for other in ["manuscript", "repository"]:
                self.run_cli("add", other, "--name", name, ok=False)
        # Adding a second never touches the first, and their names stay distinct.
        self.assertEqual(first.read_bytes(), original)
        self.assertIn("'paper.tex'", first.read_text())
        self.assertIn(
            "'paper-Paper_2.tex'",
            (self.project / "Paper_2/.latexmkrc").read_text(),
        )
        packages = [
            tomllib.loads((self.project / folder / "pyproject.toml").read_text())
            for folder in ["repository", "solver"]
        ]
        self.assertEqual(
            [package["project"]["name"] for package in packages],
            ["paper", "paper-solver"],
        )
        # The private root ignores every nested repository.
        self.assertEqual(
            (self.project / ".gitignore").read_text().splitlines(),
            [
                "*.log",
                "/manuscript",
                "/repository",
                "/Paper_2",
                "/solver",
            ],
        )
        with (self.project / "AGENTS.md").open("a") as layout:
            layout.write("\n| `Paper_2/` | Manuscript — methods | nested | Authors |\n")
        self.run_cli("add", "response", "--name", "Paper_2")
        self.assertTrue((self.project / "Paper_2/submission/response.tex").is_file())
        self.assertFalse((self.project / "manuscript/submission").exists())
        # The default folder can also be named explicitly.
        self.run_cli("add", "response", "--name", "manuscript")
        self.assertTrue((self.project / "manuscript/submission/response.tex").is_file())

    def test_named_manuscripts_need_no_unnamed_one(self):
        self.run_cli("adopt")
        error = self.run_cli("add", "response", ok=False).stderr
        self.assertIn("Set up the authoritative manuscript", error)
        self.run_cli("add", "manuscript", "--name", "paper-2")
        self.assertFalse((self.project / "manuscript").exists())
        with (self.project / "AGENTS.md").open("a") as layout:
            layout.write("\n| paper-2/ | Manuscript | nested | Authors |\n")
        # A response is never placed by guessing, even with a single candidate.
        error = self.run_cli("add", "response", ok=False).stderr
        self.assertIn("Manuscripts here: paper-2. Select the paper with --name", error)
        self.run_cli("add", "response", "--name", "other", ok=False)
        self.assertFalse((self.project / "other").exists())
        before = sorted(self.project.iterdir())
        for name in ["../letter", "a/b", "a b", "-a", ".a", "a.", "*", ""]:
            self.run_cli("add", "manuscript", f"--name={name}", ok=False)
        # Folders with a fixed meaning stay free, even before they exist.
        for name in ["workspace", "Slides", "outreach", "journal", "bibliography"]:
            self.run_cli("add", "manuscript", "--name", name, ok=False)
        self.run_cli("add", "manuscript", "--name", "repository", ok=False)
        self.run_cli("add", "repository", "--name", "manuscript", ok=False)
        self.assertEqual(sorted(self.project.iterdir()), before)
        for component in ["slides", "outreach", "agent-roles"]:
            self.run_cli("add", component, "--name", "paper-2", ok=False)

    def test_response_requires_a_manuscript(self):
        self.run_cli("adopt", "--title", "Paper", "--author", "A. Author")
        self.run_cli("add", "repository", "--name", "solver")
        self.run_cli("add", "response", "--name", "solver", ok=False)
        with (self.project / "AGENTS.md").open("a") as layout:
            layout.write(
                "\n| `solver/` | Repository with manuscript data | nested | Team |\n"
            )
        self.run_cli("add", "response", "--name", "solver", ok=False)
        self.assertFalse((self.project / "solver/submission").exists())

        source = self.base / "source"
        source.mkdir()
        self.git(source, "init")
        self.run_cli("add", "manuscript", "--name", "letter", "--link", str(source))
        with (self.project / "AGENTS.md").open("a") as layout:
            layout.write("| `letter/` | Manuscript | linked | Authors |\n")
        self.run_cli("add", "response", "--name", "letter")
        self.assertTrue((source / "submission/response.tex").is_file())

    def test_data_only_repository(self):
        self.run_cli("adopt")
        launcher = self.project / ".research-workflow/workflow.py"
        subprocess.run(
            [
                sys.executable,
                str(launcher),
                "add",
                "repository",
                "--name",
                "measurements",
                "--data-only",
            ],
            cwd=self.project,
            env=self.env,
            check=True,
            capture_output=True,
        )
        repo = self.project / "measurements"
        self.assertEqual({p.name for p in repo.iterdir()}, {".git", "README.md"})
        self.assertEqual(self.git(repo, "rev-parse", "--show-toplevel"), str(repo))
        self.assertIn("/measurements", (self.project / ".gitignore").read_text())
        self.run_cli("add", "manuscript", "--data-only", ok=False)
        self.run_cli("add", "repository", "--link", str(repo), "--data-only", ok=False)

    def test_repository_ignores_only_generated_data(self):
        self.run_cli("adopt", "--title", "Project", "--author", "A. Author")
        self.run_cli("add", "repository")
        repository = self.project / "repository"
        generated = ["data/run.csv", "figures/run.csv", "validation/run.csv"]
        inputs = ["inputs/run.csv", *(f"inputs/{path}" for path in generated)]
        for name in generated + inputs:
            (repository / name).parent.mkdir(parents=True, exist_ok=True)
            (repository / name).write_text("1\n")
        self.git(repository, "add", "-A")
        tracked = self.git(repository, "ls-files").splitlines()
        for name in generated:
            self.assertNotIn(name, tracked)
        for name in inputs:
            self.assertIn(name, tracked)

    def test_linked_checkouts(self):
        self.run_cli("adopt", "--author", "A. Author")
        self.git(self.project, "init")
        # A folder pattern from an earlier release would let Git track the link.
        (self.project / ".gitignore").write_text("/manuscript/\n")
        checkouts = {}
        for name in ["paper-source", "solver"]:
            checkouts[name] = self.base / name
            checkouts[name].mkdir()
            (checkouts[name] / "own.txt").write_text(name)
            self.git(checkouts[name], "init")
        source, solver = checkouts["paper-source"], checkouts["solver"]
        self.run_cli("add", "manuscript", "--link", str(source))
        self.run_cli("add", "repository", "--name", "solver", "--link", str(solver))
        for link, checkout in [
            ("manuscript", source),
            ("solver", solver),
        ]:
            self.assertTrue((self.project / link).is_symlink())
            self.assertEqual((self.project / link).resolve(), checkout.resolve())
            # The checkout keeps its own files: no template joins them.
            self.assertEqual(
                {path.name for path in checkout.iterdir()}, {".git", "own.txt"}
            )
        self.assertEqual(
            (self.project / ".gitignore").read_text(),
            "/manuscript/\n/manuscript\n/solver\n",
        )
        untracked = self.git(self.project, "status", "--porcelain")
        self.assertNotIn("manuscript", untracked)
        self.assertNotIn("solver", untracked)
        self.run_cli("add", "response")
        self.assertTrue((source / "submission/response.tex").is_file())
        # A link keeps its place even while its checkout is missing.
        solver.rename(self.base / "moved")
        for extra in [[], ["--link", str(source)]]:
            error = self.run_cli(
                "add", "repository", "--name", "solver", *extra, ok=False
            ).stderr
            self.assertIn("already exists", error)
        self.assertTrue((self.project / "solver").is_symlink())

    def test_linked_manuscript_keeps_other_writes_local(self):
        self.run_cli("adopt")
        source = self.base / "source"
        (source / "outreach").mkdir(parents=True)
        self.git(source, "init")
        self.run_cli("add", "manuscript", "--link", str(source))
        self.run_cli("add", "outreach")
        self.assertTrue((self.project / "outreach/README.md").is_file())
        self.assertFalse((source / "outreach/README.md").exists())

        submission = source / "submission"
        submission.symlink_to(self.base)
        self.run_cli("add", "response", ok=False)
        self.assertFalse((self.base / "response.tex").exists())
        submission.unlink()
        submission.mkdir()
        (submission / "response.tex").symlink_to(self.base / "draft")
        self.run_cli("add", "response", ok=False)
        self.assertFalse((self.base / "draft").exists())

    def test_nested_ignore_preserves_local_rules(self):
        self.run_cli("adopt", "--title", "Paper", "--author", "A. Author")
        self.git(self.project, "init")
        ignore = self.project / ".gitignore"
        rules = b"\r\n/repository\r\n!/repository\r\n# local  "
        ignore.write_bytes(rules)
        self.run_cli("add", "repository")
        self.assertEqual(ignore.read_bytes(), rules + b"\n/repository\n")
        self.git(self.project, "check-ignore", "repository")
        ignore.rename(self.base / "external")
        ignore.symlink_to(self.base / "external")
        self.run_cli("add", "manuscript", ok=False)
        self.assertFalse((self.project / "manuscript").exists())
        self.assertEqual(ignore.read_bytes(), rules + b"\n/repository\n")

    def test_link_needs_a_separate_checkout(self):
        self.run_cli("adopt")
        self.git(self.project, "init")
        plain = self.base / "plain"
        plain.mkdir()
        invalid = self.base / "invalid"
        (invalid / ".git").mkdir(parents=True)
        inside = self.project / "workspace"
        inside.mkdir()
        self.git(inside, "init")
        for target in [plain, invalid, inside, self.base / "missing", self.project]:
            self.run_cli("add", "manuscript", "--link", str(target), ok=False)
            self.assertFalse((self.project / "manuscript").is_symlink())
        self.assertFalse((self.project / ".gitignore").exists())
        self.git(plain, "init")
        self.run_cli("add", "outreach", "--link", str(plain), ok=False)

    def test_metadata_per_manuscript_leaves_project_identity(self):
        self.run_cli("adopt")
        (self.project / "project.md").write_text(
            """---
title: "Project"
slug: "paper"
authors:
  - "A. Author"
stage: "writing"
manuscripts:
  manuscript:
    title: "Letter"
    stage: "revision"
    repositories: [repository]
  methods-paper:
    title: "Methods"
    authors:
      - "B. Author"
    stage: "writing"
    repositories:
      - repository
      - solver
repositories:
  solver:
    code: "https://example.invalid/solver"
---
"""
        )
        self.assertEqual(
            workflow.identity(self.project, check_authors=True),
            ("paper", "Project", ["A. Author"]),
        )
        meta = workflow.read_frontmatter(self.project / "project.md")
        self.assertEqual(meta["stage"], "writing")
        self.run_cli("add", "repository", "--name", "solver")

    def test_agent_roles_from_adopted_snapshot(self):
        self.run_cli("adopt")
        snapshot = self.project / ".research-workflow"
        manager = snapshot / "tools/workflow.py"
        roster = self.project / "agent-roles.md"
        self.assertFalse(roster.exists())
        self.run_cli(
            "add", "agent-roles", "--edition", "draft", script=manager, ok=False
        )
        self.assertFalse(roster.exists())

        self.run_cli("add", "agent-roles", script=manager)
        self.assertEqual(
            roster.read_bytes(),
            (snapshot / "templates/agent-roles/agent-roles.md").read_bytes(),
        )
        self.assertIn("`@figures`", roster.read_text())
        self.assertFalse((self.project / "workspace").exists())
        roster.write_text("Our own roles\n")
        clash = self.run_cli("add", "agent-roles", script=manager, ok=False)
        self.assertIn("already exists; edit it", clash.stderr + clash.stdout)
        self.assertEqual(roster.read_text(), "Our own roles\n")

    def test_slides_from_adopted_snapshot(self):
        self.git(self.project, "init", "-b", "main")
        self.run_cli("adopt")
        snapshot = self.project / ".research-workflow"
        manager = snapshot / "tools/workflow.py"
        slides = self.project / "slides"
        self.assertFalse(slides.exists())
        slides.mkdir()
        existing = slides / "seminar.pptx"
        existing.write_bytes(b"existing deck")
        self.run_cli(
            "add", "slides", "--edition", "../elsewhere", script=manager, ok=False
        )
        self.assertEqual(list(slides.iterdir()), [existing])

        self.run_cli("add", "slides", script=manager)
        draft = slides / "draft"
        self.assertTrue((draft / "talk.tex").is_file())
        self.assertTrue((draft / "README.md").is_file())
        self.assertTrue((slides / "DESIGN.md").is_file())
        self.assertTrue((snapshot / "skills/research-slides/SKILL.md").is_file())
        self.assertEqual(
            self.git(draft, "rev-parse", "--show-toplevel"), str(self.project)
        )
        self.assertEqual(
            self.git(draft, "check-ignore", "build/talk.pdf"), "build/talk.pdf"
        )

        first = slides / "2027-03-12-seminar"
        draft.rename(first)
        (first / "talk.tex").write_text("First venue's source")
        (first / "presented.pdf").write_bytes(b"First venue's exact export")
        (slides / "DESIGN.md").write_text("Our design guide")
        self.run_cli("add", "slides", "--edition", first.name, script=manager, ok=False)
        self.run_cli("add", "slides", "--edition", "summer-school", script=manager)
        self.assertTrue((slides / "summer-school/talk.tex").is_file())
        self.assertFalse((slides / "summer-school/presented.pdf").exists())
        self.assertEqual((slides / "DESIGN.md").read_text(), "Our design guide")
        self.assertEqual((first / "talk.tex").read_text(), "First venue's source")
        self.assertEqual(
            (first / "presented.pdf").read_bytes(), b"First venue's exact export"
        )
        self.assertEqual(existing.read_bytes(), b"existing deck")
        self.assertEqual(
            self.git(
                first, "ls-files", "--others", "--exclude-standard", "presented.pdf"
            ),
            "presented.pdf",
        )

    def test_adoption_preserves_local_files_and_foreign_skills(self):
        (self.project / "AGENTS.md").write_text("# Local model\nOnly two models.\n")
        (self.project / "project.md").write_text("Scientific evidence")
        foreign = self.project / ".agents/skills/research-calculations"
        foreign.mkdir(parents=True)
        (foreign / "SKILL.md").write_text("My own skill")
        self.run_cli("adopt")
        agents = (self.project / "AGENTS.md").read_text()
        self.assertTrue(agents.startswith("# Local model\nOnly two models."))
        # The block routes only to the owned conventions file, so skills can be renamed.
        self.assertIn(".research-workflow/conventions.md", agents)
        self.assertNotIn(".research-workflow/skills/", agents)
        self.assertIn("`## Workflow overrides`", agents)
        self.assertEqual(
            (self.project / "project.md").read_text(), "Scientific evidence"
        )
        self.assertEqual((foreign / "SKILL.md").read_text(), "My own skill")
        self.assertFalse((self.project / "manuscript").exists())
        self.assertFalse((self.project / ".git").exists())
        self.run_cli("adopt", ok=False)

    def test_every_rule_is_a_default(self):
        conventions = (SKILL / "conventions.md").read_text()
        self.assertIn("## Defaults and overrides", conventions)
        self.assertIn("`## Workflow overrides`", conventions)
        routed = re.findall(
            r"\.research-workflow/(skills/[\w-]+/SKILL\.md)", conventions
        )
        self.assertTrue(routed)
        # A skill read mid-session repeats the precedence; preflight, which also
        # runs outside projects, opens by deferring to the project's instructions.
        for path in routed:
            text = " ".join((SKILL / path).read_text().split())
            self.assertTrue(
                "the project's AGENTS.md and the author's instructions override" in text
                or "Follow the project's instructions" in text,
                path,
            )

    def test_preflight_hands_over_to_the_pinned_copy(self):
        self.run_cli("adopt")
        skill = SKILL / "skills/manuscript-preflight/SKILL.md"
        named = re.search(r"`(\.research-workflow/\S+SKILL\.md)`", skill.read_text())
        self.assertTrue((self.project / named[1]).is_file())

    def test_release_pin_rollback_and_dirty_protection(self):
        repo, revisions = self.releases()
        # An existing index and dated folder belong to the project across releases.
        workspace = self.project / "workspace"
        records = {
            "scan-2026-01-15/README.md": "Check the latest inputs.\n",
            "index.md": (
                "## Open questions\n\n"
                "- [Scan](scan-2026-01-15/README.md) — `@analyst` `@reviewer`\n"
            ),
        }
        for path, content in records.items():
            (workspace / path).parent.mkdir(parents=True, exist_ok=True)
            (workspace / path).write_text(content)
        roster = self.project / "agent-roles.md"
        roster.write_text("Our analyst and reviewer\n")
        self.run_cli("adopt", "--source", str(repo))
        (self.project / "AGENTS.md").write_text(
            "Local instructions stay exactly unchanged\n"
        )
        (self.project / "model.py").write_text('MODEL = "fixed"\n')
        self.run_cli("update", "--to", "v3.0.0")
        self.assertEqual(self.state()["revision"], revisions[0])
        self.run_cli("update")
        self.assertEqual(self.state()["revision"], revisions[0])
        self.run_cli("update", "--unpin")
        self.assertEqual(self.state()["revision"], revisions[1])
        self.assertEqual(self.state()["version"], "v3.1.0")
        self.assertTrue(self.state()["new_installer_ran"])
        self.run_cli("update", "--to", "v3.0.0")
        # The older installer keeps the previous label; the updater must correct it.
        self.assertEqual(self.state()["version"], "v3.0.0")
        report = self.run_cli("status").stdout
        self.assertIn("Workflow v3.0.0 (snapshot, pinned to v3.0.0)", report)
        self.assertIn("matches the installed revision", report)
        self.assertEqual(roster.read_text(), "Our analyst and reviewer\n")
        for path, content in records.items():
            self.assertEqual((workspace / path).read_text(), content)
        self.assertEqual((self.project / "model.py").read_text(), 'MODEL = "fixed"\n')
        self.assertEqual(
            (self.project / "AGENTS.md").read_text(),
            "Local instructions stay exactly unchanged\n",
        )
        conventions = self.project / ".research-workflow/conventions.md"
        conventions.write_text("Local work")
        self.run_cli("update", "--unpin", ok=False)
        self.assertEqual(conventions.read_text(), "Local work")
        # Status reports the refusal offline; a dry run refuses like the update itself.
        self.assertIn("local changes", self.run_cli("status").stdout)
        self.run_cli("update", "--dry-run", ok=False)

    def test_dry_run_reports_without_updating(self):
        repo, revisions = self.releases()
        self.run_cli("adopt", "--source", str(repo))
        # A development snapshot is not a release: say the selected one may be older.
        self.assertIn("not a release", self.run_cli("update", "--dry-run").stdout)
        self.run_cli("update", "--to", "v3.0.0")
        self.assertIn(
            "Up to date: v3.0.0 (pinned)", self.run_cli("update", "--dry-run").stdout
        )
        self.assertIn(
            "to v3.1.0", self.run_cli("update", "--dry-run", "--unpin").stdout
        )
        self.assertEqual(self.state()["revision"], revisions[0])
        self.assertEqual(self.state()["pin"], "v3.0.0")
        self.state(source=str(self.base / "missing"))
        self.run_cli("update", "--dry-run", ok=False)

    def test_clean_release_checkout_is_up_to_date(self):
        repo, revisions = self.releases()
        self.run_cli("adopt", "--source", str(repo), script=repo / "tools/workflow.py")
        self.assertEqual(self.state()["revision"], revisions[1])
        self.assertIn("Up to date: v3.1.0", self.run_cli("update", "--dry-run").stdout)

    def test_adoption_records_identity_in_project_md(self):
        self.project = self.base / "My Paper"
        self.project.mkdir()
        self.run_cli("adopt")
        self.assertFalse((self.project / "project.md").exists())
        # Components never receive empty metadata; the slug follows the folder.
        self.assertIn("project.md", self.run_cli("add", "repository", ok=False).stderr)
        self.assertFalse((self.project / "repository").exists())
        self.run_cli("add", "manuscript")
        latexmkrc = (self.project / "manuscript/.latexmkrc").read_text()
        self.assertIn("my-paper.tex", latexmkrc)
        # A title and authors join an existing summary as frontmatter.
        self.project = self.base / "with-metadata"
        self.project.mkdir()
        (self.project / "project.md").write_text("# Notes\nExisting summary\n")
        authors = ["A. Author", 'B. "Quoted" Author, Jr.']
        self.run_cli(
            "adopt",
            "--title",
            "Paper: one",
            "--author",
            authors[0],
            "--author",
            authors[1],
        )
        text = (self.project / "project.md").read_text()
        self.assertTrue(text.startswith("---\n"))
        self.assertTrue(text.endswith("---\n\n# Notes\nExisting summary\n"))
        self.assertEqual(
            workflow.identity(self.project), ("with-metadata", "Paper: one", authors)
        )
        self.run_cli("add", "repository")
        manifest = tomllib.loads(
            (self.project / "repository/pyproject.toml").read_text()
        )
        self.assertEqual(manifest["project"]["name"], "with-metadata")
        self.assertEqual(
            manifest["project"]["authors"], [{"name": name} for name in authors]
        )
        readme = (self.project / "repository/README.md").read_text()
        self.assertTrue(readme.startswith("# Paper: one\n"))
        # Without a summary, adoption starts one; existing frontmatter stays as written.
        self.project = self.base / "new-summary"
        self.project.mkdir()
        self.run_cli("adopt", "--title", "Paper")
        self.assertEqual(
            (self.project / "project.md").read_text(),
            '---\ntitle: "Paper"\nslug: "new-summary"\n---\n\n# Paper\n',
        )
        self.project = self.base / "own-frontmatter"
        self.project.mkdir()
        own = "---\ntitle: Mine\n---\nBody\n"
        (self.project / "project.md").write_text(own)
        result = self.run_cli("adopt", "--author", "A. Author")
        self.assertIn("already has frontmatter", result.stdout)
        self.assertEqual((self.project / "project.md").read_text(), own)

    def test_invalid_component_metadata_leaves_existing_project_intact(self):
        self.run_cli("adopt")
        summary = self.project / "project.md"
        summary.write_text(
            "---\ntitle: Study\nslug: Sam's study\nauthors: [Ada]\n---\n"
        )
        for component in ("manuscript", "repository"):
            self.assertIn("slug", self.run_cli("add", component, ok=False).stderr)
            self.assertFalse((self.project / component).exists())
        for authors in ("\n  - name: Ada", " [{name: Ada}]", " [Ada, Bob"):
            text = f"---\ntitle: Study\nauthors:{authors}\n---\n"
            summary.write_text(text)
            self.assertIn("authors", self.run_cli("add", "repository", ok=False).stderr)
            self.assertFalse((self.project / "repository").exists())
            self.assertEqual(summary.read_text(), text)
        self.run_cli("add", "slides")

    @unittest.skipUnless(
        has_revision("v3.4.0") and has_revision("v3.5.0"), "needs the 3.x release tags"
    )
    def test_migrate_from_3_x(self):
        # The next release is this working tree, committed on top of the real history.
        upstream = self.base / "upstream"
        self.git(self.base, "clone", "--quiet", str(SKILL), str(upstream))
        shutil.rmtree(upstream / "skills")
        shutil.copytree(
            PACKAGE,
            upstream,
            ignore=shutil.ignore_patterns(".git", "__pycache__"),
            dirs_exist_ok=True,
        )
        self.git(upstream, "add", "-A")
        self.git(upstream, "commit", "--quiet", "--allow-empty", "-m", "Next")
        current = self.git(upstream, "rev-parse", "HEAD")
        launcher = upstream / "research_workflow.py"

        def launch(*args, ok=True):
            result = subprocess.run(
                [sys.executable, str(launcher), *args],
                cwd=self.project,
                env=self.env,
                text=True,
                capture_output=True,
            )
            self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
            return result

        def contents():
            return {
                str(path.relative_to(self.project)): path.read_bytes()
                for path in self.project.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
            }

        for tag in ["v3.4.0", "v3.5.0"]:
            with self.subTest(tag):
                kit = self.base / f"kit-{tag}"
                self.git(self.base, "clone", "--quiet", "-b", tag, str(SKILL), str(kit))
                self.project = self.base / f"paper-{tag}"
                self.project.mkdir()
                self.run_cli(
                    "adopt", "--source", str(upstream), script=kit / "tools/workflow.py"
                )
                agents = self.project / "AGENTS.md"
                override = "- Replaces the commit rule in `.workflow/`.\r\n"
                with agents.open("ab") as file:
                    file.write(override.encode())
                before = contents()
                # The installed 3.x updater stops with instructions and changes nothing.
                old = self.project / ".workflow/tools/workflow.py"
                refused = self.run_cli("update", "--to", current, script=old, ok=False)
                self.assertIn("research_workflow.py migrate", refused.stderr)
                self.assertIn("migrate", self.run_cli("status", ok=False).stderr)
                self.assertIn("migrate", self.run_cli("adopt", ok=False).stderr)
                self.assertEqual(contents(), before)
                # Until then, the new launcher runs the project's own version.
                self.assertIn(f"Workflow {tag}", launch("status").stdout)
                conventions = self.project / ".workflow/conventions.md"
                original = conventions.read_bytes()
                conventions.write_text("Local work")
                self.assertIn("local changes", launch("migrate", ok=False).stderr)
                self.assertFalse((self.project / workflow.FOLDER).exists())
                conventions.write_bytes(original)

                report = launch("migrate").stdout
                self.assertFalse((self.project / ".workflow").exists())
                text = agents.read_bytes().decode()
                block = text[: text.index("<!-- END research-workflow -->")]
                self.assertIn("`.research-workflow/conventions.md`", block)
                self.assertNotIn("`.workflow/", block)
                # Text outside the block stays exactly as written and is listed.
                self.assertTrue(text.endswith(override))
                self.assertIn(override.strip(), report)
                self.assertEqual(self.state()["revision"], current)
                self.assertEqual(self.state()["source"], str(upstream))
                status = launch("status").stdout
                self.assertIn("matches the installed revision", status)
                self.assertEqual(
                    "workflow.json is no longer read" in status, tag == "v3.4.0"
                )
                launch("migrate", ok=False)
                # Older releases use the old folder, so they cannot replace this one.
                after = contents()
                refused = launch("update", "--to", tag, ok=False)
                self.assertIn("predates 4.0", refused.stderr)
                self.assertEqual(contents(), after)
                self.assertIn(
                    "Up to date", launch("update", "--dry-run", "--to", current).stdout
                )

    def test_migrate_refuses_malformed_instructions_before_installing(self):
        self.run_cli("adopt")
        old = self.project / ".workflow"
        (self.project / workflow.FOLDER).rename(old)
        agents = self.project / "AGENTS.md"
        block = workflow.BLOCK.replace(workflow.FOLDER, ".workflow")
        for malformed in (
            block.replace(workflow.END, ""),
            block.replace(workflow.BEGIN, ""),
            workflow.END + "\n" + workflow.BEGIN,
            block + "\n" + block,
            workflow.BEGIN + "\n" + block,
        ):
            with self.subTest(block=malformed):
                original = ("# Local rules\r\n" + malformed).encode()
                agents.write_bytes(original)
                self.assertIn("AGENTS.md", self.run_cli("migrate", ok=False).stderr)
                self.assertEqual(agents.read_bytes(), original)
                self.assertTrue((old / "conventions.md").is_file())
                self.assertFalse((self.project / workflow.FOLDER).exists())

        # A project without any block still gets one on migration.
        agents.write_text("# Local rules\n")
        self.run_cli("migrate")
        self.assertIn(workflow.BLOCK, agents.read_text())
        self.assertTrue(agents.read_text().startswith("# Local rules\n"))

    def test_migrate_refuses_unmanaged_editable_entries(self):
        for name in ("local-note.md", "notes", "skills", "LICENSE"):
            with self.subTest(entry=name):
                self.project = self.base / f"pilot-{name}"
                self.project.mkdir()
                self.run_cli("adopt", "--editable", str(SKILL))
                old = self.project / ".workflow"
                (self.project / workflow.FOLDER).rename(old)
                agents = self.project / "AGENTS.md"
                original = workflow.BLOCK.replace(workflow.FOLDER, ".workflow")
                agents.write_text(original)
                path = old / name
                if path.is_symlink():
                    path.unlink()
                if name == "notes":
                    path.mkdir()
                    (path / "local.md").write_text("Local work")
                elif name == "LICENSE":
                    path.symlink_to(agents)
                else:
                    path.write_text("Local work")
                self.assertIn(name, self.run_cli("migrate", ok=False).stderr)
                self.assertFalse((self.project / workflow.FOLDER).exists())
                self.assertEqual(agents.read_text(), original)
                if name == "notes":
                    self.assertEqual((path / "local.md").read_text(), "Local work")
                elif name == "LICENSE":
                    self.assertEqual(path.readlink(), agents)
                else:
                    self.assertEqual(path.read_text(), "Local work")

    def test_migrate_early_editable_pilot_with_root_metadata(self):
        # Before 3.5 the editable flag lived only in workflow.json. Earlier
        # launcher and scaffold links can dangle after the checkout changes.
        old = self.project / ".workflow"
        old.mkdir()
        for name in ("conventions.md", "tools", "workflow.py", "scaffold"):
            (old / name).symlink_to(SKILL / name)
        metadata = self.project / "workflow.json"
        original = '{"mode": "editable", "title": "Original"}'
        metadata.write_text(original)
        self.run_cli("migrate")
        self.assertFalse(old.exists())
        self.assertEqual(self.state()["mode"], "editable")
        self.assertEqual(
            (self.project / workflow.FOLDER / "workflow.py").resolve(),
            SKILL / "research_workflow.py",
        )
        self.assertEqual(metadata.read_text(), original)

    def test_migrate_editable_pilot_keeps_its_checkout(self):
        kit = self.base / "kit"
        shutil.copytree(
            PACKAGE, kit, ignore=shutil.ignore_patterns(".git", "__pycache__")
        )
        files = sorted(
            path for path in kit.rglob("*") if "__pycache__" not in str(path)
        )
        script = kit / "tools/workflow.py"
        self.run_cli("adopt", "--editable", str(kit), script=script)
        (self.project / workflow.FOLDER).rename(self.project / ".workflow")
        # Another checkout must not take over the pilot.
        self.assertIn("another checkout", self.run_cli("migrate", ok=False).stderr)
        self.run_cli("migrate", script=script)
        self.assertFalse((self.project / ".workflow").exists())
        self.assertEqual(self.state()["mode"], "editable")
        self.assertEqual(
            (self.project / workflow.FOLDER / "conventions.md").resolve(),
            (kit / "conventions.md").resolve(),
        )
        self.assertEqual(
            sorted(path for path in kit.rglob("*") if "__pycache__" not in str(path)),
            files,
        )

    def test_another_tools_workflow_folder_is_left_alone(self):
        other = self.project / ".workflow/pipeline.yml"
        other.parent.mkdir()
        other.write_text("steps: []\n")
        self.run_cli("adopt")
        self.run_cli("status")
        self.run_cli("migrate", ok=False)
        self.assertEqual(other.read_text(), "steps: []\n")

    def test_central_entry_uses_project_snapshot(self):
        self.run_cli("adopt", "--author", "A. Author")
        readme = self.project / ".research-workflow/templates/repository/README.md"
        readme.write_text("Pinned project template\n")
        subprocess.run(
            [sys.executable, str(SKILL / "research_workflow.py"), "add", "repository"],
            cwd=self.project,
            check=True,
            capture_output=True,
            env=self.env,
        )
        self.assertEqual(
            (self.project / "repository/README.md").read_text(),
            "Pinned project template\n",
        )

    def test_installed_launcher_can_adopt_another_project(self):
        self.run_cli("adopt")
        launcher = self.project / ".research-workflow/workflow.py"
        other = self.base / "second-project"
        other.mkdir()
        subprocess.run(
            [sys.executable, str(launcher), "adopt"],
            cwd=other,
            check=True,
            capture_output=True,
        )
        result = subprocess.run(
            [sys.executable, str(other / ".research-workflow/workflow.py"), "status"],
            cwd=other,
            check=True,
            text=True,
            capture_output=True,
        )
        self.assertIn("matches the installed revision", result.stdout)

    def test_update_handoff_trusts_the_calling_version(self):
        self.run_cli("adopt")
        conventions = self.project / ".research-workflow/conventions.md"
        conventions.write_text("Changed under older ownership rules")
        self.run_cli("update", ok=False)
        # Only update calls _install, after its own version has checked ownership.
        self.run_cli(
            "_install", str(self.project), "--origin", "local", "--revision", "r"
        )
        self.assertEqual(
            conventions.read_text(), (PACKAGE / "conventions.md").read_text()
        )

    def test_editable_mode_never_updates_checkout(self):
        self.run_cli(
            "adopt", "--editable", str(PACKAGE), "--title", "Paper", "--author", "A"
        )
        package = self.project / ".research-workflow"
        # Only the kit files are linked, not the checkout's history, tests, or docs.
        self.assertFalse(package.is_symlink())
        self.assertEqual(
            (package / "workflow.py").resolve(), PACKAGE / "research_workflow.py"
        )
        self.assertTrue((package / "conventions.md").is_symlink())
        for absent in [".git", "tests", "README.md", "AGENTS.md"]:
            self.assertFalse((package / absent).exists())
        self.assertEqual(self.state()["mode"], "editable")
        self.run_cli("add", "repository")
        self.run_cli("update", ok=False)
        self.assertIn("Editable installation", self.run_cli("status").stdout)

    def test_optional_files_join_existing_folders(self):
        self.run_cli("adopt", "--author", "A. Author")
        self.run_cli("add", "manuscript")
        submission = self.project / "manuscript/submission"
        submission.mkdir()
        (submission / "cover-letter.tex").write_text("Existing letter")
        self.run_cli("add", "response")
        self.assertTrue((submission / "response.tex").exists())
        self.assertEqual(
            (submission / "cover-letter.tex").read_text(), "Existing letter"
        )
        (submission / "response.tex").write_text("My response")
        self.assertIn("response.tex", self.run_cli("add", "response", ok=False).stderr)
        self.assertEqual((submission / "response.tex").read_text(), "My response")

    def test_existing_outreach_locations(self):
        self.run_cli("adopt")
        legacy = self.project / "manuscript/outreach"
        legacy.mkdir(parents=True)
        (legacy / "social-posts.md").write_text("Draft")
        root_outreach = self.project / "outreach"
        self.run_cli("add", "outreach")
        self.assertTrue((legacy / "README.md").is_file())
        self.assertEqual((legacy / "social-posts.md").read_text(), "Draft")
        (legacy / "README.md").write_text("Local guide")
        self.run_cli("add", "outreach", ok=False)
        self.assertEqual((legacy / "README.md").read_text(), "Local guide")
        self.assertFalse(root_outreach.exists())
        root_outreach.mkdir()
        self.run_cli("add", "outreach")
        self.assertTrue((root_outreach / "README.md").is_file())
        self.assertEqual((legacy / "README.md").read_text(), "Local guide")


if __name__ == "__main__":
    unittest.main()
