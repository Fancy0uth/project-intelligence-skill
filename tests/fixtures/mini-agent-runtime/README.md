# Mini Agent Runtime (Controlled Test Fixture)

A small Python runtime demonstrating an Agent Loop, Tool Registry/Dispatch with parameter validation, and character-budget Context Window management.

## Current Capabilities
- Tool registration and name-based dispatch (`src/mini_agent/tools.py`)
- Sliding-window context pruning preserving system instructions (`src/mini_agent/context.py`)
- Bounded step Agent Loop with injectable model provider (`src/mini_agent/loop.py`)

## Planned (Not Yet Implemented)
- Streaming token responses over HTTP SSE
- Persistent long-term vector memory
