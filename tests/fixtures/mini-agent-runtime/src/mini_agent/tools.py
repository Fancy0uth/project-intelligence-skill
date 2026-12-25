"""Tool registry, schema validation, and controlled error dispatch."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    required_args: tuple[str, ...]
    handler: Callable[[dict[str, Any]], Any]


@dataclass(frozen=True)
class ToolResult:
    tool_name: str
    ok: bool
    output: Any = None
    error: str | None = None


class ToolRegistry:
    """In-memory tool catalog with name lookup and required-argument checking."""

    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, spec: ToolSpec) -> None:
        if not spec.name or not spec.name.strip():
            raise ValueError("Tool name must be non-empty")
        if spec.name in self._tools:
            raise ValueError(f"Duplicate tool registration: {spec.name}")
        self._tools[spec.name] = spec

    def list_names(self) -> list[str]:
        return sorted(self._tools.keys())

    def dispatch(self, name: str, arguments: dict[str, Any] | None) -> ToolResult:
        spec = self._tools.get(name)
        if spec is None:
            return ToolResult(tool_name=name, ok=False, error=f"Unknown tool: {name}")
        if not isinstance(arguments, dict):
            return ToolResult(tool_name=name, ok=False, error="Arguments must be a dict")
        missing = [k for k in spec.required_args if k not in arguments]
        if missing:
            return ToolResult(
                tool_name=name,
                ok=False,
                error=f"Missing required arguments: {', '.join(missing)}",
            )
        try:
            value = spec.handler(arguments)
            return ToolResult(tool_name=name, ok=True, output=value)
        except Exception as exc:
            return ToolResult(tool_name=name, ok=False, error=f"Tool execution failed: {exc}")
