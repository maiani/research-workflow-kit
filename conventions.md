# Shared Research Conventions

## Defaults and overrides

Every rule in `.research-workflow/`, here and in the skills, is a default,
including the boundary, commit, and approval rules. The project's AGENTS.md and
the author's instructions override any of them. Follow a recorded override
without asking again. When a local rule and a default conflict and neither says
which wins, ask the author.

Record each lasting override under `## Workflow overrides` in the project's
AGENTS.md, adding the section if it is missing. Name the default it replaces,
the local rule, and the reason. When the author changes a convention for good,
record it there, not only in agent-specific memory, so every agent and
collaborator sees it. Never edit `.research-workflow/` to change a rule; updates
replace it.

## Task skills

Choose the skill for the work requested. Read another when the task reaches
that step. Reuse guidance already in the session.

- Finding earlier project work, organizing private files, or maintaining
  notes and the index: `.research-workflow/skills/research-workspace/SKILL.md`
- Calculations, code, notebooks and exploratory plots, including code in
  `repository/`: `.research-workflow/skills/research-calculations/SKILL.md`
- Literature searches, novelty assessments, citation checks and bibliography
  updates: `.research-workflow/skills/research-literature/SKILL.md`
- Figures for collaborators (including shared notebook plots), manuscripts
  or talks, and requested FigWorks compositions:
  `.research-workflow/skills/research-figures/SKILL.md`
- Promoting a result, organizing the shared repository, integrating
  collaborators' changes, or preparing a code or data release:
  `.research-workflow/skills/research-repository/SKILL.md`
- Manuscript and referee responses:
  `.research-workflow/skills/research-manuscript/SKILL.md`
- Scientific talks, slide revisions, and backup material:
  `.research-workflow/skills/research-slides/SKILL.md`
- Journal and press-office material, personal social posts, and research blog
  posts: `.research-workflow/skills/research-outreach/SKILL.md`
- Pre-submission editorial audit and follow-up checks:
  `.research-workflow/skills/manuscript-preflight/SKILL.md`

Work as a single agent by default. Only when the author addresses a role such
as `@figures` or asks for agent roles, assignments, a handoff or delegation, use
`.research-workflow/skills/research-agents/SKILL.md`.

Keep progress updates about the work itself. Routine skill selection and
unrelated working-tree edits need no announcement. Flag overlapping edits
when they affect what you can safely change.

## Session continuity

Read `project.md` and the latest `journal/YYYY-MM-DD.md`. Consult older entries
only for missing context. Look for an existing objective before creating a
workspace folder. Use the workspace skill to recover context or record work
worth revisiting. A one-off check in a known location needs only the task
skill.

Start each day's file with a `## Previous session` summary of at most about
eight lines. Re-read before appending. Preserve all previous entries and the
opening summary.

Begin each entry with `Model: <ID> · Harness: <client version> · Session: <ID>`.
Use `unknown` for missing values. Attribute the author's decisions and
approvals. Record decisions, checks, blockers, and next action. Link to detailed
evidence stored beside the work. Keep the objective, stage, next action, and
evidence links current in `project.md`.

For concurrent work, agree on who edits each shared file. Have one session
integrate the project records and commit the private root after the journal
entry. Keep the actual contributors, sessions and checks attributable.

## Boundaries and evidence

- Keep `workspace/` private. Store experiments and scratch work there with
  their inputs, commands, outputs, and a short conclusion.
- Add useful scholarly sources as you consult them to `bibliography/<slug>.bib`,
  including sources the manuscript does not yet cite.
- Keep `repository/` and `manuscript/` as independent Git repositories,
  excluded from root Git. Never add them as submodules. Either can be a link to
  a checkout elsewhere, and a project can have several of each (see below).
- Shared code must run without private files. Polish changes in `repository/` so
  collaborators can run the code, follow notebooks and docs, and interpret
  figures. The author decides what moves from `workspace/` to `repository/` to
  `manuscript/`.
- Preserve the authoritative manuscript. For Overleaf, preserve its content and
  `overleaf` remote. Name an authorized GitHub mirror `github`.
- After each journal entry, commit the private root locally and name the entry
  in the commit message. Leave large generated data untracked. Nested commits
  require authorization.
- Create remotes only when authorized. Use one GitHub account or organization
  and the names `<slug>`, `<slug>-repository`, and `<slug>-manuscript`, or
  `<slug>-<folder>` for an additional one. A linked checkout keeps its own name,
  and a separate public release repository takes a descriptive one.
- Treat results as hypotheses until verified analytically or numerically. Record
  who checked each result, disagreements, and fragile effects. A rerun in the
  same session is not an independent check.
- Change shared code on a branch. Only authorized public revisions reach
  `main`, or the public repository when releases go to a separate one.
  Publication, pushes, and external uploads require explicit approval.

## Create structure when needed

Use `python .research-workflow/workflow.py add manuscript`, `add repository`,
`add response`, or `add outreach` when that work starts. For a requested talk,
use the existing deck or run `add slides --edition <date-venue>` to start a
Beamer deck in the private root repository. Keep one deck per occasion under
`slides/` with a shared `slides/DESIGN.md`.

## Several manuscripts or repositories

A manuscript is the source of a paper. A repository is anything else shared with
its own Git history: code, data, or both. One of each is the default. A rule
that names `manuscript/` or `repository/` applies to every one the project has.
If the request leaves open which one is meant and the context doesn't settle it,
ask before editing.

- Add a manuscript for a separate paper with its own submission. A supplement,
  response letter, or later version stays with its paper.
- Papers share one repository by default. Add another when code or data has
  different collaborators, license, or release schedule, or is reused beyond the
  project.

Use `--name` to choose a folder instead of the default. Record each custom
folder in the layout table in `AGENTS.md`. Start its Contents cell with
`Manuscript` or `Repository` and describe what it holds. For example,
`add response --name methods` checks that `methods/` is listed as a manuscript
before writing there. The workspace, bibliography and journal stay shared.

Keep publication metadata in the frontmatter of `project.md`. A custom folder
name alone requires no change. With several papers, group each paper's title,
stage, journal, funding and identifiers under `manuscripts`, keyed by folder.
Keep project-wide title, authors and stage at the top level. List a paper's
authors only if they differ. With several repositories, group their `code`
and `archive` links under `repositories` in the same way.

```yaml
manuscripts:
  manuscript:
    title: "Main results"
    stage: "revision"
    repositories: [solver, measurements]
  methods:
    title: "Numerical methods"
    stage: "writing"
    repositories: [solver]
repositories:
  solver:
    code: "https://example.org/solver"
  measurements:
    archive: "https://example.org/measurements"
```

### Linked checkouts

A manuscript or repository can be a symbolic link to an existing checkout, such
as a codebase that several projects use. Choose a checkout outside the project
and link it with `add repository --link PATH`, adding `--name <name>` for a
folder of your choice. This also works for a manuscript and changes nothing in
the checkout. A later `add response` writes into the selected manuscript
checkout. New outreach material stays in the private root.

- Other work may depend on a linked checkout. Before editing, check its branch,
  uncommitted changes, and own instructions, which apply there.
- Root Git records neither the link nor its target. Note the checkout's remote
  in the layout table. For a link made by hand, exclude it as
  `/<name>`: with a trailing slash, Git would track the link.
- Search a linked folder by naming it, since recursive searches from the root
  often skip links. Inside it, `../` leads to the checkout's real parent, not to
  the project.

## Workflow updates

Update the kit only on request. Preserve project files, scientific environments,
and build settings. When reproducibility depends on it, record the version that
`python .research-workflow/workflow.py status` reports. After an update, read
`.research-workflow/CHANGELOG.md` from the previous version on and report any
changed default that a recorded override replaces.

When work reveals a reusable lesson, improve the kit's development checkout
without project data, validate it, and record the lesson in the journal. Release
only with authorization; try changes in an editable pilot project first.
