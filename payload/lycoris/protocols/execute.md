# Protocol `lycoris run`: execute a phase

**Step 0.** Read in full: `lycoris/rules/markup.md`, `lycoris/rules/logs-evidence.md`, `lycoris/rules/team.md`, `lycoris/rules/change-docs.md`. Why: you write code, logs, evidence and tests, commit, and update descriptions in the same change.
Then start your reply with the trace line: `Protocol execute · read: markup, logs-evidence, team, change-docs`.

Before writing, check eligibility per `lycoris/rules/phase-scope.md` (read it along with the live plan and approvals). With no phase ID, pick the operator's first runnable phase; with a phase ID, report its exact blocker if it cannot run. Do not route an independent phase back to discovery. Output: marked-up phase code, tests, a phase report.

## Coder role

The coder does not search for context: it starts from a task that already names target files. Here the task is the phase in `plan.xml` (`Modules`, `WriteScope`, `Actions`). The markup sample is the skeleton phase code.
A session may run several phases in a row: keep it alive while the course does not change (prohibition 13).

## Before starting

1. Check that the phase `OWNER` is the current operator. Never take someone else's phase.
2. Switch to the phase `BRANCH` (create it from the main branch if missing).
3. Gather phase context by hops "root graph → module → block": your modules in `graph.xml`, their requirements in the registry, inter-module contracts in `spec.xml`, neighbour modules by their contracts and grep slices, not by reading all code.
4. Set the phase status to `in_progress`.

If a dependent edit is clear, authorized and in `WriteScope`, include it without asking again. If you find a requirements gap, a contradiction that needs a decision, or a required edit outside `WriteScope`, stop the affected work and propose a coordinated delta. Do not guess or hand over an inconsistent subset.

## Loop over phase modules

For each module in `Modules`:

1. **Module contract.** Write the file header in your own words: purpose, scope, dependencies, links to graph and requirements, rationale, keywords with symptoms, module map.
2. **Section contracts** for groups of functions; **function contracts** only for the hardest ~10%. All before the bodies.
3. **Code**, with semantic blocks of about 500 tokens in long functions.
4. **Logs** in every block: `[Module][function][BLOCK] belief=… | fields`.
5. **Evidence** for each invariant of the phase requirements: an `evidence("REQ-NNN", …)` call in the block where the invariant must hold.
6. **Tests after code:** run the `Verification` scenarios through the CLI, add unit tests.

Edit existing code only as whole blocks between anchors (`markup.md`).

**Subagents.** Use sparingly: a subagent starts without your context and without cache, which costs 10–50× and loses what you know. Worth it for genuinely independent modules in a large phase: one subagent = exactly one module within its files; it does not edit shared artifacts, it proposes a graph delta. In a small project reread the code yourself.

## Finishing the phase

The order matters: statuses first, so the checker sees this phase's requirements; verification last, so nothing overwrites its result.

1. Check affected dependencies and update documentation per `change-docs.md`: `CHANGE_SUMMARY` of touched modules; every requirement implemented in this phase gets status `implemented`.
2. Run the markup self-check from `markup.md`: `python3 lycoris/tools/check.py` without arguments, and `doxygen` in the Python profile. Fix every FAIL. The checker now also fails on an `implemented` requirement that no product code references.
3. Run `lycoris/protocols/verify.md` for the phase. It moves requirements with verdict `ok` to `verified`; do not set them back. The phase is not handed over until verification passes.
4. Recheck active holds against the shared plan and approvals. If clear, set the phase status to `done`. Commit: `PHASE-N: <what was done> (REQ-…)`.
5. **Stop and show the phase report.** This is checkpoint `G5-PHASE-N`. The phase becomes `accepted` only on the operator's approval.

## Phase report

A chat message and a pull request description (template `lycoris/templates/pull-request.md`), in the operator's language. No report file. Content:

```
PHASE-N: <title> — ready for acceptance
Done: <modules and what is in them>
Requirements: REQ-… → evidence verdict (ok / fail / no data), log line
Scenarios: UC-… → passed / failed, proven by what
Not done: <what and why> or "all per plan"
Delta to shared artifacts: <what to change in graph, requirements, plan and why> or "none"
Assumptions: <result of grep ASSUMPTION over phase files> or "none"
Markup check: <summary line of check.py; doxygen warnings count, or "doxygen not installed">
How to check by hand: <commands>
```

Ask whether the operator accepts the result of the named phase (`G5-PHASE-N`). In a team, acceptance is the pull request merged by a human.

## Do not

- Do not start the next phase before the current one is accepted if it depends on it.
- Do not fix other people's modules "while at it": write a delta or use `lycoris fix`.
- Do not write "everything works" without log lines and verdicts.
- No tests before code; no input→output pairs from control data in a generation task.
- Do not fetch context through RAG chunks or MCP documentation: fragments break coherence. Navigate by grep on tags, from graph to block.
- Do not hand work to another model or subagent by retelling: the sample is marked-up code.

**Next protocol:** `lycoris/protocols/verify.md` inside the phase; after handover, `lycoris/protocols/status.md` can route independent work while this phase waits for acceptance.
