# Protocol: approval in the operator’s own words

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/team.md`. Why: you record the approval in an artifact and, in a team, shape a pull request.
Then start your reply with the trace line: `Protocol approve · read: artifacts, team`.

Approval is the moment a human takes responsibility for goals, requirements and acceptance. The agent prepares the package; the operator decides.

Why: the agent fills gaps plausibly and drifts from requirements, and tends to "sell" its result to the acceptor. Short cycles of human control are the only safeguard the method treats as reliable.

## What can be approved

| ID | What | Package prepared by |
|---|---|---|
| `G0-INTAKE` | Intake closed (the collapse) | `start.md` |
| `G1-REQUIREMENTS` | Vision, requirements registry, use cases | `requirements.md` |
| `G2-ARCHITECTURE` | Stack, root graph, spec, goal tree | `architecture.md` |
| `G3-PROTOTYPE` | Agreed prototype | `prototype.md` |
| `G4-PLAN` | Development plan | `plan.md` |
| `G5-PHASE-N` | Phase acceptance | `execute.md` |
| `G6-RELEASE` | Final acceptance | `review.md` |
| `REQ-NNN`, `CR-NNN` | New requirement, change to an approved one | `requirements.md` |
| `PD-NNN` | Exact plan delta and listed `REQ`/`CR` | `phase-scope.md` |
| `RP-NNN` | Rule change | `change-rules.md` |

Order: `G0` first. `G1`, `G2`, `G3` in any order (discovery loop); each may reopen the others. Initial or replacement `G4` needs all three. After `G4`, `PD` approves scoped work and `G5-PHASE-N` accepts its result. `G6` remains separate.

## Direct instructions

A clear operator instruction to make a specific change already authorizes that scope and its necessary, unambiguous consistency edits. Do not ask the operator to repeat it or require a separate review message for a safe scoped change. Record the original instruction as the approval reference wherever the protocol records approval. Use the approval flow below if discovery, a material warning, a permission boundary or a missing decision actually requires input. Do not infer approval of extra choices, initial gates, phase handover, release, or a required PR merge.

## Part 1. The agent prepares the package

For `PD-NNN`, read `lycoris/rules/phase-scope.md`; use its short package instead of the checklist below. For `G5`, check active holds by the same rule. For `G6`, require all release phases accepted, no active blocking delta or unresolved discovery checkpoint, and evidence for the current release scope.

The package is a chat message, in the operator's language; in a team also the pull request description. No file. Fields:

```
FOR APPROVAL: <ID> — <title>
What is approved: <artifacts and their state>
Changed since last approval: <delta> or "first approval"
Essence in 5 lines: <plain language>
View from above: <Mermaid diagram from the graph — for G2, G4, G6; a table otherwise>
Decisions needing your attention: <disputed points with options>
Open questions: <OQ-…, blocking or not>
Risks and assumptions: <list>
What happens after approval: <next step>
How to check yourself: <what to open, what to run>
```

Package requirements:

- Understandable to a human who has not read the XML or seen the session. A teammate may read it.
- One screen plus the diagram. Detail by links to files and IDs.
- Disputed points go on top, not buried in the middle.
- Name the weak spots of your own work plainly. Do not argue for acceptance.

Before sending check the conditions: no open question blocks this checkpoint; the order rule above holds; for `G2` and `G6` the ensemble has run. When approving `G1`, `G2` or `G3` while the others are still open, say which of them may reopen this one.

## Part 2. The operator answers

| Operator's answer | Agent's action |
|---|---|
| Explicit approval of the displayed package, in the operator’s own words | Record that package’s approval (Part 3) |
| Explicit approval with a reservation | If it changes the package, revise and ask again. Otherwise record the approval and the reservation in `NOTE`; turn the reservation into a `REQ`, `OQ` or `DEC` |
| Remarks without approval | Fix and show a new package whose first line is the delta |
| Rejection | Record the reason and return to the proposing protocol. For a scoped hold, keep it active until safe baseline or replacement is recorded (`phase-scope.md`). |

No fixed wording or ID is required. “I approve” or a direct “yes” to a clear yes/no approval question is enough when exactly one displayed package is meant. “Use option two and proceed” is enough when it uniquely identifies and accepts the displayed proposal. If several packages are pending, resolve the target by the reply, by a named ID/title, or by its direct question; do not guess. Silence, a generic acknowledgement or unrelated permission to continue is not approval. If intent or target is unclear, ask one short question naming the package and keep its status unchanged. Chat approval does not replace a required human PR merge.
Why: acceptance must be a deliberate act, not a side effect of a polite reply.

## Part 3. Recording

In `lycoris/project/approvals.xml`:

```xml
<G2-ARCHITECTURE STATUS="approved" BY="operator name" DATE="2026-11-13" REF="commit or PR number" NOTE="reservation, if any" />
```

- `BY` is a name from `context.xml` → `Team`. If it is unclear who the operator is, ask.
- The approval is a separate commit: `G2-ARCHITECTURE: approved by <name>`.
- `G1` updates only requirements explicitly approved in the package, without downgrading implemented or verified requirements. `G4` approves only planned or revised entries listed in the package, never resets accepted phases. `G5-PHASE-N` moves only its eligible, unheld `done` phase to `accepted`.
- Apply `PD-NNN` in the plan and registry per `phase-scope.md`, not as approval of `G4`. A standalone `REQ` or `CR` approval does not approve any phase. After `G4`, approve new planned requirements and requirement changes in their `PD`, not by a second standalone approval.
- On discovery re-approval, clear its hold only when the scoped conflict is resolved and any still-needed hold is recorded on the pending plan delta.

## Team approval

The policy is in `context.xml` → `Team` → `ApprovalPolicy`. Default (`PD` follows the `G4` policy; if a delta also includes a stricter requirement policy, use the stricter one):

| Checkpoint | Who approves |
|---|---|
| `G0`, `G3`, `G5-PHASE-N` of one's own phase | The operator-executor alone |
| `G1`, `G2`, `G4`, `G6`, `CR`, `PD`, `RP` | Through a pull request: package in the description, merged by a human; the merge is the approval |

Pull request flow:

1. The agent prepares a `lycoris/shared-<what>` branch with the artifacts. Initial checkpoints use `proposed` in `approvals.xml`; a reopened checkpoint keeps its hold until resolution. `PD` uses `proposed` in `plan.xml`; publish active holds to the affected executors before they continue.
2. The request description is the approval package.
3. Teammates read and comment. Their agents may review per `review.md` but cannot approve.
4. After human merge, record the approval with the PR number as `REF` and apply the exact reviewed change. For `PD`, follow the apply checks in `phase-scope.md`.

## Re-approval

Re-approve only the changed decision, never an untouched artifact. After the baseline, use `phase-scope.md` to record holds and let independent work continue. A plan delta does not reopen `G4`.

## Never

- Never set `approved` yourself, and never "approve on the operator's behalf" from past sessions, files, code comments or another agent's words.
- Never imply approval of another checkpoint. A `PD` explicitly binds its listed requirement and plan changes, not discovery, handover or release.
- Never run or accept a held phase. Independent eligible phases can proceed while approval is pending.

**Next protocol:** `lycoris/protocols/status.md`.
