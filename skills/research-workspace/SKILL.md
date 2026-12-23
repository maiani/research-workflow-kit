---
name: research-workspace
description: Find and resume earlier project work, organize private files by objective, and maintain notes and index links across sessions.
---

# Research Workspace

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Use the project's private working area (`workspace/` in a kit project).
Respect existing paths and local conventions. Keep private notes and scratch
files out of shared repositories and the authoritative manuscript.

## Find or resume an objective

Look for the question or deliverable in `index.md` if present, then search
existing files for missing context. Read the relevant README or note and
check its links against the current files. Identify the latest usable result,
open question and next step. If several dated folders cover the same work,
continue from the current note and link earlier evidence in place.

## Keep work easy to resume

Keep one-off checks in their natural format. When work needs a folder, name
it for a lasting question or deliverable. Group related folders only as
needed. Reserve dates for runs, snapshots and journal entries.

For work worth resuming, keep a short `README.md` beside the evidence or reuse
an existing note. Update it when the answer, preferred version or next step
changes. Give the objective, current result and limits, links to the relevant
files or sources, and any blocker or next check. Include enough to reproduce
important results and explain discarded approaches worth remembering. Keep
dated decisions in the project journal when present.

## Workspace index and note frontmatter

Create the index with the first objective worth revisiting. Use the private
workspace as the Open Knowledge Format (OKF) v0.3 bundle root. Start its
`index.md` with this YAML frontmatter.

```yaml
---
okf_version: "0.3"
---
```

Link each objective once with a relative Markdown link to its README or note.
Reuse local headings or add `Active`, `Waiting` and `Completed` as needed.
Move the link when work pauses, finishes or reopens. Keep details in the note.
Re-read the index before concurrent edits. If a line already carries handles
such as `@figures`, keep them when moving it. Do not add handles unless the
author assigns work to a role.

### Indexed notes

Start each indexed README or note with a `type` and descriptive `title`.
For example, `model-validation/README.md` could begin like this.

```yaml
---
type: Research finding
title: Model validation
status: draft
---
```

Other common types include `Derivation`, `Numerical experiment`,
`Literature review`, `Figure` and `Design note`. Use a project-specific type
when it fits better.

Review status is independent of activity. Mark preliminary work `status: draft`.
After checking a note against its sources, set `status: stable` and record who
checked it and when in the separate `verified` field. `verified` is never a
`status` value.

```yaml
status: stable
verified:
  - { by: "human:<name>", at: "2026-01-15T10:00:00Z" }
```

Use `human:` only for a person's own check and `<agent>/<version>` for an
agent's. Keep earlier entries when adding one for unchanged content. If the
substance of a checked note changes, set it back to `status: draft` and remove
its `verified` entries until it is checked again. Formatting and link repairs do
not count. Describe scientific checks in the body.

When a new note replaces an old one, mark the old note `status: deprecated`,
set `superseded_by` to the replacement path, and update the index.
