# Poster Content Specification: mini-agent-runtime (S05 System Architecture & S11 Hackathon)

- **Primary Pattern**: `S05` — System Architecture & Topology (`engineering_arch`)
- **Comparison Pattern**: `S11` — Hackathon & Competition Showcase (`hackathon_demo`)
- **Evidence Revision**: `3628b5c59733831621e68195ed54d30876351e01`

## S05 Content Outline (Engineers / Tech Conference)
- **Title**: `Mini Agent Runtime：受控工具调度与上下文预算约束的极简 Python Agent 架构` (intentionally bilingual & moderately long to validate T9 wrapping/readability)
- **Subtitle**: Decoupling Loop Control, Validated Tool Dispatch, and System-Pinned Context Pruning for Inspectable Local Execution (`E-001`–`E-004`).
- **Hero Visual**: 4-node verified SVG architecture topology (`CLI Entrypoint -> AgentLoop -> ContextWindowManager & ToolRegistry`) with exact edge labels and evidence IDs.
- **Execution Trace**: 4 concrete source-anchored steps (`cli.py:33-50`, `context.py:26-39`, `loop.py:40-80`, `tools.py:41-58`).
- **Honest Verification & Limitations**: 3/3 unit tests & 2-step CLI smoke run (`E-007`, `E-008`); unused `pydantic` dependency (`E-005`), no live LLM adapter or SSE streaming (`E-006`, `E-009`).
