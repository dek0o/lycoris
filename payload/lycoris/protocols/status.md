# Protocol `lycoris status` and `lycoris next`

**Step 0.** Use `lycoris/rules/phase-scope.md` when a baseline plan exists. Start your reply with the trace line: `Protocol status · read: phase-scope` (or `AGENTS.md only` before the baseline).

`lycoris status` shows where the project is. `lycoris next` shows it and performs the next step. Why: artifacts, not session memory, carry project state.

## Steps

1. Read `lycoris/VERSION`, `lycoris/project/approvals.xml`, live phase statuses and dependencies and active deltas in `plan.xml`. Use ID slices for relevant questions or requirements, the project name and `Team` in `context.xml`, and the last `INSTALL`/`UPDATE` and `SWEEP` lines in the rules changelog. Read `graph.xml` only for an impact question or a requested map.
2. Choose the next step in this order:

   | State | Next |
   |---|---|
   | `G0-INTAKE` not approved | `start.md` |
   | No approved `G4` baseline; any of `G1`–`G3` unresolved | Discovery: prefer a prototype for product or technology uncertainties |
   | No approved `G4` baseline; `G1`–`G3` approved | Plan or await explicit `G4` approval |
   | Baseline approved; an operator-owned phase is runnable | `execute.md` for that phase; prefer resuming an eligible `in_progress` phase |
   | No runnable phase; approval or dependency pending | Report the exact waiting phase(s), blocker IDs and whose move; do not restart discovery globally |
   | All release phases accepted, no blocking changes or unresolved discovery, `G6` pending or stale | `review.md` for the release |
   | No released-scope work pending and current release approved | Maintenance: `requirements.md`, `fix.md`, `sweep.md` |

3. Report only useful state: version, runnable phase IDs, held phase IDs with reasons, approval IDs awaiting the operator, and the next action. Show queued drafts separately if relevant. Do not print the full plan or repeat a package. A requested map is a Mermaid diagram from the graph, not part of routine status.
4. On `lycoris next`, perform the selected action. Stop for input only when that action requires the operator or no eligible work is available.

Report inconsistent state instead of silently fixing it. A reopened discovery checkpoint alongside approved `G4` is valid when it has an explicit scope. An older reopened record without scope, unknown dependency, overlapping eligible parallel `WriteScope`, or phase owner missing from `Team` needs resolution. If the version differs from the last `INSTALL`/`UPDATE` journal entry, report it. After an update start a new session to reload `AGENTS.md`.
