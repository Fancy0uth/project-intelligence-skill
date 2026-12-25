# Layered Interview Pitches: mini-agent-runtime

> **Reminder**: Confirm your exact personal contribution in `CONTRIBUTION_CHECK.md` before replacing `[my confirmed scope]` phrases with first-person ownership statements.

## 1. 30-Second Elevator Pitch (Recruiter Screen)
`mini-agent-runtime` is a lightweight Python agent runtime focused on the three reliability primitives behind tool-using agents: a step-bounded `AgentLoop`, a validated `ToolRegistry` that turns tool failures into structured observations, and a system-pinned `ContextWindowManager` (`E-002`–`E-004`). Rather than relying on a black-box framework, it decouples the model interface via an injectable callback so tool errors, pruning, and stop conditions are verified deterministically with local unit tests (`E-007`, `E-008`).

## 2. 1-Minute Overview (Standard Interview Opener)
When building tool-using agents, small bugs—like a hallucinated tool name, missing argument, or unbounded prompt history—can easily crash runs or loop forever. In `mini-agent-runtime` (`[state confirmed personal role]`), the runtime is split into three small, pure-stdlib Python modules (`E-002`–`E-004`):
- `AgentLoop` enforces a hard `max_steps` cap and explicit `stopped_reason` values (`E-004`),
- `ToolRegistry.dispatch` checks tool existence and required keys and catches exceptions into `ToolResult(ok=False)` so errors become context observations (`E-002`), and
- `ContextWindowManager` pins system prompts while trimming the oldest turns to stay within `max_chars` (`E-003`).
Currently it is a locally tested runtime (`3/3` unit tests and a 2-step scripted CLI demo pass, `E-007`, `E-008`)—not a live production service—and the next steps I'd prioritize are real LLM provider adapters, Pydantic type validation, and offline trajectory evaluation (`E-005`, `E-009`).

## 3. 3-Minute Deep Walkthrough (Technical / Hiring Manager)
1. **Problem & Boundary (0:00–0:35)**: Isolate core agent control-loop mechanics into an inspectable, offline-testable Python library without heavy framework coupling (`E-001`–`E-004`).
2. **Architecture & Execution Chain (0:35–1:40)**: Walk through `cli.py:main` (`L33-50`) -> `AgentLoop.run` (`loop.py:40-80`) -> `ContextWindowManager.build_prompt_messages` (`context.py:26-39`) -> injected `model_fn` -> `ToolRegistry.dispatch` (`tools.py:41-58`) -> `RunResult` (`E-001`–`E-004`).
3. **Key Decisions & Trade-offs (1:40–2:25)**:
   - Returning `ToolResult(ok=False)` instead of raising keeps the loop recoverable, at the cost of needing structured error logging so broad `except Exception` doesn't hide bugs (`E-002`, `E-004`).
   - Injectable `model_fn` enables fast deterministic testing (`0.000s` unittest runs), while deferring live LLM retry/rate-limit handling (`E-007`, `E-009`).
4. **Verification & Honest Gaps (2:25–3:00)**: 3 unit tests and CLI smoke run pass (`E-007`, `E-008`); gaps include unused `pydantic` dependency (`E-005`), character-vs-token budgeting (`E-003`), untested `invalid_action` branch (`E-007`), and missing observability/eval harness (`E-009`).
