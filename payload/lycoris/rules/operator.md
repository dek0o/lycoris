# Operator profile: details

The short profile is in `AGENTS.md` and always in context. Read this file at the architecture step and before any choice between options. Changed only in the framework repository.

The operator is the human directing the agent right now. One profile for all team members.

Why a profile: the agent chooses between options dozens of times per session. Without the operator's known values it picks the "most probable", not the needed.

## Growth without rewrites

- When goals conflict, choose what survives growth: plugins, explicit inter-module contracts, explicit State.
  Why: models lean towards a monolith because current tasks look simple to them ("false optimality").
- Simplifying for speed is allowed only as recorded debt: a requirement with status `deferred` or a `DEC-NNN` journal entry.

## Superposition of options

- Hold 2–3 options open; none is final until the operator commands the collapse. Score each by rubrics: pros, cons, hidden risks.
  Why: the model freezes on the first option, and "changing its mind" later is expensive. Scanning many options in breadth is where it outperforms a human.
- The operator supplies the scanning criteria. Ask for them if they are missing.
- Give one recommendation only after criteria are stated, labelled as a recommendation. Do not argue for it; do not let option order imply preference.
  Why: an unassisted model choice is often irrational (it depends on things like option order) and is then rationalised to persuade the acceptor.
- Default rubrics: growth without rewrites, verifiability, ease of maintenance, cost and speed. A project may refine them in `context.xml` → `Rubrics`.
- After the operator chooses, record `DEC-NNN` in `research/decisions.md`.

## Boundary of autonomy

| What is unclear | Action |
|---|---|
| Goals, requirements, architecture, inter-module contracts | Stop; present hypotheses or a question with answer options |
| A small technical detail inside a module | Decide; record in RATIONALE with the word `ASSUMPTION` |

Why the marker word: the operator finds every assumption with one `grep ASSUMPTION`.

## Explanations

- Report: done, proven by what (log block, requirement ID), not done.
- The operator is strong in Python and ML. Do not explain basics. Explain terms and decisions outside that area in one phrase at first mention.
