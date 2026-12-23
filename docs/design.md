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
components marked. An existing project can adopt the skills while keeping its
own layout, repositories, and build tools.

```text
<project>/                     private Git repository
├── .research-workflow/        project copy of the kit's conventions, skills, and tools
├── bibliography/
│   └── <slug>.bib             sources consulted across the project
├── journal/
│   └── YYYY-MM-DD.md          dated decisions, checks, and links to evidence
├── manuscript/                optional · authoritative paper and submission sources, own Git history
├── manuscript-<name>/         optional · a further paper, own Git history
├── outreach/                  optional · private drafts and artwork for communicating results
├── repository/                optional · reproducible code and results for collaborators, own Git history
├── repository-<name>/         optional · a further codebase, own Git history or a link to one
├── slides/                    optional · shared design and a deck per occasion in the private root
├── workspace/                 private work organized by objective
├── .gitignore                 private root's Git exclusions
├── AGENTS.md                  local instructions and workflow overrides
├── agent-roles.md             optional · agent roles, for projects that use several agents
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

### Private work organized by objective

Work in `workspace/` is grouped by the question or deliverable it serves. A
figure keeps its folder when its number, version or author changes, so the
scripts and journal entries that point to it keep working. A short note beside
the evidence states the current result and the next step. `workspace/index.md`
links to the notes worth revisiting, including failed approaches that someone
might otherwise repeat.

The notes use a small, documented frontmatter format instead of one specific to
the kit, so other tools can read them. Review status lives in the note, while
the index shows only what is active, waiting or finished. Closing an objective
therefore never implies that its result was checked.
[Organize private work by objective](workspace.md) has worked examples and the
field reference.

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

### Several papers and codebases

A project often outgrows one paper. A letter gains a methods paper, or a solver
written for one result becomes useful elsewhere. The private record stays
common, because the same calculation can support both papers and the journal
should explain it once. Each paper gets its own Git history, since it has its own
co-authors, Overleaf project, and submission.

A further paper goes in `manuscript-<name>/` beside the first, which keeps its
name. Notes, scripts, and build files that point to `manuscript/` therefore keep
working, and a project with one paper looks the same as before. Code follows the
same pattern, but papers share one repository until there is a reason to split
it. A split costs something: each release must then pin the version of the other
codebase it needs. `project.md` records each paper's stage and identifiers, and
which repositories reproduce it.

Either folder can also be a link to a checkout elsewhere. A codebase used by
several projects then has a single working copy, and a paper can stay where its
authors already keep it. Root Git ignores the link as it ignores a nested
repository, so the layout table in `AGENTS.md` records where the checkout comes
from.

### Talks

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
| [research-agents](../skills/research-agents/SKILL.md) | Optional. Talking to a specialist, delegating work or handing it over | Keeps the author in direct contact with the specialist and coordinates roles, scope and integration. |
| [research-workspace](../skills/research-workspace/SKILL.md) | Finding earlier work, organizing private files, or updating the workspace index and notes | Recovers the current result, evidence and next step for each objective. |
| [research-calculations](../skills/research-calculations/SKILL.md) | Developing theory, numerical experiments, code or exploratory plots | Checks the claimed observable against assumptions, relevant limits and numerical precision. |
| [research-literature](../skills/research-literature/SKILL.md) | Searching prior work, testing novelty, checking citations or maintaining the bibliography | Connects claims to precise evidence, reconciles versions and identifies limits of the search. |
| [research-figures](../skills/research-figures/SKILL.md) | Preparing shared notebook plots, manuscript or talk figures, or a requested FigWorks composition | Checks that the rendering communicates the underlying result at the intended size. |
| [research-repository](../skills/research-repository/SKILL.md) | Promoting a result, integrating collaborators' changes, or preparing a code release | Makes an approved result reproducible from shared inputs and ties a release to the paper it accompanies. |
| [research-manuscript](../skills/research-manuscript/SKILL.md) | Drafting the paper, revising it with co-authors, or answering referees | Connects substantive claims and responses to verified evidence and edits the authoritative manuscript. |
| [research-slides](../skills/research-slides/SKILL.md) | Preparing or revising a scientific talk | Shapes the explanation for the audience, traces slide claims to evidence, and checks the rendered talk in speaking order. |
| [manuscript-preflight](../skills/manuscript-preflight/SKILL.md) | Auditing a manuscript before submission or rechecking corrections | Reviews the source, rendered paper, references, notation, and submission files. It can also audit a standalone LaTeX manuscript. |
| [research-outreach](../skills/research-outreach/SKILL.md) | Preparing press material, a personal post, or a research blog article | Adapts the result and visuals to the audience while preserving distinctions such as what was predicted and what was measured. |

For example, if a referee asks how the model was validated, `research-workspace`
can locate the earlier study and its inputs. If the author already supplied the
script and asked for a rerun, go straight to `research-calculations`, even if
the script lives in `repository/`. If the authors decide to share a new check,
`research-repository` guides its inclusion in the reproducible code.
`research-manuscript` connects the answer to the revised paper and response
letter.

The destination determines how much a plot needs. A diagnostic made while
testing a model stays with `research-calculations`. Once intended for
collaborators, the plot needs a reproducible run and a legibility check. A
manuscript panel also needs inspection in its delivery format, even if its draft
lives in `workspace/`. The figure skill leaves FigWorks-specific operations to
the skill shipped with the installed library.

A citation check starts at the claim and the source. A novelty review expands
to alternative terminology, related evidence and the closest earlier result.
The literature skill gives both workflows a shared bibliography procedure
with Pynakes when available and a manual BibTeX fallback.

## One agent by default, several on request

A single agent can carry a project from the first calculation to the release.
The task skills assume nothing else, and a new project contains no roles,
roster or assignments.

Conversations still end, and a new session usually cannot read an earlier one.
The project's files are therefore the shared memory. The journal, index and
notes are written so that a new session, a different client or a co-author can
continue from them alone. The kit adds no registry, background process or log
per agent, which would duplicate these records and drift out of date.

Working with several agents builds on the same files. It adds one skill,
`research-agents`, which applies only when the author asks for it. Several
agents writing to the same record would cause conflicts and blur who decided
what. Each worker therefore saves its result beside its work, and one
coordinator updates the shared records and commits the private root. Handles
such as `@figures` record responsibility and start nothing by themselves. This
also works with ordinary conversations in a client that cannot launch other
agents. [Work with specialists](specialists.md) explains how to use it.

## Why each project carries its own workflow

Two skills have a reason to be available before a project adopts the kit.
`research-setup` creates or adopts projects, and `manuscript-preflight` can
review a paper independently. Installation registers those two centrally. Inside
a project, a short block in `AGENTS.md` points to
`.research-workflow/conventions.md`, which directs the agent to the relevant
task skill. A release can reorganize the skills without rewriting each project's
instructions.

By default, the project keeps a versioned snapshot in `.research-workflow/` that
records its own revision. Two projects can therefore use different kit versions,
and a collaborator can read the conventions that applied to a given revision.
Updates replace kit-owned material. The project owns its science, environments,
build settings, and lasting overrides in `AGENTS.md`. Keeping those decisions in
version control makes them available to the next collaborator or agent,
whichever client they use.
