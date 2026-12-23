# Research Workflow Kit changelog

This file records changes to the research workflow itself, independently of any
paper, dataset, or public-code release created from the template.

## Unreleased (4.0.0)

### Migration from 3.x

Version 4.0 renames the kit's folder in each project from `.workflow/` to
`.research-workflow/`. Until a project migrates, it keeps working on its
installed version, and `update` stops without changing anything. To stay on
3.x, pin it with `python .workflow/workflow.py update --to v3.5.0`.

1. Commit or set aside other changes, so the move is easy to review.
2. From the project root, run `python KIT/research_workflow.py migrate`, where
   `KIT` is a checkout of version 4.0 or later. It installs the new folder,
   updates the paths in the kit's `AGENTS.md` block and removes the old folder.
   It refuses if the old folder has local edits, and it drops a pin.
3. Review the lines it lists in `AGENTS.md` and `project.md`. Check your own
   scripts for `.workflow/` too. Leave journal entries as written.
4. Coming from 3.4 or earlier, also follow steps 1 to 4 of the
   [migration from 3.4](#migration-from-34).

For an editable pilot, run `migrate` from the checkout it is linked to.
Pilots from 3.4 and earlier retain their original `workflow.json` for review.
Migration stops before installation if the pilot contains unexpected files
or links, or if the workflow block in `AGENTS.md` has missing, duplicated
or reversed markers. Preserve local files outside `.workflow/` and repair
the reported problem before retrying. If the block is entirely absent,
migration adds it.

### Changes

- The kit's folder is now `.research-workflow/`, which says what it holds and
  is unlikely to clash with another tool. The new `migrate` command moves
  existing projects.
- The `research-work` skill is now `research-calculations`. Skills reach
  projects through `conventions.md`, so project files need no change.
- Organize recurring private work by objective. Reuse a README or existing
  note beside the evidence, and link it from `workspace/index.md` when worth
  revisiting. Optional Active, Waiting and Completed headings track progress
  independently of the note's review status. Existing paths stay in place.
  Initialization leaves the workspace empty apart from `.gitkeep`.
- The new `research-workspace` skill covers finding and resuming private work
  and includes YAML examples for the index and notes. Projects receive it in
  their workflow snapshot. Routine calculations use `research-calculations`.
- Record a completed note check in OKF's separate `verified` field, with `by`
  and `at`, and set `status: stable`. Earlier guidance could be read as
  `status: verified`, which OKF does not define. Correct such notes when you
  next revise them. If the substance of a checked note changes, return it to
  `draft` and remove its `verified` entries until it is checked again.
- Use `research-figures` for plots shared with collaborators, paper and talk
  figures, and requested FigWorks compositions. It replaces the figure guide
  inside `research-work`. Quick exploratory plots keep their existing workflow.
- Use `research-literature` for prior work, novelty, citation checks and
  bibliography maintenance. It covers Pynakes and manual BibTeX workflows.
- A project can have several manuscripts and repositories. `add manuscript` and
  `add repository` take a folder name with `--name`. For custom names,
  `add response` checks the manuscript entry in the layout table in `AGENTS.md`.
  Only projects with several papers or repositories need to group their
  metadata in `project.md`.
- A manuscript or repository can be a symbolic link to a checkout elsewhere.
  `add manuscript --link PATH` and `add repository --link PATH` create one
  without changing the checkout. New projects exclude `/manuscript` and
  `/repository` without a trailing slash, because Git would otherwise track the
  link. In an existing project, `add --link` adds the right line. If you already
  made a link by hand, remove the slash from its line in the root `.gitignore`.
- Use `add repository --data-only` to start a dataset with a README. In code
  repositories, generated `data/`, `figures/` and `validation/` directories
  are ignored only at the root. Check older ignore rules for missing inputs.
- Removed the `install` command. Projects carry their own skills, so nothing
  needs to be installed globally. To start or adopt a project, ask your agent to
  follow `skills/research-setup/SKILL.md` in a checkout of the kit. You can
  delete the `research-setup` and `manuscript-preflight` links that earlier
  versions made in your agent's skill directory.
- `manuscript-preflight` read from outside a project hands over to the project's
  pinned copy.
- Working with several agents is optional. Agents work alone by default and use
  the new `research-agents` skill only when the author addresses a role or
  asks to delegate, assign or hand over work. It uses available session
  controls or prepares a handoff from project files. During delegated work, the
  coordinator alone updates the project records and commits the private root.
  Addressing a role directly keeps the conversation here, even when another
  worker has that role. Ask to enter its session or delegate to it explicitly.
- On request, handles beside workspace index links record which role is
  responsible, `add agent-roles` creates a private `agent-roles.md` roster, and
  a private role profile can carry preferences between projects. None of these
  needs an agent service or new project configuration.

## 3.5.0 — 2026-12-14

### Migration from 3.4

Check `python .workflow/workflow.py status` first. If you keep the 3.4 pin,
skip this migration. For an editable pilot, see below.

- To follow stable releases, run `python .workflow/workflow.py update` on an
  unpinned snapshot or `python .workflow/workflow.py update --unpin` on a
  pinned one.
- To pin this release, run `python .workflow/workflow.py update --to v3.5.0`.

Before changing project files, confirm that `status` reports the new release
and says that `workflow.json` is no longer read.

1. Merge missing details from `workflow.json` into the frontmatter of
   `project.md`. Keep current project values if the old file contains
   defaults from a rollback. Use a lowercase, hyphen-separated slug and one
   string per author.

   ```yaml
   ---
   title: "Project title"
   slug: "project-slug"
   authors:
     - "First Author"
     - "Second Author"
   stage: "writing"
   ---
   ```

   Preserve any additional information before removing the old `## Authors`
   section.

2. Delete `workflow.json`, which `status` flags while it remains.
3. In the `AGENTS.md` block, replace the sentence naming `workflow.json` with:
   "This project uses the shared research workflow pinned in `.workflow/`,
   which records its version and update settings. Change it only with
   `python .workflow/workflow.py`."
4. Move any link to a scientific conventions note into AGENTS.md.

An editable pilot follows its checkout. Skip the update command and apply
only steps 1, 3, and 4 once the checkout has changed. To retire its
`workflow.json`, move that file and the old `.workflow/` aside and adopt
again with `--editable`.

### Changes

- Added the `research-slides` skill for scientific talks and an optional
  `add slides` command for a Beamer starter, talk brief, slide source map,
  and project-owned `slides/DESIGN.md`. The `--edition` option creates a
  separate deck for each occasion.
- `workflow.json` is retired. The title, slug, and authors live only in the
  frontmatter of `project.md`, which `init` writes and `adopt` adds when given
  them. `--author` repeats, and `pyproject.toml` lists each author. The kit's
  state moves into `.workflow/installed.json`, replaced with the snapshot.
- The frontmatter also records the project's `stage` and, as they arrive, its
  `journal`, `arxiv`, `doi`, `code`, `archive`, and `funding`. The repository
  skill derives `CITATION.cff` from it, and outreach checks it before treating
  a result as public.
- The research skill uses Open Knowledge Format v0.3 for durable notes in the
  private workspace. A question-based index appears when there is a finding
  worth revisiting.
- The repository skill describes how to publish a single reviewed commit per
  release to a separate public repository while keeping the working history
  private. The example stops on a tag collision and pushes the public branch
  and verified tag together.
- Component creation checks slugs before writing manuscript or repository
  files and rejects author mappings in place of names in repository metadata.
- Manuscript preflight now checks for backup and review files relative to the
  requested directory. A checkout named `paper-review` no longer causes the
  checker to include backups.
- The figure smoke test works with VecTeX 0.5 and 0.6.

## 3.4.0 — 2026-12-08

### Migration from 3.3

Run `python .workflow/workflow.py update` in each project. The snapshot gains
the outreach skill, the repository layout guidance, and its own
`CHANGELOG.md`; existing AGENTS.md files, repositories, and manuscripts are
unchanged.

The updated conventions state that every rule is a default and where
overrides are recorded; existing AGENTS.md blocks are not rewritten. Add a
`## Workflow overrides` section to each project's AGENTS.md and move into it
any overrides kept elsewhere, such as in agent-specific memory.

Scripts that call the central checkout use `research_workflow.py`. Installed
snapshots keep their `.workflow/workflow.py` command. For an editable pilot
whose launcher link points to the old checkout filename, retarget that link to
`research_workflow.py` in the same checkout.

Existing manuscripts keep their own `.pre-commit-config.yaml` and `justfile`.
To stop Badness formatting BibTeX, apply the new `exclude` and versions there,
drop `'*.bib'` from the `justfile` format targets, and run
`pre-commit install-hooks`.

### Changes

- Every rule the kit gives agents is a default. `conventions.md` opens with
  the precedence: the project's AGENTS.md and the author's instructions
  override any rule, including boundary, commit, and approval rules, and
  agents ask only when a conflict says nothing about which wins. Lasting
  overrides go under `## Workflow overrides` in AGENTS.md, naming the default,
  the local rule, and the reason, rather than only in agent-specific memory.
  New projects' AGENTS.md has the section, the pointer block names it, each
  project skill repeats the precedence, and adoption lists conflicts for the
  author. After an update, agents report changed defaults that an override
  replaces, using the changelog now shipped in `.workflow/`.
- The repository skill suggests a layout to grow into: a model package,
  per-figure `compute/` and `plots/` scripts sharing one stem, `analytics/`,
  `notebooks/` for exploration, `tests/`, and a `figures.json` manifest as the
  only figure list. It asks for `reproduce`, `replot`, `test`, and per-check
  tasks, a short README with details in `REPRODUCING.md` and a figure guide,
  and a credentials-free install before a public release. A new repository's
  README shows this layout, and its `.gitignore` ignores `data/`, `figures/`,
  and `validation/` instead of `plots/figures/`.
- Badness no longer formats BibTeX files, in the manuscript pre-commit hook
  or in `just format`. Its BibTeX style re-sorted and realigned bibliographies
  that Pynakes formats, so the two tools rewrote each other's output. The
  manuscript hooks now pin Badness v0.31.0 and Pynakes v0.10.0, and drop the
  deprecated `pynakes-keys-check` hook, whose duplicate-key check
  `pynakes-lint` already runs.
- Added a project skill for journal and institutional PR packages, personal
  social posts, and blog posts that can share figures and animations.
  `add outreach` now creates `outreach/README.md` in the project root without
  requiring a manuscript. Projects with only `manuscript/outreach/` keep using
  it.
- Renamed the GitHub repository to
  [maiani/research-workflow-kit](https://github.com/maiani/research-workflow-kit).
  Installation examples and the default update source use the new URL.
- The checkout launcher is now `research_workflow.py`.
- Routine notebook edits use the research skill even in `repository/`.
  Exploratory plots in `workspace/` use the existing plotting tools. Figures
  shared with collaborators get a readability and reproduction check.
- Removed repeated instructions across the skills, editorial checklist, and
  project template. Expanded CLI help and documented how updates check
  snapshot ownership and hand installation over to the selected revision.

## 3.3.0 — 2026-11-24

### Migration from 3.2

Run `python .workflow/workflow.py update` in each project. Agents then start
journal entries with a provenance line and commit the root repository locally
after each entry; existing journal entries and AGENTS.md files are unchanged.
The commit rule also applies to adopted projects: if an adopted project's root
repository is shared and should stay manual, say so in its AGENTS.md.

Agents no longer check for updates. `check` is replaced by `update --dry-run`,
and `init --status` is removed. Updating drops the unused `updates` setting from
workflow.json.

### Changes

- Agent-written journal entries begin with a provenance line giving the model
  ID, harness and version, and session ID, with `unknown` rather than a guess.
  Entries mark the author's decisions and authorizations as theirs, and each
  check records who ran it: a rerun in the same session is not independent. A
  new project's first journal entry states that `workflow.py init` created it.
- The private root repository is committed locally after each journal entry,
  naming the entry, with large generated data left untracked. Commits in
  `repository/` and `manuscript/` still require authorization. `init` now makes
  the initial root commit by default, and `--commit` only adds initial commits
  in new nested repositories. Without a Git identity, `init` warns and leaves
  the root staged instead of failing.
- Simplified the project commands to `adopt`, `add`, `status`, and `update`.
  Agents no longer check for updates at session start. `update --dry-run`
  replaces `check`: it reports what an update with the same `--to`, `--unpin`,
  or `--source` would install, refuses where the update would, and changes
  nothing. `status` now works offline and reads as text: version, pin, source,
  and whether `.workflow/` has local changes. The daily check cache,
  `check --force`, the `updates` setting, and the unused `init --status` option
  are gone; new projects' project.md starts with the status "Initial setup.".
- Removed rules repeated in files agents load together. conventions.md no longer
  restates the AGENTS.md override, update-check caching, or the squash-merge and
  superseded-prototype details kept in the research-repository skill.
  research-work drops its journaling summary and its pointer to
  research-repository, which conventions already routes. New projects' AGENTS.md
  intro and journal header are shorter. With the new rules, conventions.md is
  still slightly shorter than in 3.2.0.

## 3.2.0 — 2026-11-24

### Migration from 3.1

Run `python .workflow/workflow.py update` in each project. The new-project files
moved from `.workflow/scaffold/` to `.workflow/templates/project/`; compare
against that path when adapting an existing AGENTS.md by hand.

Rerun `python workflow.py install` (with the same `--skills-dir`) from the
central checkout to register `manuscript-preflight`. If you installed the
standalone `editorial-presubmission-check` skill, remove it so only one audit
skill remains.

### Changes

- Added the `manuscript-preflight` skill for pre-submission editorial and
  source-readiness audits and follow-up rechecks. It is integrated from
  [maiani/manuscript-preflight](https://github.com/maiani/manuscript-preflight)
  at `e635adf` (v1.1), by the same author under the same license, and works
  outside workflow projects too: its checklist and standard-library checker live
  in its own folder. The checker now reads build logs from the latexmkrc
  `$aux_dir` or `$out_dir`, so it finds logs in kit manuscripts without options;
  `--log-dir` overrides this. In workflow projects, reports are kept in
  `workspace/preflight/` and noted in the journal. `install` registers it
  centrally beside `research-setup`, so it is available for any manuscript.
- Merged `scaffold/` into `templates/project/`. `init` and `add` share one
  placeholder renderer, so an unknown placeholder is a clear error in both, and
  `init --check` now validates every template, not only the project files.
- The project snapshot includes the kit's LICENSE.
- New projects no longer get a root `.gitattributes`, a leftover from when the
  manuscript lived in the root repository; the manuscript repository keeps its
  own, now covering only its justfile. `add outreach` no longer creates an empty
  `visuals/` placeholder. The project `.gitignore` drops manuscript-only LaTeX
  patterns. Existing project files are unchanged.

## 3.1.0 — 2026-11-20

### Migration from 3.0

Run `python .workflow/workflow.py update` in each project; `workflow.json` then
records the readable version. Existing AGENTS.md files are not rewritten: their
block still routes to conventions.md, which now names the repository skill. To
add the new project layout, adapt it from `.workflow/scaffold/AGENTS.md` by
hand.

### Changes

- Added the `research-repository` skill for `repository/`, parallel to
  `research-manuscript`: promotion, organization and README provenance,
  collaborator branches, and authorized codebase releases, including a review
  before anything becomes public and tagging releases to manuscript versions.
  `research-work` now covers research, calculations, code, and figures wherever
  the code lives. Existing projects receive the skill on update, without changes
  to their AGENTS.md.
- New projects' AGENTS.md again opens like 2.x: the shared-workflow block sits
  under the title, followed by a project layout giving each folder's contents,
  Git repository with the project's own remote names, and visibility, which
  folders are created on demand, and the workspace → repository → manuscript
  flow. Adopted projects still receive only the appended block; the rules stay
  in conventions.md for both.
- `workflow.json` records a readable `version` (release tag, or nearest tag plus
  commits), kept correct after updates, including rollbacks to 3.0.0. AGENTS.md
  points to it instead of copying a number, so updates still never edit it.
- Restored 2.x rules lost in 3.0: the journal path and `## Previous session`
  heading, honest reporting of fragile effects, Overleaf as the authoritative
  manuscript, squash-merging shared code into `main` at public revisions, figure
  file naming, and no in-figure titles.
- Corrected the bibliography note: only `bibliography/<slug>.files/` is ignored.

## 3.0.0 — 2026-11-18

### Migration from 2.x

The setup skill is now `research-setup` (was `init-research-workflow`). Pull the
kit checkout, remove the old skill link or copy from your agent's skill
directory, and run `python workflow.py install` again. Existing 2.x projects
adopt the workflow without moving files (`workflow.py adopt`); their copied
instructions remain local overrides and need selective review, not automatic
replacement.

### Changes

- Added a top-level `workflow.py` for one-time skill installation,
  initialization, and adoption, with agent-led installation first in the README.
- The kit lives at the repository root: `skills/`, `tools/`, `scaffold/`,
  `templates/`, `conventions.md`, and `tests/`. Only `research-setup` is
  installed globally.
- Each project receives a versioned `.workflow/` snapshot of the kit, with two
  ongoing skills: `research-work` (research, code, figures, codebase releases)
  and `research-manuscript` (manuscript, referee responses, outreach). The
  project's AGENTS.md gets a short block routing to `.workflow/conventions.md`,
  which names the skills. Local AGENTS.md rules override the shared defaults.
- Added release selection, persistent version pins, local-change protection,
  cached update checks, and editable pilot installs that link only the kit
  files. Updates run the selected version's installer and change only
  `.workflow/`, never local instructions, scientific content, environments,
  locks, or manuscript configuration. Checks report updates only for older
  releases, never suggest a downgrade, and never update automatically.
- New projects start with private work, context, bibliography, and journal only.
  Manuscript and shared repositories, outreach, and referee-response templates
  are added on demand with `add`; slides have no scaffold. Response and outreach
  templates can join existing folders without overwriting files.
- Initialization no longer stages or commits by default; `--commit` is explicit.
  Removed the `--no-commit` and `--slug` flags and the `init_project.sh`
  wrapper. `adopt` accepts `--title` and `--author` for components added later.
- Replaced the Pixi scaffold with a minimal uv-compatible `pyproject.toml`.
  Use existing Python environments for development; add dependencies as needed
  and lock and verify them when preparing a codebase release.
- Delegated figure API guidance to FigWorks' packaged skill, checked against
  FigWorks 0.11.0, VecTeX 0.5.0, and VecView 0.5.0. Updated optional manuscript
  hooks to Badness 0.29.1 and Pynakes 0.9.0.

## 2.0.0 — 2026-10-13

### Migration from 1.x

Initialize new projects through `skills/init-research-workflow/SKILL.md` or
`scripts/init_project.py` inside that skill folder; the template no longer
contains `bootstrap.sh`. Setup requires Python 3.11+ and Git. Existing projects
are not migrated automatically: adopt the manuscript `.latexmkrc`, updated
hooks, and workflow guidance selectively. Manuscript builds now write auxiliary
files to `aux/` and PDFs to `out/`. Agent instructions live in `AGENTS.md`;
clients that do not load it automatically should be told to read it explicitly.

### Changes

- Updated the Badness pre-commit hook to 0.27.0 and added Pynakes 0.7.0
  bibliography lint and duplicate citation-key checks.
- Removed CLAUDE.md aliases; keep one shared AGENTS.md and agent-neutral skill
  instructions, with optional client metadata separated from the workflow.
- Documented explicit instruction loading and evidence-based cross-checks when
  switching agents; allow empty Claude metadata directories during setup.
- Incorporated mature-project practices: convention notes when needed, model
  reuse, script/result mappings, cache provenance, and current project-stage
  summaries.
- Added a minimal outreach README and visuals folder for authoritative sources,
  reproducible assets, schematic/data distinctions, and delivery provenance.
- Consolidated setup into one Python initializer outside the template, with a
  compatibility shell wrapper. Tests are no longer copied into new projects.
- Moved figure examples into an on-demand guide and trimmed unrelated ignore
  rules.
- Made notebook dependencies optional and documented system TeX; setup itself
  requires only Python and Git.
- Preserved empty-directory checks, directory renaming, independent Git roots,
  initial-commit options, and authoritative Overleaf configuration/content.
- Documented optional VecView integration: direct scene panels, embedded plots,
  fixed-size labels anchored in 3D, and reusable camera projections.
- Replaced the manuscript Just build/cleanup/diff machinery with `.latexmkrc`
  and thin build/watch/clean recipes; separate ignored `aux/` and `out/`
  directories retain incremental build state.
- Updated the plotting workflow to FigWorks 0.8 / VecTeX 0.4 and Python 3.12+,
  including named panels, SVG/PDF/PNG export, fonts, and system dependencies.
- Corrected stale skill verification instructions and bootstrap behavior for
  fresh checkouts and no-commit initialization; protect ancestor Git
  repositories.
- Added the development-only `init-research-workflow` skill under `skills/`.
- Replaced `tex-fmt` with `badness`.
- Moved the GitHub repository plan out of `project.md` into the condensed
  project-boundary table in `AGENTS.md`.
- Added `svg.py`, `vectex`, and `figworks` to the generated plotting stack, with
  figure guidance requiring sketch panels to be built programmatically with
  `svg.py` and assembled with Matplotlib panels using FigWorks instead of
  hand-edited SVG.
- Adopted [vectex](https://github.com/maiani/vectex) for LaTeX labels inside
  sketches: it compiles snippets with `pdflatex` and `dvisvgm` into portable,
  textext-editable SVG groups, backed by its own on-disk cache. It replaces the
  bundled `repository/plots/latex_svg.py`, which has been removed along with
  `drawsvg`.
- Use the normal shell Python for private `workspace/` exploration unless the
  user specifies another environment. Use Pixi for `repository/`, keeping the
  manifest and lockfile together and verifying promoted code there.

## 1.2 — 2026-07-24

- Clarified that `repository/` is the shared/public artifact for reproducible
  code, documentation, and accompanying collaborator material, while
  `workspace/` is the author's private, personal working area.
- Added Windows support through Git Bash: Python command discovery now accepts
  `python3` or `python`, executable shell inputs are pinned to LF line endings,
  paths containing spaces are covered by the smoke test, and the generated Pixi
  workspace targets Linux, macOS, and Windows.
- Added optional, pinned Badness and pre-commit integration to generated
  manuscript repositories.
  Bootstrap does not require either tool; opt-in recipes format, check, or
  install hooks using semantic wrapping while excluding generated latexdiff
  sources.
- Consolidated bibliography guidance in `AGENTS.md`; bootstrap now creates the
  project BibTeX file directly instead of carrying bibliography placeholder
  files.

## 1.1 — 2026-07-10

- Made manuscript bootstrapping create a committed nested Git repository when
  no Overleaf remote is supplied, and always removed both nested repositories
  from the root index.
- Standardized journaling on one file per day with explicit daily discovery and
  same-day append behavior.
- Required figure scripts to generate SVG, PDF, and PNG outputs, with PNG used
  for inspection and finalized SVGs moved into the manuscript for touch-up.
- Made the workflow version visible in `AGENTS.md` and the root `README.md`.
- Clarified the boundary between private exploration, finalized public code,
  and the manuscript.
- Documented the unbootstrapped-template exception to normal journaling.
- Clarified that bibliography capture applies to useful external scholarly
  resources, not the project's own files.
- Added an isolated end-to-end bootstrap smoke test.
- Made generated projects thin by removing root bootstrap documentation, tests,
  assets, script, and bootstrap-specific agent instructions after setup.

## 1.0

- Established the research workflow, three-folder layout, journaling chain,
  bibliography conventions, figure standards, and guided bootstrap process.
