# Protocol `lycoris req`: requirements

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/change-docs.md`. Why: you create IDs and change the registry, including what is already approved.
Then start your reply with the trace line: `Protocol requirements · read: artifacts, change-docs`.

Two modes: building the registry (before `G1-REQUIREMENTS`) and working with requirements at any later moment.

Why a registry: a spec is a lossy summary of requirements and has no special status in the model's context. Primary requirements encoded as anchors (IDs) and threaded through code and logs matter more than the spec. The customer does not understand a spec but understands their own notes — and the model works well from a registry of those notes.

## Mode 1. Building the registry (discovery loop, before `G1`)

1. **Collect from every source:** intake answers, files in `research/inbox/`, green findings and risks from boards, findings from prototypes, correspondence and notes, the chat itself.
2. **One entity per requirement** `REQ-NNN` in `lycoris/project/requirements.xml`: `Text` (compressed English), `Quote` (operator's original words when they matter), `Why` with a `GOAL-…` link, `SOURCE` (`intake:D1`, `research:<card>`, `proto:<name>`, `chat:<date>`), `PRIORITY` (`must`, `should`, `could`).
3. **Split what is glued.** "Fast and accurate search" is two requirements.
4. **Find contradictions and gaps.** Show a contradiction to the operator and ask to choose. A gap becomes `OQ-NNN`.
5. **Describe use cases** `UC-NNN`: actor, goal, flow, requirements involved. Include internal system scenarios (background jobs, reactions to events), not only user actions.
6. **Add invariants** to `must` requirements: verifiable statements `INV-NNN-K` that later become evidence in logs. Phrase them by meaning, without exact values of internal variables.
7. **Refine Vision and the goal tree** in `context.xml`. Every requirement has a goal; every goal has at least one requirement. Show orphans to the operator.
8. **Approval package** (`approve.md`): requirements by priority, use cases, open questions, contradictions and how they were resolved, what prototypes have confirmed so far.
9. Ask for `lycoris approve G1-REQUIREMENTS`. Approved requirements get status `approved`.

`G1` cannot be approved while open questions with `BLOCKS="G1"` exist. `G1` does not have to precede `G2` or `G3`: a prototype may show that requirements must change, which reopens `G1` by delta.

## Mode 2. `lycoris req <text>` at any moment

Any operator wish, remark or refinement that changes system behaviour goes to the registry first.

1. Classify: new requirement, refinement, or change to an approved one.
2. New — create `REQ-NNN` with status `draft` and `SOURCE="chat:<date>"`.
3. Change to an approved one — create `CR-NNN` per `lycoris/rules/change-docs.md`: what changes, why, which modules and phases are affected.
4. Show the operator one line: ID, wording, what is affected. Ask for `lycoris approve <ID>`.
5. Only after approval may the requirement enter the plan and the code.

Why this strict: a wish voiced in chat and implemented at once leaves no trace. A week later nobody can explain why the code does this.

## Do not

- No user stories instead of use cases.
- Do not trim the registry "to the essentials": it holds everything primary.
- Do not delete requirements. An unneeded one gets status `dropped` with a reason.
- Do not invent requirements for the operator. Put your own idea as a hypothesis or a question.
- Do not treat the registry as paperwork to finish before prototyping.

**Next protocol:** `lycoris/protocols/prototype.md` or `lycoris/protocols/architecture.md` (discovery loop).
