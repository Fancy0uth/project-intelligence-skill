# Learning Map: mini-agent-runtime

- **Learning Goal**: Deeply understand Agent Loop, Tool Calling, and Context Management mechanics so you can trace, modify, and explain them cleanly.
- **Target Scope**: Core runtime execution path (`cli.py` -> `loop.py` -> `tools.py` & `context.py`)
- **Assumed Baseline**: Comfortable with Python classes/dataclasses; building mental model of Agent runtime internals.
- **Recommended Target Mastery**: **L3 (Can Explain)** for all three modules, **L4 (Can Modify)** on M1 (`Tool Calling & Agent Loop`).
- **Source Profile Revision**: `3628b5c59733831621e68195ed54d30876351e01` (`../PROJECT_PROFILE.json`)

---

## 1. Global Mental Model

- **What it does**: Runs a synchronous, step-bounded `Thought -> Tool Call -> Observation` loop over an injectable model callback, keeping system instructions pinned inside a fixed character budget (`E-001`–`E-004`).
- **Macro Architecture**: See `../architecture.mmd`.
- **Primary Entrypoint**: `src/mini_agent/cli.py:main` (`L33-L50`) (`E-001`).
- **Verified Local Commands (`RUNTIME`)**:
  - `python3 -m unittest discover -s tests -v` (`E-007`, 3/3 passed)
  - `PYTHONPATH=src python3 -m mini_agent.cli "Compute 19 + 23"` (`E-008`, 2 steps -> `42.0`)

---

## 2. Execution-Driven Learning Route (Ordered by Runtime Flow & Dependency)

| Order | Module | Prerequisite | Execution Chain Covered | Source Anchor | Target Level |
|---|---|---|---|---|---|
| **M1** | Agent Loop & Validated Tool Calling | None | `cli.main -> AgentLoop.run -> ToolRegistry.dispatch -> ToolResult feedback` | `src/mini_agent/loop.py:40-80`, `src/mini_agent/tools.py:25-58` (`E-002`, `E-004`) | L3 / L4 |
| **M2** | Pinned-System Context Window Pruning | M1 | `AgentLoop.run -> ContextWindowManager.build_prompt_messages -> stats` | `src/mini_agent/context.py:14-48` (`E-003`) | L3 |
| **M3** | Test Harness & Extension Boundaries (Schema Validation / Live Model Adapter) | M1, M2 | `tests/test_runtime.py` + gap analysis (`pyproject.toml` unused `pydantic`) | `tests/test_runtime.py:12-53`, `pyproject.toml:6-8` (`E-005`, `E-007`) | L3 / L4 |

---

## 3. Staged Pacing Note

Per Learn Mode rules, **only M1** has been generated below (matching the explicit Tool Calling / Agent Loop focus). M2 and M3 remain queued until you complete M1's self-check or explicitly request them.
