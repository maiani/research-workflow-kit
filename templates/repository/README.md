# {{ PAPER_TITLE }}

Shared material accompanying the manuscript. Promote only finalized code and
material approved for sharing; this codebase must not depend on private files.

## Repository structure

Create each folder when it is first used and list only those that exist.
Name `<package>/` after the model.

```text
.
├── <package>/      model and observables
├── compute/        figure calculations and their checks; write data/
├── plots/          figure scripts that only draw from data/
├── analytics/      self-contained checks of the closed-form results
├── notebooks/      exploration notebooks, not needed to reproduce results
├── tests/          model and calculation tests
├── inputs/         data the code cannot regenerate, with its origin and license
├── data/           generated numerical data (ignored by Git)
├── figures/        generated figures (ignored by Git)
├── figures.json    figure-to-source manifest
└── pyproject.toml  dependencies
```

## Development

Run scripts with the Python environment you already use; no virtual environment
or lockfile is needed to start. `pyproject.toml` starts with no dependencies:
add only what this codebase uses, and lock them when preparing a release.

## Release preparation

Before a codebase release, review the Python version requirement and declare all
runtime dependencies in `pyproject.toml`. Then resolve and validate them:

```sh
uv lock
uv sync --locked
uv run --locked python path/to/verification_script.py
```

Replace the example script path with this codebase's actual verification
command. Run this verification in a clean checkout or fresh environment. Check
the results against the manuscript, then include `pyproject.toml` and `uv.lock`
in the release. Keep `.venv/` untracked. Later reproduction uses the checked-in
lockfile:

```sh
uv sync --locked
uv run --locked python path/to/figure_script.py
```

Document non-Python requirements separately: TeX, fonts, system libraries, and
hardware as applicable. Add notebooks or specialized plotting packages only if
used. Dependency upgrades after release are deliberate changes with validation.

## Reproducible results

`figures.json` maps each manuscript figure to its scripts, and `plots/README.md`
gives each figure's panels, parameters, conventions, and approximate runtime.
`REPRODUCING.md` covers setup, clean runs, figure tooling, and system
requirements that the Python lockfile does not capture. For cached results,
record the code version and how to rebuild or invalidate the cache. A cache
must not be the only surviving source of a result.

## Citation

When the manuscript and repository have publication identifiers, document how to
cite them here.
