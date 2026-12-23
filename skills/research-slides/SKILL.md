---
name: research-slides
description: Plan, write, revise, or review a scientific talk, connecting its spoken argument, slide visuals, and backup material to the underlying evidence.
---

# Research slides

Follow the project's instructions, the author's brief, and the venue
requirements. Work in the existing editable deck and its native format. Read its
design guide before drafting or restyling slides. For a new Beamer talk in a
workflow project, run
`python .research-workflow/workflow.py add slides --edition <date-venue>` from
the project root. With no edition name the starter uses `slides/draft/`.

## One deck per occasion

Keep the shared design in `slides/DESIGN.md`. Each occasion has its own
directory under `slides/` with editable sources, a brief, and a source map.
For a repeat talk, start in a new edition, carry over the useful frames and
local artwork, and adjust the examples and backup material to the new brief.
Leave delivered editions intact. Existing projects can apply this convention
alongside an older deck in another layout.

After delivery, keep the exact file that was shown beside that edition's
editable source. If shared figures, themes, or fonts can change independently,
record their revisions or retain the inputs needed to reproduce the edition.

## Plan around what the audience needs to understand

Identify the audience's starting knowledge, speaking time (including any Q&A),
and the result they should be able to explain afterwards. Record provisional
assumptions in the talk brief. For a revision, keep the established brief
unless the requested change affects it.

Find the hardest step between what the audience knows and what the evidence
shows. Sketch the main sequence around that step. For example, show a reference
case, change one condition, then point to the observable consequence. Give time
to the comparison or control that makes the inference credible. Keep a
qualification in the main talk when it changes the conclusion. Put secondary
derivations, cross-checks, and likely follow-up questions in backup.

## Build from the evidence

For each substantive claim, record a stable frame label or title and the
specific source behind it in the talk notes or source map. Use the manuscript
section, figure panel, calculation, or external citation that a future editor
could check, naming the paper when the project has several. For a numerical
result, keep its regime, units, and evidence status. Credit external results on
the slides where they appear. When a result changes, use the map to find
affected slides and flag discrepancies with the paper.

Show a published or manuscript panel when its axes, labels, and comparison
survive at presentation size. Reference the maintained figure and record any
crop. If the audience needs to see how a mechanism works, make an editable
talk-specific diagram beside the deck. A sequence of reveals can show what
changes while holding the reference case, scale, and viewpoint fixed. Mark
schematics clearly where they could be mistaken for calculations or data.

Use the supplied venue template or a comparable talk chosen by the author to
establish layout, typography, and voice. In a new deck, adapt the talk's
`DESIGN.md` once those choices are known. Carry the project's scientific
notation and colour meanings through plots, equations, and annotations.
When a reference deck is private, describe the applicable design decisions
in the project's own words. Personal guides and assets stay with their owner.

## Review the talk as delivered

Export the presentation and step through it in speaking order, including
intermediate builds. Check that the audience can see the exact feature cited
by each claim, that crops retain scale and units, and that labels and glyphs
remain legible at projection size. Check the duration against the spoken
sequence; overlays can turn one frame into several PDF pages. Treat an
unrehearsed duration as an estimate. Recheck the relevant frames after a
figure, font, or source changes. Keep the editable source, build or export
instructions, and talk-specific artwork together.
