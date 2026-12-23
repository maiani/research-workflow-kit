# Research Workflow Kit

Portable skills and project conventions for the full lifecycle of AI-assisted scientific research, from the first question and exploratory calculations through collaboration, manuscript submission and revision, code release, and outreach. Each project owns its scientific choices, evidence, manuscript, environments, and local instructions.

![Project index. The sidebar shows research-setup, workflow conventions, the project record, and the optional research-agents skill for delegating at any stage. Private work uses research-workspace, research-calculations and research-literature in workspace/. Shared code uses research-repository in repository/. The paper and referee replies use research-manuscript and manuscript-preflight in manuscript/. Talks use research-slides in slides/. Shared code, papers and talks also use research-figures. Press and blog drafts use research-outreach in outreach/.](docs/project-index.svg)

Install the kit once, then start a project or adopt it in an existing one.
Each project keeps its own version of the skills. Your agent follows the skill
for the task at hand, so a referee’s question can take you back to a calculation
and then into the response letter. [How the workflow fits together](docs/design.md)

One agent is enough for everything here. If you want specialists or parallel
work, the kit also has
[optional multi-agent coordination](#optional-work-with-several-agents): you can
talk to named roles such as `@figures`, delegate tasks and keep one shared
project record. It uses whatever agent sessions your client offers and adds no
service of its own.

## Install once with your agent

Give your agent this request:

> Install the research workflow from
> <https://github.com/maiani/research-workflow-kit> on this computer. Read its
> README, reuse an existing checkout if present, and register its skills for
> my agent. Do not initialize or modify any research project yet.

The agent needs local file and command access, Python 3.11+, Git, and access to
that repository. No uv, virtual environment, or scientific packages are needed
to install, initialize, or adopt the workflow.

For agents carrying out installation, clone once into a persistent location,
then run the top-level entry point:

```sh
git clone https://github.com/maiani/research-workflow-kit.git \
  "$HOME/.local/share/research-workflow"
python "$HOME/.local/share/research-workflow/research_workflow.py" install
```

The installer registers `research-setup` and `manuscript-preflight`. The latter
can audit any LaTeX manuscript before submission. The default skill directory
is `~/.agents/skills/`. Use
`python research_workflow.py install --skills-dir PATH` for a different agent's
configured skill directory; for Claude Code, that is
`--skills-dir ~/.claude/skills`. Gemini CLI reads `~/.agents/skills/`
directly (or use `--skills-dir ~/.gemini/skills`); to have it load
`AGENTS.md` instead of only `GEMINI.md`, set
`"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` in its
`settings.json`. The installer links both skills to this
checkout: keep the checkout in place. It preserves existing installations and is
safe to rerun. If links are unavailable, keep the complete kit checkout and ask
the agent to read `skills/research-setup/SKILL.md` explicitly.

## Ask your agent to use it

Open the intended project folder in your agent and say:

> Use research-setup to start a research project here. My objective is …

For an existing project:

> Use research-setup to adopt the workflow here. Preserve my files and local
> conventions. Do not stage or commit anything.

The agent gathers only missing context and runs setup or adoption. In later
sessions, ask for the research work normally: the project's AGENTS.md sends the
agent to `.research-workflow/conventions.md`, which names the skill for each
task.

## Resume work in the private workspace

The [research-workspace skill](skills/research-workspace/SKILL.md) helps
recover prior work and organize its evidence. For a calculation or exploratory
plot in a known location, the agent can go straight to `research-calculations`.
Use [research-figures](skills/research-figures/SKILL.md) when preparing a
figure for others and [research-literature](skills/research-literature/SKILL.md)
when checking claims against sources or updating the bibliography.

Give recurring work a stable home under `workspace/`. Keep the current
version, evidence and next step in its `README.md` or an existing note. Add a
link to `workspace/index.md` when the work is worth revisiting. A quick check
can stay a single script.

See [Organize private work by objective](docs/workspace.md) for a sample
index, a worked README and how to use existing folders. Its
[frontmatter reference](docs/workspace.md#frontmatter-reference) explains what
belongs in each file.

## Optional: work with several agents

The kit is designed to work with a single agent, and that is the default. Skip
this section if you prefer it that way. Agents set up roles, assignments or
other agents only when you ask.

To talk to a specialist, address the role in any conversation in the project.

> @figures, work with me here on the main figure. Let's compare layouts
> before editing anything.

Continue in that conversation without repeating the name. The handle is
ordinary text. “Be my figure specialist in this chat” works too. To reach
an existing session, say “Let me talk to @figures.” To delegate a task,
say “Ask @figures to compare these layouts.”

To split the work between agents, ask for it.

> Coordinate the figure revision. Have the figure specialist prepare two
> layouts and a reviewer check both. I want to talk directly to the designer.

The [coordination skill](skills/research-agents/SKILL.md) uses the session
controls your client offers. If you can't enter the specialist's conversation,
it prepares a handoff for a separate chat, which can recover the work from the
project files.

[Work with specialists](docs/specialists.md) covers what sessions share,
assignments that last across sessions, role profiles and an optional
[agent roster](docs/specialists.md#keep-an-agent-roster).

## Start a project from the command line

Create an empty project folder and run:

```sh
python /path/to/research-workflow-kit/research_workflow.py init \
  /path/to/project --title "Project title" --author "First Author" \
  --author "Second Author"
```

This creates `project.md`, `AGENTS.md`, a private `workspace/`, a bibliography,
a dated journal, and the hidden `.research-workflow/` snapshot. The frontmatter
of `project.md` holds the title, slug, authors, and stage, and later collects
publication identifiers. The private root Git repository gets a local initial
commit; pass `--commit` to also commit new manuscript or artifact repositories.
`--manuscript` and `--repository` create those components immediately;
`--overleaf-url URL` clones an existing Overleaf manuscript instead, preserving
its content and never committing into it.

Nothing else is created in advance. When a task needs an optional component, run
from the project root:

```sh
python .research-workflow/workflow.py add agent-roles   # optional roster of agent roles
python .research-workflow/workflow.py add manuscript    # independent Git repository
python .research-workflow/workflow.py add repository    # independent Git repository
python .research-workflow/workflow.py add response      # referee response template
python .research-workflow/workflow.py add outreach      # project-root outreach/README.md
python .research-workflow/workflow.py add slides --edition 2027-03-12-seminar
```

For a second paper or codebase, give it a name. The first one keeps its folder:

```sh
python .research-workflow/workflow.py add manuscript --name methods    # manuscript-methods/
python .research-workflow/workflow.py add repository --name solver     # repository-solver/
python .research-workflow/workflow.py add response --name methods      # referee response for that paper
```

To use a checkout you already have, such as a codebase shared between projects
or an Overleaf clone, link it instead. The checkout's files stay as they are:

```sh
python .research-workflow/workflow.py add repository --name solver --link ~/code/solver
python .research-workflow/workflow.py add manuscript --link ~/papers/letter
```

[Several papers and codebases](docs/design.md#several-papers-and-codebases)
explains when to split them.

Response requires a manuscript repository. Outreach can start at any time and
belongs to the private root repository. Talks can also start independently.
Use an existing deck in its own format, or start a Beamer deck for a specific
occasion in `slides/<edition>/`. Omit `--edition` to start in `slides/draft/`.
Each edition has an audience brief and a source map. Keep its presented export
beside its editable source. The decks share a project-owned `slides/DESIGN.md`.

## Adopt an existing project

From the existing project root:

```sh
python /path/to/research-workflow-kit/research_workflow.py adopt \
  --title "Project title" --author "Author"
```

Adoption installs `.research-workflow/` and appends a short block to `AGENTS.md`
pointing the agent at `.research-workflow/conventions.md`. It creates no
scaffold, moves no research files, and does not change existing repositories.
The optional title and authors go into the frontmatter of `project.md` for later
components.

## Defaults and overrides

Every rule the kit gives agents is a default, including the commit and approval
rules. Change one for a project in its AGENTS.md under `## Workflow overrides`:
name the default, the local rule, and the reason. Agents follow these overrides,
ask when a local rule conflicts with a default without saying which wins, and
record lasting changes you make in conversation there rather than only in
agent-specific memory. Do not edit `.research-workflow/`: updates replace it and
refuse while it has local changes. After an update, agents check
`.research-workflow/CHANGELOG.md` for changed defaults that an override
replaces.

## Kit source layout

```text
skills/
  research-setup/        start or adopt a project (installed globally)
  research-agents/       optional: specialist conversations, delegation, handoffs
  research-workspace/    find, resume, and organize private work
  research-calculations/ theory, calculations, code, and exploratory plots
  research-literature/   literature searches, evidence, novelty, and bibliography
  research-figures/      shared plots, paper figures, and presentation graphics
  research-repository/   promotion, shared code, collaboration, and codebase releases
  research-manuscript/   manuscript and referee responses
  research-slides/       scientific talks, slide revisions, and backup material
  research-outreach/     press packages, personal social posts, and blog posts
  manuscript-preflight/  pre-submission audits (installed globally; works anywhere)
conventions.md           shared rules and routing to the skills
tools/                   the kit's Python commands
templates/               project files for `init` and optional components for `add`
research_workflow.py     install, init, adopt, migrate, and project commands
```

### How the commands fit together

Use `research_workflow.py` in a kit checkout. Projects install that launcher
as `.research-workflow/workflow.py`.

| When you run | Where the work happens |
| --- | --- |
| `install` | The [launcher](research_workflow.py) links the two central skills into the agent's skill directory. |
| `init` | The [initializer](tools/init_project.py) renders the scaffold, installs the kit into it, and prepares any requested components in a temporary directory. It copies the prepared project into the target before making initial commits. |
| `adopt` | The [project manager](tools/workflow.py) attaches the kit to the current directory and records project metadata for later commands. |
| `add`, `status`, `update` | From an attached project's root, the launcher delegates to that project's copy of the manager. This keeps command behavior tied to the installed revision. |
| `migrate` | From the root of a project on 3.x, the checkout's [project manager](tools/workflow.py) replaces `.workflow/` with `.research-workflow/` and updates the kit's `AGENTS.md` block. |

## Updates

Projects from before 4.0 keep the kit in `.workflow/`. To move one to 4.0, follow
the [migration steps](CHANGELOG.md#migration-from-3x).

For projects on 3.4, follow the [migration steps](CHANGELOG.md#migration-from-34)
before removing `workflow.json`. A normal update keeps an existing pin.

From a project root:

```sh
python .research-workflow/workflow.py status
python .research-workflow/workflow.py update --dry-run
python .research-workflow/workflow.py update
python .research-workflow/workflow.py update --to v4.0.0
python .research-workflow/workflow.py update --unpin
```

`.research-workflow/installed.json` records the installed `version`: a release
tag such as `v4.0.0`, or the nearest tag plus commits for an unreleased
revision. The project's AGENTS.md points there rather than copying a number that
updates would make stale.

Normal updates select the latest stable numeric release tag; `--to` pins a tag
or commit until `--unpin`. `--dry-run` reports what an update with the same
options would install and changes nothing; it warns when an unreleased revision
is installed, since the selected release may be older. `status` works offline:
it shows the installed version and pin, and whether `.research-workflow/` has
local changes that would make an update refuse.

Before an update, the installed manager compares the files in
`.research-workflow/` with the hashes in `.research-workflow/installed.json`. If
files were added, edited, or removed, it stops so you can review those changes.
After this check, the selected revision's installer replaces the snapshot. The
templates in the snapshot are available for future components. To bring a
template change into an existing manuscript or code repository, compare it with
the project's copy and apply the changes you want.

## Develop improvements across projects

Use one pilot project with an editable installation:

```sh
python /path/to/research-workflow-kit/research_workflow.py adopt \
  --editable /path/to/research-workflow-kit
```

The pilot's `.research-workflow/` links to the checkout's kit files, so changes
take effect immediately; it is never pulled or updated by the manager. Other
projects should use release snapshots so experiments do not change their
instructions.

When project work reveals a reusable lesson, change the kit without project
data, validate it, and record why in the project's journal. Release with
explicit maintainer authorization; other projects then choose whether to update.

## Validation

```sh
python research_workflow.py init --check
python -m unittest discover -s tests -v
TEST_LATEX=1 python -m unittest discover -s tests -v
```

The last command also exercises manuscript builds and cleanup with an installed
Just/TeX toolchain. `tests/smoke-figures.py OUTPUT-DIRECTORY` checks the figure
stack in an environment that has it installed.

## License

MIT; see [LICENSE](LICENSE).
