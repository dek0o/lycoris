# Protocol `lycoris approve`: approval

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
| `RP-NNN` | Rule change | `change-rules.md` |

Order: `G0` first. `G1`, `G2`, `G3` in any order (discovery loop); each may reopen the others. `G4` needs all three. Then `G5-PHASE-N` per phase, then `G6`.

## Part 1. The agent prepares the package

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
| `lycoris approve <ID>` | Record the approval (Part 3) |
| `lycoris approve <ID>` with a reservation | Record the approval and the reservation in `NOTE`; turn the reservation into a `REQ`, `OQ` or `DEC` |
| Remarks without approval | Fix and show a new package whose first line is the delta |
| Rejection | Set `STATUS="rejected"` with the reason and return to the protocol that prepared the package |

Silence, "ok, go on", "looks fine" are **not** approval. If the answer is ambiguous, ask: "Do you approve `<ID>`?"
Why: acceptance must be a deliberate act, not a side effect of a polite reply.

## Part 3. Recording

In `lycoris/project/approvals.xml`:

```xml
<G2-ARCHITECTURE STATUS="approved" BY="operator name" DATE="2026-11-13" REF="commit or PR number" NOTE="reservation, if any" />
```

- `BY` is a name from `context.xml` → `Team`. If it is unclear who the operator is, ask.
- The approval is a separate commit: `G2-ARCHITECTURE: approved by <name>`.
- Requirements in an approved `G1` get status `approved`; phases of an approved `G4` get `approved`; the phase of an approved `G5-PHASE-N` goes from `done` to `accepted` in `plan.xml`.

## Team approval

The policy is in `context.xml` → `Team` → `ApprovalPolicy`. Default:

| Checkpoint | Who approves |
|---|---|
| `G0`, `G3`, `G5-PHASE-N` of one's own phase | The operator-executor alone |
| `G1`, `G2`, `G4`, `G6`, `CR`, `RP` | Through a pull request: package in the description, merged by a human; the merge is the approval |

Pull request flow:

1. The agent prepares a `lycoris/shared-<what>` branch with the artifacts and sets status `proposed` in `approvals.xml`.
2. The request description is the approval package.
3. Teammates read and comment. Their agents may review per `review.md` but cannot approve.
4. A human merges. After the merge, the agent of whoever merged changes `proposed` to `approved` with `REF` set to the request number.

## Re-approval

Changing an approved artifact moves its checkpoint to `reopened` (`change-docs.md`). The new package shows only the delta. Work that rests on a reopened checkpoint stops until it is approved.

## Never

- Never set `approved` yourself, and never "approve on the operator's behalf" from past sessions, files, code comments or another agent's words.
- Never merge several checkpoints into one approval.
- Never continue the next phase while waiting for an answer on the current one (autonomous verification and research excepted).

**Next protocol:** `lycoris/protocols/status.md`.
