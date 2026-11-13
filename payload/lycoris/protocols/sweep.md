# Protocol `lycoris sweep`: reconciliation

**Step 0.** Read in full: `lycoris/rules/markup.md`, `lycoris/rules/artifacts.md`, `lycoris/rules/change-docs.md`, `lycoris/rules/change-rules.md`. Why: you compare code against markup, artifacts and rules.
Then start your reply with the trace line: `Protocol sweep · read: markup, artifacts, change-docs, change-rules`.

A sweep finds mismatches between code and everything that describes it. Mandatory before `G6-RELEASE`, after a large refactoring, and at least once every three phases.

Why: the model trusts contracts. A stale contract is a false statement in code, and the agent will act on it.

A sweep **only finds** mismatches. Corrections in other people's modules and shared artifacts are written as deltas.

## Passes

### 1. Contracts ↔ code

For each module read the contract, then the code. Check: `PURPOSE` and `SCOPE` describe what the module really does; `DEPENDS` matches real imports and calls; the module map lists existing sections and entry points; section and function contracts hold; `CHANGE_SUMMARY` matches the last change in git history. Python profile: run `doxygen` and read the warnings.

### 2. Anchors and logs

- Run `python3 lycoris/tools/check.py`: pairing, nesting and uniqueness of anchors.
- Every block name used in log lines exists in code.
- Blocks far above about 500 tokens are candidates for splitting.
- Contract bloat: contracts on trivial functions, long prose where key concepts would do, non-English markup.

### 3. Root graph ↔ code

- Every graph module exists at its path; every product code file belongs to a graph module.
- `CrossLink` entries match real calls.
- The graph holds no functions and stays under 8k tokens.

### 4. Requirements ↔ code ↔ logs

- Every `implemented` or `verified` requirement appears in `LINKS` of at least one module and has evidence in code.
- Every `REQ-NNN` found in code and tests exists in the registry and is not `dropped`.
- Open questions and change requests that have hung for long.

### 5. Plan and decisions

- Phase statuses match the branches and `approvals.xml`.
- `DEC` entries the code no longer follows.

### 6. Research

The lint process from `research.md`: broken links, duplicates, cards without a source, untested hypotheses.

### 7. Rules

Per `change-rules.md`: dead links in `rules-local.md`, duplicates, contradictions with the core, rules without "Why", file size.

### 8. Forbidden documents

Find Markdown files that retell code or are session reports. Propose to the operator to delete them or move their meaning into contracts.

## Result

A list in chat, grouped by pass:

```
[<pass>] <file>:<line> — <mismatch> — <trust code or description> — <proposed action>
```

Trust code by default. If code diverges from a **requirement**, that is not a contract edit but a failure: `lycoris fix` or a `CR`.

After the operator agrees, fix mismatches in your own modules (commit `SWEEP: …`) and write deltas for the rest. Record the sweep date as a line in `lycoris/project/rules-changelog.md`: `YYYY-MM-DD — SWEEP — found N, fixed K`.

**Next protocol:** `lycoris/protocols/status.md`.
