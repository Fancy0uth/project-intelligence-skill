"""Local JSON-backed operations task triage store (no Slack, no Stripe, no auth)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

VALID_STATUSES = ("open", "in_progress", "blocked", "done")


@dataclass
class TaskItem:
    task_id: str
    title: str
    owner: str
    priority: str
    status: str = "open"


def load_tasks(json_path: Path) -> list[TaskItem]:
    if not json_path.is_file():
        return []
    raw = json.loads(json_path.read_text(encoding="utf-8"))
    return [TaskItem(**item) for item in raw]


def add_task(json_path: Path, item: TaskItem) -> list[TaskItem]:
    if item.status not in VALID_STATUSES:
        raise ValueError(f"Unsupported status: {item.status}")
    tasks = load_tasks(json_path)
    tasks.append(item)
    json_path.write_text(json.dumps([asdict(t) for t in tasks], indent=2), encoding="utf-8")
    return tasks
