---
name: research-manuscript
description: Draft or revise a research manuscript or referee response using the project's verified evidence.
---

# Research Manuscript

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Preserve collaborator edits. Trace substantive claims to evidence and flag
unverified interpretations and unresolved author decisions.

In a workflow project, keep the target `journal`, the `funding` to
acknowledge, and the `stage` in the frontmatter of `project.md`. Update the
stage when writing starts and at submission, revision, and publication, and add
the `arxiv` ID and `doi` once they exist.

## Set up and build

- When writing starts and no manuscript repository exists, run
  `python .research-workflow/workflow.py add manuscript`. For an existing
  Overleaf project, use its authorized checkout rather than a competing
  manuscript.
- Run `latexmk` (or `just build`) from `manuscript/`; `.latexmkrc` selects the
  main file. Use `latexmk other.tex` for supplemental material or
  `latexmk submission/response.tex` for a response letter.
- Keep `aux/` and `out/` for incremental builds. `just clean` keeps PDFs,
  `just clean-all` also removes them, and both accept filenames. `just watch`
  previews continuously. Overleaf uses its own paths and build commands.
- Inspect the rendered output. Changes to build settings, formatting, or
  dependency locks are separate project changes.

## Source conventions

- Use semantic line breaks ([sembr.org](https://sembr.org)): start each
  sentence, and useful long clauses, on a new source line, even without a
  formatter.
- Badness formatting is optional: `just format` or `just format-check` use the
  repository's `badness.toml` and skip generated `*_diff.tex` files and BibTeX
  files. Pynakes owns the layout of `.bib` files; two formatters on one file
  rewrite each other's output.
- Pre-commit hooks are opt-in: Badness formats LaTeX sources, and Pynakes checks
  BibTeX entries, including duplicate citation keys, offline. Run `just install-hooks`
  only when wanted and `pre-commit` is installed; hooks are per clone and
  Overleaf does not run them.

## Revisions and referee reports

- Generate diffs explicitly with `latexdiff --flatten old.tex new.tex >
  revision_diff.tex`, then `latexmk revision_diff.tex`. Review bibliography and
  package-specific diff issues for the actual manuscript.
- Create only the response and material the actual report needs;
  `python .research-workflow/workflow.py add response` adds a starting template
  under `manuscript/submission/`. Map each response to manuscript edits and
  evidence.

For a submission audit or a recheck after corrections, use
`manuscript-preflight`.
