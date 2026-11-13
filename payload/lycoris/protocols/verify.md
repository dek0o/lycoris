# Protocol `lycoris verify`: verification

**Step 0.** Read in full: `lycoris/rules/logs-evidence.md`. Why: the verdict is made by the format of logs and evidence.
Then start your reply with the trace line: `Protocol verify · read: logs-evidence`.

Verification runs on logs and evidence. This is the autonomous part of the work: testing and diagnostics may run long without stops.

## Tester role

A fast, cheap model can do this (`context.xml` → `Models` → `Worker`).
The tester works from logs, not from the graph: it jumps from a log line straight to the code block, then checks the database and configs. Its output for the coder is a report that already names target files and blocks.

## Steps

1. **Run the code.** The phase `Verification` scenarios (or all `UC` scenarios for `G6`) through the CLI, as an agent test: act as a tester exploring the system, not as the coder confirming their own work. With a UI — a Playwright pass or headless handler-chain tests. Then unit tests.
2. **Collect a log slice** per scenario. Ignore the final status: read the lines.
3. **Compare belief and fact** in every line of the slice. A mismatch is a finding even when the test is green.
4. **Check evidence.** For each phase requirement find its record in the trace:

   | In the trace | Verdict |
   |---|---|
   | Record present, `signal=ok` | Requirement confirmed in this run → status `verified` |
   | Record present, `signal=fail` | Failure → failure packet |
   | No record | "No data": the evidence is not written or the scenario never reached the block. This is not "ok" |

5. **Check by meaning.** For LLM answers and complex logic judge the log slice as a critic by the requirement's rubrics, or with a semantic validator, not by exact comparison.
6. **Check the slice for security:** no secrets, tokens or personal data in logs.
7. **Write failures as packets** and fix per `fix.md`. Counter: at most three attempts per failure, then escalate.

## Failure packet

Five fields:

```
Scenario: <UC-NNN or command>
Expected: <what should have happened, with a REQ reference>
Observed: <what happened, the log line>
First diverging block: [M-…][function][BLOCK_…]
Next step: <what to check or change>
```

## Result

A table for the phase report: requirement → verdict → log line; scenario → passed or not. Verification passes when every `must` requirement of the phase has verdict `ok`, no failure packet is open and the markup self-check is clean.

If a requirement cannot be verified by evidence (for example "the UI is clear"), say so: "verified manually by the operator", and how.

## Do not

- Do not change a test to make it pass. Code changes; if the requirement is wrong, open a `CR`.
- Do not remove evidence that reports `fail`.
- Do not put values from control data into the code.
- Do not stop at SUCCESS: the slice and the evidence check are still mandatory.

**Next protocol:** on failures — `lycoris/protocols/fix.md`; on success — back to `execute.md`, "Finishing the phase".
