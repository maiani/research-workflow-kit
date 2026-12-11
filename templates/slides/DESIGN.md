---
version: alpha
name: Research talks
description: Shared visual conventions for scientific presentations.
colors:
  primary: "#000000"
  surface: "#FFFFFF"
typography:
  frame-title:
    fontFamily: Computer Modern Sans Serif
    fontSize: 1.3em
  body:
    fontFamily: Computer Modern Sans Serif
    fontSize: 1em
spacing:
  margin: 60px
omitted:
  - section: rounded
    reason: Slide layouts use unframed text and figures.
components:
  evidence-frame:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.body}"
---

# Design for project talks

## Overview

Use this guide across the project's decks. Record an individual venue's
exceptions in that edition's brief. Adapt the tokens and rationale together
as the presenter establishes a style. If a previous talk is a private
reference, record the choices that apply here. Keep the
reference deck, its artwork, and personal branding with their owner.

## Colors

Use black text on a white slide. Carry the project's symbols, units, and
figure colours into the talk. Label the reference and comparison cases directly, or distinguish
them by line style as well as colour. Reserve highlights for the feature the
audience should follow. Record any recurring assignments here once chosen.

| Quantity or role | Appearance in plots, equations, and annotations |
| --- | --- |

## Typography

Set titles and body text in the standard Beamer sans serif. Type sizes are
relative to the deck's body size. Check the smallest axis label, citation,
and equation index at the expected viewing distance.

## Layout

Use a 16:9 canvas. The margin token is measured on a 960-pixel-wide reference
slide. Give the comparison that supports the finding the most space. Place
its interpretation near the feature the speaker will point to.

## Voice & Content Strategy

Use the frame title to pose the question or state the finding. Keep the
qualification that determines when the claim holds beside the evidence.

## Components

- **Evidence.** Show the relevant panel and retain its axes, units, legend,
  and credit. If a crop makes the comparison ambiguous, redraw it from the
  maintained source and record the adaptation in the source map.
- **Mechanism.** Establish the reference state, then reveal what changes.
  Keep the viewpoint, geometry, and labels fixed across builds so movement
  on screen corresponds to a change in the system.
- **Comparison.** Give cases the same scale and visual order. Label the
  condition that differs. Put the qualification beside the conclusion when
  the conclusion depends on it.

Add a frame reference here when a layout, notation choice, or reveal sequence
is worth repeating. Check it in the exported deck before reusing it.
