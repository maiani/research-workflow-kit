---
name: research-repository
description: Promote approved research code and data to the project's shared repository, organize and document it for collaborators, and prepare authorized releases.
---

# Research Repository

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

## Promote

- Promote only the results the author approves. Create `repository/` with
  `python .research-workflow/workflow.py add repository` if needed.
- Move each model and its observables once, then make workspace experiments
  import the shared version. Label the retained prototype as superseded, linking
  its replacement, rather than keeping two active implementations.
- Reproduce promoted results using shared code and inputs alone. Compare with
  the private evidence. Record the promotion and any
  discrepancy in the journal.

## Organize

Grow toward this layout as results are promoted, creating each folder when it
is first used:

```text
<package>/      model and observables, in descriptively named modules
compute/        per figure: calculate, assert the result, save data/<stem>.npz
plots/          per figure: load data/<stem>.npz and only draw
analytics/      self-contained checks of the paper's closed forms
notebooks/      exploration notebooks that import the package
tests/          model and calculation tests
figures.json    figure number → stem, scripts, and manuscript filename
inputs/         data the code cannot regenerate, tracked by Git
data/ figures/  generated outputs, ignored by Git
```

- Use one stem per figure across its scripts, data, and outputs, so a figure
  can be redrawn without recomputing it. Schematics need only a plot script.
- Notebooks explore and explain. Every result in the paper must also come
  from `compute/` or `analytics/`, so reproduction never runs a notebook.
- List figures only in the manifest. The runner reads it, the docs link to
  it, and a test checks that each listed script exists.
- Provide `reproduce`, `replot`, `test`, and one task per analytic check, with
  options to run selected figures and to write into a new empty directory such
  as `validation/`. Record package versions and output hashes with each run.
- Keep the README to the layout, these commands, citation, and license. Give
  each figure's panels, parameters, conventions, and approximate runtime in a
  guide beside the plot scripts, and setup and clean runs in `REPRODUCING.md`.
- Declare dependencies in `pyproject.toml` as shared code starts using them.
  Defer locking until release. Isolate optional or access-restricted
  dependencies so the main results reproduce from public sources.
- For a cache, record the generating code version and how to rebuild or
  invalidate it; a cache must not be the only source of a result.

## Data

- Preserve original inputs and apply corrections in code. Document origin,
  format, units and license. Check sharing permissions before adding files.
- For externally hosted inputs, give retrieval instructions, a version and a
  checksum. Verify the checksum when loading the data.
- For a dataset alone, `add repository --data-only` starts with a README.
  Document how to interpret and cite the data. Skip code-specific setup and
  release steps.

## Several papers or repositories

- Make it clear which scripts, inputs, figures and releases support each paper.
  Each paper's results should be reproducible independently, even when figure
  numbers overlap. Preserve existing release layouts.
- When shared code changes, check affected results against the earlier paper's
  release and record discrepancies.
- Define a model in one repository. Another that needs it declares it as a
  dependency. A local editable install is fine during development; a release
  pins a commit or version its readers can obtain. Never import through a
  neighbouring folder or a link, which exist only in this project.
- To use a codebase that already has a checkout, run
  `python .research-workflow/workflow.py add repository --name solver --link PATH`.
  Keep its layout, tools, and release practice.

## Collaborate

- Work on a branch. Merge collaborators' changes and preserve fetched history.
- At an authorized public revision, squash-merge the branch into `main`, so
  `main` always represents the latest release. With a separate public
  repository (see below), its `main` holds the releases instead, and finished
  work may reach the private `main`.

## Release

A codebase release accompanies a manuscript version, such as a preprint, a
revision, or the published paper. Prepare it completely, then wait for explicit
authorization before tagging, pushing, making the repository public, or
uploading an archive.

- With uv, run `uv lock`, then reproduce representative outputs in a clean
  environment with `uv sync --locked` and `uv run --locked`. Include
  `pyproject.toml` and `uv.lock`. Retain other managers unless migration is
  requested.
- Install and reproduce once with Git credentials disabled. A dependency that
  then fails to install blocks a public release.
- Document system tools, fonts, and hardware separately; the lockfile does not
  capture them. Preserve an existing release lock unless a change is
  intentional.
- Check the results against the manuscript version being released, keep
  numerical settings and model choices explicit, and record the workflow version
  used (`python .research-workflow/workflow.py status`).
- Before anything becomes public, review the files and history to be published
  for private paths, workspace references, credentials, unpublished data,
  oversized files, and the licenses of included material.
- Confirm the license and how to cite the code. Tag each release and record in
  the README which manuscript version it accompanies, naming the paper when the
  project has several. Derive the README's citation and `CITATION.cff` from the
  project's frontmatter (`project.md` in a workflow project), adding ORCIDs
  where known. Record the public repository URL and an archive DOI, for example
  from Zenodo, in that frontmatter first, as `code` and `archive`.

### Separate public repository

To keep the working history private, keep `<slug>-repository` private and
publish each release as one squashed, tagged commit to a separate public
repository with a descriptive name, added as the remote `public`. Never push a
private branch, history, or tag there. Verify the remote URL and review the
release tree first. Run the entire block together after authorization. If a
tag already exists, stop and inspect it before proceeding.

```sh
(
  set -eu
  tree=$(git rev-parse --verify "<release-ref>^{tree}")
  parent=$(git ls-remote --refs public refs/heads/main)
  if [ -n "$parent" ]; then
    git fetch --no-tags public refs/heads/main
    parent=$(git rev-parse --verify "FETCH_HEAD^{commit}")
  fi
  commit=$(git commit-tree "$tree" ${parent:+-p "$parent"} -m "Release <version>")
  git tag -a "<version>" "$commit" -m "<version>: <manuscript version>"
  tag=$(git rev-parse --verify "refs/tags/<version>^{tag}")
  test "$(git rev-parse --verify "$tag^{commit}")" = "$commit"
  git push --atomic --no-follow-tags public \
    "$commit:refs/heads/main" "$tag:refs/tags/<version>"
)
```

Review the release tree rather than the private history, and connect the
archive, such as Zenodo, to the public repository. Carry issues and
contributions from the public repository back by hand.
