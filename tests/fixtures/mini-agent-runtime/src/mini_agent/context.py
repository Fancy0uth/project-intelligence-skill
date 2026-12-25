"""Character-budget context window manager with system-message pinning."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Message:
    role: str
    content: str


class ContextWindowManager:
    """Keeps system messages pinned and trims oldest non-system turns to fit budget."""

    def __init__(self, max_chars: int = 2000) -> None:
        if max_chars < 100:
            raise ValueError("max_chars must be >= 100")
        self.max_chars = max_chars
        self._messages: list[Message] = []

    def add(self, role: str, content: str) -> None:
        self._messages.append(Message(role=role, content=content))

    def build_prompt_messages(self) -> list[Message]:
        system_msgs = [m for m in self._messages if m.role == "system"]
        other_msgs = [m for m in self._messages if m.role != "system"]

        used = sum(len(m.content) for m in system_msgs)
        kept_reversed: list[Message] = []
        for msg in reversed(other_msgs):
            cost = len(msg.content)
            if used + cost > self.max_chars and kept_reversed:
                break
            kept_reversed.append(msg)
            used += cost

        return system_msgs + list(reversed(kept_reversed))

    def stats(self) -> dict[str, int]:
        active = self.build_prompt_messages()
        return {
            "total_stored": len(self._messages),
            "active_messages": len(active),
            "active_chars": sum(len(m.content) for m in active),
            "max_chars": self.max_chars,
        }
