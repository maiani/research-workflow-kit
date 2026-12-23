# {{ PROJECT_TITLE }}

{{ WORKFLOW_BLOCK }}

## Project layout

| Path | Contents | Git repository | Visibility |
| --- | --- | --- | --- |
| `project.md` | Frontmatter with title, authors, stage, and publication identifiers; objective, next action, links to evidence | root | Private |
| `journal/` | One `YYYY-MM-DD.md` per day, opening with a Previous session summary | root | Private |
| `workspace/` | Calculations, figure drafts, reviews and scratch work. `index.md` links to objectives worth revisiting. | root | Private; never shared |
| `bibliography/` | `{{ PROJECT_SLUG }}.bib`, a superset of every manuscript's references | root | Private |
| `outreach/` | Optional press packages, personal posts, blog drafts, and shared visuals | root | Private |
| `slides/` | Optional research talk, brief, and sources for its claims | root | Private |
| `repository/` | Repository — shared code, data and accompanying material | nested `{{ PROJECT_SLUG }}-repository` | Collaborators; public on release |
| `manuscript/` | Manuscript — authoritative source; an `overleaf` remote is authoritative | nested `{{ PROJECT_SLUG }}-manuscript` | Co-authors; public on submission |

The private root repository is `{{ PROJECT_SLUG }}`. For custom folders, start the
Contents cell with `Manuscript` or `Repository` as above. Give the remote for
each linked checkout.

## Project-specific instructions

Record scientific assumptions, notation and conventions (signs, units, bases),
environments, and working preferences here or in notes linked from here.

## Workflow overrides

Each rule here replaces a default from `.research-workflow/`. Name the default,
the local rule, and the reason.

None yet.
