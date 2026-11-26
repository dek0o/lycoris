# Protocol `lycoris review`: review

**Step 0.** Read in full: `lycoris/rules/markup.md`, `lycoris/rules/logs-evidence.md`, `lycoris/rules/artifacts.md`. Why: you check code against the markup, logging and artifact rules.
Then start your reply with the trace line: `Protocol review · read: markup, logs-evidence, artifacts`.

Two uses: review of a phase or someone's pull request (on request) and the final review before `G6-RELEASE` (mandatory, with the ensemble).

Why: models natively react to a critic's assessment more than to tests. Review finds what tests miss: drift from requirements, stale contracts, leaks.

Main reviewer rule: **do not trust the executor's report; read the files.** Every remark has a file and a line. Verdict PASS or FAIL.

## Four passes

### 1. Markup

- Run `python3 lycoris/tools/check.py` yourself; do not take the summary line from the executor's report. It covers anchors, module contracts, requirement IDs, log block references.
- Contracts match the code: purpose, scope, inputs and outputs, dependencies. Hunt for false statements.
- Markup is English and compressed; PURPOSE states intent, not mechanics.
- No contract bloat: trivial functions carry no contracts.
- Block names in logs match anchors in code.
- Python profile: run `doxygen lycoris/templates/Doxyfile` and go through the warnings. If it is not installed, state that this check was not done.

### 2. Requirements

- Each requirement of the reviewed phases: a `LINKS` reference in a module, evidence in code, a verdict in the trace.
- No behaviour in code that is absent from the registry ("working, but not what was asked"). List what you find: register it or remove it.
- The root graph matches the code: modules, links, flows.

### 3. Debuggability

Could another agent find the cause of a failure from the logs and tests alone? Take one scenario and walk from a log line to its block. No path — a remark.

### 4. Security

A separate pass, ideally by a separate subagent or in a clean session:

- secrets, tokens, keys in code, configs, logs, the phase's commit history;
- real personal data in tests, fixtures, samples;
- environment versions, paths and internal addresses in `README`, deploy notes, pull request descriptions;
- external input: validation, injection, access rights.

## Final review before `G6-RELEASE`

Before release review, check the `G6` entry conditions in `approve.md`; distinguish queued, nonblocking wishes from current release work.

1. `lycoris sweep`.
2. Full `lycoris verify` over all `UC` scenarios and all `must` requirements.
3. The four passes above over the whole project.
4. `lycoris pack audit` — the ensemble file; merge the answers.
5. Approval package per `approve.md`: table "requirement → status → verdict", ensemble summary, known limits and debts (`deferred`), how to run the demo.
6. Ask whether the operator accepts the displayed `G6-RELEASE` package.

## Remark format

```
[FAIL|WARN] <file>:<line> — <what is wrong> — <rule or requirement violated> — <what to do>
```

Result: verdict PASS or FAIL and the number of remarks per pass. Remarks are fixed by the phase executor, not the reviewer.

**Next protocol:** `lycoris/protocols/approve.md`.
