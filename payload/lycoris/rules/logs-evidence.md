# Logs, evidence and tests

Read before writing logs, evidence or tests. Strict author mode: Log Driven Development and evidence-based testing. TDD is prohibited.

## Log line

Required minimum:

1. **Code binding:** `[module ID][function][BLOCK]`.
2. **Belief and fact:** `belief=` — what the code was supposed to do; then what actually happened.
3. **Stable `key=value` fields:** agents parse logs with their own mini-scripts.

```python
log.info("[M-RETRIEVER][hybrid_search][BLOCK_FUSE_AND_DEDUP] "
         "belief=sparse/dense overlap partially | "
         "sparse=%d dense=%d returned=%d", len(sparse), len(dense), len(result))
```

Why: the tester jumps from a failure straight to the code block, and a belief/fact mismatch shows where the logic went wrong.

Where to log: entry and exit of public functions, every business-logic branch, every external call, every place where data changes shape or size. ML stages: tensor shapes, sample sizes, share of empty results, latency, tokens.

## Evidence (EBT)

Chain: **requirement → invariant → evidence**.

1. The architect turns `REQ-NNN` into verifiable invariants `INV-NNN-K` in the registry.
2. Code in the right block writes an evidence record per invariant.
3. A test checks the result and the evidence verdict in the trace.

```python
evidence("REQ-015", clause="unique chunk ids",
         ok=len({c.id for c in result}) == len(result),
         where="[M-RETRIEVER][hybrid_search][BLOCK_FUSE_AND_DEDUP]",
         data={"returned": len(result)})

def test_hybrid_search_dedup_leaves_evidence(index, trace):
    result = hybrid_search("password reset", top_k=5)
    assert len(result) <= 5
    assert verdict(trace(), "REQ-015")["signal"] == "ok"
```

`evidence()` and `verdict()` are project helpers. The method's author has not published his. A reference Python implementation is in `lycoris/templates/evidence.py`: copy it into the project code and register it as a graph module.

**Logging must be switched on, or evidence vanishes.** Python logging defaults to WARNING: block logs and ok-evidence at INFO are silently dropped and every verdict becomes "no data". The skeleton phase configures a handler at level INFO for the application and this fixture for tests:

```python
@pytest.fixture
def trace(caplog):
    caplog.set_level(logging.INFO)
    return lambda: caplog.messages
```

Why: usually two lines of code, and the output is a machine-checkable answer to "was REQ-015 fulfilled in this run".

Quality requirements become invariants too: "recall@5 on the control set ≥ X", "the answer cites only retrieved chunks", "embedding shape = 768".

## Which tests

Tests are written **after** code. Their job is to run the code and fill the logs.

| Kind | Purpose |
|---|---|
| Agent tests (E2E passes) | The agent acts as a professional tester and walks `UC-NNN` scenarios via CLI, MCP or Playwright. The strongest kind: the model is an exploiter here, not the coder being checked |
| Target tests | Reproduce actually found bugs. Each is tied to a `FIX-NNN` entry |
| Unit tests | Quick "nothing broke" check |
| Headless UI tests | Handler chains without a browser |
| Semantic validators | Direct calls to a small model (SLM) inside tests, using semantic-check templates written by the strong model, for outputs an exact assert cannot judge |

## Prohibitions

| Prohibition | Why |
|---|---|
| No tests before code; green tests are never the quality criterion | The model fits code to the test (reward hacking). Tests are deliberately removed from SFT training for this reason |
| No control numbers or input→output pairs shown to the model in a coding task | The code works only on the examples |
| Phrase checks by meaning, not by exact values of internal variables | Such checks survive refactoring |
| Never trust SUCCESS: always read a log slice | SUCCESS is hypnotic: agents skip further checks after it about half the time |
| A test of the model's own code by the same model proves little | The model notices it is being checked; use agent tests and evidence instead |

LLM answer quality and other complex logic are judged by a critic model over the log and rubrics, not by an exact assert.

## Anti-loop

In autonomous testing and fixing keep an attempt counter per failure. After the third failed attempt stop and escalate (`fix.md`). Before any fix, search the symptom in `lycoris/project/fixes.xml`.
Why: without a counter the agent circles; without the fix base it re-solves what is already solved.

## Service scripts

Keep two folders for the agent's own tooling: `service_scripts/` (environment checks, start/stop, deploy and config diagnostics) and `tests/`. When a failure smells of environment or deployment, write or reuse a service script instead of typing ad-hoc commands. Both folders are the agent's sandbox: throwaway probes are deleted once the thing works; `check.py` and Doxygen skip `service_scripts/`.
Why: many bugs come from deployment and wrong environment configuration, and agents were trained to administer the environment through scripts while building a chain of proof.

## CLI for the tester agent

The backend must expose a CLI through which an agent walks scenarios without a UI (for example `ingest`, `search`, `ask`, `eval`). It is designed in at the architecture step.
Why: a cheap way for the agent to run code and read logs; a CLI turns into an MCP server easily.
