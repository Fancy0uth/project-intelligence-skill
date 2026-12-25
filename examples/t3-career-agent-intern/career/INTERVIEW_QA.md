# Technical Interview Probing Q&A: mini-agent-runtime

Every reference answer explicitly separates **Verified Basis**, **Unverified / Honesty Boundary**, and **Discussion / Improvement Direction**.

---

## Q1 (Architecture): Why split `AgentLoop`, `ToolRegistry`, and `ContextWindowManager` instead of one class?
- **Verified Basis (`E-002`, `E-003`, `E-004`)**: Each module owns a single state boundary: `ToolRegistry._tools` owns tool definitions/validation, `ContextWindowManager._messages` owns prompt history/budgeting, and `AgentLoop` owns per-run step control and `tool_history`.
- **Unverified / Honesty Boundary**: No multi-agent concurrency or distributed state persistence is implemented; all state is single-process in-memory (`E-009`).
- **Discussion Direction**: Keeping boundaries clean makes it straightforward to swap `ContextWindowManager` for a token-aware compactor or plug in an MCP tool registry without rewriting `AgentLoop`.

## Q2 (Execution Trace): Walk line-by-line through what happens when the model outputs a tool call for an unregistered tool.
- **Verified Basis (`E-002`, `E-004`, `E-007`)**: In `src/mini_agent/loop.py:59-65`, `AgentLoop.run` sees `action_type == "tool_call"` and calls `self.registry.dispatch(tool_name, args)`. In `src/mini_agent/tools.py:41-44`, `self._tools.get(name)` is `None`, so it returns `ToolResult(tool_name=name, ok=False, error=f"Unknown tool: {name}")`. `AgentLoop` appends it to `tool_history`, adds a `"tool"` message `f"{tool_name} -> ERROR:Unknown tool: {name}"` into context, and continues to the next step (until `final` or `max_steps`).
- **Unverified / Honesty Boundary**: Verified for `ToolRegistry.dispatch` directly in unit tests (`E-007`), while a real LLM's ability to self-correct from that string is untested (`E-009`).
- **Discussion Direction**: Including `available_tools` in the error message or returning structured error codes can improve model recovery rates.

## Q3 (Data Structures): What exact payloads pass between `AgentLoop` and `model_fn`?
- **Verified Basis (`E-003`, `E-004`)**: `AgentLoop` passes `(list[Message], list[str])` where `Message` is a frozen dataclass `(role, content)` (`context.py:9-11`) and `list[str]` is sorted registered tool names (`tools.py:38-39`). `model_fn` returns an untyped dict with `"type"` (`"final"` or `"tool_call"`).
- **Unverified / Honesty Boundary**: `decision` is not schema-validated; malformed `arguments` only get caught inside `dispatch` (`E-002`, `E-004`).
- **Discussion Direction**: Replacing raw dicts with typed dataclasses or Pydantic discriminated unions would catch protocol drift earlier.

## Q4 (Trade-offs): Why use character count (`max_chars`) instead of exact tokens in `ContextWindowManager`?
- **Verified Basis (`E-003`)**: `ContextWindowManager` tracks `len(m.content)` with zero third-party tokenizer dependencies (`src/mini_agent/context.py:30-37`).
- **Unverified / Honesty Boundary**: Character counts diverge significantly across English vs CJK/code tokens, and if a single newest non-system message exceeds `max_chars`, `kept_reversed` still retains it (`L34-36`), allowing budget overshoot.
- **Discussion Direction**: Inject a `token_counter: Callable[[Message], int]` with a safe fallback and explicit oversized-message truncation policy.

## Q5 (Failure Modes): What happens if `model_fn` returns `{"type": "thought"}` or raises an exception?
- **Verified Basis (`E-004`, `E-007`)**: For `{"type": "thought"}`, `loop.py:67-72` returns immediately with `stopped_reason="invalid_action:thought"` (currently **not** covered by `tests/test_runtime.py`). If `model_fn` itself raises an exception, `AgentLoop.run` does **not** catch it—it propagates out.
- **Unverified / Honesty Boundary**: Neither `invalid_action` nor `model_fn` network/timeout exceptions are tested (`E-007`, `E-009`).
- **Discussion Direction**: Wrap `model_fn` with bounded exponential backoff for transient provider errors while failing fast on schema/auth errors.

## Q6 (Validation & Dependencies): `pyproject.toml` lists `pydantic>=2.0`, yet `tools.py` only checks `required_args`. Why?
- **Verified Basis (`E-002`, `E-005`)**: `pyproject.toml:6-8` declares `pydantic>=2.0`, but zero source files import it; `ToolRegistry.dispatch` only checks `isinstance(arguments, dict)` and missing required keys (`tools.py:45-53`).
- **Unverified / Honesty Boundary**: Because no ADR or commit history explains this, treat it honestly as an unfinished/unused dependency rather than fabricating a reason.
- **Discussion Direction**: Either remove the unused dependency to keep the package truly zero-dependency, or attach a Pydantic model per `ToolSpec` for strict argument type/constraint validation.

## Q7 (Observability & Evaluation): How would you test and evaluate this agent if connected to a real LLM?
- **Verified Basis (`E-007`, `E-009`)**: Today only 3 deterministic unit tests and a scripted CLI exist; no telemetry or offline eval suite is implemented.
- **Unverified / Honesty Boundary**: Be completely candid that observability and LLM evaluation are **not** built in this repo yet.
- **Discussion Direction**: Emit structured JSONL traces per step (`step`, `prompt_chars`, `tool_name`, `ok`, `latency_ms`, `stopped_reason`) and build a fixed offline benchmark measuring task success rate, invalid tool call rate, and average steps-to-completion.

## Q8 (Personal Attribution): Which parts of this repo did *you* build vs AI tools or teammates?
- **Verified Basis**: Pending candidate input in `CONTRIBUTION_CHECK.md`.
- **Coaching Rule**: State your exact personal actions honestly (design choices, manual edits, debugging, tests written/verified). Never claim solo authorship of AI-generated code you cannot trace or modify live.
