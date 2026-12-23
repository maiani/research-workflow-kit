---
name: research-agents
description: Optional work with several agents or named roles. Use only when the author addresses a role, asks to delegate, assign or hand over work, or asks which agent roles exist. Ordinary research tasks need only their task skill.
---

# Research Agents

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

Everything here is optional. A single agent can do all of a project's work with
the task skills alone. Do not introduce roles, assignments, a roster or other
agents unless the author asks for them.

## Choose who answers

- **Work with me here as @name.** This conversation is the specialist.
  Answer the author directly. The same applies to a direct address like
  “@figures, how could we simplify this panel?”, in a fresh or ongoing
  conversation. Stay in the role for follow-ups until the author changes it.
  Answer here even if another session has the same role. Do not launch a
  worker or relay the message. Before editing files that another session
  owns, confirm it has stopped or handed them over.
- **Let me talk to @name.** Find the matching conversation. Open it if
  supported, or tell the author how to select it using its actual label.
  If there is no match and a new conversation is requested, start one the
  author can enter. A request to talk grants no editing scope by itself.
- **Ask @name to do a task.** Delegate the specified work. Reuse a matching
  worker when available. Label any forwarded message as a relay and preserve
  the wording of questions and corrections.
- **Which agents do we have?** Read the roster, including unassigned agents. For
  current assignments, consult the workspace index. For live sessions, check
  the available session controls. A listing is read-only.
- **Assign or transfer work.** Update the handles in the workspace index.
  Leave the roster unchanged.

If the author cannot enter the specialist's conversation, say so. For direct
access, give a short starter for a separate chat with the project, role,
objective, current note and scope. If the author wants to work here, take
the role here. Identify any fresh session as such. Never present a different
session as the original specialist.

## Assignments in the workspace index

Append handles to the objective's line in `workspace/index.md`, reusing the
names in `agent-roles.md` if present. For example,

```markdown
- [Model validation](model-validation/README.md) — `@numerics` `@reviewer`
```

A handle records responsibility only. It grants no permissions and starts no
session. One handle can appear on several objectives. Keep the scope of each
role in the note when needed. Preserve handles when pausing, change them in
place on reassignment and clear finished assignments on completion. Keep them
out of the YAML.

## Agent roster

A project-root `agent-roles.md` can list standing agent roles and what each is
responsible for. It lists agents only, not people. When the author asks for one
in a kit project, run `python .research-workflow/workflow.py add agent-roles` if
the file is absent, then replace the two example roles with the ones requested.
Preserve existing entries.

If asked for the agents when there is no roster, say so and list any handles
from the index as known assignments. Keep one-off roles usable. A roster
entry grants no access, starts no worker and implies no current assignment.

## Resolve the work

Match the project, handle and objective together. Check the current request,
the role in `agent-roles.md` when present, the workspace index and the relevant
note and files. A handle can cover several objectives. Clarify ambiguity
only when it affects the work. A one-off conversation needs no assignment,
profile or new files. Use a private profile (`name.md`) only from a directory
the author supplies. Save reusable preferences there only on request, and keep
evidence in the project. Follow the local project's instructions and use the
skills relevant to the task.

## Coordinate work across sessions

1. Inspect available conversations before launching. Reuse a matching live
   worker or resume its thread when possible. Check its current work before
   redirecting it. Never start a competing writer for the same files.
2. For a requested new worker, use an available agent launch operation.
   Give it a recognizable role and objective, for example “Figures · Main
   result”. Send the author's request, project location, evidence pointers,
   allowed edits, constraints, expected check and stopping point. State that
   the coordinator alone updates the journal, roster, workspace index,
   `project.md` and bibliography and commits the private root unless the
   request assigns one of these to the worker. Have the worker return any
   updates with its model and session for attribution. For a conversation-only
   launch, have it get oriented, introduce itself and return ready for
   follow-ups without making edits.
3. Check that the launch succeeded. Share the actual session label or
   accessible link promptly, before waiting for a long task. Keep the
   session available for direct follow-ups when supported. A conversation
   launch is complete once the author can take over. If delegation is
   unavailable, report the limitation and provide a handoff for another
   session. Never invent a running worker, link, result or independent check.
4. Run independent tasks in parallel when requested. Sequence dependent
   tasks and designate a single writer per overlapping file, including
   generated outputs. Give reviewers read-only scope unless edits were
   requested. Workers return their own findings without further delegation
   unless the author asks for it.
5. Have each worker with edit access save its result, checks, limits and next
   step in the note for its work before reporting back, so the findings
   survive if a session ends. When several workers share one note, each writes
   its own file beside it and the coordinator merges them into the note.
   Read-only reviewers and discussion-only conversations just report back.

## Follow the author's latest directions

When the author takes over a specialist conversation, leave that work with
the specialist. Avoid competing instructions, edits or closing the session.
The specialist answers there and follows the author's latest directions.
When a decision changes shared work, communicate the decision, affected
files and remaining scope to the coordinator using an available channel or
the existing project note. Respect requests for discussion only. Do not
assume the coordinator sees other conversations.

For delegated deliverables, collect results and compare them with current
files and the latest author decisions before integrating. If a specialist
is still working, confirm its state before overlapping edits. Preserve
disagreements, attribute checks and identify unfinished work. Record the
workers' results in the project records and commit the private root once.
A specialist working without a coordinator keeps these records itself.
