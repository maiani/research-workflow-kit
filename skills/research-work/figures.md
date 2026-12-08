# Shared research figures

For a plot entering or changing in `repository/`, run its notebook cell or
generator with shared inputs and inspect the result at its intended size.
Label quantities and units where applicable, distinguish the series, and give
enough context in the notebook or caption for a collaborator to interpret it.
For an inline notebook plot, that completes the figure polish.

## Use FigWorks' own skill

Use the project's existing generator and style. For a new composition in
FigWorks, or a change to an existing figure's FigWorks layout or export, follow
the `figworks` skill shipped with the installed version. Locate it with:

```sh
python -m figworks.skill path
```

Read its `SKILL.md` and the references needed for the task. For older versions
without this command, consult the matching documentation. Respect the project's
environment and version when working on published figures.

## Manuscript and presentation figures

- Import model parameters from their source. Distinguish computed results,
  measured data, and illustrative schematics.
- Once numbering is established, name generators and outputs by manuscript
  figure (`Fig4-description.py` → `Fig4-description.pdf`; `FigS2-…` for
  supplementary figures), and keep element IDs stable across revisions. Omit
  in-figure titles; the caption carries them. Keep theme choices in the
  project's style.md.
- Retain editable SVG and the generator. Export requested delivery formats and a
  PNG preview; inspect the rendering and report any outstanding visual review.
- For FigWorks outputs, run preflight for the intended export. Review warnings
  and unchecked features as well as errors; passing preflight is not a
  scientific validation.
- Record source data, commands, and relevant versions with important figures.
- Keep manual Inkscape touch-up distinct from generated output, with provenance
  in manuscript/svg/ when used. Fix reusable problems in the generator.
