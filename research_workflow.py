#!/usr/bin/env python3
"""Install the central skills, start a project, or adopt the research workflow."""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Setup, plus skills that also work outside workflow projects; the rest stay pinned per project.
CENTRAL = [ROOT / "skills/research-setup", ROOT / "skills/manuscript-preflight"]


def main():
    """Handle central skill registration and forward other commands to their CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    install = commands.add_parser(
        "install", help="Register the central skills once for your agent"
    )
    install.add_argument(
        "--skills-dir",
        type=Path,
        default=Path.home() / ".agents/skills",
        help="agent skill directory (default: ~/.agents/skills)",
    )
    commands.add_parser(
        "init",
        help="Initialize an empty project; use init --help for options",
        add_help=False,
    )
    for name in ["adopt", "status", "update", "add", "migrate"]:
        commands.add_parser(
            name, help=f"Run {name} in the current project", add_help=False
        )
    # Each child parser owns its flags and help text. Forward its arguments
    # verbatim so an older launcher can run a newer project's commands.
    args, rest = parser.parse_known_args()
    if args.command == "install":
        if rest:
            parser.error("unrecognized arguments: " + " ".join(rest))
        folder = args.skills_dir.expanduser().resolve()
        folder.mkdir(parents=True, exist_ok=True)
        preserved = []
        for skill in CENTRAL:
            target = folder / skill.name
            if target.is_symlink() and target.resolve() == skill.resolve():
                print(f"Already installed: {target}")
            elif target.exists() or target.is_symlink():
                preserved.append(str(target))
            else:
                try:
                    target.symlink_to(skill, target_is_directory=True)
                except OSError as error:
                    parser.exit(
                        1,
                        f"Cannot link the skill: {error}\n"
                        f"Keep the complete kit at {ROOT} and ask the agent to read {skill / 'SKILL.md'}.\n",
                    )
                print(f"Installed {target}")
        if preserved:
            parser.error(
                f"Preserving existing skills at {', '.join(preserved)}; review them before installing."
            )
        print("Ask your agent: Use research-setup to start or adopt this project.")
        return
    if args.command == "init":
        script = ROOT / "tools/init_project.py"
    else:
        # Adoption and migration need this kit. Once attached, the project's snapshot
        # supplies add, status and update; before 4.0 it was in .workflow/.
        script = ROOT / "tools/workflow.py"
        if args.command not in {"adopt", "migrate"}:
            for folder in [".workflow", ".research-workflow"]:
                local = Path.cwd() / folder / "tools/workflow.py"
                if local.is_file():
                    script = local
    command = [sys.executable, str(script)]
    if args.command != "init":
        command.append(args.command)
    raise SystemExit(subprocess.call(command + rest))


if __name__ == "__main__":
    main()
