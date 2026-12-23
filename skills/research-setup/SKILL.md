---
name: research-setup
description: Start a research project in an empty directory or adopt the workflow in an existing project while preserving its files and local conventions.
---

# Set Up a Research Workflow

Resolve this SKILL.md through any symlink. The kit root is two directories above
its containing folder. Use `research_workflow.py` from a kit checkout. Inside
an installed `.workflow/` snapshot the same launcher is named `workflow.py`.
Keep the complete kit together for setup.

## Existing projects

When asked to adopt the workflow, inspect the project's instructions and
repository boundaries first. Run from its root:

```sh
python <kit-root>/research_workflow.py adopt [--title "<title>"] [--author "<author>" ...]
```

Pass the known title and authors, one `--author` each, for later components.
Adoption adds a pinned snapshot and an `AGENTS.md` pointer, and records them in
the frontmatter of `project.md`; add them by hand to existing frontmatter.
Preserve local rules. Compare them, and any conventions the author has given
agents elsewhere, with `.workflow/conventions.md`; list each conflict for the
author and record the ones kept under `## Workflow overrides` in AGENTS.md.
Adoption alone grants no permission to change science, environments, manuscript
settings, remotes, or publication status.
Use `--editable /path/to/checkout` only for an explicitly designated pilot.

## New projects

Confirm the intended directory. Require it to be empty, except for empty
reserved `.git`, `.agents`, `.codex`, `.claude`, `.gemini`, and `.aws` directories. For a
populated project, use adoption instead of copying a scaffold over it.

Derive a lowercase kebab-case slug from the directory name. Collect the missing
title, authors, and short objective, reusing information already supplied. Ask
one question at a time when needed. The title can serve as the description.
Confirm any directory rename. Ask about an existing Overleaf project when
manuscript work is part of the current task; do not require future publication
choices to begin.

```sh
python <kit-root>/research_workflow.py init "$PWD" \
  --title "<title>" --author "<author>" [--author ...] --desc "<objective>" \
  [--rename-to "<confirmed-slug>"] [--overleaf-url "<url-or-id>"]
```

Quote each value. Setup needs only Python 3.11+ and Git. It commits the private
root repository locally. Pass `--commit` to also commit new nested repositories,
only with explicit authorization; never commit into an Overleaf checkout.

Add `--manuscript` or `--repository` when needed. An Overleaf URL implies
`--manuscript` and preserves the authoritative remote as `overleaf`.
Remote creation and publication require explicit authorization.

## Verify and continue

Read the project's `AGENTS.md`. Check `python .workflow/workflow.py status` and
the frontmatter of `project.md`. After initialization, also verify the dated
journal, bibliography, and independent Git roots for any requested components.
Confirm root Git excludes them. Continue the research task using
`.workflow/conventions.md` and record the objective, evidence, and next action
in the project context and journal.
