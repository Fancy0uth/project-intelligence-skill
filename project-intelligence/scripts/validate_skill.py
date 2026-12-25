#!/usr/bin/env python3
"""Validate project-intelligence Skill structure, frontmatter, and relative links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)(?:#[^)]+)?\)")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter '---'")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md YAML frontmatter closing '---' not found")
    raw = text[4:end]
    body = text[end + 5 :]
    if yaml is not None:
        data = yaml.safe_load(raw) or {}
    else:
        data = {}
        for line in raw.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip()
    if not isinstance(data, dict):
        raise ValueError("Frontmatter must parse to a mapping")
    return data, body


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"Missing SKILL.md at {skill_md}"]

    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != "project-intelligence":
        errors.append(f"Expected frontmatter name 'project-intelligence', got {name!r}")
    if not isinstance(desc, str) or len(desc.strip()) < 40:
        errors.append("Frontmatter description is missing or too short (< 40 chars)")

    # Check all relative links in SKILL.md
    links = sorted(set(LINK_RE.findall(body)))
    if not links:
        errors.append("SKILL.md contains no relative links to references/assets/scripts")
    for rel in links:
        target = (skill_dir / rel).resolve()
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: {rel}")
        elif target.is_file() and target.stat().st_size == 0:
            errors.append(f"Linked file is empty: {rel}")

    # Check every file inside skill_dir is non-empty and not placeholder-only
    for path in sorted(skill_dir.rglob("*")):
        if path.is_file():
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            size = path.stat().st_size
            if size == 0:
                errors.append(f"Empty file detected: {path.relative_to(skill_dir)}")
            elif path.suffix in {".md", ".py", ".html", ".yaml", ".yml"}:
                content = path.read_text(encoding="utf-8").strip()
                if len(content) < 30:
                    errors.append(f"File looks like an empty stub: {path.relative_to(skill_dir)}")

    # Verify required reference files exist
    required = [
        "references/core/analysis-workflow.md",
        "references/core/project-profile-schema.md",
        "references/core/evidence-rules.md",
        "references/learn/learning-principles.md",
        "references/learn/learning-workflow.md",
        "references/showcase/communication-principles.md",
        "references/showcase/audience-model.md",
        "references/showcase/showcase-workflow.md",
        "references/showcase/poster-patterns.md",
        "references/showcase/benchmark-library.md",
        "references/showcase/quality-rubric.md",
        "references/career/hiring-principles.md",
        "references/career/evaluator-model.md",
        "references/career/competency-model.md",
        "references/career/contribution-evidence.md",
        "references/career/project-to-role-mapping.md",
        "references/career/resume-writing.md",
        "references/career/interview-workflow.md",
        "assets/project-profile-template.md",
        "assets/learning-guide-template.md",
        "assets/showcase-brief-template.md",
        "assets/poster-content-template.md",
        "assets/poster-render-template.html",
        "assets/resume-project-template.md",
        "scripts/validate_artifacts.py",
        "scripts/render_poster.py",
    ]
    for rel in required:
        if not (skill_dir / rel).is_file():
            errors.append(f"Missing required skill file: {rel}")

    # Verify SKILL.md stays concise (progressive disclosure)
    line_count = len(text.splitlines())
    if line_count > 260:
        errors.append(f"SKILL.md is too long ({line_count} lines > 260); keep bulky docs in references/")

    return errors


def main() -> int:
    skill_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate_skill(skill_dir)
    if errors:
        print(f"FAIL: {len(errors)} issue(s) found in {skill_dir}")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"PASS: Skill structure, frontmatter, and all reference/asset links verified in {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
