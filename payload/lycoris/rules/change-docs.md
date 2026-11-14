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
| Operator approved a checkpoint | `approvals.xml` (only on `lycoris approve`); on `G5-PHASE-N` also the phase status `accepted` in `plan.xml` |
| Bug found and fixed | Target test, `FIX-NNN` in `fixes.xml`, the symptom into module `KEYWORDS` |
| Source added to research | Frontmatter of the file in `research/inbox/`, a card, new tags into `research/topics.md` |
| Rule proposal approved | `rules-local.md` and `rules-changelog.md` |
| Open question `OQ` closed | Status `closed` and the answer in the registry; consequences into `REQ` or `DEC` |

## Changing what is already approved

An approved artifact is never edited silently.

1. A change to a requirement with status `approved` or higher is a `CR-NNN` in the registry: what changes, why, which modules are affected.
2. Show the operator only the delta and ask for `lycoris approve CR-NNN`.
3. After approval the old requirement gets status `changed` with a link to the new one. The ID is not reused.
4. If the change touches architecture, the prototype or the plan, that checkpoint gets status `reopened` and is re-approved (again by delta).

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
