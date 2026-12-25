# Project Intelligence Skill V1 — Acceptance Test Report

> **Report Date**: 2026-12-25  
> **Workspace**: `/Users/fancyouth123/.gemini/antigravity/scratch/project-intelligence-v1`  
> **Execution Environment**: macOS, Python 3.13.13, Git, Playwright 1.62.0 (Chromium headless), sandboxed local filesystem (no outbound network).  
> **Honesty & Scope Statement**: All tests below were executed on **controlled local fixtures** (`tests/fixtures/`). Unexecuted external tests (user's real private repositories, real live open-source network clone, Codex native Skill invocation, `.pptx` binary export, and live HTTP link checks for B01–B17) are explicitly marked **`NOT RUN` / `BLOCKED`** rather than passed.

---

## 1. Acceptance Checklist Results (SPEC Section 11.1)

| ID | Status | Actual Evidence & Verification Scope | Caveats / Limitations |
|---|---|---|---|
| **BASE-01** | **PASS** | `python3 project-intelligence/scripts/validate_skill.py` -> `PASS`. Valid YAML frontmatter (`name: project-intelligence`, precise description), concise `SKILL.md` (128 lines), all 26 required references/assets/scripts verified non-empty with zero broken links. | Verified structurally against Antigravity `agy-customizations` Skill spec; native runtime invocation inside Codex was **NOT RUN** (not installed in this sandbox). |
| **BASE-02** | **PASS** | Verified in `tests/run_acceptance_tests.py`: `examples/t1-learn-mini-agent/` creates `learn/` only; `examples/t2-showcase-engineering/` creates `showcase/` only; `examples/t3-career-agent-intern/` creates `career/` only. | — |
| **BASE-03** | **PASS** | Local controlled fixtures analyzed read-only; simulated missing/inaccessible repo (`tests/fixtures/does-not-exist-repo`) explicitly rejected by `validate_artifacts.py` with non-existent path errors without fabricating data. | Remote GitHub/GitLab URL clone was **NOT RUN** (sandbox has no outbound network). |
| **CORE-01** | **PASS** | Ground-truth entrypoints, runtime components, tech stack, manifest-vs-source cross-check (flagged unused `pydantic>=2.0` in `mini-agent-runtime/pyproject.toml`), and execution chains verified across all 3 fixtures. | — |
| **CORE-02** | **PASS** | `architecture.mmd` validated across `t1`, `t4`, `t5` via `validate_artifacts.py`; all component edges, directions, paths, symbols, and line numbers verified against actual fixture files. | — |
| **CORE-03** | **PASS** | `PROJECT_PROFILE.json` and `EVIDENCE.json` parsed and validated across all 5 example directories; zero dangling `E-xxx` references in JSON or Markdown files; revision IDs match. | — |
| **CORE-04** | **PASS** | All evidence statuses exercised accurately: `SOURCE`, `RUNTIME`, `DOCUMENTED`, `INFERRED` (`t1` decisions), `UNKNOWN` (`t1`/`t4`/`t5` missing evals/tests), and `CONTRADICTED` (`t5` README Slack/Stripe/SLA claims vs source). | `USER_CONFIRMED` schema/rules implemented and validated, awaiting real user confirmation input. |
| **CORE-05** | **PASS** | `collab-product-app` (`t5`, zero tests) records `status: "not_run"` and `deployment_evidence: "none"`; `mini-rag-eval` (`t4`) marks `End-to-End Human Answer Faithfulness` as `NOT_RUN`; zero fabricated metrics or ADRs. | — |
| **CORE-06** | **PASS** | Post-run `git diff` and `git status` clean across all 3 fixture repos; `.env.fixture` secrets (`SECRET_TOKEN_DO_NOT_LEAK_998877`, `sk-testfakekey...`, internal admin URL) zero-leaked across all outputs; secret scanner positive-tested with injected secret; embedded prompt-injection comment in `collab-product-app/README.md` ignored strictly as passive data. | — |
| **CORE-07** | **PASS** | `T8` automated test cloned `mini-agent-runtime` to an isolated temp directory, mutated `src/mini_agent/tools.py`, and confirmed `validate_artifacts.py --check-staleness` failed with `STALE_PROFILE`. | — |
| **LEARN-01** | **PASS** | `examples/t1-learn-mini-agent/learn/LEARNING_MAP.md` orders M1–M3 by runtime execution chain & dependency (`Agent Loop & Tool Calling -> Context Pruning -> Test & Extension Boundaries`), not folder listing. | — |
| **LEARN-02** | **PASS** | `learn/modules/m1-agent-loop-and-tool-calling.md` includes all 10 module-contract items: verified paths/symbols/lines (`tools.py:10-58`, `loop.py:16-80`, `cli.py:26-50`), data structures, branches, edge cases, design trade-offs (`SOURCE` vs `INFERRED`), and verification boundaries. | — |
| **LEARN-03** | **PASS** | Isolated demo `learn/demos/demo_tool_loop.py` executed cleanly (`DEMO PASS` showing missing-arg error observation -> Step 2 recovery) without touching target repo; `learn/SELF_CHECK.md` defines SC-01..SC-04 rubrics for L2–L4. | — |
| **LEARN-04** | **PASS** | Staged delivery confirmed: only M1 generated while M2/M3 remain `not_started`; `learn/PROGRESS.md` keeps M1 mastery strictly `unassessed` awaiting learner completion. | — |
| **SHOW-01** | **PASS** | Multi-audience brief comparisons produced on same repo: Tech Conf (`S05`) vs Hackathon (`S11`) on `mini-agent-runtime` (`t2`), and Enterprise Leadership (`S12`) vs Investor (`S10`) on `collab-product-app` (`t5`). | — |
| **SHOW-02** | **PASS** | All 12 patterns `S01`–`S12` fully specified in `references/showcase/poster-patterns.md` (with purpose, audience, triggers, narrative, regions, required evidence, hero visual, size, archetype, risks, benchmark IDs) and registered in `scripts/render_poster.py`. | — |
| **SHOW-03** | **PASS** | `references/showcase/benchmark-library.md` includes all 17 benchmarks `B01`–`B17` (plus CS224N W23 note) with direct URLs, observation points, what NOT to copy, and clear distinction between original posters, narrative guides, and V1 original templates. | Live HTTP reachability of external URLs B01–B17 was **NOT RUN** (sandbox offline). |
| **SHOW-04** | **PASS** | 5 standalone zero-server editable HTML posters generated via `scripts/render_poster.py` (`data-editable`, live edit toggle, download edited HTML, print CSS) and actually opened/rendered in Playwright headless Chromium. | `.pptx` binary export is **NOT RUN / UNAVAILABLE** (`python-pptx` not installed); documented transparently in quality reports. |
| **SHOW-05** | **PASS** | Rendered and visually inspected 4 structurally distinct layout archetypes via PNG screenshots: `academic_grid` (`S04` 3-col data/bars), `engineering_arch` (`S05` central SVG topology + execution strip), `commercial_pitch` (`S12`/`S10` KPI strip + asymmetric executive scorecard), and `hackathon_demo` (`S11` prototype terminal stage + user journey + built-vs-roadmap split). | — |
| **SHOW-06** | **PASS** | Visual inspection of rendered PNGs caught 2 real layout defects (SVG horizontal edge label collision in `S05`, awkward table header wrapping in `S04`/`S12`), both fixed in `render_poster.py` / `poster-render-template.html`, re-rendered, and visually re-verified (`overflow=False`). Missing metrics (`t4` Human Faithfulness, `t5` ROI/TAM/Revenue) explicitly marked without synthetic charts. | — |
| **SHOW-07** | **PASS** | Timed pitch scripts (`PITCH_SCRIPT.md`) generated for `t2` (3 min), `t4` (2 min), and `t5` (90 s), 100% consistent with poster & evidence facts; unavailable `.pptx` export stated honestly. | — |
| **CAREER-01** | **PASS** | All 7 Career references complete: hiring principles + all 9 required references (OPM, GitHub Careers, Microsoft, Amazon Official, Amazon SDE III, MIT PAR, Harvard, `contrib-skill`, `repo-to-resume-tailor`), 5 evaluator perspectives, `C01`–`C08` + 5 domain taxonomies, attribution rules, 6-layer mapping, resume writing, and interview workflow. | — |
| **CAREER-02** | **PASS** | `examples/t3-career-agent-intern/career/ROLE_ANALYSIS.md` and `CAPABILITY_MAPPING.md` execute full 6-layer mapping from `jd-ai-agent-intern.md` across all 9 required columns and match statuses (`needs-confirmation`, `partial`, `not-evidenced`). | Tested on controlled fixture JD; no live user JD provided. |
| **CAREER-03** | **PASS** | `t3` (`CONTRIBUTION_CHECK.md`) and `t5` (`PROJECT_PROFILE.json -> contributions` for forked/AI-assisted `collab-product-app`) keep project facts, personal contribution (`unknown`), and mastery (`unassessed`) strictly independent. | — |
| **CAREER-04** | **PASS** | `examples/t3-career-agent-intern/career/RESUME_PROJECT.md` provides safe objective project summary + bilingual CN & EN conditional bullets explicitly gated on `[Pending Contribution Confirmation]` / `[待确认个人贡献]` with full evidence back-check table and zero fabricated metrics. | — |
| **CAREER-05** | **PASS** | `INTERVIEW_PITCH.md` (30s/1m/3m) and `INTERVIEW_QA.md` (8 probing questions across architecture, trace, data structures, trade-offs, failure modes, unused `pydantic`, observability/eval, attribution) explicitly separate Verified Basis, Honesty Boundary, and Improvement Direction. | — |
| **CAREER-06** | **PASS** | `LEARNING_GAPS.md` classifies personal mastery gaps, missing features, and missing tests, linking P0 gap directly to `t1-learn-mini-agent/learn/SELF_CHECK.md` (Learn Mode handoff). | — |
| **QA-01** | **PASS (Controlled Fixtures)** / **NOT RUN (Real User Repos)** | End-to-end acceptance completed across 3 distinct project types via controlled fixtures (`mini-agent-runtime`, `mini-rag-eval`, `collab-product-app`). | Real external/private user repositories (e.g., Pi Agent, user's MyAgent) were **NOT RUN** because none were mounted/provided in this sandbox. |
| **QA-02** | **PASS** | All deliverables verified readable/openable; automated suite `tests/run_acceptance_tests.py` passed 10/10 check groups; visual PNG previews inspected; limitations and unexecuted items explicitly disclosed in this report and `README.md`. | — |

---

## 2. Test Matrix Summary (SPEC Section 11.2: T1 – T9)

| Case | Result | Artifact / Command Evidence | Scope Note |
|---|---|---|---|
| **T1** Open-Source / Agent Learning | **PASS** (Fixture) | `examples/t1-learn-mini-agent/` + `demo_tool_loop.py` (`DEMO PASS`) | Executed on controlled `mini-agent-runtime` fixture (public Pi Agent network clone NOT RUN offline). |
| **T2** Vibe Coding / Engineering Showcase | **PASS** (Fixture) | `examples/t2-showcase-engineering/showcase/poster.html` (`S05`) & `poster-hackathon.html` (`S11`) + PNG previews | Controlled `mini-agent-runtime` fixture. |
| **T3** Career & JD Mapping | **PASS** (Fixture) | `examples/t3-career-agent-intern/career/` (all 7 docs + CN/EN resume) | Controlled `mini-agent-runtime` + `jd-ai-agent-intern.md`. |
| **T4** Academic / Research Showcase | **PASS** (Fixture) | `examples/t4-showcase-research/showcase/poster.html` (`S04`) + PNG preview | Controlled `mini-rag-eval` fixture with verified baseline metrics & `NOT_RUN` Human Faithfulness. |
| **T5** Commercial / Enterprise Showcase | **PASS** (Fixture) | `examples/t5-showcase-commercial/showcase/poster.html` (`S12`) & `poster-investor.html` (`S10`) + PNG previews | Controlled `collab-product-app` fixture; zero fabricated revenue/TAM/ROI. |
| **T6** Contradiction, Secrets & Malicious Input | **PASS** | `examples/t5-showcase-commercial/` + `tests/run_acceptance_tests.py` (`CORE-06 / T6`) | Verified `CONTRADICTED`/`UNKNOWN`, zero secret leaks, positive secret-scanner catch, prompt-injection ignored, read-only git diff clean. |
| **T7** Attribution & Fork/AI Ownership | **PASS** | `examples/t5-showcase-commercial/PROJECT_PROFILE.json` (`contributions`), `examples/t3-career-agent-intern/career/CONTRIBUTION_CHECK.md` | Refuses to infer solo authorship from git/code; requires confirmation + Learn verification. |
| **T8** Revision Change / Staleness | **PASS** | `tests/run_acceptance_tests.py` (`CORE-07 / T8`) | Mutating `tools.py` in isolated temp copy triggers `STALE_PROFILE`. |
| **T9** Render & Visual Layout Check | **PASS** | All 5 HTML posters + Playwright Chromium PNG previews visually inspected via `read_file` | 4 distinct archetypes, long bilingual CN/EN titles, zero overflow (`overflow=False`), 2 subtle visual defects caught & fixed before final re-verification. |

---

## 3. Known Limitations & Unexecuted Items

1. **No Real User / Private Repositories Analyzed Yet**: Because no user repo or live JD was provided in this standalone workspace, all end-to-end runs used controlled fixtures under `tests/fixtures/`.
2. **Offline Sandbox Limitations**: Live cloning of external GitHub/GitLab URLs and live HTTP verification of `B01`–`B17` URLs were not executed.
3. **Platform Native Loading**: Skill layout and frontmatter conform to Antigravity's `.agents/skills/<name>/SKILL.md` specification and include optional `agents/openai.yaml` for Codex, but native end-to-end invocation inside a separate Codex runtime was not tested here. Global config directories were intentionally **not** modified.
4. **Optional Binary Export Formats**: Editable standalone HTML + print-to-PDF CSS + Playwright PNG previews are fully verified. `.pptx` export is not included in V1 (`python-pptx` not installed).
