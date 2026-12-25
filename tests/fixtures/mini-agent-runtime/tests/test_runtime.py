"""Unit tests for mini-agent-runtime."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from mini_agent import AgentLoop, ContextWindowManager, ToolRegistry, ToolSpec


class TestMiniAgentRuntime(unittest.TestCase):
    def test_tool_dispatch_and_controlled_errors(self):
        reg = ToolRegistry()
        reg.register(ToolSpec("mul", "Multiply", ("x", "y"), lambda a: a["x"] * a["y"]))
        ok_res = reg.dispatch("mul", {"x": 3, "y": 4})
        self.assertTrue(ok_res.ok)
        self.assertEqual(ok_res.output, 12)

        unknown = reg.dispatch("missing_tool", {})
        self.assertFalse(unknown.ok)
        self.assertIn("Unknown tool", unknown.error or "")

        missing_arg = reg.dispatch("mul", {"x": 3})
        self.assertFalse(missing_arg.ok)
        self.assertIn("Missing required arguments", missing_arg.error or "")

    def test_context_pruning_preserves_system(self):
        ctx = ContextWindowManager(max_chars=120)
        ctx.add("system", "SYS_PROMPT")
        ctx.add("user", "A" * 60)
        ctx.add("assistant", "B" * 60)
        ctx.add("user", "C" * 50)
        active = ctx.build_prompt_messages()
        self.assertEqual(active[0].role, "system")
        self.assertEqual(active[-1].content, "C" * 50)
        self.assertLessEqual(sum(len(m.content) for m in active), 120)

    def test_agent_loop_completes_and_enforces_max_steps(self):
        reg = ToolRegistry()
        reg.register(ToolSpec("echo", "Echo", ("text",), lambda a: a["text"]))
        ctx = ContextWindowManager(max_chars=400)
        ctx.add("system", "System")

        def never_stop(messages, tools):
            return {"type": "tool_call", "name": "echo", "arguments": {"text": "ping"}}

        loop = AgentLoop(reg, ctx, never_stop, max_steps=3)
        res = loop.run("Loop forever")
        self.assertEqual(res.stopped_reason, "max_steps_reached")
        self.assertEqual(res.steps_taken, 3)
        self.assertEqual(len(res.tool_history), 3)


if __name__ == "__main__":
    unittest.main()
