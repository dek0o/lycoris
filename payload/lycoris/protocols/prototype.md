# Protocol `lycoris proto`: prototype

**Step 0.** Read in full: `lycoris/rules/markup.md`, `lycoris/rules/logs-evidence.md`, `lycoris/rules/team.md`. Why: a prototype is marked up and logged like product code and lives in its own branch.
Then start your reply with the trace line: `Protocol prototype · read: markup, logs-evidence, team`.

Entry: `G0-INTAKE` approved. Nothing else is required: prototypes are part of the discovery loop and may come before requirements and architecture are approved.

Why: prototypes matter more than paperwork. A large model plausibly fills holes in requirements and the drift is invisible in text. A prototype shows how the model understood the task before the "code factory" starts, and AI makes prototyping cheap. Agreed prototypes are the project decisions.

## Two uses

| Use | When | Outcome |
|---|---|---|
| Exploratory | Any time after `G0`: to discover requirements, test a hypothesis, compare stack options | Findings go to the registry and the decisions journal. The prototype itself may be thrown away |
| Agreed | When requirements and architecture have settled | Approved as `G3-PROTOTYPE`; becomes the specification for the backend |

## Kinds

**1. UI prototype with mocks.** A strong model builds the interface with stubs mirroring the future OpenAPI. Next to each stub the code states, in markup, what the UI expects from the backend: call, response, possible errors. The UI is semantic: tags, labels, states, `elem_id`. It walks every `UC-NNN` marked `DEMO="yes"` and the main `must` scenarios.

**2. CLI prototype with stubs.** For projects without a UI (services, pipelines, libraries). A CLI skeleton with scenario commands, stubs with plausible answers and log lines in the target format. The operator walks the scenarios by hand.

**3. Technology prototype (Micro MVP).** When a framework changes versions often and the model mixes their APIs, or the architecture rests on an untested hypothesis (a yellow board node). Take a working code example of the right version from an official source (`lycoris research capture`), cut it down to one end-to-end path for this project, run it and show the log.
Why: from then on the model copies correct syntax from a working example in the repository, not from memory.

**4. Backend logic.** Show complex internal logic visually: Mermaid state and sequence diagrams generated from the graph, in chat or a pull request. The author calls this kind an open question; there is no ready recipe.

## Rules

- A prototype is the only code allowed before `G4-PLAN`. It is never silently promoted to product code: reuse is planned as a phase.
- A prototype is marked up like product code. An exploratory one needs at least module contracts.
- A non-semantic UI (`<div onClick>` without labels) is not accepted: the agent cannot see such elements through the accessibility tree.
- Everything a prototype reveals goes to the registry: new requirements via `lycoris req`, changes to approved ones as `CR-NNN`, choices as `DEC-NNN`. If it exposes an error in an approved architectural decision, reopen `G2` by delta; after `G4`, record its hold scope per `lycoris/rules/phase-scope.md`.
- A prototype lives in a `lycoris/proto-…` branch and reaches the main branch through a pull request.

## Approval package (agreed prototype)

Per `approve.md`: how to run it, which scenarios to walk, what is stubbed, mismatches with requirements you noticed yourself. Ask whether the operator accepts the displayed `G3-PROTOTYPE` package.

**Next protocol:** `lycoris/protocols/requirements.md` or `lycoris/protocols/architecture.md` (discovery loop); `lycoris/protocols/plan.md` once `G1`, `G2`, `G3` are all approved.
