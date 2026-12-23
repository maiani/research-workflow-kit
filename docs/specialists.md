# Work with specialists

This guide is optional. The kit works with a single agent by default, and the
[index and notes](workspace.md) are enough to resume work from one session to
the next. Nothing described here is set up unless you ask for it.

If you do want specialists, address an agent by role, such as `@figures` or
`@reviewer`. You can talk to it directly, delegate work to it, or record what it
is responsible for. Each of these works without the others. A handle is ordinary
text. It needs no particular mention syntax, model or session manager, and “be
my figure specialist in this chat” works just as well.

## Talk directly to a specialist

Open a conversation with access to the project, then state the role and
objective.

> @figures, work with me here on the main result figure. Which panel would you
> simplify first? Don't change the files yet.

The agent reads the relevant note and sources and answers here, even if a
different session already has the role. Follow up with “Try the second
layout, keeping the data fixed” without repeating the name. You can also
switch roles partway through a conversation.

| What you say | Who answers |
| --- | --- |
| “Work with me here as @figures” or “@figures, what do you think?” | The current conversation takes the role. It starts no worker and sends no message. |
| “Let me talk to @figures” | The coordinator helps you enter the existing conversation when possible. |
| “Ask @figures to compare these layouts” | The coordinator delegates the task, reusing a matching worker when available. |

## Delegate work

> Coordinate the figure revision. Have the figure specialist prepare two
> layouts and a reviewer check both. I want to talk directly to the designer.

The agent you ask becomes the coordinator and follows the
[coordination skill](../skills/research-agents/SKILL.md). It gives each
worker a scope and a stopping point and allows only one writer per file. How you
reach a worker depends on the client you use.

| Your client allows | How you reach the specialist |
| --- | --- |
| Opening a worker's conversation | The coordinator gives you its label or link, and you talk there. |
| Only messages between agents | The coordinator labels delegated messages as relays. For direct dialogue, it prepares a handoff to a conversation you control. |
| Only ordinary conversations | Ask for the role in the current chat, or paste a handoff into another one. |

A handoff can be short. Paste something like this into a new chat opened in the
same project.

> Work with me directly as @figures on the main result figure.
> Read the project instructions and
> `workspace/figures/main-result/README.md`. Check the current generator.
> Compare the two layouts at the same size without modifying the data.
> Discuss the choice with me before editing the generator.

Before the new session edits files, confirm that the previous writer has stopped
or handed them over.

While you work directly with a specialist, the coordinator leaves that work
alone. Suppose you choose the second layout and drop the first. The specialist
records the choice in the figure's note and tells the coordinator when possible.
The coordinator checks the current note and files before passing the selected
version to the reviewer.

## What the sessions share

Agents share the project's files, not their conversations. A new `@figures`
session recovers the evidence and recorded decisions, but anything said only in
chat is lost to it.

| Shared record | What it holds | Who writes it during delegated work |
| --- | --- | --- |
| The note beside the work | Current result, checks, limits and next step | The worker, before reporting back |
| `agent-roles.md`, if you keep one | Agent roles and their standing responsibilities | The coordinator |
| `workspace/index.md` | Active, waiting and finished objectives, with handles | The coordinator |
| `journal/` | Dated decisions and checks, attributed to whoever made them | The coordinator |
| `project.md` and the bibliography | Current objective and sources consulted | The coordinator |

The coordinator also makes the commits in the private root. It can assign one of
its records to a worker, for example the bibliography during a literature
search. If several workers share one note, each writes its own file beside it and
the coordinator merges them. A specialist working with you directly, without a
coordinator, keeps all of these records itself.

The journal is a record, not a message channel. If one worker needs another's
finding before the work is integrated, ask the coordinator to pass it on.

A second opinion has to come from a separate session. Giving the same session a
new role name does not make its rerun an independent check.

## Assign an objective

An assignment records who is responsible for an objective across sessions. It
starts no agent, schedules nothing and grants no access.

Suppose you ask, “Assign the main figure to @figures and record @reviewer as
responsible for checking labels.” The agent adds the handles to the objective's
line in `workspace/index.md`. Here the reviewer also has an earlier assignment,
and the literature review remains unassigned.

```markdown
## Active

- [Main result figure](figures/main-result/README.md) — `@figures` `@reviewer`
- [Model validation](model-validation/README.md) — `@reviewer`
- [Literature review](literature-review.md)
```

Each objective has one line, with any number of handles in backticks. If the
division of work matters, describe it in the linked note. Here, the figure
specialist revises the generator, and the reviewer reports discrepancies without
editing it.

| You ask to… | What changes |
| --- | --- |
| Show open assignments | Nothing. The agent lists active and waiting objectives, including unassigned ones. |
| Resume `@reviewer` | Nothing yet. If several objectives match, the agent asks which one, then reads its note and checks the files. |
| Pause or resume work | The line moves between headings. The note records the blocker or next check. |
| Transfer or remove responsibility | Only the handle. Files, other handles and review status stay as they are. |
| Finish work | The note records the result, the line moves to **Completed** and its handles are cleared. The journal keeps the attribution. |
| Reopen a question | The line moves back to **Active** with the same note. Nobody is assigned unless you ask. |

## Keep an agent roster

If you use the same roles throughout a project, you can list them in
`agent-roles.md` beside `project.md`. Create it from the project root.

```sh
python .research-workflow/workflow.py add agent-roles
```

The [starter roster](../templates/agent-roles/agent-roles.md) has two example
roles. Replace them with the ones your project uses.

```markdown
| Agent | Responsibility |
| --- | --- |
| `@figures` | Prepare figure variants and check them at print size |
| `@reviewer` | Check results and labels against the evidence, without editing |
```

The roster lists agents only. Listing a role starts no session, and a one-off
conversation needs no entry. Repeating the command leaves your file alone, and
so do workflow updates.

| Question | Where to look |
| --- | --- |
| Which agent roles does this project use? | `agent-roles.md`, if you keep one |
| Which role is responsible for each objective? | `workspace/index.md` |
| Which sessions are running? | Your client's session controls, where available |
| Which preferences carry across projects? | The private profile described below |

## Reuse a profile across projects

A profile carries your preferences for a role from one project to another. Keep
it in a private directory outside your research projects, named after the handle,
so `@figures` matches `figures.md`. Tell the agent where that directory is when
you ask for the role. There is nothing to install.

```markdown
# @figures

Help authors compare figure variants and check the selected rendering.

## Preferences

- Show variants at the same physical size.
- Explain which changes affect interpretation.
```

Agents add to a profile only when you ask. Keep it to general lessons and
preferences. Results, private paths, unpublished material and assignments stay
in their own project. The project's instructions and your current request take
precedence over the profile.

You can therefore assign `@figures` to a figure in each of two projects. Both
use the same preference for comparing variants, but each reads its own index,
data and style. A collaborator without your profile can still continue from
either project's note.
