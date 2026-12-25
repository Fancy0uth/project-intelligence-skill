# Self-Check & Mastery Rubric: M1 (Agent Loop & Validated Tool Calling)

| Check ID | Target Level | Verification Task | Passing Criteria | Status |
|---|---|---|---|---|
| SC-01 | L2 | Draw `cli -> AgentLoop -> ToolRegistry -> ContextWindowManager` from memory and trace a 2-step `add` call | Correct call direction and `ToolResult` feedback path | `pending_user` |
| SC-02 | L3 | Explain why `dispatch()` catches exceptions and returns `ToolResult(ok=False)` instead of raising, plus 1 trade-off | Explains loop resilience + cites broad exception / logging caveat | `pending_user` |
| SC-03 | L3 | Predict exact `RunResult` for `divide(10, 0)` repeated with `max_steps=2` | Correctly predicts `stopped_reason='max_steps_reached'`, `steps_taken=2`, `len(tool_history)==2` with `ok=False` | `pending_user` |
| SC-04 | L4 | Modify isolated `learn/demos/demo_tool_loop.py` to reject empty-string arguments and verify with an assertion | Modified demo runs cleanly; learner explains equivalent edit location in `src/mini_agent/tools.py` | `pending_user` |
