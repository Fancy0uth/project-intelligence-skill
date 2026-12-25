# General & Domain Competency Model

## 1. General Engineering Competencies (C01 – C08)

| ID | Competency | Observable Diagnostic Question | High-Signal Evidence Types |
|---|---|---|---|
| **C01** | Problem & Requirements Framing | How did you define requirements, user needs, constraints, and priorities? | Problem statement, acceptance criteria, PRD, scoped task breakdown |
| **C02** | System Design | How did you decompose components, define interfaces, and manage boundaries? | Verified architecture diagram, interface contracts, module separation, real ADRs |
| **C03** | Technical Implementation | How did you turn designs into working, maintainable code? | Real source paths, execution chains, clean data structures, runnable code |
| **C04** | Technical Decisions & Trade-offs | Why choose Approach A over B, and what did it cost? | Documented design notes, comparative experiments, user-confirmed rationales, explicit limitations |
| **C05** | Debugging & Root-Cause Resolution | How did you diagnose failures, isolate root causes, and verify fixes? | Issue traces, diffs, reproduction commands, logs, regression tests |
| **C06** | Engineering Verification & Evaluation | How did you verify correctness, edge cases, failure modes, and metrics? | Test suites, executed verification runs, benchmark configs & measured results |
| **C07** | Project Delivery | How did you drive the system to a usable, shippable outcome? | Runnable MVP/demo, release artifacts, documentation, deployment evidence (when real) |
| **C08** | Learning & Transfer | How did you ramp up on unfamiliar tech and apply it to new tasks? | Independent reproduction, targeted code modifications, documented learning/migration |

*Note*: Cross-functional collaboration and communication can be recorded as supplementary behavioral competencies when backed by real user-confirmed scenarios—never inferred solely from git logs.

---

## 2. Extensible Domain Competency Taxonomies

> These are starting taxonomies, **not** mandatory checklists for every role. Always prioritize the actual JD when provided.

| Target Track | Representative Domain Competencies |
|---|---|
| **AI Agent Engineer** | LLM API & message protocols, Agent Loop control & stop conditions, Tool Calling / schema registration / validation, state & orchestration, Context Window management & compaction, Memory design, error/retry/fallback handling, evaluation & observability |
| **RAG Engineer** | Document ingestion & parsing, Chunking strategies, Embedding pipelines, indexing, keyword/vector/hybrid retrieval, Reranking, context assembly, grounded generation, citation verification, retrieval & answer evaluation |
| **Backend Engineer** | API contracts & validation, database modeling & transactions, caching, async/concurrency, error handling & idempotency, auth/security, observability, deployment & automated testing |
| **ML Engineer** | Data cleaning & leak-free splitting, feature engineering, training loops, experiment tracking & metric selection, error analysis, serving/deployment, model monitoring |
| **Full-Stack Engineer** | Frontend/backend contracts, client state & UX flows, API design, persistence, auth/security, end-to-end testing, cohesive feature delivery |

---

## 3. JD Reverse-Extraction Rules

When a target JD is supplied:
1. Extract concrete **job tasks** (what the person will actually build/maintain/debug), **hard requirements**, **preferred qualifications**, and **domain context**.
2. Tag implicit work tasks inferred from the JD explicitly as `INFERRED`.
3. Map each job task to relevant `C01–C08` + domain competencies.
4. **Prohibitions**: Never optimize for fake "ATS keyword scores", stuff unrelated tech buzzwords, or treat a missing JD as verified company alignment (when no JD is supplied, use the general track taxonomy and state *"No company-specific JD verified"*).
