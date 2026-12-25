# Pitch Script: mini-agent-runtime (3-Minute Technical / Hackathon Walkthrough)

> **Fact Consistency**: Every statement below aligns 1:1 with `POSTER_CONTENT.md` and `EVIDENCE.json` (`E-001`–`E-009`). No fabricated metrics or unbuilt features are claimed.

## 0:00 – 0:30 | Hook & Problem
Many agent prototypes rely on heavy, opaque frameworks where a hallucinated tool name or runaway loop crashes execution and hides why prompts overflowed. `mini-agent-runtime` isolates the three core runtime responsibilities—loop control, validated tool dispatch, and context-window pruning—into a small, testable pure-stdlib Python architecture (`E-002`–`E-004`).

## 0:30 – 1:30 | Architecture & Real Execution Chain
Walk across the topology on the poster (`S05`):
1. `cli.py:main` initializes a `ContextWindowManager` with a 500-character budget, registers the `add` tool in `ToolRegistry`, and starts `AgentLoop` with `max_steps=4` (`E-001`).
2. On every step, `ContextWindowManager.build_prompt_messages()` pins all `system` messages and drops the oldest non-system turns so the prompt stays bounded while keeping the newest turn (`E-003`).
3. `AgentLoop.run()` calls an injectable `model_fn` callback (`E-004`). When it receives a `tool_call`, `ToolRegistry.dispatch()` checks tool existence, dict structure, and `required_args`, catching any handler exception into a structured `ToolResult(ok=False, error=...)` (`E-002`).
4. Instead of crashing, the error string is fed back into context as a tool observation so the model can recover, while `max_steps` guarantees bounded termination (`E-004`, `E-007`).

## 1:30 – 2:30 | Verified Proof & Honest Boundaries
What is actually verified today:
- All 3 unit tests pass covering unknown tools, missing arguments, system-pinned context pruning, and `max_steps_reached` enforcement (`E-007`).
- Running the local CLI completes `"Compute 19 + 23"` in 2 steps, returning `add -> OK:42.0` within `113/500` characters (`E-008`).
- Equally important is what we do **not** claim yet: the CLI uses a scripted deterministic model rather than a live LLM API, `pydantic` in `pyproject.toml` is not yet wired into argument type validation (`E-005`), and HTTP SSE streaming plus vector memory remain planned (`E-006`, `E-009`).

## 2:30 – 3:00 | Next Steps & Q&A
Next engineering priorities are adding a real LLM provider adapter with retry/rate-limit handling, wiring schema-level argument validation, and building an offline trajectory evaluation suite (`E-005`, `E-009`). Happy to walk through any file in `src/mini_agent/` or test edge cases live.
