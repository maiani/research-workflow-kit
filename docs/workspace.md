# Organize private work by objective

An objective is a question or deliverable someone might return to independently.
The same figure can go through several revisions, change number and pass between
authors while its purpose stays the same. Giving it one stable folder in
`workspace/` means everyone can find the current version and the reasoning
behind it.

| If you want to know… | Start here |
| --- | --- |
| What does the project need next? | `project.md` |
| Which pieces of work are active, waiting or finished? | `workspace/index.md`, once it exists |
| How do I continue one of them? | Its `README.md` or existing note, beside the evidence |
| When and why did we make a decision? | `journal/YYYY-MM-DD.md` |

You can ask your agent to do any of this. The
[research-workspace skill](../skills/research-workspace/SKILL.md) gives it the
same rules.

## Decide where the work belongs

Look in the index and search existing files first. If the objective already
exists, continue in the same place. A quick check can stay a script, notebook
cell or note. A failed approach deserves a durable note if it would otherwise
be easy to repeat.

When several files belong together, choose a short folder name that will still
make sense next month. Keep dates for individual runs and snapshots. Group
related folders when it helps navigation. Here is one possible workspace after
several sessions. `init` creates none of these entries in advance.

```text
workspace/
├── index.md
├── model-validation/
│   ├── README.md
│   ├── validate.py
│   └── results.csv
├── figures/
│   ├── overview/
│   │   └── sketch.svg
│   └── main-result/
│       ├── README.md
│       ├── plot.py
│       └── variants/
│           └── wide.pdf
└── literature-review.md
```

Keep a check with the figure if it only explains that panel. If several
figures depend on the same validation study, give the study its own folder
and link to it from each figure. Shared generators stay in `repository/` and
the authoritative paper in `manuscript/`. Private notes can link to either
without copying them.

## Keep a short record beside the work

Write enough for someone to continue without finding the original conversation.
Update the note when the result, preferred version or next step changes. No
body headings are required. `figures/main-result/README.md` might read as
follows.

```markdown
---
type: Figure
title: Main result figure
status: draft
---

# Main result figure

Compare the model predictions with the observations.
Use the single-column version from [plot.py](plot.py). The labels in
the [wide layout](variants/wide.pdf) were too small at print size.

Next, check that the two series are distinguishable in grayscale.
```

What else to record depends on the work.

- **A validation study** needs its criteria, input data, results and remaining
  uncertainty. Give the command and link the script and output so someone can
  check the conclusion.
- **A literature review** needs the comparison question, sources examined,
  disagreements and gaps. Use citation keys from `bibliography/<slug>.bib`. A
  self-contained review is already its own note.

## Find, pause and reopen work

Create `workspace/index.md` with the first entry worth revisiting. Whoever does
the work, person or agent, keeps it up to date. Each link leads to one current
note. Omit headings you don't need.

```markdown
---
okf_version: "0.3"
---

# Workspace

## Active

- [Main result figure](figures/main-result/README.md)

## Waiting

- [Model validation](model-validation/README.md)

## Completed

- [Literature review](literature-review.md)
```

Suppose the validation needs more data. Record what is missing in its README
and move the link to **Waiting**. When the data arrive, check the inputs and
move the link back to **Active**. Once the question is answered, record the
conclusion and move the link to **Completed**. If a referee asks for another
check, reopen the same objective. Only the link moves, never the folder.

If you use several agents, a line can also name the role responsible, for
example `@figures`. [Work with specialists](assignments.md) explains how. With a
single agent, leave the handles out.

## Record whether a note has been checked

The index headings track activity. The note's own frontmatter tracks review.
The two are independent, so a completed literature search can still have
`status: draft` while its synthesis awaits checking.

After checking a note against its sources, change its status and record who
checked it and when.

```yaml
---
type: Research finding
title: Model validation
status: stable
verified:
  - { by: "human:<name>", at: "2026-01-15T10:00:00Z" }
---
```

Use `human:` only for a person's own check and `<agent>/<version>` for an
agent's. Describe what was checked in the body of the note.

A check covers only the text that was checked. If you later change the result,
its limits or the evidence, set the note back to `draft` and remove its
`verified` entries until someone checks it again. Otherwise the new text would
still look checked. Git and the journal keep the earlier check. Fixing a link or
the formatting changes nothing.

When a new note replaces an old one, keep the old file so that existing links
still work. Mark it as deprecated, point to the replacement and update the
index link.

```yaml
status: deprecated
superseded_by: ../model-validation/README.md
```

## Frontmatter reference

These fields follow the
[Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md),
which lets readers and tools find these notes among ordinary scratch files. OKF
itself requires only `type` in a note. The kit also asks for a title and a
version in the index. The YAML block goes at the very top of the file.

| File | Field | Use |
| --- | --- | --- |
| `workspace/index.md` | `okf_version` | Always. Keep the quotes in `"0.3"` so the version stays text. |
| Indexed note | `type` | Always. The kind of work, such as `Research finding`, `Derivation`, `Numerical experiment`, `Literature review`, `Figure` or `Design note`. Projects can add their own. |
| Indexed note | `title` | Always. A descriptive name for the objective. |
| Indexed note | `status` | `draft` for preliminary work, `stable` once checked, `deprecated` once replaced. A missing `status` means `stable`, so mark drafts explicitly. |
| Indexed note | `verified` | After a check. A list of who (`by`) and when (`at`). It is a separate field, never a `status` value. Remove it when the substance of the note changes. |
| Replaced note | `superseded_by` | With `status: deprecated`. The path to the replacement, relative to this note. |

Keep activity and any assignments out of the frontmatter. Scratch files and notes
that the index doesn't link to need none.

## Adopt this in an existing workspace

Start with the next objective you touch. Reuse an existing index and its
headings where available. If earlier runs occupy several dated folders, link
the current note from the index and mention useful earlier runs in that note.
Keep the paths that scripts and journal entries already use. There is no
migration, bulk indexing or new command to run.
