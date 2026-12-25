"""Bounded Agent Loop coordinating model decisions, tool calls, and context updates."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from .context import ContextWindowManager, Message
from .tools import ToolRegistry, ToolResult


ModelDecisionFn = Callable[[list[Message], list[str]], dict[str, Any]]


@dataclass
class RunResult:
    final_answer: str
    steps_taken: int
    stopped_reason: str
    tool_history: list[ToolResult] = field(default_factory=list)


class AgentLoop:
    """Executes iterative Thought -> Action(Tool) -> Observation cycles with a hard step cap."""

    def __init__(
        self,
        registry: ToolRegistry,
        context: ContextWindowManager,
        model_fn: ModelDecisionFn,
        max_steps: int = 5,
    ) -> None:
        if max_steps < 1:
            raise ValueError("max_steps must be >= 1")
        self.registry = registry
        self.context = context
        self.model_fn = model_fn
        self.max_steps = max_steps

    def run(self, user_goal: str) -> RunResult:
        self.context.add("user", user_goal)
        tool_history: list[ToolResult] = []

        for step in range(1, self.max_steps + 1):
            prompt_messages = self.context.build_prompt_messages()
            decision = self.model_fn(prompt_messages, self.registry.list_names())
            action_type = decision.get("type")

            if action_type == "final":
                answer = str(decision.get("content", ""))
                self.context.add("assistant", answer)
                return RunResult(
                    final_answer=answer,
                    steps_taken=step,
                    stopped_reason="completed",
                    tool_history=tool_history,
                )

            if action_type == "tool_call":
                tool_name = str(decision.get("name", ""))
                args = decision.get("arguments")
                result = self.registry.dispatch(tool_name, args)
                tool_history.append(result)
                obs = f"OK:{result.output}" if result.ok else f"ERROR:{result.error}"
                self.context.add("tool", f"{tool_name} -> {obs}")
                continue

            return RunResult(
                final_answer="",
                steps_taken=step,
                stopped_reason=f"invalid_action:{action_type}",
                tool_history=tool_history,
            )

        return RunResult(
            final_answer="",
            steps_taken=self.max_steps,
            stopped_reason="max_steps_reached",
            tool_history=tool_history,
        )
