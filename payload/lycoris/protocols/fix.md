# Protocol `lycoris fix`: debugging and fixes

**Step 0.** Read in full: `lycoris/rules/markup.md`, `lycoris/rules/logs-evidence.md`, `lycoris/rules/change-docs.md`. Why: you edit marked-up code, write a target test and update descriptions in the same commit.
Then start your reply with the trace line: `Protocol fix · read: markup, logs-evidence, change-docs`.

Debug path: log line → code block → cause. Never the other way round.

Why: without anchors the agent thrashes across files. With logs bound to blocks it reaches the cause in one or two hops.

## Steps

1. **Fix base first.** Search the symptom in `lycoris/project/fixes.xml` (grep by words of the error and by module ID). If this failure happened before, read the entry and start from its solution.
   Why: otherwise the agent re-solves what is solved, sometimes worse than last time.
2. **Reproduce.** Run the scenario through the CLI or a test and get a log slice. No reproduction — no fix.
3. **Build the failure packet** (five fields, `verify.md`). Find the first diverging block by the log line where belief and fact part.
4. **Reach the block.** Open it by `[M-…][function][BLOCK_…]`. Look at neighbours through contracts and grep slices. Check database state and configs if the block depends on them. If the failure smells of environment or deployment, run the environment check from `service_scripts/` first, or add one.
5. **Classify the cause:**

   | Cause | Action |
   |---|---|
   | Error inside the block | Minimal edit of the whole block between anchors |
   | Contract wrong or stale | Edit contract and code together |
   | Requirement wrong | Stop: `CR-NNN` via `lycoris req` |
   | Architectural (wrong module boundaries, a link missing from the graph) | Stop and hand to the operator with the failure packet. Do not patch |
   | Cause in someone else's module | Failure packet to the module owner; do not bend your code around it |

6. **Target test.** After the edit write a test reproducing exactly this bug. It must fail on the old code and pass on the new.
7. **Verify** per `verify.md`: log slice, evidence of affected requirements.
8. **Update documentation** in the same commit (`change-docs.md`): module `CHANGE_SUMMARY`; the symptom into module `KEYWORDS`; a `FIX-NNN` entry in `fixes.xml` with symptoms, module and block, cause, solution, target test.
9. Commit: `FIX-NNN: <what was fixed> ([M-…][BLOCK_…])`. Branch `lycoris/fix-FIX-NNN` unless the fix is inside your own running phase.

## When stuck

- At most three attempts per failure.
- After the second failed attempt call a **consultant**: a subagent on the strongest available model (`context.xml` → `Models` → `Consultant`), given the failure packet, the block code and what was tried. Its fresh context can unfreeze you from a wrong hypothesis that your own context keeps returning to. If the harness has no subagents, build `lycoris pack task` for a strong model in a clean chat.
- A consultant call runs without cache and costs 10–50× a normal step. One call per failure, not a habit.
- After the third failed attempt stop: failure packet to the operator with everything that was tried.

Why a consultant before the operator: black-box and environment failures are where a worker freezes on a wrong hypothesis; a second model with an empty context often breaks the loop.

## Limits

- One change — one failure. Include necessary edits to affected dependencies and verify their behaviour per `change-docs.md`; no unrelated improvements "while at it".
- A small fix on the operator's explicit request (typo, constant) may skip the failure packet, but steps 7–8 are still mandatory.

## Refactor without regret

If the failures come from an architecture error inside a module, the module is rewritten from an updated contract, not patched. With the requirements registry, markup and logs the risk of breaking the application is low. The operator decides; the rewrite is planned as a new phase.

**Next protocol:** `lycoris/protocols/verify.md`, then back to the interrupted work.
