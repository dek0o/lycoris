## @file hybrid.py
#  @brief hybrid chunk search: BM25 + dense, RRF fusion
#  @version 1.2.0
#
#  @purpose find knowledge-base chunks relevant to a question (GOAL-1.1)
#  @scope search + ranking only; answer generation -> M-GENERATOR
#  @depends M-INDEX, M-EVIDENCE
#  @links M-RETRIEVER, REQ-012, REQ-015
#  @rationale RRF over weighted sum: BM25 and cosine scales incomparable.
#             ASSUMPTION: candidate pool = 4 x top_k, untuned.
#  @aag Retriever -> fuse(sparse, dense) -> top_k relevant chunks
#  @keywords RAG, HybridSearch, BM25, RRF, dedup, search finds nothing, empty result,
#            duplicate hits, "поиск не находит", "дубли в выдаче"
#  @modulemap
#    - SECTION_SEARCH: hybrid_search — public entry point
#    - SECTION_FUSION: rrf_fuse, dedup_by_id — ranking merge helpers
#  @changesummary v1.2.0 — dedup before RRF (FIX-007, double counting)
#
# LYCORIS markup sample, Python profile: Doxygen contracts, region sections and blocks.
# Rules: lycoris/rules/markup.md. Field set reconstructed from the method author's public posts.

import logging

from app.evidence import evidence
from app.index import bm25, dense_search
from app.types import Chunk

log = logging.getLogger(__name__)


# region SECTION_SEARCH
#   PURPOSE: public search entry; guarantees size and uniqueness of the result
#   KEYWORDS: entry point, top_k, REQ-015

## @purpose top_k chunks most relevant to query
#  @param query user query
#  @param top_k result size
#  @return chunks by RRF score desc, unique ids
#  @sideeffects none
#  @invariant len(result) <= top_k; unique chunk ids (REQ-015, INV-015-1)
#  @keywords Retriever, RRF
def hybrid_search(query: str, top_k: int = 5) -> list[Chunk]:
    # region BLOCK_SPARSE_CANDIDATES
    sparse = bm25.search(query, k=top_k * 4)
    log.info("[M-RETRIEVER][hybrid_search][BLOCK_SPARSE_CANDIDATES] "
             "belief=BM25 non-empty for non-empty query | candidates=%d", len(sparse))
    # endregion BLOCK_SPARSE_CANDIDATES

    # region BLOCK_FUSE_AND_DEDUP
    dense = dense_search(query, k=top_k * 4)
    result = rrf_fuse(dedup_by_id(sparse), dedup_by_id(dense))[:top_k]
    log.info("[M-RETRIEVER][hybrid_search][BLOCK_FUSE_AND_DEDUP] "
             "belief=sparse/dense overlap partially | "
             "sparse=%d dense=%d returned=%d", len(sparse), len(dense), len(result))
    evidence("REQ-015", clause="unique chunk ids",
             ok=len({c.id for c in result}) == len(result),
             where="[M-RETRIEVER][hybrid_search][BLOCK_FUSE_AND_DEDUP]",
             data={"returned": len(result)})
    return result
    # endregion BLOCK_FUSE_AND_DEDUP
# endregion SECTION_SEARCH


# region SECTION_FUSION
#   PURPOSE: merge ranked lists without double counting (REQ-015)
#   KEYWORDS: RRF, reciprocal rank, dedup, double counting

def rrf_fuse(sparse: list[Chunk], dense: list[Chunk]) -> list[Chunk]:
    scores: dict[str, float] = {}
    by_id: dict[str, Chunk] = {}
    for ranked in (sparse, dense):
        for rank, chunk in enumerate(ranked):
            scores[chunk.id] = scores.get(chunk.id, 0.0) + 1.0 / (60 + rank)
            by_id[chunk.id] = chunk
    return [by_id[i] for i in sorted(scores, key=scores.get, reverse=True)]


def dedup_by_id(chunks: list[Chunk]) -> list[Chunk]:
    seen: set[str] = set()
    return [c for c in chunks if not (c.id in seen or seen.add(c.id))]
# endregion SECTION_FUSION
