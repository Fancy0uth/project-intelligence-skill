# Resume Project Expression: mini-agent-runtime

- **Target Role / Level**: AI Agent Engineering Intern (`tests/fixtures/jd-ai-agent-intern.md`)
- **Contribution Confirmation Status**: **Pending User Confirmation** (No unconfirmed first-person ownership claims are cleared for submission yet)
- **Source Profile Revision**: `3628b5c59733831621e68195ed54d30876351e01` (`../PROJECT_PROFILE.json`)

---

## 1. Objective Project Fact Summary (Safe Prior to Personal Contribution Confirmation)

> `mini-agent-runtime` is a lightweight Python agent runtime implementing a step-bounded `AgentLoop`, a `ToolRegistry` with required-argument validation and structured error capture (`ToolResult`), and a system-pinned character-budget `ContextWindowManager` (`E-001`–`E-004`). It passes 3 local `unittest` cases and a 2-step scripted CLI run (`E-007`, `E-008`), with no live LLM API adapter, streaming SSE, or offline evaluation harness yet (`E-006`, `E-009`).

---

## 2. Mandatory Confirmation Checklist Before Using Draft Bullets Below

- [ ] Confirm your exact personal scope on `loop.py`, `tools.py`, `context.py`, and `tests/test_runtime.py` (`CONTRIBUTION_CHECK.md`).
- [ ] Replace `[待确认个人动作 / Confirm Action Verb]` with an accurate verb reflecting what *you* personally did (e.g., `实现 / Implemented`, `修改并测试 / Modified and tested`, `基于 AI 脚手架重构并验证 / Refactored and verified`).
- [ ] Verify you can explain all cited source files and limitations at **L3** before submitting.

---

## 3. Conditional Resume Bullets — Chinese (中文)

### `mini-agent-runtime`（轻量级 Python AI Agent 运行时）| `[待确认角色]` | `[用户补充时间]`
- **`[待确认个人贡献]`** 面向 Agent 工具调用失控与异常中断问题，基于纯 Python 标准库实现受 `max_steps` 约束的 `AgentLoop` 编排与可注入 `model_fn` 抽象，将工具执行错误转为结构化 `ERROR` 观测回传上下文，覆盖步数上限终止与 2 步本地 CLI 闭环验证（`E-001`, `E-004`, `E-007`, `E-008`）。
- **`[待确认个人贡献]`** 设计/维护 `ToolRegistry` 工具注册与分发机制，实现重名校验、参数字典及必填键校验与异常捕获，返回统一 `ToolResult`，通过本地单元测试验证未知工具与缺失参数受控失败路径（注：当前为键存在性校验，未接入 `pydantic` 类型校验）（`E-002`, `E-005`, `E-007`）。
- **`[待确认个人贡献]`** 实现 `ContextWindowManager` 字符预算滑动窗口裁剪策略，固定保留 `system` 指令并优先保留最新对话轮次，通过单元测试验证窗口边界约束与系统指令保留行为（`E-003`, `E-007`）。

---

## 4. Conditional Resume Bullets — English

### `mini-agent-runtime` (Lightweight Python AI Agent Runtime) | `[Confirm Role]` | `[Dates]`
- **`[Pending Contribution Confirmation]`** `[Implemented / Built]` a step-bounded Python `AgentLoop` with an injectable `model_fn` interface and explicit `stopped_reason` handling, feeding structured tool error observations back into context rather than crashing; verified via `max_steps` unit tests and a 2-step deterministic CLI run (`E-001`, `E-004`, `E-007`, `E-008`).
- **`[Pending Contribution Confirmation]`** `[Implemented / Maintained]` `ToolRegistry` supporting unique tool registration, dict/required-key argument checks, and exception capture into structured `ToolResult` payloads, verified against unknown-tool and missing-argument failure unit tests (`E-002`, `E-007`).
- **`[Pending Contribution Confirmation]`** `[Built / Verified]` `ContextWindowManager` to pin `system` messages while pruning oldest turns under a configurable `max_chars` budget, verified via automated unit tests (`E-003`, `E-007`).

---

## 5. Evidence Back-Check Table

| Bullet # | Claimed Fact | Evidence ID & Locator | Contribution Status | Honesty / Risk Caveat |
|---|---|---|---|---|
| 1 | Bounded `AgentLoop`, injectable `model_fn`, error feedback, 2-step CLI & `max_steps` test | `E-001`, `E-004`, `E-007`, `E-008` (`loop.py:40-80`, `cli.py:33-50`) | `needs-confirmation` | Must not imply live LLM production traffic or streaming (`E-006`, `E-009`) |
| 2 | `ToolRegistry` required-key validation & structured `ToolResult` error capture | `E-002`, `E-005`, `E-007` (`tools.py:25-58`) | `needs-confirmation` | Do not claim full Pydantic/JSON Schema type validation (`E-005`) |
| 3 | System-pinned `max_chars` context pruning & unit test | `E-003`, `E-007` (`context.py:14-48`) | `needs-confirmation` | Character budget, not tokenizer-exact token count |
