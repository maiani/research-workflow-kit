# Design of the Research Workflow Kit

The kit supports the full lifecycle of a research project, from framing a
question and investigating it to sharing reproducible results, writing and
revising a paper, releasing its code, and communicating the findings. Across
that span, the audience changes. An author may need to remember why a promising
approach failed. A collaborator needs enough code and data to reproduce a result.
A reader of the paper needs to know what claim the evidence supports.

Two choices shape the design. The project layout gives each audience an
appropriate place to work. The skills describe how to carry out particular
tasks wherever they arise. A referee's question, for example, can reopen a
calculation months after the original figure was shared.

## The project on disk

This is the default layout of a project created with `init`, with optional
directories marked. An existing project can adopt the skills while keeping its
own layout, repositories, and build tools.

```text
<project>/                     private Git repository
├── .workflow/                 project copy of the kit's conventions, skills, and tools
├── bibliography/
│   └── <slug>.bib             sources consulted across the project
├── journal/
│   └── YYYY-MM-DD.md          dated decisions, checks, and links to evidence
├── manuscript/                optional · authoritative paper and submission sources, own Git history
├── outreach/                  optional · private drafts and artwork for communicating results
├── repository/                optional · reproducible code and results for collaborators, own Git history
├── slides/                    optional · shared design and a deck per occasion in the private root
├── workspace/                 private investigations, inputs, and outputs
├── .gitignore                 private root's Git exclusions
├── AGENTS.md                  local instructions and workflow overrides
└── project.md                 title, authors, stage, and identifiers; objective, next action
```

### A short project summary and a dated research record

`project.md` answers “Where are we now?” The journal answers “Why did we make
that choice?” Keeping them separate lets an author revise the current objective
while preserving the reasoning behind an earlier one. At the start of a session,
a researcher or agent can read the summary and latest entry, then follow a link
to the calculation in `workspace/`. The inputs, command, output, and conclusion
stay together there. The journal records who checked a result, what remains
uncertain, and what the author decided.

The bibliography has the same project-wide scope. A paper that motivates a
control calculation belongs in the research record even if it never appears
in the manuscript's references.

### Finding an earlier scientific result

The journal is useful when you remember *when* a decision was made. When you
remember the *question*, start at `workspace/index.md`. This index grows as
investigations yield findings worth revisiting. Each entry leads to a topic
note beside its evidence. A failed approach is worth indexing when knowing why
it failed would save someone from repeating it.

For example, `workspace/cutoff-convergence/README.md` could begin with a
question as its title and a status marking the investigation as preliminary.

```yaml
---
type: Research finding
title: Does the peak position converge with the cutoff?
status: draft
---
```

In the body, give the observed drift over the tested cutoffs, link the script
and data, and say whether the peak position is converged to the precision the
paper claims. If a later run changes the answer, update the note and record
the decision in the journal. Using Open Knowledge Format (OKF) v0.3 gives
readers and tools a common way to discover these notes alongside ordinary
scratch files. The index declares the format version, and each note carries
its own review status. [OKF specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)

### Independent histories for exploration, shared code, and the paper

An exploratory calculation belongs in the private root. When the author decides
a result is ready for collaborators, **promotion** means making it reproducible
from the shared repository's code and inputs and checking it against the
private result. Subsequent experiments can import the shared model. That gives
collaborators a working implementation and the author one place to correct it.

`repository/` and `manuscript/` each have their own Git history. The root
repository ignores both directories. A collaborator can therefore check out the
code without receiving the private journal, and co-authors can continue editing
the paper in its authoritative Overleaf repository when one exists. A code
release can identify the manuscript version it reproduces, even as work on the
next revision continues.

These boundaries also explain why the project grows on demand. A new question
needs somewhere to record evidence. Shared code becomes useful when someone
else needs to run it. A referee response belongs beside the submission in
`manuscript/submission/`. Outreach drafts live by default in the private root,
where a press image or animation can serve several audiences.

A talk can start before there is a paper. Its source map links slide claims
to the relevant calculations, figures, or papers. A speaker can reuse a
manuscript panel and add a talk-specific diagram to explain the mechanism.
`slides/DESIGN.md` pairs machine-readable style tokens with guidance for
presenting scientific evidence. The project can adapt both using the
[DESIGN.md format](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md).
Each venue edition keeps its own audience brief, editable
source, and the exact presentation shown, so preparing the next seminar
preserves the record of an earlier one.

## How the skills divide the work

A skill is a set of instructions for a specific task. Several skills may apply
to one result over its lifetime. The task determines which to use, even when
two tasks touch the same file.

| Skill | When it applies | What it contributes |
| --- | --- | --- |
| [research-setup](../skills/research-setup/SKILL.md) | Starting a project or adopting the kit in an existing one | Establishes the objective and project context. Adoption preserves the team's existing files and local conventions. |
| [research-work](../skills/research-work/SKILL.md) | Investigating a question in the private workspace or shared code | Connects calculations, literature, and figures to explicit assumptions and checks such as a known limit or convergence test. |
| [research-repository](../skills/research-repository/SKILL.md) | Promoting a result, integrating collaborators' changes, or preparing a code release | Makes an approved result reproducible from shared inputs and ties a release to the paper it accompanies. |
| [research-manuscript](../skills/research-manuscript/SKILL.md) | Drafting the paper, revising it with co-authors, or answering referees | Connects substantive claims and responses to verified evidence and edits the authoritative manuscript. |
| [research-slides](../skills/research-slides/SKILL.md) | Preparing or revising a scientific talk | Shapes the explanation for the audience, traces slide claims to evidence, and checks the rendered talk in speaking order. |
| [manuscript-preflight](../skills/manuscript-preflight/SKILL.md) | Auditing a manuscript before submission or rechecking corrections | Reviews the source, rendered paper, references, notation, and submission files. It can also audit a standalone LaTeX manuscript. |
| [research-outreach](../skills/research-outreach/SKILL.md) | Preparing press material, a personal post, or a research blog article | Adapts the result and visuals to the audience while preserving distinctions such as what was predicted and what was measured. |

For example, if a referee asks whether a figure depends on a numerical cutoff,
`research-work` guides the convergence check, even if the script already lives
in `repository/`. If the authors decide to share that check, `research-repository`
guides its inclusion in the reproducible code. `research-manuscript` connects
the answer to the revised figure and response letter. This lets a project
return to any task as the scientific question changes.

## Why each project carries its own workflow

Two skills have a reason to be available before a project adopts the kit.
`research-setup` creates or adopts projects, and `manuscript-preflight` can
review a paper independently. Installation registers those two centrally.
Inside a project, a short block in `AGENTS.md` points to
`.workflow/conventions.md`, which directs the agent to the relevant task skill.
A release can reorganize the skills without rewriting each project's instructions.

By default, the project keeps a versioned snapshot in `.workflow/` that records
its own revision. Two projects can therefore use different kit versions, and a
collaborator can read the conventions that applied to a given revision. Updates
replace kit-owned material. The project owns its science, environments, build
settings, and lasting overrides in `AGENTS.md`. Keeping those decisions in
version control makes them available to the next collaborator or agent,
whichever client they use.
