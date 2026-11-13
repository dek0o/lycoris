// FILE: src/retrieval/hybrid.ts
// VERSION: 1.2.0
// START_MODULE_CONTRACT
//   PURPOSE: find knowledge-base chunks relevant to a question (GOAL-1.1)
//   SCOPE: search + ranking only; answer generation -> M-GENERATOR
//   DEPENDS: M-INDEX, M-EVIDENCE
//   LINKS: M-RETRIEVER, REQ-012, REQ-015
//   RATIONALE: RRF over weighted sum: BM25 and cosine scales incomparable.
//              ASSUMPTION: candidate pool = 4 x topK, untuned.
//   AAG: Retriever -> fuse(sparse, dense) -> topK relevant chunks
//   KEYWORDS: [RAG, HybridSearch, BM25, RRF, dedup, search finds nothing, empty result,
//              duplicate hits, "поиск не находит", "дубли в выдаче"]
// END_MODULE_CONTRACT
//
// START_MODULE_MAP
//   SECTION_SEARCH: hybridSearch - public entry point
//   SECTION_FUSION: rrfFuse, dedupById - ranking merge helpers
// END_MODULE_MAP
//
// START_CHANGE_SUMMARY
//   LAST_CHANGE: v1.2.0 - dedup before RRF (FIX-007, double counting)
// END_CHANGE_SUMMARY
//
// LYCORIS markup sample for languages other than Python: paired anchors in comments.
// Rules: lycoris/rules/markup.md. For other languages only the comment sign changes.

import { bm25, denseSearch } from "../index";
import { evidence } from "../evidence";
import { log } from "../log";
import type { Chunk } from "../types";

// START_SECTION_SEARCH
//   PURPOSE: public search entry; guarantees size and uniqueness of the result
//   KEYWORDS: [entry point, topK, REQ-015]

// START_CONTRACT: hybridSearch
//   PURPOSE: topK chunks most relevant to query
//   INPUTS: { query: string; topK: number }
//   OUTPUTS: { Chunk[] - by RRF score desc, unique ids }
//   SIDE_EFFECTS: none
//   INVARIANTS: result.length <= topK; unique chunk ids (REQ-015, INV-015-1)
//   KEYWORDS: [Retriever, RRF]
// END_CONTRACT: hybridSearch
export function hybridSearch(query: string, topK = 5): Chunk[] {
  // START_BLOCK_SPARSE_CANDIDATES
  const sparse = bm25.search(query, topK * 4);
  log.info(
    `[M-RETRIEVER][hybridSearch][BLOCK_SPARSE_CANDIDATES] ` +
      `belief=BM25 non-empty for non-empty query | candidates=${sparse.length}`,
  );
  // END_BLOCK_SPARSE_CANDIDATES

  // START_BLOCK_FUSE_AND_DEDUP
  const dense = denseSearch(query, topK * 4);
  const result = rrfFuse(dedupById(sparse), dedupById(dense)).slice(0, topK);
  log.info(
    `[M-RETRIEVER][hybridSearch][BLOCK_FUSE_AND_DEDUP] ` +
      `belief=sparse/dense overlap partially | ` +
      `sparse=${sparse.length} dense=${dense.length} returned=${result.length}`,
  );
  evidence("REQ-015", {
    clause: "unique chunk ids",
    ok: new Set(result.map((c) => c.id)).size === result.length,
    where: "[M-RETRIEVER][hybridSearch][BLOCK_FUSE_AND_DEDUP]",
    data: { returned: result.length },
  });
  return result;
  // END_BLOCK_FUSE_AND_DEDUP
}
// END_SECTION_SEARCH

// START_SECTION_FUSION
//   PURPOSE: merge ranked lists without double counting (REQ-015)
//   KEYWORDS: [RRF, reciprocal rank, dedup, double counting]

export function rrfFuse(sparse: Chunk[], dense: Chunk[]): Chunk[] {
  const scores = new Map<string, number>();
  const byId = new Map<string, Chunk>();
  for (const ranked of [sparse, dense]) {
    ranked.forEach((chunk, rank) => {
      scores.set(chunk.id, (scores.get(chunk.id) ?? 0) + 1 / (60 + rank));
      byId.set(chunk.id, chunk);
    });
  }
  return [...scores.entries()].sort((a, b) => b[1] - a[1]).map(([id]) => byId.get(id)!);
}

function dedupById(chunks: Chunk[]): Chunk[] {
  const seen = new Set<string>();
  return chunks.filter((c) => (seen.has(c.id) ? false : (seen.add(c.id), true)));
}
// END_SECTION_FUSION
