# Module M1: Agent Loop & Validated Tool Calling

- **Objectives**: Reach **L3 (Can Explain)** and **L4 (Can Modify)** on how `AgentLoop` coordinates model decisions with `ToolRegistry.dispatch` and converts tool failures into recoverable observations.
- **Prerequisites**: Basic Python dataclasses, callables, and exception handling.
- **Evidence Basis**: `E-001`, `E-002`, `E-004` (`SOURCE`); `E-007`, `E-008` (`RUNTIME`); `E-009` (`UNKNOWN` for live LLM adapters).

---

## 1. Role in Architecture & Business Flow

In `../architecture.mmd`, `AgentLoop` is the central controller. Instead of letting a model execute arbitrary functions directly, it forces every action through a bounded loop (`max_steps`) and a single validated gatekeeper (`ToolRegistry.dispatch`), feeding both successes and errors back into conversation state (`E-002`, `E-004`).

---

## 2. Source Reading Order

1. `src/mini_agent/tools.py:ToolSpec,ToolResult` (`L10-L22`) — Immutable contracts for tool definitions and outcomes (`E-002`).
2. `src/mini_agent/tools.py:ToolRegistry.register,dispatch` (`L31-L58`) — Name lookup, required-key checking, and exception wrapping (`E-002`).
3. `src/mini_agent/loop.py:RunResult,AgentLoop.run` (`L16-L80`) — Step cap, `final` vs `tool_call` vs `invalid_action` branching, and observation append (`E-004`).
4. `src/mini_agent/cli.py:scripted_model,main` (`L26-L50`) — Concrete 2-step wiring example (`E-001`).

---

## 3. Inputs, Outputs & Key Data Structures

- **`ToolSpec`**: `(name: str, description: str, required_args: tuple[str, ...], handler: Callable[[dict], Any])` (`E-002`).
- **Model Decision Payload**: Expected dict with `"type": "final"` (`"content"`) or `"type": "tool_call"` (`"name"`, `"arguments"`) (`E-004`).
- **`ToolResult`**: `(tool_name: str, ok: bool, output: Any = None, error: str | None = None)` (`E-002`).
- **`RunResult`**: `(final_answer: str, steps_taken: int, stopped_reason: str, tool_history: list[ToolResult])` (`E-004`).

---

## 4. Guided Walkthrough & Core Mechanism

1. `AgentLoop.run(user_goal)` appends `("user", user_goal)` to `ContextWindowManager`, then loops `step` from `1` to `max_steps` (`src/mini_agent/loop.py:40-44`) (`E-004`).
2. On each iteration, it pulls a pruned prompt via `self.context.build_prompt_messages()` and passes `(prompt_messages, self.registry.list_names())` into the injected `model_fn` (`L45-L46`) (`E-004`).
3. If `action_type == "final"`, it records the assistant turn and exits with `stopped_reason="completed"` (`L49-L57`) (`E-004`).
4. If `action_type == "tool_call"`, it delegates to `ToolRegistry.dispatch(tool_name, args)`:
   - Unknown name -> `ToolResult(ok=False, error="Unknown tool: ...")` (`tools.py:42-44`)
   - Non-dict arguments -> `ToolResult(ok=False, error="Arguments must be a dict")` (`tools.py:45-46`)
   - Missing `required_args` -> `ToolResult(ok=False, error="Missing required arguments: ...")` (`tools.py:47-53`)
   - Handler exception -> caught and returned as `ToolResult(ok=False, error="Tool execution failed: ...")` (`tools.py:54-58`) (`E-002`).
5. `AgentLoop` appends `f"{tool_name} -> OK:{output}"` or `ERROR:{error}` as a `"tool"` message and continues to the next step (`loop.py:59-65`) (`E-004`).

---

## 5. Branches, Loops, Edge Cases & Limitations

- **Termination Guarantee**: Hard loop bound `max_steps` returns `stopped_reason="max_steps_reached"` (verified by `test_agent_loop_completes_and_enforces_max_steps`, `E-007`).
- **Invalid Action Branch**: Any `decision.get("type")` other than `"final"` or `"tool_call"` exits immediately with `stopped_reason=f"invalid_action:{action_type}"` (`loop.py:67-72`). **Note**: Not covered by current unit tests (`E-007`).
- **Missing Type Validation**: Passing `{"a": "not-a-number", "b": 2}` passes `required_args` check and only fails inside the handler (`float("not-a-number")`), returning `Tool execution failed` (`E-002`, `E-005`).

---

## 6. Design Decisions & Trade-offs

- **Observed Choice (`SOURCE`)**: `dispatch()` returns `ToolResult(ok=False)` instead of raising exceptions (`E-002`).
- **Hypothesis (`INFERRED`)**: Keeps the agent loop alive so an LLM can read the error observation and self-correct arguments on the next step.
- **Trade-off**: Broad `except Exception` prevents crashes during tool runs, but can hide unintended developer bugs unless structured logging or error categorization is added.

---

## 7. Isolated Minimal Practice Demo

- **Demo File**: `../demos/demo_tool_loop.py` (completely isolated; target fixture repo untouched).
- **Differences from Real Implementation**: Uses an inline 2-tool demo (`divide` and `lookup`) with a scripted recovery model that intentionally triggers a missing-argument error on Step 1, reads the `ERROR:` observation, and retries successfully on Step 2. Simplifies out `ContextWindowManager` pruning.
- **Run Command**: `python3 learn/demos/demo_tool_loop.py`

---

## 8. Active Mastery Checks ("Explain / Modify / Verify")

1. **Explain (L3)**: Why does `ToolRegistry.dispatch` return `ToolResult(ok=False, ...)` instead of raising `KeyError`/`ValueError` directly to the caller? What is the downside?
2. **Trace New Input (L2/L3)**: Trace what `AgentLoop.run("divide 10 by 0")` returns if `max_steps=2` and the model keeps calling `divide(a=10, b=0)` without self-correcting. Specify exact `stopped_reason`, `steps_taken`, and `tool_history` length.
3. **Modify & Verify (L4)**: Edit `learn/demos/demo_tool_loop.py` (NOT the original repo!) to reject empty string arguments (e.g., `""`) in addition to missing keys, and add an assertion proving the new error observation works.

---

## 9. Verification Boundaries

- **Verified via `SOURCE`**: `src/mini_agent/tools.py`, `src/mini_agent/loop.py`, `src/mini_agent/cli.py` (`E-001`, `E-002`, `E-004`).
- **Verified via `RUNTIME`**: 3 unit tests (`E-007`), CLI smoke run (`E-008`), and isolated teaching demo.
- **Unverified / `UNKNOWN`**: Real LLM tool-call retry reliability, `invalid_action` branch unit test coverage, and concurrent tool calls (`E-007`, `E-009`).
