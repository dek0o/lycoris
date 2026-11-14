# Protocol `lycoris legacy`: attaching LYCORIS to existing code

**Step 0.** Read in full: `lycoris/rules/artifacts.md`, `lycoris/rules/markup.md`, `lycoris/rules/change-docs.md`. Why: you restore the graph and the registry and mark up someone else's code.
Then start your reply with the trace line: `Protocol legacy · read: artifacts, markup, change-docs`.

For projects where code already exists but markup, graph and requirements registry do not.

Why a separate protocol: a finished project cannot start from intake and wait for architecture. First the picture of what exists is restored; then the project enters the normal cycle.

Effort reference: full markup of a 133k-line project took agents more than 20 hours. So markup goes in layers, most useful first.

## Step 1. Short intake

Run `start.md`, but state what is visible from the code (stack, interfaces, structure) as facts for confirmation instead of hypotheses. What the operator must supply: the project goal, what hurts now, what is planned to change, who takes part. `G0-INTAKE` is approved.

## Step 2. Restore the root graph

1. Walk the code and build `graph.xml`: modules, purpose, paths, meaningful links, data flows. No functions.
2. For human-written code, signatures and existing comments are enough to read. Read AI-written code module by module in full.
3. Mark each module's markup state with the `MARKUP` attribute: `none`, `traps` (layer 1), `contracts` (layer 2), `full` (layers 3–4). Update it as layers land.
   Why: `check.py` reads it. A module marked `none` or `traps` is not failed for a missing module contract, and a `legacy:` requirement not yet threaded through code is a warning, not a failure. Without the attribute the first legacy phase could never pass the check.
4. Show the operator a Mermaid diagram and the list of places where you could not tell what the code is for.

## Step 3. Registry in hindsight

1. Restore requirements from what the code does, the README, tests, issue history: `REQ-NNN` with status `implemented` and `SOURCE="legacy:<where>"`.
2. The operator confirms or rejects each: behaviour the code has by accident is not a requirement.
3. New operator wishes are registered normally with status `draft`.

`G1-REQUIREMENTS` and `G2-ARCHITECTURE` ("architecture as is") are approved. The ensemble is optional for `G2` in legacy mode. `G3-PROTOTYPE` gets status `skipped` with the reason "existing product".

## Step 4. Markup in layers

| Layer | What is marked up | Effect |
|---|---|---|
| 1. Traps | Only places with non-obvious logic: hidden dependencies, call order, magic values, bug workarounds | About 80% of the effect of full markup |
| 2. Module contracts | Headers of all files: purpose, scope, dependencies, keywords with symptoms | Graph navigation and grep slices start working |
| 3. Modules about to change | Full markup (sections, hard functions, blocks, logs) of modules that will be modified soon | Edits become atomic |
| 4. The rest | On touch: any module being edited gets full markup | Gradual coverage |

Build the trap list with the operator: they know where the code "bites". Add files with the most fixes in git history.

Rules for marking up someone else's code:

- Markup does not change behaviour. Logic edits are prohibited in this protocol.
- A contract describes what the code really does, not what it should. A mismatch with a requirement goes to the findings list.
- Block-bound logs and requirement evidence are added in layers 3–4.

## Step 5. Plan

Write the markup layers as phases in `plan.xml` (layers 1 and 2 first), approve `G4-PLAN`, then work the normal cycle: `execute.md`, `verify.md`.

New features in a legacy project take the full cycle: requirements, graph delta, a prototype if needed, a plan phase.

## Do not

- Do not rewrite working code for an "AI-friendly architecture" without a separate operator decision (`DEC`).
- Do not mark up everything in one pass.
- Do not delete existing documentation: propose to the operator what to move into contracts and what to remove.

**Next protocol:** `lycoris/protocols/plan.md`.
