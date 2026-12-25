# Mini RAG Eval (Controlled Academic/Research Fixture)

Lightweight Python implementation of overlapping document chunking, lexical + token-overlap hybrid retrieval, and inline citation verification, paired with an offline 20-query evaluation record.

## Scope & Caveats
- Pure Python stdlib; uses deterministic lexical TF/IDF + token Jaccard proxy (no external GPU embeddings).
- Offline retrieval metrics (`Recall@3`, `MRR@3`) are recorded in `eval/benchmark_results.json`.
- Human answer-faithfulness evaluation has **not** been executed yet.
