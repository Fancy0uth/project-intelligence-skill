"""Generates a markdown weekly triage summary from local JSON tasks."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from .tasks import load_tasks


def generate_weekly_summary(json_path: Path) -> str:
    tasks = load_tasks(json_path)
    counts = Counter(t.status for t in tasks)
    lines = [
        "# Weekly Operations Task Summary",
        f"- Total tasks: {len(tasks)}",
        f"- Open: {counts['open']} | In Progress: {counts['in_progress']} | Blocked: {counts['blocked']} | Done: {counts['done']}",
        "",
        "## Blocked Items",
    ]
    blocked = [t for t in tasks if t.status == "blocked"]
    if not blocked:
        lines.append("- None")
    else:
        for t in blocked:
            lines.append(f"- [{t.task_id}] {t.title} (Owner: {t.owner}, Priority: {t.priority})")
    return "\n".join(lines) + "\n"
