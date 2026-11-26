# Rules for updating project documentation

Project documentation = markup in code + XML artifacts. It is updated **in the same change** as its cause, never "later".
Why: the model trusts what is written in code. It takes a stale contract for truth and edits wrongly; documentation that lags the code makes agents degrade.

## Trigger table

| Event | Update in the same commit |
|---|---|
| Module code changed | Module contract (if purpose, scope or dependencies changed), module map, `CHANGE_SUMMARY`; contracts of touched sections and functions |
| Block or section renamed or split | Paired anchors, references to it in log lines and tests |
| Module or link added, removed, renamed | `graph.xml`. A phase executor writes this as a delta (`team.md`) |
| Operator voiced a new wish or refinement | `requirements.xml`: new `REQ` or `CR` — **before** code |
| A prototype or research revealed something | `requirements.xml` (`REQ`, `OQ`) and, if it was a choice, `research/decisions.md` |
| Requirement implemented | Status `implemented`, module link; in code — `REQ-NNN` in `LINKS` and an evidence record |
| Evidence for a requirement passed in `verify` | Status `verified` |
| Operator chose an option (stack, approach, dropping an idea) | `research/decisions.md`: new `DEC-NNN` |
| Stack or frame changed | `context.xml` + `DEC-NNN` |
| Phase started or finished | Phase status in `plan.xml`: `in_progress`, then `done` |
| Operator approved a checkpoint | `approvals.xml` (after explicit approval or required human merge); on `G5-PHASE-N` also the phase status `accepted` in `plan.xml` |
| Bug found and fixed | Target test, `FIX-NNN` in `fixes.xml`, the symptom into module `KEYWORDS` |
| Source added to research | Frontmatter of the file in `research/inbox/`, a card, new tags into `research/topics.md` |
| Rule proposal approved | `rules-local.md` and `rules-changelog.md` |
| Open question `OQ` closed | Status `closed` and the answer in the registry; consequences into `REQ` or `DEC` |

## Propagate changes to dependencies

1. From each changed ID, symbol, contract or path, trace upstream sources that must change and downstream users of changed behaviour. Follow references through direct and indirect dependencies until the remaining edges are unchanged or compatible. Search by ID/name and use the existing graph, contracts and plan; do not reread or rewrite unrelated areas.
2. Update only the impacted pieces together: callers and providers, schemas/config/defaults, contracts and shared artifacts, examples, tests and log/evidence expectations, as applicable. If a plan prerequisite or required verification changes, update the dependent phase references through `phase-scope.md`; preserve historical acceptance and use a new phase for rework.
3. Check links, assumptions and invariants across the affected boundary, not just the file initially requested. Run focused verification for both the changed behaviour and affected consumers. If a required edit is outside write scope or needs a choice, name the blocker and coordinate a scoped delta. Do not hand over a known inconsistent partial change; a staged rollout is allowed only if each intermediate state is compatible and verified.

Why: a correct local edit can still break consumers or leave conflicting instructions.

## Changing what is already approved

An approved artifact is never edited silently.

1. A change to an `approved`, `implemented` or `verified` requirement is a `CR-NNN`: what changes, why, affected modules and phases. Prepare the replacement under a new `REQ` ID.
2. Show only the delta. A clear direct instruction can authorize the exact `CR-NNN`; otherwise ask about the displayed delta only when intent or a real decision is unresolved. After the baseline, route planned work via `lycoris/rules/phase-scope.md`. Log and scope any material change to approved discovery decisions by that rule.
3. After approval (directly or in a plan delta), set the `CR` and its replacement `REQ` to `approved`; set the old requirement to `changed` with a link to the new one. Keep its historical code and evidence links; reverify affected behaviour in the new work. Never reuse an ID.

Why: without a change record nobody can explain why the code differs from what was approved.

## Do not create

- Markdown descriptions of architecture, modules, APIs. Their place is the root graph and contracts.
- Session reports and summaries, "done today", "notes for the next session".
- To-do lists outside `plan.xml`.

Context between sessions and between team agents is carried by marked-up code, the root graph, the plan, the requirements registry and the decisions journal. Nothing else.

A `README.md` for humans is allowed: what the project is and how to run it. It does not retell the code structure.

## Contract sweep

`lycoris sweep` reconciles markup and artifacts with code (`lycoris/protocols/sweep.md`). Mandatory: before `G6-RELEASE`, after a large refactoring, at least once every three phases.
Why: descriptions drift even when the trigger table is followed. In an A/B test, five false statements planted in contracts measurably lowered agent accuracy.

## Diagrams

Mermaid diagrams (C4, sequence, state, ER) give the human a view from above. They are **generated** from `graph.xml` at approval time and shown in chat or in a pull request description. They are not stored in the repository and are not a source of truth.
Why: reading thousands of spec lines is pointless for a human, and a stored diagram goes stale like any document.
