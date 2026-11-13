# Protocol `lycoris research`: research

**Step 0.** No rule files needed beyond `AGENTS.md`: the research rules are all in this file.
Start your reply with the trace line: `Protocol research · read: AGENTS.md only`.

Research lives in `research/`. The human views it in Obsidian (open `research/` as a separate vault); the agent works with files directly. Card, board and journal text is in the operator's language; frontmatter keys and tags are English.

Why a separate loop: architecture decisions must rest on verifiable sources, not on the model's "general knowledge". A card with a source link is the unit of that verification.

## Structure

| Path | Content |
|---|---|
| `research/inbox/` | Raw material: articles, transcripts, links, task statements. The agent deletes nothing here |
| `research/cards/<topic>/` | Cards and summaries. One topic = one folder |
| `research/boards/<topic>.canvas` | Obsidian boards |
| `research/topics.md` | Tag list: one line per tag, `tag — what it is about` |
| `research/decisions.md` | Decisions journal `DEC-NNN` |

Start by getting an overview: `tree -N -I '.git|.obsidian' research` (or `find research -type f`).

## Processes

The operator names the process after the command (`lycoris research distill`, `lycoris research query …`). If not named, infer it.

### capture

A file appeared in `research/inbox/`, or the operator gave a link or text. Save the material into `inbox/` and add frontmatter: `source`, `date`, `tags`. The file stays in `inbox/`. If the publication date is unknown, use the capture date and say so.

### distill

One card per source in `research/cards/<topic>/`, by the template `lycoris/templates/research/card.md`: 3–7 theses in your own words; source link `[[inbox/file-name]]`; a "what this gives the project" line; open questions. Record no fact without a source. Once a topic has several cards, write a summary card with a table "project requirement → what the sources give → what is left to us".

### board

Topic board `research/boards/<topic>.canvas`: a `file` node per card, labelled edges. Sample: `lycoris/templates/research/board.canvas`. Colours:

| Colour | Meaning |
|---|---|
| none | cards and the original task |
| `4` green | confirmed finding |
| `3` yellow | hypothesis |
| `1` red | contradiction or risk |

On short architecture sketches colour means the role of a block: `6` purple — control (rights, identity, audit), `5` cyan — data path, `2` orange — external services.

`.canvas` format: JSON with `nodes` and `edges`. Node: `id`, `type` (`text`, `file`, `link`, `group`), `x`, `y`, `width`, `height`, plus `text` or `file`. Edge: `id`, `fromNode`, `toNode`, `label`. `id` is 16 hex characters. Lay nodes on a grid with a step of at least 40 px. A `file` node path is relative to `research/`.

### query

Answer from the knowledge base and name the card each fact comes from. If the base has no answer, say so and suggest what to look for. Save the answer into `research/cards/` only with the operator's consent. For new sources on complex APIs and fresh technology use web search, then pass results through capture and distill.

### decide

Record a project decision in `research/decisions.md`: `DEC-NNN`, date, decision, why, alternatives considered, the cards and requirements it rests on. The operator decides; the agent records.

### lint

On request and as part of `lycoris sweep`: broken links, duplicates, cards without a source, untested hypotheses, stale decisions. Result as a list in chat.

## Bridge to LYCORIS

Research does not end with cards. At the end of every distill session propose:

| Finding | Becomes |
|---|---|
| Green finding implying "the system must…" | Requirement candidate: `lycoris req …` with `SOURCE="research:<card>"` |
| Comparison of technologies or approaches | An option for the superposition in `lycoris arch` |
| Red risk | Open question `OQ-NNN` or a constraint requirement |
| Yellow hypothesis the architecture depends on | A Micro MVP in `lycoris proto` |
| Terms and pattern names | `Keywords` in `context.xml` |

Why: the registry collects requirements from **all** sources. A finding left only on a board never reaches the code.

## Editing rules

| Rule | Why |
|---|---|
| Reread a board from disk before editing it | The human may have changed it in Obsidian |
| If the human saved a board after the agent read it, write a new version beside it: `<topic>-v2.canvas` | Manual work is never overwritten |
| Never delete or rename existing files without an explicit request | Links point to them |
| File names: hyphens instead of spaces; the name tells the content | Files are found by name |
| Add a new tag to `research/topics.md` first | Tags do not sprawl into synonyms |
| Commit before and after a large series of edits | One-command rollback |
| Never add `.obsidian/` to git | Personal UI settings |

**Next protocol:** back to the discovery loop (`requirements.md`, `prototype.md`, `architecture.md`) or to the interrupted work.
