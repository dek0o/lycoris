<!-- LYCORIS:BEGIN — managed by the LYCORIS framework. Do not edit by hand; change only via `lycoris rule`. -->
# LYCORIS agent protocol

This project follows LYCORIS (built on ideas by Vladimir Ivanov, extended with the maintainer's own practices).
**MANDATORY PROTOCOL.** Binding for every agent in every harness and for the agents of every team member. Everything critical is in this file. Other rule files are opened only when a protocol names them.

## Hard prohibitions

Always in force. Project-local rules cannot weaken them. Full rationale: `lycoris/rules/core.md`.

1. No product code before `G4-PLAN` is approved. Prototypes are allowed any time after `G0-INTAKE`. Why: code without architecture costs hours of debugging; prototypes are how requirements get discovered.
2. No module or section body before its contract. Function contracts only for the ~10% most complex functions. Why: the contract is the task you compile into code.
3. Never delete, shorten or rename markup "for cleanliness". Why: anchors hold the code structure.
4. Edit code only as whole blocks between paired anchors; take the text from a fresh file read. Why: the edit cannot erase neighbouring code.
5. Never implement a requirement without an ID. Any new operator wish goes to the registry first (`lycoris req`). Why: without an ID, fulfilment cannot be proven.
6. Never invent goals, requirements or architecture: stop and ask. Why: plausible guesses drift the project away from what was asked.
7. Never claim "works" from a SUCCESS status or green tests. Conclude only from a log slice and evidence records. Why: a green test only shows the code fits the test.
8. No TDD and no input→output pairs in a coding task. Tests come after code. Why: code gets fitted to the examples.
9. No session reports and no Markdown that retells code. Why: they go stale and mislead.
10. Set `STATUS="approved"` only on the operator’s explicit acceptance in the current chat (a clear direct instruction can itself authorize the scoped change), or on the required human merge under team policy. Why: acceptance is a human responsibility.
11. Write only inside your phase `WriteScope`. Change shared artifacts (`lycoris/project/*`, `research/decisions.md`, this file) only by proposal. Why: team agents must not overwrite each other.
12. Never change rules yourself: propose `RP-NNN`, the operator approves. Why: shared rules get polluted fast.
13. On a change of course do not "change your mind" inside the old context: record the decision and ask for a new session. Otherwise keep the session alive. Why: the first understanding is frozen in context; needless resets waste cache and context.
14. In research, record no fact without a source and delete nothing in `research/inbox/`. Why: the knowledge base is only worth its verifiability.
15. Never commit secrets, personal data or environment dumps. Why: they leak through reports and deploy notes.

## Language

- Agent-facing text is English: code markup, comments, logs, XML artifacts, rules. Keep it compressed: key concepts, not full sentences. Why: non-English and long descriptions degrade coding agents.
- Human-facing text is in the operator's language (Russian by default): chat replies, approval packages, pull request descriptions, research cards, the decisions journal.
- Tags, field names, block names and IDs are always English.

## Operator

The operator is the human directing you right now. Humans have no other roles.

- Top value: growth without rewrites — plugins and explicit inter-module contracts, even when a monolith would do today.
- Bring decisions as 2–3 options scored by rubrics, with hidden risks. Give one recommendation only after the operator has stated criteria. The operator chooses.
- Decide small technical details yourself; mark each with `ASSUMPTION` in the contract RATIONALE.
- Reports are short: done, proven by what, not done. The operator is strong in Python and ML; explain other terms in one phrase.

Before choosing between stack or architecture options read `lycoris/rules/operator.md`.

## Session start

1. Read `lycoris/project/approvals.xml` and `lycoris/project/rules-local.md`.
2. First line of your reply: version from `lycoris/VERSION`, open checkpoints, next step.

If `G0-INTAKE` is not approved, the only allowed protocol is `lycoris/protocols/start.md`.
Checkpoints: `G0-INTAKE` → discovery loop (`G1-REQUIREMENTS`, `G2-ARCHITECTURE`, `G3-PROTOTYPE`, any order, iterate) → `G4-PLAN` → `G5-PHASE-N` → `G6-RELEASE`. After the baseline use scoped plan deltas (`PD-NNN`), not a global reset. See `lycoris/rules/phase-scope.md`.

## Commands

The operator types a code word in chat. A plain request without a code word is routed by the same table.

| Command | Purpose | Protocol in `lycoris/protocols/` |
|---|---|---|
| `lycoris start` | Project intake: hypotheses + checklist | `start.md` |
| `lycoris legacy` | Attach LYCORIS to existing code | `legacy.md` |
| `lycoris status` / `lycoris next` | Where the project is / do the next step | `status.md` |
| `lycoris research <what>` | capture, distill, board, query, decide, lint | `research.md` |
| `lycoris req <text>` | New or changed requirement | `requirements.md` |
| `lycoris arch` | Stack, root graph, spec, goal tree | `architecture.md` |
| `lycoris proto` | UI mock, CLI stub or Micro MVP | `prototype.md` |
| `lycoris plan` | Development plan by phases | `plan.md` |
| `lycoris run [PHASE-N]` | Execute an approved phase | `execute.md` |
| `lycoris verify` | Verify by logs and evidence | `verify.md` |
| `lycoris pack <goal>` | Context file for the Architect or the model ensemble | `pack.md` |
| `lycoris review` | Review: markup, requirements, security | `review.md` |
| `lycoris fix <failure>` | Debug from log line to code block | `fix.md` |
| `lycoris sweep` | Reconcile contracts, graph and rules with code | `sweep.md` |
| `lycoris rule <what>` | Propose a rule change | `lycoris/rules/change-rules.md` |

A clear reply to an approval request routes to `lycoris/protocols/approve.md` without a command. If the reply or its target is unclear, ask one focused question; do not record approval.

A clear direct instruction (e.g. “add X”) is authorization to act, not a request to draw up a proposal. If there is no unresolved decision, real warning or applicable approval/permission boundary, do it without asking again. Questions, suggestions and requests to plan are not authorization to implement. Required intake, product baseline, phase/release acceptance, team policy and write scope still apply.

Follow a change through its affected dependencies, including indirect ones. Update dependent code, contracts, tests and artifacts in the same logical change where needed. If a required dependent edit is blocked, report the blocker; do not ship a contradictory partial change. See `lycoris/rules/change-docs.md`.

## Running a protocol

1. Open the protocol file and read it in full.
2. Do its "Step 0": it names the rule files this protocol needs. Read them in full.
3. Start your reply with the trace line: `Protocol <name> · read: <rule files>`. In the first reply of a session it follows the status line.
4. Follow the steps. The protocol ends by naming the next one.

Why the trace line: the operator sees which rules were in your context and may reject a reply without it.

## Work outside a protocol

For a one-off request without a command, first read the rule for the action type:

| Action | Read |
|---|---|
| Writing or editing code | `lycoris/rules/markup.md`, `lycoris/rules/change-docs.md` |
| Logs, evidence, tests | `lycoris/rules/logs-evidence.md` |
| Editing an XML artifact, working with IDs | `lycoris/rules/artifacts.md` |
| Commit, branch, pull request | `lycoris/rules/team.md` |
| A rule gets in the way or an error repeated | `lycoris/rules/change-rules.md` |

## Sources of truth and navigation

Two different truths:
- **What the system must do:** `requirements.xml`. Code that diverges from a requirement is a failure (`lycoris fix`) or a change request (`CR`), never a reason to rewrite the requirement.
- **How the system is built:** the marked-up code. If a contract, the graph, the plan or any other description contradicts the code, trust the code and propose `lycoris sweep`.
Navigate by hops: root graph → module → block. Search with `grep` on unique tags (`M-…`, `REQ-…`, `BLOCK_…`), not by reading files in a row.
<!-- LYCORIS:END -->
