# Project Profile: mini-agent-runtime

> **Repository**: `tests/fixtures/mini-agent-runtime` (controlled fixture)  
> **Revision / Snapshot**: `3628b5c59733831621e68195ed54d30876351e01` (`clean`)  
> **Analyzed At**: `2026-12-25T16:40:00+08:00`  
> **Scope / Depth**: `full-repo` / `deep`

## 1. Project Positioning & Core Capabilities

`mini-agent-runtime` is a lightweight local Python agent runtime separating **bounded loop orchestration**, **validated tool dispatch**, and **character-budget context pruning** (`E-001`–`E-004`).

| ID | Capability | Maturity | Evidence | Limitations |
|---|---|---|---|---|
| F-001 | Tool Registry & Validated Dispatch | `tested_scope` | `E-002`, `E-007` | Checks required argument names only; no JSON Schema type validation |
| F-002 | System-Pinned Context Pruning | `tested_scope` | `E-003`, `E-007` | Character count budget, not model tokens |
| F-003 | Bounded Agent Loop | `tested_scope` | `E-004`, `E-007`, `E-008` | Synchronous single tool call per step; CLI uses scripted model |
| F-004 | HTTP SSE Streaming & Vector Memory | `planned` | `E-006` | Documented as planned; absent from source |

## 2. Verified Technology Stack

| Dependency | Declared In | Actually Used? | Role | Evidence |
|---|---|---|---|---|
| Python stdlib (`dataclasses`, `json`, `unittest`) | `pyproject.toml` | Yes | Complete runtime & unit tests | `E-002`, `E-003`, `E-004` |
| `pydantic>=2.0` | `pyproject.toml` | **No (unused)** | Declared but never imported in `src/` or `tests/` | `E-005` |

## 3. Architecture & Runtime Flow

See `architecture.mmd`. Single-process C4 Component architecture:
- `cli.py:main` (`L33-L50`) wires `ContextWindowManager`, `ToolRegistry`, `scripted_model`, and `AgentLoop` (`E-001`, `E-008`).
- `AgentLoop.run` (`src/mini_agent/loop.py:40-80`) runs `1..max_steps`, fetching pruned prompts from `ContextWindowManager.build_prompt_messages` (`src/mini_agent/context.py:26-39`), calling `model_fn`, dispatching `tool_call` via `ToolRegistry.dispatch` (`src/mini_agent/tools.py:41-58`), and recording tool observations (`E-002`, `E-003`, `E-004`).

## 4. Verification & Limitations

- **Unit Tests (`RUNTIME`)**: `python3 -m unittest discover -s tests -v` -> 3/3 passed (`E-007`).
- **CLI Smoke Run (`RUNTIME`)**: `PYTHONPATH=src python3 -m mini_agent.cli "Compute 19 + 23"` -> `steps_taken=2`, `stopped_reason=completed`, `add -> OK:42.0` (`E-008`).
- **Deployment Evidence**: None. No live LLM API, observability exporter, or offline agent eval suite (`E-009`).
