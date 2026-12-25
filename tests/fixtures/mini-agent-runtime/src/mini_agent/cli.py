"""Local CLI demo for mini-agent-runtime (no external API calls)."""

from __future__ import annotations

import json
import sys

from .context import ContextWindowManager
from .loop import AgentLoop
from .tools import ToolRegistry, ToolSpec


def build_demo_registry() -> ToolRegistry:
    reg = ToolRegistry()
    reg.register(
        ToolSpec(
            name="add",
            description="Add two numbers a and b",
            required_args=("a", "b"),
            handler=lambda args: float(args["a"]) + float(args["b"]),
        )
    )
    return reg


def scripted_model(messages, available_tools):
    if not any(m.role == "tool" for m in messages):
        return {"type": "tool_call", "name": "add", "arguments": {"a": 19, "b": 23}}
    last_tool = [m for m in messages if m.role == "tool"][-1].content
    return {"type": "final", "content": f"Computed result using {available_tools}: {last_tool}"}


def main() -> int:
    goal = " ".join(sys.argv[1:]) or "Compute 19 + 23"
    ctx = ContextWindowManager(max_chars=500)
    ctx.add("system", "You are a concise tool-using assistant.")
    loop = AgentLoop(build_demo_registry(), ctx, scripted_model, max_steps=4)
    res = loop.run(goal)
    print(
        json.dumps(
            {
                "final_answer": res.final_answer,
                "steps_taken": res.steps_taken,
                "stopped_reason": res.stopped_reason,
                "context_stats": ctx.stats(),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
