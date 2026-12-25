# Gap Analysis & Learn-Mode Action Plan: mini-agent-runtime -> AI Agent Intern

| Gap ID | Gap Category | Related JD Requirement | Current State (`E-xxx`) | Recommended Action (Connected to Learn Mode) | Priority |
|---|---|---|---|---|---|
| GAP-01 | **Personal Mastery Unassessed** | JD-01, JD-02, JD-03 | `mastery_status: unassessed`; `contribution_status: unknown` | Complete `CONTRIBUTION_CHECK.md` + run Learn Mode `t1-learn-mini-agent/learn/SELF_CHECK.md` (SC-01..SC-04) to verify **L3/L4** on `loop.py` & `tools.py`, then unlock Learn **M2** (`context.py`). | **P0 (Before Resume Submission)** |
| GAP-02 | **Missing Project Feature + Evidence** | JD-05 (Observability & Offline Eval) | `not-evidenced` (`E-009`): no structured trace logging or eval harness | Add a minimal JSONL step-trace logger + 10-case offline task evaluation script measuring completion rate & tool error recovery. | **P1 (High JD Impact)** |
| GAP-03 | **Partial Implementation** | JD-02 (Tool Schema Validation) | `partial` (`E-002`, `E-005`): `pydantic` declared unused; key-presence check only | Wire real type/schema validation per `ToolSpec` (or explicitly remove unused `pydantic`) and add unit tests for bad argument types. | **P1** |
| GAP-04 | **Missing Test Evidence** | JD-04 (Failure Path Tests) | `partial` (`E-007`): `invalid_action` and handler-exception paths lack unit tests | Add regression tests in `tests/test_runtime.py` (in your own working repo copy) covering `invalid_action` and tool exceptions. | **P2** |
| GAP-05 | **Missing Live Provider Adapter** | JD-06 (`INFERRED`) & JD-07 (Preferred) | `not-evidenced` (`E-006`, `E-009`): scripted model only; no streaming SSE | Implement a clean provider adapter with timeouts/retries; treat SSE streaming as optional stretch after P0–P2. | **P2** |
