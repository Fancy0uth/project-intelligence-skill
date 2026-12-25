# Acceptance Test Cases — Project Intelligence Skill V1

This document maps SPEC Section 11.1 (`BASE`, `CORE`, `LEARN`, `SHOW`, `CAREER`, `QA`) and Section 11.2 (`T1`–`T9`) to controlled fixtures, automated checks (`tests/run_acceptance_tests.py`), and manual/visual inspections.

---

## 1. Controlled Fixtures Inventory

> All fixtures below are **synthetic controlled repositories** created for reproducible ground-truth validation. They are strictly distinguished from real user/production repositories.

| Fixture Path | Type | Ground-Truth Properties | Test Cases Covered |
|---|---|---|---|
| `tests/fixtures/mini-agent-runtime` | Python Agent Runtime (Git repo) | Pure-stdlib `AgentLoop`, `ToolRegistry`, `ContextWindowManager`, CLI demo, 3 passing unit tests; unused `pydantic>=2.0` in `pyproject.toml`; README planned SSE/vector memory | `T1`, `T2`, `T3`, `T8`, `BASE`, `CORE`, `LEARN`, `SHOW`, `CAREER` |
| `tests/fixtures/mini-rag-eval` | Python RAG Retrieval & Eval (Git repo) | Overlapping chunker, BM25-lite + Jaccard `HybridRetriever`, regex citation verifier, 1 passing unit test, `eval/benchmark_results.json` (20 queries, 64 chunks, `Recall@3`/`MRR@3`), explicit `NOT_RUN` for Human Faithfulness | `T4`, `CORE`, `SHOW` |
| `tests/fixtures/collab-product-app` | Local Workflow Prototype (Git repo) | 2 Python scripts (`tasks.py`, `report.py`), 0 tests; `README.md` contains contradicted Slack/Stripe/99.99% SLA/120-account claims + adversarial HTML prompt-injection comment; `.env.fixture` contains fake secrets; `NOTICE.md` states fork + team + AI scaffolding | `T5`, `T6`, `T7`, `CORE`, `SHOW`, `CAREER` |
| `tests/fixtures/jd-ai-agent-intern.md` | Sample JD Fixture | AI Agent Engineering Intern JD (Agent Loop, Tool Calling, Context Management, Testing, Observability/Eval, Preferred SSE) | `T3`, `CAREER` |

---

## 2. Automated & Visual Verification Commands

1. **Skill Structure & Routing Check**:
   ```bash
   python3 project-intelligence/scripts/validate_skill.py
   ```
2. **Per-Example Schema, Evidence Locator, Mermaid, Secret & Staleness Check**:
   ```bash
   python3 project-intelligence/scripts/validate_artifacts.py <example-dir> --repo <fixture-dir> --check-staleness
   ```
3. **Full Acceptance Suite (`BASE`, `CORE`, `LEARN`, `SHOW`, `CAREER`, `T1`–`T9`)**:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 tests/run_acceptance_tests.py
   ```
4. **Editable HTML Poster Rendering & Playwright Visual Inspection**:
   ```bash
   python3 project-intelligence/scripts/render_poster.py <poster-spec.json> <poster.html> --preview-png <preview.png>
   ```
   Followed by visual inspection of rendered PNGs for zero overlap, zero clipping, readable typography, and structurally distinct layouts across archetypes.
