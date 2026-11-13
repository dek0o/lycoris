## @file evidence.py
#  @brief evidence-based testing helpers: write and read evidence records keyed by requirement ID
#  @version 1.1.0
#
#  @purpose let code leave machine-checkable proof that a requirement invariant held,
#           and let tests and agents get a verdict by requirement ID
#  @scope evidence records only; ordinary log lines are written by the code itself
#  @depends stdlib
#  @links M-EVIDENCE
#  @rationale framework reference implementation: the LYCORIS author has not published his helpers.
#             One log line with JSON payload: readable by grep and by scripts.
#  @aag Code -> evidence(REQ, ok) -> log line; Test -> verdict(trace, REQ) -> ok | fail | no_data
#  @keywords EBT, evidence, verdict, invariant, proof, no data, trace
#  @modulemap
#    - evidence — write one evidence record
#    - parse_trace — extract evidence records from log text
#    - verdict — final verdict for a requirement over a trace
#  @changesummary v1.1.0 — logger level INFO by default; damaged record fails its own requirement
#
# Copy this file into the project code and add module M-EVIDENCE to the root graph.
# The application must attach a log handler (file or stream) at level INFO, or records go nowhere.

import json
import logging
from typing import Any, Iterable

log = logging.getLogger("lycoris.evidence")
# ok-records are INFO. Without an explicit level the default WARNING drops them and verdict() says no_data.
log.setLevel(logging.INFO)

EVIDENCE_MARK = "[EVIDENCE]"


def evidence(req_id: str, clause: str, ok: bool, where: str = "",
             data: dict[str, Any] | None = None) -> bool:
    record = {
        "req": req_id,
        "clause": clause,
        "signal": "ok" if ok else "fail",
        "where": where,
        "data": data or {},
    }
    line = f"{EVIDENCE_MARK}[{req_id}] {json.dumps(record, ensure_ascii=False, sort_keys=True)}"
    log.log(logging.INFO if ok else logging.ERROR, line)
    return ok


def parse_trace(lines: Iterable[str]) -> list[dict[str, Any]]:
    records = []
    for line in lines:
        pos = line.find(EVIDENCE_MARK)
        if pos == -1:
            continue
        head = line[pos + len(EVIDENCE_MARK):]
        req = head[1:head.find("]")] if head.startswith("[") and "]" in head else "?"
        try:
            records.append(json.loads(line[line.find("{", pos):]))
        except json.JSONDecodeError:
            # a cut or damaged record counts against its requirement, never as "no data"
            records.append({"req": req, "signal": "fail", "clause": "unparsed record", "raw": line})
    return records


## @purpose final verdict for one requirement over a run trace
#  @param lines log lines
#  @param req_id requirement ID
#  @return signal: "ok" (all records ok) | "fail" (any record fail) | "no_data" (no records); records
#  @sideeffects none
#  @invariant absence of records never yields "ok"
#  @keywords verdict, no_data, missing evidence
def verdict(lines: Iterable[str], req_id: str) -> dict[str, Any]:
    # region BLOCK_VERDICT
    records = [r for r in parse_trace(lines) if r.get("req") == req_id]
    if not records:
        signal = "no_data"
    elif any(r.get("signal") != "ok" for r in records):
        signal = "fail"
    else:
        signal = "ok"
    return {"req": req_id, "signal": signal, "records": records}
    # endregion BLOCK_VERDICT
