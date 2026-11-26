# Protocol `lycoris start`: project intake

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/operator.md`. Why: confirmed answers go straight into XML artifacts with IDs, and hypotheses are held open by the operator-profile rules.
Then start your reply with the trace line: `Protocol start · read: artifacts, operator`.

**MANDATORY.** Until `G0-INTAKE` is approved this is the only allowed protocol (plus `lycoris research capture` for materials the operator brings).

Why this shape: a classic customer interview is where a model is weak. It is strong at scanning hypotheses in breadth once a human supplies the scanning vector. So the operator tells the story, the agent lays out hypotheses in superposition, the operator injects criteria and corrects, then commands the collapse. The checklist guarantees nothing essential is left unknown.

## Input

- `lycoris/templates/questionnaire.md` — the checklist of what must be known when intake closes.
- Everything the operator already said in chat and the files they pointed to.

If product code already exists in the repository, stop and propose `lycoris legacy`.

## Steps

1. **Listen first.** Ask the operator to describe the project freely and name the materials (notes, correspondence, competition rules). Put materials into `research/inbox/` (capture, `research.md`).
2. **Map the story onto checklist blocks A–I.** For every item mark: stated, inferable, unknown.
3. **Scan hypotheses block by block.** For each item that is not stated, lay out 2–3 hypotheses of what the project could be here, each with its consequence. Say explicitly that none is final until the collapse. No recommendation and no persuasion at this stage; do not let option order imply preference. One block per message, at most four items.
4. **Take the operator's criteria.** The operator picks, merges, corrects or adds criteria. Use those criteria as the scanning vector for the following blocks. If the operator gives no criteria, ask for them.
5. **Ask directly only what cannot be hypothesised:** deadline, team, harnesses, models, access, hard constraints.
6. **Make vague answers verifiable.** "Fast", "convenient", "as usual" become a number, an example or a criterion. Name any contradiction between answers and ask the operator to choose.
7. **Record only what is confirmed.** After each block write confirmed items into the target artifacts (the "Target" column of the checklist): `lycoris/project/context.xml`; raw requirements as `REQ-NNN` with status `draft` and `SOURCE="intake:<block>"`; scenarios as `UC-NNN`. Keep the operator's wording in `<Quote>` when the exact words matter. Unconfirmed hypotheses are not written as facts.
8. **"I don't know" is an answer.** Create `OQ-NNN` and state which checkpoint it blocks. Never substitute your own answer.
9. **Mandatory items.** Intake cannot close while items marked with an asterisk in the checklist are empty. The rest may go to `OQ`.
10. **Collapse.** Show the summary in chat, in the operator's language: project in one phrase, root goal and non-goals; number of requirements and use cases; open questions and what they block; remaining contradictions; hypotheses that stayed open. Ask whether the operator accepts the displayed `G0-INTAKE` summary. Their explicit decision closes intake.
11. **Propose the first move of the discovery loop:** a prototype, a research topic or the requirements registry — whichever removes the most uncertainty.

## Do not

- Do not run a question-by-question interrogation when a hypothesis can be offered instead.
- Do not propose architecture or stack here. A stack the operator names is recorded as a frame, unjudged.
- Do not rewrite answers "in your own words" with loss of meaning.
- Do not close intake with a single "understood".

## Output

`context.xml` filled, draft `requirements.xml`, materials in `research/inbox/`, `G0-INTAKE` approved.

**Next protocol:** the discovery loop — `lycoris/protocols/prototype.md`, `lycoris/protocols/research.md` or `lycoris/protocols/requirements.md`.
