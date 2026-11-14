# Team work

Read before a commit, branch, pull request or an edit to shared artifacts. Same rules for every member's agent in every harness.

## Model

Module owner + branch + pull request.

| Rule | Why |
|---|---|
| Each phase in `plan.xml` has one `OWNER`, one `BRANCH` and a `WriteScope` | Two agents never edit the same files |
| The agent works only in its phase branch and writes only inside its `WriteScope` | Another module may be mid-edit by another agent |
| Branch names: `lycoris/phase-N-short`, `lycoris/proto-short`, `lycoris/shared-short`, `lycoris/fix-FIX-NNN` | The name tells what is inside |
| `main` is reached only through a pull request merged by a human | The merge is the act of acceptance (prohibition 10 in `AGENTS.md`) |
| One pull request = one phase or one change to shared artifacts | A small request is one a human can actually check |

## Shared artifacts

Shared: `lycoris/project/*.xml`, `lycoris/project/rules-local.md`, `research/decisions.md`, root `AGENTS.md`.

- A phase executor does not edit them in the phase branch. If the graph, requirements or plan must change, write a **delta** in the phase report: what to change and why.
- The delta is applied by the operator acting as architect: a separate pull request from `lycoris/shared-…`, or a separate commit prefixed `lycoris(shared):` in the same request. The operator decides which.
- Exceptions, all limited to the executor's own phase: the phase status in `plan.xml` (`in_progress`, `done`); the status of its requirements (`implemented`, then `verified` after verification); `FIX-NNN` entries in `fixes.xml` for failures fixed inside the phase.

Why: a shared artifact is the team's agreement. A silent edit by one agent breaks everyone else's work.

## Commits

- The message starts with an ID: `PHASE-2: hybrid search with dedup (REQ-012, REQ-015)`.
- A separate commit before and after any large series of edits.
- Code, its markup and the related artifacts change in one commit (`change-docs.md`).

Why: the ID links a commit to its requirement and back.

## Pull request

The description is the approval package, in the operator's language. Template: `lycoris/templates/pull-request.md`.

A reviewing agent does not trust the description and reads the files. Verdict PASS or FAIL; every remark has a file and a line.

## Concurrent work and research

- A human and an agent never edit the same file at the same time.
- Before editing a `.canvas` board the agent rereads it from disk. If the human saved it after the agent's read, the agent writes a new version beside it: `<topic>-v2.canvas`.
- Existing research files are never deleted or renamed without an explicit request.

## New team member

Nothing to configure: the member's agent reads `AGENTS.md`. If the harness does not load it by itself, the member starts with "Read AGENTS.md and follow it".
The agent's first action is `lycoris status`. It never takes a phase whose `OWNER` is someone else.
