#!/usr/bin/env python3
"""Isolated teaching demo for M1: Tool error observation & self-correction loop.

Isolated from tests/fixtures/mini-agent-runtime (does not modify target repo).
Simplification vs real repo: omits ContextWindowManager pruning to focus purely
on ToolRegistry validation -> ERROR observation -> next-step recovery.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class MiniTool:
    name: str
    required_args: tuple[str, ...]
    handler: Callable[[dict[str, Any]], Any]


def dispatch(tools: dict[str, MiniTool], name: str, args: dict[str, Any]) -> tuple[bool, str]:
    spec = tools.get(name)
    if spec is None:
        return False, f"Unknown tool: {name}"
    missing = [k for k in spec.required_args if k not in args]
    if missing:
        return False, f"Missing required arguments: {', '.join(missing)}"
    try:
        return True, str(spec.handler(args))
    except Exception as exc:
        return False, f"Tool execution failed: {exc}"


def run_recovery_demo() -> dict[str, Any]:
    tools = {
        "divide": MiniTool("divide", ("a", "b"), lambda x: float(x["a"]) / float(x["b"])),
    }
    observations: list[str] = []

    # Step 1: intentionally omit required arg 'b'; Step 2: recover after reading ERROR observation
    for step in range(1, 5):
        if step == 1:
            call = ("divide", {"a": 10})
        elif step == 2 and any("Missing required arguments: b" in o for o in observations):
            call = ("divide", {"a": 10, "b": 2})
        else:
            return {"stopped_reason": "completed", "steps": step, "observations": observations}

        ok, msg = dispatch(tools, call[0], call[1])
        observations.append(f"step {step} [{call[0]}] -> {'OK' if ok else 'ERROR'}: {msg}")

    return {"stopped_reason": "max_steps_reached", "steps": 4, "observations": observations}


if __name__ == "__main__":
    result = run_recovery_demo()
    assert result["stopped_reason"] == "completed"
    assert any("ERROR: Missing required arguments: b" in o for o in result["observations"])
    assert any("OK: 5.0" in o for o in result["observations"])
    print("DEMO PASS:", result)
