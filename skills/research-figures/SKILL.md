---
name: research-figures
description: Create, revise, or review scientific figures for collaborators, manuscripts, and talks, including shared notebook plots and requested FigWorks compositions. Skip routine private exploratory plots.
---

# Research Figures

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

## Match the checks to the destination

Identify the comparison the reader should see and the intended display size.
Read the current generator, source data and nearby figures. A private draft
of a paper figure still needs a print-size check. A quick diagnostic plot
can stop once it answers the question.

For a plot in shared code, run its notebook cell or generator with shared
inputs alone and inspect the result at its intended size.
Label quantities and units where applicable, distinguish the series, and give
enough context in the notebook or caption for a collaborator to interpret it.
For an ordinary notebook-only plot, stop here. For a requested FigWorks
composition, also follow the FigWorks guidance below.

## Revise without changing the result

- For a new composition, give each panel a purpose and identify its input.
  For a local edit, preserve unaffected panels, style and scientific choices.
- Import parameters and data from their sources. Check units, normalization,
  scales, uncertainty and series labels against the underlying values.
  Distinguish calculations, measurements and illustrative schematics.
- Compare variants using the same inputs. If a change to the data or model
  is needed, verify it separately and say how the interpretation changed.
- Keep the working generator and record the preferred version when several
  alternatives exist. Preserve earlier manual edits separately.

## Use FigWorks' own skill

Keep the project's existing tools. For a new composition in FigWorks, or a
change to an existing figure's FigWorks layout or export, follow
the `figworks` skill shipped with the installed version. Run this command
in the project environment to locate it.

```sh
python -m figworks.skill path
```

Read its `SKILL.md` and the references needed for the task. For older versions
without this command, consult the matching documentation. Respect the project's
environment and version when working on published figures. Run preflight for
the intended export. Review errors, warnings and unchecked features.

## Manuscript and presentation figures

- Follow the existing figure manifest and naming scheme. Once manuscript
  numbering is established, default to `Fig4-description.py` and
  `Fig4-description.pdf` (`FigS2-…` for supplements). Numbers belong to one
  paper: with several, keep each paper's figures in a subfolder named after its
  manuscript, and check a shared figure in every paper using it. Keep workspace
  folders and element IDs stable. Let the caption carry the title. Keep theme
  choices in the project's `style.md` when present.
- Retain the generator and editable source, including SVG for FigWorks.
  Export requested formats and a PNG preview. Inspect the rendered deliverable
  at print or projection size for clipping, missing glyphs, contrast and
  legibility. Check that the caption or slide claim matches the visible data.
  Report scientific checks, automated preflight and visual inspection
  separately, including any checks still outstanding.
- Record source data, commands, and relevant versions with important figures.
- For manual Inkscape touch-ups, record provenance in `manuscript/svg/` when
  used. Fix reusable problems in the generator.
