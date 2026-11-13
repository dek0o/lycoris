# Intake checklist

Used by `lycoris/protocols/start.md`. This is a coverage checklist, not an interview script: for each item the agent first looks for the answer in the operator's story and materials, then offers hypotheses, and asks directly only what cannot be hypothesised.
Items with an asterisk are mandatory: `G0-INTAKE` cannot close without them.

Target files: `context.xml` and `requirements.xml` in `lycoris/project/`.
Mode column: **H** — offer 2–3 hypotheses in superposition; **Q** — ask directly; **M** — take from materials, confirm.

## Block A. Essence and goal

| Item | Mode | Target |
|---|---|---|
| A1* What is being built, in one phrase | H | `context.xml` → `Annotation` |
| A2* Why: which problem it solves | H | `Vision` → `GOAL-1` |
| A3* How we will know it worked: a measurable sign of success | H | `Vision` → `SuccessCriteria` |
| A4* What is explicitly **not** done | H | `Vision` → `NonGoals` |
| A5* Deadline and milestones | Q | `Constraints` → `Deadline` |
| A6 Kind of project (product, hackathon, coursework, research, portfolio); who judges it and by what criteria | M/Q | `Annotation`, `Constraints` |

## Block B. Users and scenarios

| Item | Mode | Target |
|---|---|---|
| B1* Who uses the result: people, services, agents | H | `Users` |
| B2* Three to five main scenarios: who, does what, gets what | H | `requirements.xml` → `UC-NNN` |
| B3 What the system does on its own: background jobs, schedules, reactions to events | H | `UC-NNN` |
| B4 What must be shown at the demo or defence | Q | `UC-NNN` with `DEMO="yes"` |

Why B3: internal system scenarios are often harder than user actions and get lost in user stories.

## Block C. Domain and materials

| Item | Mode | Target |
|---|---|---|
| C1* Key domain terms and names of applicable approaches | H | `Keywords` |
| C2 Analogues, references, solutions to look up to | M/Q | `research/inbox/` |
| C3 Existing materials: notes, correspondence, articles, task statement | Q | `research/inbox/` |
| C4 What must be researched or prototyped before designing | H | topics for `lycoris research`, candidates for `lycoris proto` |

Why C1: domain terms and pattern names "switch on" the right knowledge in the model.

## Block D. Requirements and constraints

| Item | Mode | Target |
|---|---|---|
| D1* What the system must be able to do | H | `REQ-NNN`, `PRIORITY="must"` |
| D2 What is desirable but can wait | H | `REQ-NNN`, `PRIORITY="should"` or `could` |
| D3* Quality requirements with numbers: speed, accuracy, volume, reliability | H | `REQ-NNN` with an invariant |
| D4* Data: source, volume, personal or restricted | Q | `Constraints` → `Data` |
| D5 Hard limits: budget, hardware, licences, competition rules, forbidden services | Q | `Constraints` |

## Block E. Stack and frame

| Item | Mode | Target |
|---|---|---|
| E1* What is already decided about the stack and cannot change | Q | `Stack` → `Fixed` |
| E2 What is forbidden or unwanted | Q | `Stack` → `Forbidden` |
| E3* Where it will run: local, server, cloud, customer site | H | `Stack` → `Deployment` |
| E4 Main code language | Q | `Stack` → `MarkupProfile` (`python-doxygen` or `anchors`) |
| E5 Rubrics for comparing options. Default: growth without rewrites, verifiability, ease of maintenance, cost and speed | Q | `Rubrics` |

Open stack choices are not settled here: they go to `lycoris arch` and, when uncertain, to a Micro MVP.

## Block F. Interfaces and prototype

| Item | Mode | Target |
|---|---|---|
| F1* User interface, if any: web, bot, CLI, API | H | `Interfaces` |
| F2* What to prototype first: UI with mocks, CLI with stubs, Micro MVP on a doubtful technology | H | `Interfaces` → `Prototype` |
| F3 External systems and APIs to integrate with | Q | `Interfaces` → `External` |

## Block G. Verification and acceptance

| Item | Mode | Target |
|---|---|---|
| G1* How the operator accepts the result: what they run, what they look at | H | `Acceptance` |
| G2 Statements that must always hold (invariants) | H | `INV` in the matching `REQ` |
| G3 Control data or reference sets for quality evaluation | Q | `Acceptance` → `EvalData` |

Control data from G3 is used only for verification. It never enters a code generation task.

## Block H. Team and environment

| Item | Mode | Target |
|---|---|---|
| H1* Who takes part and in which agent harness | Q | `Team` |
| H2* Who approves checkpoints: one person or any member; which checkpoints need a pull request | Q | `Team` → `ApprovalPolicy` |
| H3* Models by role: Architect (strongest), Worker (fast, cheap), Collector (light), Consultant (strong, on demand) | Q | `Models` |
| H4 Strong models available in chats for the ensemble (2–3 different ones) | Q | `Models` → `Ensemble` |
| H5 Repository location and main branch name | Q | `Team` → `Repo` |

## Block I. Risks and open questions

| Item | Mode | Target |
|---|---|---|
| I1 The riskiest or least understood part | H | `OQ-NNN`, research topics, Micro MVP candidates |
| I2 What may break the deadline | H | `Constraints` → `Risks` |
| I3 Anything important that was not covered | Q | by meaning |

## Additions for ML, RAG and agent projects

In blocks D and G also cover:

- pipeline stages (ingest, chunking, index, retrieval, generation, tools, evaluation) — they become root graph modules;
- quality metrics with thresholds — they become invariants with IDs;
- tools the agent needs — each becomes a separate plugin with its own contract;
- CLI commands needed for end-to-end checks without a UI (for example `ingest`, `search`, `ask`, `eval`).
