# Talk brief

| Decision | Working brief |
| --- | --- |
| Audience and assumed background | |
| Venue, date, speaking time, and Q&A | |
| Main result and the step the audience needs to see | |

[The shared design guide](../DESIGN.md) records the project's presentation
style. Record any venue-specific requirements here.

## Source map

Use the frame label from `talk.tex` or the slide title. Record the panel,
section, or calculation precisely enough to revisit the claim after a revision.

| Frame | Claim and scope | Evidence | Visual source, crop, or adaptation |
| --- | --- | --- | --- |
| main-result | | | |

## Build

From this directory, run the following command with latexmk, pdfLaTeX, and
Beamer installed. The resulting presentation is `build/talk.pdf`.

```sh
latexmk -pdf -halt-on-error -outdir=build talk.tex
```

Keep talk-specific editable artwork next to the deck and reference manuscript
panels from their maintained location. Step through the exported PDF when
checking overlays and crops.

## Presented version

After the talk, keep the exact export shown here as `presented.pdf`, or retain
the delivered native file if it contains animations. Record the date and any
external figure or theme revisions needed to reproduce it. Build outputs in
`build/` are disposable. For the next venue, create a sibling edition and
copy the editable material you want to reuse.
