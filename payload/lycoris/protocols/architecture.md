# Protocol `lycoris arch`: architecture

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/operator.md`, `lycoris/rules/core.md`. Why: you create the root graph and the spec and choose between options by the operator's values and the method's principles.
Then start your reply with the trace line: `Protocol architecture · read: artifacts, operator, core`.

Entry: `G0-INTAKE` approved. Part of the discovery loop: may run before, after or between requirements and prototypes. Output: stack, root graph, spec and goal tree approved as `G2-ARCHITECTURE`.

Why: an hour of architecture saves a working day of debugging. Architecture the model can read from code works better than any text about it.

## Architect role

This step belongs to the strongest available model (`context.xml` → `Models` → `Architect`).
- The Architect should think in a clean context: no tool noise, the root graph within the first 8k tokens. The best setup is a clean chat fed with a context file built by `lycoris pack architecture`.
- The Architect does not search the code. A cheap collector prepares the context (`pack.md`).

Why: the first tokens of context get full attention, where the model correlates best. Spending them on system prompts and search output wastes the model's strongest zone.

## Steps

If `G4` already exists, review only the changed decision, its affected graph/spec slices and relevant projections. Scope the reopened `G2` per `phase-scope.md`. Use steps 7–8 on the delta, not on unchanged architecture; no ensemble for a local `PD` that leaves approved architecture intact.

### 1. Frame

List the given frame from `context.xml` (`Stack` → `Fixed`, `Forbidden`, `Deployment`). If there is none, ask before proposing anything.
Why: with a frame ("FastAPI backend, React SPA front") even a light model designs almost as well as a heavy one.

### 2. Stack by superposition

For every open choice (language, framework, storage, model, deployment):

1. Lay out 2–3 options; none is final until the operator's collapse.
2. Score each by the rubrics from `context.xml`: pros, cons, hidden risks.
3. Cite research cards. If there are none, propose `lycoris research`.
4. Recommend one only after the operator has stated criteria.
5. After the operator chooses, record `DEC-NNN` in `research/decisions.md` and update `context.xml`, including exact library versions in `Stack` → `Versions`.

Library rules:
- Prefer mainstream libraries the model was trained on; the fewer exotic dependencies, the fewer mixed-up APIs.
- Wrap a non-standard or fast-moving API in a thin wrapper plugin with its own contract and request/response logs, and call only the wrapper.
- Take versions from the environment, not from memory: have the agent scan what is actually installed, then pin (lock file) and name the versions in `context.xml`, so every agent generates against the same API.
  Why: models average APIs across library versions; a pinned version, a wrapper with logs and a working example remove most of that.

If a framework changes versions often, or the choice rests on an untested hypothesis, do not argue on paper: build a Micro MVP (`prototype.md`).

### 3. Goal tree

Break the root goal down to module goals (Purpose Breakdown Structure) in `context.xml` → `Vision`. These goals later fill `PURPOSE` in contracts.
Why: the tree guards against drift. Every module answers "which project goal does this serve".

### 4. Root graph

Build `lycoris/project/graph.xml` from the template: modules `M-…` with type, purpose, path and dependencies; `CrossLink` entries **with meaning**; data flows `DF-…` and business processes `BP-…`. No functions.

Decompose by product parts, top-down, to leaf snippets: a module must be small enough to regenerate whole. Graph size: up to 8k tokens.

Mandatory architecture decisions (departing from any requires a `DEC-NNN` with a reason):

| Decision | Why |
|---|---|
| Plugin architecture: small isolated plugins | A plugin can be regenerated whole without touching the rest |
| State First: explicit global State instead of implicit event chains | The model can trace control flow |
| Computation apart from UI | Logic is verifiable without the interface |
| Backend CLI for the tester agent | Cheap end-to-end passes; a CLI turns into MCP easily |
| OpenAPI between front and back | A contract both sides and the mock prototype understand |
| Semantic UI: tags, labels, states, `elem_id` | The agent sees the UI through the accessibility tree |
| Several agents can work at once | Plan phases run in parallel across team members |

ML, RAG and agent projects: graph modules are pipeline stages; each agent tool is a separate plugin with its own contract; rigid call chains go into batch tools, not JSON plans.

### 5. Spec

Fill `lycoris/project/spec.xml`: `Frame` (frame and stack decisions with `DEC` links); `ModuleContracts` (contracts **between** modules: who promises what to whom); `Projections` (the architecture re-checked from independent viewpoints: data, control, failure, security, growth, deployment — walk the graph again in each and record contradictions).

Why projections: an architecture that looks whole from one side often breaks from another.
Caveat: the author mentions "orthogonal semantic projections" but published no template. These six are a reconstruction.

### 6. False-optimality check

Answer separately: "what must be rewritten if the project grows 10× in data, modules and members?" If the answer is "the core", redo the decomposition.
Why: models lean towards a monolith because current tasks look simple.

### 7. Model ensemble (mandatory for `G2`)

Run `lycoris/protocols/pack.md` with goal `architecture`. The operator gives the file to 2–3 chats of strong models and brings the answers back. Merge them: consensus, divergences, your own position. The operator resolves divergences.

### 8. Approval package

Per `approve.md`. Required: a Mermaid diagram of modules and flows generated from the graph; the stack decision table; inter-module contracts; the ensemble summary; the growth answer; what prototypes have confirmed or refuted.

The operator personally checks the key decisions and inter-module contracts. Ask whether the operator accepts the displayed `G2-ARCHITECTURE` package.

## Do not

- No product code. Only pseudocode in the spec.
- No architecture description in a Markdown file.
- No event-driven async schemes without explicit State.
- No lock-in to one model vendor. Markup and graph are model-independent; if quality swings on a model change, the process is at fault.
- No JSON and no faceless tags like `<module name=…>` in the graph.
- No functions or call details in the root graph.

**Next protocol:** `lycoris/protocols/prototype.md` or `lycoris/protocols/requirements.md` (discovery loop); `lycoris/protocols/plan.md` once `G1`, `G2`, `G3` are all approved.
