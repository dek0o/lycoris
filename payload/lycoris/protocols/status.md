# Protocol `lycoris status` and `lycoris next`

**Step 0.** No rule files needed beyond `AGENTS.md`: state is read from project artifacts.
Start your reply with the trace line: `Protocol status · read: AGENTS.md only`.

`lycoris status` shows where the project is. `lycoris next` shows it and performs the next step.

Why: project state lives in artifacts, not in session memory. Any member's agent gets the same picture.

## Steps of `lycoris status`

1. Read `lycoris/VERSION`, `lycoris/project/approvals.xml`, `lycoris/project/plan.xml`, open `OQ` and `CR` in `requirements.xml`, the project name and `Team` in `context.xml`, the last `INSTALL`/`UPDATE` and `SWEEP` lines in `rules-changelog.md`. Read `graph.xml` only for the state checks below or when a map is asked for.
2. Determine the stage:

   | State of approvals | Stage | Next protocol |
   |---|---|---|
   | `G0-INTAKE` not approved | Intake | `start.md` |
   | `G0` approved; any of `G1`, `G2`, `G3` not approved | Discovery loop | Whichever removes the most uncertainty: `prototype.md`, `research.md`, `requirements.md`, `architecture.md` |
   | `G1`, `G2`, `G3` approved; `G4-PLAN` not | Planning | `plan.md` |
   | Phases not in status `accepted` | Development | `execute.md` for the operator's nearest phase |
   | All phases accepted; `G6-RELEASE` not | Final review | `review.md` |
   | Everything approved | Maintenance / next iteration | `requirements.md`, `fix.md`, `sweep.md` |

   In the discovery loop prefer an early prototype over more paperwork when the open questions are about what the product should look like or whether a technology works.

3. Print a short status, in the operator's language:

```
LYCORIS <version> · <project>
Stage: <name>
Approved: G0 ✔ G1 ✔ G2 — G3 ✔ G4 —
Awaiting approval: <ID and whose move> or "nothing"
Plan: PHASE-1 accepted · PHASE-2 in_progress (Name) · PHASE-3 approved (Name)
Requirements: total N · verified K · implemented M · draft D
Open questions: OQ-… (blocks G…)
Reopened: <checkpoints with status reopened> or "none"
Sweep due: yes / no (last — <when>)
Next step: <what and by which protocol>
```

4. If the operator asks for a "map" or "view from above", generate a Mermaid diagram from `graph.xml` into chat.

## Steps of `lycoris next`

1. Run `lycoris status`.
2. If the next step is the operator's move (awaiting approval, an open question), say so and stop.
3. Otherwise open the protocol of the next step and run it.

## State checks

Report any inconsistency to the operator; do not fix it silently:

- `G4` approved while one of `G1`, `G2`, `G3` is not;
- a module in code that is missing from the graph, or the reverse;
- a phase `in_progress` whose owner is not in `Team`;
- `lycoris/VERSION` differs from the version in the last `INSTALL` or `UPDATE` line of `rules-changelog.md` (after a framework update start a new session so the harness reloads `AGENTS.md`).

**Next protocol:** per the table in step 2.
