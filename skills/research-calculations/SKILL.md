---
name: research-calculations
description: Develop and verify theoretical results, numerical experiments, research code, notebooks, and exploratory plots in private or shared work.
---

# Research Calculations

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Define the target and checks before expanding a calculation. State which
observable, comparison or limiting case will answer the question.

## Develop and verify

- Check prior work before making novelty claims. Record assumptions, units,
  bases, observables, and competing explanations where they affect the result.
- For a derivation, state the regime of each approximation and check signs,
  dimensions and relevant limits. Distinguish exact identities from estimates.
- For a numerical result, test the claimed observable at the required
  precision. Vary relevant cutoffs, discretization or sample size. Compare
  with an independent calculation or known limit where possible.
- Keep analytic checks in self-contained scripts that end with `assert`-style
  comparisons against the closed-form results stated in the paper.

## Code

- Define each model and its observables once; figure scripts and notebooks
  import them. Private experiments may reuse shared code, never the reverse.
- When signs, bases, units, or normalizations become nontrivial, record them in
  one conventions note linked from the project's `AGENTS.md`. Check physical
  invariants when changing conventions across code, manuscript, and figures.
- For exploratory plots in `workspace/`, use the existing plotting tools and
  stop when the plot answers the research question. Saving it with the
  experiment needs no `research-figures` or `figworks` skill or presentation
  polish.
- When a plot will appear in `repository/` (including notebook output), a paper,
  or a talk, use the `research-figures` skill. Use it also for a requested
  FigWorks composition.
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
