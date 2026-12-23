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
the `arxiv` ID and `doi` once they exist. With several manuscripts, use the
paper's own entry under `manuscripts`.

## Set up and build

- When writing starts and no manuscript repository exists, run
  `python .research-workflow/workflow.py add manuscript`. For an existing
  Overleaf project, use its authorized checkout rather than a competing
  manuscript. `--link PATH` attaches a checkout kept elsewhere.
- Run `latexmk` (or `just build`) from the manuscript's folder; `.latexmkrc`
  selects the main file. Use `latexmk other.tex` for supplemental material or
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

## Several papers in one project

- For a separate paper, choose a folder with `add manuscript --name methods`
  or a similar name. In the project layout in `AGENTS.md`, start its Contents
  cell with `Manuscript` so `add response --name methods` can identify it.
- Keep each paper's sources self-contained, including the figures, macros, and
  bibliography it uses. Co-authors, Overleaf, and arXiv receive only that folder.
- Keep notation and shared numerical values consistent between companion papers,
  or state the difference. When a shared result changes, list every paper that
  uses it and its stage; the authors decide how to correct a submitted one.
- Cite a companion paper where relevant and explain its contribution. Flag text,
  figures, or claims that appear in both.

## Revisions and referee reports

- Generate diffs explicitly with `latexdiff --flatten old.tex new.tex >
  revision_diff.tex`, then `latexmk revision_diff.tex`. Review bibliography and
  package-specific diff issues for the actual manuscript.
- Create only the response and material the actual report needs;
  `python .research-workflow/workflow.py add response` adds a starting template
  under `manuscript/submission/`, or with `--name <name>` under that paper's
  folder. Map each response to manuscript edits and evidence.

For a submission audit or a recheck after corrections, use
`manuscript-preflight`.
