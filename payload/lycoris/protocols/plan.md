# Protocol `lycoris plan`: development plan

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/team.md`. Why: you fill the plan and assign owners, branches and write scopes.
Then start your reply with the trace line: `Protocol plan · read: artifacts, team`.

For an initial plan (or an explicit full replacement): `G1-REQUIREMENTS`, `G2-ARCHITECTURE` and `G3-PROTOTYPE` must be approved. Output: the baseline in `lycoris/project/plan.xml`, approved as `G4-PLAN`.

With an approved baseline, open `lycoris/rules/phase-scope.md` and propose a `PD-NNN` instead. For a delta, apply the scope, dependency, verification and coverage checks only to the changed entries and their dependants; do not regenerate the baseline or ask for `G4` again.

Why: a linear to-do list has no context or goals. A development plan describes planned changes as actions on product parts, each with a purpose and a way to verify it.

## Steps

1. **Split into phases by product parts** (graph modules), not by kinds of work. One phase = one or a few related modules that can be delivered and verified together. Add a work breakdown (WBS) only when a phase has more than about 20 actions.
2. **Bound the phase.** About one hour of autonomous work and no more than about 1,000–1,500 lines of new code. Larger — split.
   Why: the operator checks at the end of a phase. The longer the phase, the further drift gets.
3. **Fill every phase** `PHASE-N`: `Purpose` (with a `GOAL` link); `Reqs`; `Modules`; `OWNER` (a member from `context.xml` → `Team`); `BRANCH`; `WriteScope`; `Actions` `A-N-K` as descriptions of what to create or change and why, no code; `Verification` (scenarios to walk, log markers and `REQ` evidence that must appear); `DoneWhen`.
4. **Check non-overlap.** `WriteScope` of phases that may run in parallel do not intersect. Dependencies go to `DependsOn`.
5. **Check coverage.** Every `must` requirement is in at least one phase. Every graph module is in at least one phase. Show gaps to the operator.
6. **Put a skeleton phase first:** project frame, State, logging switched on at level INFO, evidence helpers (`lycoris/templates/evidence.py`) with the `trace` test fixture, the tester CLI, a `service_scripts/` folder with an environment check that scans installed versions and a run script, pinned dependency versions. Its code, written by the strong model, becomes the markup sample for all later phases.
   Why: work is handed between models through marked-up code, not through a brief.
7. **Plan reuse of prototype code explicitly:** which prototype parts are carried over, by which phase.
8. **Mental test.** Before asking for approval, simulate the system on paper. For each `must` use case run the planned algorithm step by step and trace the data flow: which module receives what, what it turns it into, what it passes on, what the log line and the evidence record will say. State the predicted result. Every step with no owner module, no phase, no data source or no evidence is a gap: fix the plan or show the gap to the operator.
   Why: a model can run code "mentally" and predict its result, but often skips this and processes text by pattern. Asking it to model the algorithm before generation makes later fixes markedly more reliable; the method's author does this at the algorithm planning stage, where the model builds the data flows.
9. **Approval package** per `approve.md`: phase table (purpose, requirements, owner, branch, size), order and dependencies, uncovered requirements, gaps found by the mental test. Ask whether the operator accepts the displayed `G4-PLAN`.

## Do not

- No linear to-do list in place of the plan.
- No long autonomous development sessions. Only testing and diagnostics may run long unattended.
- No phases cut by kind of work ("all models", "all tests"): a phase must be deliverable and verifiable whole.

## After approval

- An approved phase is not rewritten on the fly. If the plan proves wrong mid-phase, the affected executor stops and proposes a `PD-NNN`. The baseline `G4` and unrelated phases stay approved.
- New requirements after `G4` go into new phases, not into running ones.

Why: the first understanding of a task is frozen in the model's context. A carefully checked task works better than constant revision.

**Next protocol:** `lycoris/protocols/execute.md`.
