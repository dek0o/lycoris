# Code markup

Read before writing or editing code. Full examples: `lycoris/templates/markup-python.py`, `lycoris/templates/markup-generic.ts`.

Profiles:
- **Python** — contracts in Doxygen format, code blocks in region tags (the author's choice since version 2.0).
- **Other languages** — comments with paired `START_…` / `END_…` anchors.

Caveat: the author's Doxygen templates, compression prompts and grep tags are private. Field names and slice recipes here are reconstructed from his public posts. The principle is the same; exact names may differ.

## Language and density

- Markup, comments and log text are English.
- Compressed style: key concepts and relations, no filler words, no full sentences. `PURPOSE: hybrid chunk search, RRF fusion, no duplicates` — not a paragraph.
- PURPOSE (why) is mandatory. A DESCRIPTION of what the code does is optional and usually omitted.
- KEYWORDS may carry symptom phrases verbatim in the language users report them.

Why: tested across languages and vendors — English comments work best, shorter comments work better, long descriptions are neutral or harmful, and intent ("why") is the part agents degrade without. Compression saves about 5× tokens and the keywords hook the agent's search tools.

## Three levels

| Level | Describes | Required |
|---|---|---|
| Module contract | File header: purpose, scope, dependencies, links to graph and requirements, rationale, module map, last change | Every product code file |
| Section contract | A group of related functions inside a large module: purpose, keywords | Every section of a module larger than one screen of functions |
| Function contract | Purpose, inputs, outputs, side effects, invariants | Only the ~10% most complex or surprising functions |
| Semantic block | A named stretch of about 500 tokens inside a long function | Any function longer than one block |

Why modules and sections first: the generation quantum grew to about 32k tokens. Models now need module contracts and section sub-contracts, almost never per-function ones. Left alone, they write a small module header, section dividers with a meaning line, and describe only the hardest functions. Cultivate that natural behaviour.

A trivial function gets no contract and no blocks. Do not add them for uniformity.

## Module contract fields

| Field | Content |
|---|---|
| `PURPOSE` | Why the module exists; from the goal, not the mechanics |
| `SCOPE` | What it does and deliberately does not do (and who does instead) |
| `DEPENDS` | Graph module IDs it depends on |
| `LINKS` | Its graph node, requirements `REQ-…`, goal `GOAL-…` |
| `RATIONALE` | Why this solution and not the obvious alternative. Assumptions marked `ASSUMPTION` |
| `AAG` | "actor → action → goal" chain in one line |
| `KEYWORDS` | Domain terms, pattern names and **symptoms** from bug reports ("search finds nothing", "empty result"). Always on **one line**, however long: a wrapped list is invisible to a line-based grep |
| `MODULE_MAP` | Sections and public entry points with a few words each |
| `CHANGE_SUMMARY` | Last change and its reason |

Why symptoms in KEYWORDS: the agent looks for the failure site by words from the bug report. In a community A/B test this raised the hit rate of finding the right place to 100%.

Function contract fields: `PURPOSE`, `INPUTS`, `OUTPUTS`, `SIDE_EFFECTS`, `INVARIANTS` (with `REQ` reference), `KEYWORDS`.

## Python profile: Doxygen and regions

A module contract is the file header and starts with `## @file <name>`; `check.py` looks for exactly that. The contract of a function is a `##` block **before** the definition. Separate the header from ordinary comments with an empty line, and write `@modulemap` entries on the field's own lines separated by `;` — a dash list or a missing empty line makes Doxygen glue the next field into the previous one. Sections and blocks are `# region NAME` / `# endregion NAME` pairs. A section contract is plain `#` lines right after the section's opening region.

```python
# region SECTION_FUSION
#   PURPOSE: merge sparse+dense rankings, no duplicates (REQ-015)
#   KEYWORDS: RRF, dedup, duplicate hits

## @purpose top_k chunks most relevant to query
#  @param query user query
#  @param top_k result size
#  @return chunks by RRF score desc, unique ids
#  @sideeffects none
#  @invariant len(result) <= top_k; unique chunk ids (REQ-015)
def hybrid_search(query: str, top_k: int = 5) -> list[Chunk]:
    # region BLOCK_SPARSE_CANDIDATES
    sparse = bm25.search(query, k=top_k * 4)
    # endregion BLOCK_SPARSE_CANDIDATES
    ...
# endregion SECTION_FUSION
```

Custom fields (`@purpose`, `@scope`, `@depends`, `@links`, `@rationale`, `@aag`, `@keywords`, `@modulemap`, `@changesummary`, `@sideeffects`) are declared in `lycoris/templates/Doxyfile`. `@param`, `@return` and `@invariant` are built-in Doxygen commands.

Run `doxygen lycoris/templates/Doxyfile` after edits in this profile. It reports markup errors on the console and builds the XML code overview. If `doxygen` is not installed, say so in the phase report instead of skipping silently.
Why Doxygen: models know the format well, which makes markup more stable; the tool checks it for free and is fast (about 50k lines per minute).

## Other languages: anchors in comments

```ts
// START_SECTION_FUSION
//   PURPOSE: merge sparse+dense rankings, no duplicates (REQ-015)
//   KEYWORDS: [RRF, dedup, duplicate hits]

// START_CONTRACT: hybridSearch
//   PURPOSE: topK chunks most relevant to query
//   INPUTS: { query: string; topK: number }
//   OUTPUTS: { Chunk[] - by RRF score desc, unique ids }
//   SIDE_EFFECTS: none
//   INVARIANTS: result.length <= topK; unique chunk ids (REQ-015)
// END_CONTRACT: hybridSearch
export function hybridSearch(query: string, topK = 5): Chunk[] {
  // START_BLOCK_SPARSE_CANDIDATES
  const sparse = bm25.search(query, topK * 4);
  // END_BLOCK_SPARSE_CANDIDATES
  ...
}
// END_SECTION_FUSION
```

File header: `START_MODULE_CONTRACT` … `END_MODULE_CONTRACT`, `START_MODULE_MAP` … `END_MODULE_MAP`, `START_CHANGE_SUMMARY` … `END_CHANGE_SUMMARY`.

## Rules

| Rule | Why |
|---|---|
| The model writes the contract itself, in its own words, before the code | The wording is closer to its training examples, so the code is more accurate |
| The contract stands above the definition | The model reads causally: task first, then body |
| A block is about 500 tokens. Name in `UPPER_SNAKE`, unique in the file, says WHAT the block does, not HOW | The block name is the coordinate for edits and logs |
| Every opening anchor has a closing one with the same name. All code of a marked function, including `return`, sits inside a block | A paired anchor bounds the edit; no orphan lines between blocks |
| Field names are never renamed or translated | Grep runs on them |
| Renaming a block also changes its references in logs and tests | Otherwise the log points nowhere |
| Markers must not look like real XML tags | The model starts confusing markup with code |
| Markup is never removed "for cleanliness"; never ask to "write shorter" code | See prohibition 3 in `AGENTS.md` |
| The contract stays pressed against its code; never move it to a separate file or tool | Token distance between description and code degrades the agent |
| Experimental notebooks are not marked up | Markup pays off on code that lives and gets edited |

## Code style for models

Write code the way a model reads it:

| Rule | Why |
|---|---|
| Text proximity: keep logically related code close together | Attention holds context and relations better over short distances |
| Linear first: a sequence of steps before nesting and many small functions | Premature fragmentation scatters one thought across the file |
| Explicit and concrete over clever and generic | The model has to re-derive every indirection on each read |
| Informative names for variables and functions | Names are anchors too |
| Comments say why, not what | Intent is the part that cannot be read from the code |
| Simple data structures until a richer one is needed | Fewer shapes to track |

## Editing marked-up code

Read the file first and take the exact block text with its anchors. When replacing a block, section or function, the search fragment starts at the opening anchor and ends at the closing one — in both the search and the replacement part. Take line numbers only from a fresh read, never from memory.

In the same change update the contract, the module map and `CHANGE_SUMMARY` (`change-docs.md`).

## Semantic slices with grep

Uniform tags make the code queryable like a table: one grep cuts across hundreds of modules without opening the graph. Prefer a slice over reading files.

| Question | Slice (Python profile; for anchors replace `@field` with `FIELD:`, and `@changesummary` with `LAST_CHANGE:`) |
|---|---|
| Which modules implement or touch a requirement | `grep -rn "REQ-015" src` |
| What depends on a module | `grep -rn "@depends.*M-INDEX" src` |
| Purpose of every module at a glance | `grep -rn "@purpose" src --include="*.py" -m1` |
| Where a symptom or concept lives | `grep -rni "@keywords.*empty result" src` |
| All sections and blocks of a file | `grep -n "region " path/to/file.py` |
| Every assumption the agents made | `grep -rn "ASSUMPTION" src` |
| What changed last and why | `grep -rn "@changesummary" src` |

Replace `src` with the project code paths from `context.xml`.
Why: grep sits highest in agents' learned trajectories; they will grep regardless, so the markup is built to be grepped.

## Markup self-check

Two halves. The algorithmic half is a script; the semantic half is the agent.

```bash
# from the project root; code paths come from context.xml -> Stack -> CodePaths
python3 lycoris/tools/check.py
# Python profile: markup errors and the XML code overview
doxygen lycoris/templates/Doxyfile && cat lycoris/project/.doxygen/warnings.log
```

`check.py` (stdlib only) reports `[FAIL] file:line — reason` for:
- anchors: unclosed, crossed, mismatched closing name, duplicate names in a file (regions and `START_`/`END_`, including `MODULE_CONTRACT`, `MODULE_MAP`, `CHANGE_SUMMARY`, `CONTRACT:`);
- product files without a module contract (file header `## @file` or `START_MODULE_CONTRACT`; a function's `@purpose` does not count);
- `REQ-NNN` in code that is missing from the registry or `dropped`; requirements marked `implemented` or `verified` that no product code references (a mention only in tests does not count);
- log and evidence references `[M-…][function][BLOCK_…]` to a block that does not exist in the same file (tests may reference any block of the project).

Run it without arguments before handing over a phase. With explicit paths it reports only those files and skips registry coverage. Test files, `service_scripts/` and legacy modules marked `MARKUP="none"` or `"traps"` in the graph are exempt from the module-contract check.

Run both before handing over a phase and paste the summary line into the phase report. Fix every FAIL; never edit the script to silence one.

What the script cannot see is the agent's half: whether a contract is true, whether PURPOSE states intent, whether a block name says what the block does. That is checked in `review` and `sweep`.
Why a script: requirement threading must be checkable both by algorithms and by agents; counting anchors by hand or with `wc -l` misses swapped, crossed and renamed pairs.
