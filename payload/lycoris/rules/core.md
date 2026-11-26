# LYCORIS principles and rationale for the prohibitions

Reference file. Not read at session start: the prohibitions themselves are in `AGENTS.md` and always in context.
Read when: doing architecture, before proposing a rule change, or when a prohibition looks pointless.

## Eight principles

1. **Code is the main context carrier.** Everything describing code lives in the code: names, contracts, anchors, logs.
   Why: models are trained to read code and trust it; they open external docs about half the time, and stale docs are toxic.
2. **A task must fit the training "quantum".** One generation task = one module or section with a contract, not "build everything".
   Why: models learned on "task → code" pairs of bounded size (about 32k tokens by late 2026). A contract reproduces that pair.
3. **Top-down decomposition.** Root graph → module contract → section contract → code. Split by product parts (PBS), not by to-do items.
   Why: a linear to-do list has no goals or links.
4. **Goals over instructions.** PURPOSE and RATIONALE ("why") lead every contract. Goals form a tree from the project root goal down to a function.
   Why: models were rewarded for reaching goals. Without a goal they follow the letter and miss the point.
5. **Anchors for attention.** Unique tag names, KEYWORDS, repeated key terms.
   Why: under sparse attention the model clearly sees only anchors; the same tags hit grep and vector search.
6. **Logs are the agent's eyes.** Correctness is proven by block-bound logs and evidence records keyed by requirement ID.
   Why: a green test only shows the code fits the test.
7. **Architecture over documentation.** Plugins, explicit global State, computation apart from UI, a CLI for the tester agent.
   Why: the model reads such structure from code; prose about architecture goes stale.
8. **The human owns goals, requirements and acceptance.** The agent proposes, the operator approves.
   Why: the agent fills gaps plausibly; its own unassisted choices are often irrational and then rationalised.

Common cause of all prohibitions: practices designed for humans do not transfer to models. They were trained differently.

## Rationale by prohibition number

The prohibition text is in `AGENTS.md` and is not repeated here.

| № | Topic | Rationale |
|---|---|---|
| 1 | Code before plan; prototypes early | About an hour of architecture per working day lets a task close in ~4 hours; without it, 30 minutes of quick code and up to 8 hours of debugging. Prototypes beat paperwork: they show how the model understood the task before the "code factory" starts |
| 2 | Body before contract | The model writes the contract in its own words, closer to its training examples. Since the quantum grew, models need module and section contracts; they describe only the ~10% hardest functions |
| 3 | Deleting markup | After markup was introduced in a 133k-line project, edit rollbacks disappeared. "Write shorter" pulls the model off its habitual block size |
| 4 | Edits off anchors | Models recognise anchors reliably and confuse line numbers. An anchor-to-anchor edit is atomic |
| 5 | Requirement without ID | A spec is a lossy summary of requirements and has no special status in context. Requirements encoded as anchors and threaded through code and logs keep the code "nailed" to them |
| 6 | Inventing | A large model fills holes with the "most probable" decision. The result looks working but does the wrong thing |
| 7 | Success by status | A SUCCESS signal is hypnotic: agents skip further checks after it about half the time |
| 8 | TDD and control pairs | In training, tests are thrown away before SFT precisely because they cause fitting. Measured cost cited by the author: −3–10% accuracy, up to +80% spend |
| 9 | Reports and retellings | A session report describes an application that no longer exists. Cited study: such files cost about −3% agent quality and +20% tokens |
| 10 | Approval without command | See principle 8. Silence or a polite "ok" is not acceptance |
| 11 | Writing outside scope | A shared artifact is a team agreement. A silent edit by one agent breaks the others' work |
| 12 | Self-edited rules | A framework-level safeguard, not from the method's author: in a shared-memory swarm experiment reported by another source (the KanDDDinsky workshop), the shared rules file ended up polluted by participants' agents |
| 13 | Rethinking in old context | "Changing its mind" is an expensive and unreliable operation for a model: old vectors with wrong hypotheses stay above in context. But long-lived sessions are otherwise better: bigger context means better decisions, and cache resets cost 10–50× |
| 14 | Facts without source | Architecture decisions rest on cards. An unverifiable card voids the decision |
| 15 | Secrets and data | Environment versions and real data leak into deploy notes and agent reports |

## Workflow

Short iterations. Checkpoints are approved by the operator.

| Checkpoint | What is approved | Protocol |
|---|---|---|
| `G0-INTAKE` | Intake closed, project context filled | `start.md` |
| `G1-REQUIREMENTS` | Vision, requirements registry, use cases | `requirements.md` |
| `G2-ARCHITECTURE` | Stack, root graph, spec, goal tree. Model ensemble mandatory | `architecture.md` |
| `G3-PROTOTYPE` | Agreed prototype | `prototype.md` |
| `G4-PLAN` | Development plan by phases with owners | `plan.md` |
| `G5-PHASE-N` | Acceptance of each phase by logs and evidence | `execute.md`, `verify.md` |
| `G6-RELEASE` | Final acceptance. Ensemble review mandatory | `review.md` |

**Discovery loop.** After `G0`, research, prototypes, requirements and architecture run as one iterative loop in any order; `G1`, `G2`, `G3` may be approved in any order and reopened by each other's findings. All three must be approved before `G4`.
Why: turning a spec-driven process into a waterfall is a known failure. Prototypes are cheap with AI and are the agreed project decisions; requirements and architecture are refined against them.

**Direct work.** A clear operator instruction authorizes the requested change and its necessary consistency edits without a second approval. Preserve actual decision, permission and acceptance boundaries. Trace and update affected dependencies in the same logical change (`change-docs.md`).

**Control mode.** An approved phase is executed in full; the agent stops with a report at the end of the phase. It stops earlier only on a requirements gap, an architectural problem or a need to write outside `WriteScope`.
Why: the operator chose per-phase control. To bound drift, a phase is planned for about one hour of autonomous work.

**Next iteration.** Keep the approved `G4` baseline. After it, bind a local requirement and its plan change in one `PD-NNN`; keep unrelated phases runnable. Use `phase-scope.md` for holds and re-approve discovery decisions only when materially changed. Phase acceptance and release remain separate.

## When a rule gets in the way

Do not bypass it silently. Do the work by the rule, then propose a change via `lycoris/rules/change-rules.md`.
