# Showcase Brief: mini-rag-eval (Academic Research Evaluation — S04)

- **Target Audience**: Academic Conference / NLP & IR Research Peers
- **Audience Judgment**: Is the retrieval hypothesis clear, are baselines & units reported rigorously, and are unexecuted evaluations disclosed honestly?
- **Selected Pattern**: `S04` — Experimental Evaluation & Benchmark (`academic_grid`, `variant: "eval_focus"`)
- **Benchmark Principles**: `B05` (CS224N Dense Retrieval evidence chain: Problem → Method → Experiments → Limitations), `B08` (figure/table-first quantitative communication), `B06` (avoid text walls).
- **Anti-Fabrication Handling**: Quantitative retrieval metrics (`Recall@3`, `MRR@3`) come verbatim from `eval/benchmark_results.json` (`E-004`) with exact unit (`ratio 0-1`) and dataset size (`20 queries, 64 chunks`); `End-to-End Human Answer Faithfulness` is explicitly marked **Pending Verification (`NOT_RUN`)** (`E-006`).
