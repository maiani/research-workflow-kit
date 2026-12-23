---
name: research-outreach
description: Prepare journal publicity or institutional press packages, personal social posts, and research blog posts from project evidence, reusing figures and animations across outputs.
---

# Research outreach

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Start with the requested audience, the paper or project result, and its status.
In a workflow project, take the stage, journal, and paper links from the
frontmatter of `project.md`, using the paper's entry under `manuscripts` when
there are several. Verify publication status before describing a result as
published. Check the central claim against its source. Say what was measured, calculated, or
predicted, and keep the qualification that matters to the reader. Use the
project's existing outreach location. In a workflow project starting outreach,
run `python .research-workflow/workflow.py add outreach` from the project root.

## Journal and institutional PR package

Read the recipient's brief. Write a plain-language summary an editor can reuse:
what question the researchers asked, what they found, and why it matters to
that readership. Assemble the requested items, such as a graphical abstract,
a captioned press image with credit, and a paper link. When both the journal
and press office need material, adapt the same facts to each brief's length,
format, and release timing.

## Personal social posts

Write in the author's voice. Pick one result the author wants to share and
give the reader a concrete reason to open the paper. Adapt the opening, level
of detail, link, and visual to each requested platform. Check that the final
copy fits with the link included.

## Research blog posts

Open with a question the reader can try to answer, an everyday observation,
or a small worked example. Give the result early. Follow one example through
the mechanism and its observable consequence. Place a figure or animation at
the step it explains and tell the reader what to look for as something changes.
Introduce technical terms when the example needs them.

For a shorter post, cut parallel analogies and secondary results first. Keep
the comparison that makes the main result convincing. End when the reader
can say what the evidence showed or what experiment would test the prediction.
Link to the paper for the full argument.

## Shared visuals and delivery

Reuse the original figure generator or editable artwork. Keep outreach-specific
masters together and derive each outlet's crop, still, or animation from them.
Record inputs, reproduction commands, parameters, and dependencies with the
source, including runtime and cache provenance for expensive computations.
Label schematics and computed results clearly. Check credits, licenses, and the
actual print or web rendition, including animation playback. Confirm any embargo
and obtain author authorization before sending or publishing.
