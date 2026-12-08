---
name: research-repository
description: Promote approved research code to the project's shared repository, organize and document it for collaborators, and prepare authorized codebase releases.
---

# Research Repository

## Promote

- Promote only the results the author approves. Create `repository/` with
  `python .workflow/workflow.py add repository` if needed.
- Move each model and its observables once, then make workspace experiments
  import the shared version. Label the retained prototype as superseded, linking
  its replacement, rather than keeping two active implementations.
- Reproduce promoted results using shared code and inputs alone. Compare with
  the private evidence. Record the promotion and any
  discrepancy in the journal.

## Organize

- Separate model code, figure generators, and analytic checks as needed.
- Declare dependencies in `pyproject.toml` as shared code starts using them.
  Defer locking until release.
- Keep the README current: map each figure or analytic claim to its script and
  shared model, with inputs, parameters, expected output, command, and
  approximate runtime. For a cache, record the generating code version and how
  to rebuild or invalidate it; a cache must not be the only source of a result.

## Collaborate

- Work on a branch. Merge collaborators' changes and preserve fetched history.
- At an authorized public revision, squash-merge the branch into `main`, so
  `main` always represents the latest release.

## Release

A codebase release accompanies a manuscript version, such as a preprint, a
revision, or the published paper. Prepare it completely, then wait for explicit
authorization before tagging, pushing, making the repository public, or
uploading an archive.

- With uv, run `uv lock`, then reproduce representative outputs in a clean
  environment with `uv sync --locked` and `uv run --locked`. Include
  `pyproject.toml` and `uv.lock`. Retain other managers unless migration is
  requested.
- Document system tools, fonts, and hardware separately; the lockfile does not
  capture them. Preserve an existing release lock unless a change is
  intentional.
- Check the results against the manuscript version being released, keep
  numerical settings and model choices explicit, and record the workflow version
  used (`workflow.json`).
- Before anything becomes public, review the files and history to be published
  for private paths, workspace references, credentials, unpublished data,
  oversized files, and the licenses of included material.
- Confirm the license and how to cite the code. Tag each release and record in
  the README which manuscript version it accompanies; add an archive DOI, for
  example from Zenodo, once one exists.
