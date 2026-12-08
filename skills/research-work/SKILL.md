---
name: research-work
description: Develop and verify calculations, numerical experiments, research code, notebooks, and plots in either the private workspace or the shared repository.
---

# Research Work

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Define the target and checks before expanding a calculation.

## Develop and verify

- Check prior work before making novelty claims. Record assumptions, units,
  bases, observables, and competing explanations where they affect the result.
- Validate results against relevant limits, convergence checks, or independent
  calculations.
- Keep analytic checks in self-contained scripts that end with `assert`-style
  comparisons against the closed-form results stated in the paper.

## Code

- Define each model and its observables once; figure scripts and notebooks
  import them. Private experiments may reuse shared code, never the reverse.
- When signs, bases, units, or normalizations become nontrivial, record them in
  one conventions note linked from `project.md`. Check physical invariants when
  changing conventions across code, manuscript, and figures.
- For exploratory plots in `workspace/`, use the existing plotting tools and
  stop when the plot answers the research question. Saving it with the
  experiment needs no figure guide, FigWorks skill, or presentation polish.
- When a plot will appear in `repository/` (including notebook output), a paper,
  or a presentation, read the relevant part of [figures.md](figures.md). Use it
  also for a requested FigWorks composition.
- With Matplotlib, plot and label through the axes and save through the figure.
  Reserve pyplot for figure creation, style selection, and rcParams reads.

## Environments

- Use the project's specified Python or the normal shell environment. Avoid
  creating environments per project or experiment or borrowing an unrelated one.
- Keep the existing dependency manager unless migration is requested. Prefer uv
  for new projects. During exploration, avoid `uv run`, `uv sync`, and `uv add`:
  they create environments or resolve dependencies. Lock at release.
- Record commands and relevant versions with important results. Declare only
  dependencies the code uses.
- Report missing packages and ask before changing a shared environment. Avoid
  vendoring, rewriting working code around missing packages, forced installs,
  and `--break-system-packages`. Agree on isolation for demonstrated conflicts.

## Bibliography

Manage the project bibliography with
[pynakes](https://github.com/maiani/pynakes) when available;
`pynakes capabilities` lists the installed commands:

```sh
pynakes ref import bibliography/<slug>.bib DOI-arXiv-ID-or-URL
pynakes lint bibliography/<slug>.bib
```

Otherwise add BibTeX entries manually. Keep local copies of useful sources in
`bibliography/<slug>.files/`, pynakes' material folder, which Git ignores.
