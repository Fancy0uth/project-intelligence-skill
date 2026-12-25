# Role Analysis: AI Agent Engineering Intern

- **Target Role**: AI Agent Engineering Intern (Applied AI Team)
- **Source JD**: `tests/fixtures/jd-ai-agent-intern.md`
- **Seniority Calibration**: Internship level — evaluate solid Python engineering, clear execution understanding, debugging/testing habits, and learning velocity (do **not** apply Senior SDE III system-scale thresholds).

---

## 1. Reverse-Extracted Job Demands & Competency Map

| Job Demand ID | Concrete Work Task from JD | Requirement Tier | General Competency | AI Agent Domain Competency |
|---|---|---|---|---|
| JD-01 | Implement & maintain iterative Agent Loop with stop conditions & error recovery | Hard Requirement | `C02`, `C03`, `C04` | Agent Loop control, stopping criteria, error recovery |
| JD-02 | Design & validate Tool Calling schemas, argument checking, and safe dispatch | Hard Requirement | `C02`, `C03` | Tool Calling, schema registration, argument validation |
| JD-03 | Build context-window management & truncation/compaction within prompt budget | Hard Requirement | `C03`, `C04` | Context Management & prompt budget control |
| JD-04 | Write automated unit & integration tests for agent trajectories and tool failures | Hard Requirement | `C05`, `C06` | Agent trajectory & failure-path testing |
| JD-05 | Instrument structured logging/observability & run offline task-success evaluations | Hard Requirement | `C06`, `C07` | Observability & offline agent evaluation |
| JD-06 | Handle real LLM API integration, rate limits, malformed tool outputs *(INFERRED from "tool-using LLM agents for internal developer workflows")* | `INFERRED` | `C05`, `C06` | LLM API protocols, retry/fallback handling |
| JD-07 | Streaming responses (SSE/WebSockets) or multi-agent orchestration | Preferred | `C02`, `C08` | Streaming protocols / orchestration |

---

## 2. Evaluator Priority Notes (`evaluator-model.md`)

- **Recruiter / Screen**: Looks for direct match on Python + Agent Loop / Tool Calling / Context Management + honest internship scope.
- **Hiring Manager / Tech Interviewer**: Will probe whether the candidate genuinely understands loop termination, tool validation edge cases, testing rigor, and real limitations (e.g., scripted vs live LLM, unused `pydantic`).
