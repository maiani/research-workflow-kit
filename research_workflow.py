#!/usr/bin/env python3
"""Start a project, adopt the research workflow, or manage an attached project."""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    """Forward each command to the script that implements it."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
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
