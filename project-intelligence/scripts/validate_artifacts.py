#!/usr/bin/env python3
"""Deterministic validator for Project Intelligence output artifacts.

Checks:
1. JSON parseability and minimal schema for PROJECT_PROFILE.json and EVIDENCE.json
2. Evidence status enum validity and zero dangling evidence IDs
3. Real source file paths and verified line ranges for SOURCE locators (read-only)
4. Mermaid diagram basic syntax validity (architecture.mmd)
5. Secret / credential leak scan across generated artifacts
6. Revision & fingerprint staleness check against target repository
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

VALID_STATUSES = {
    "SOURCE",
    "RUNTIME",
    "DOCUMENTED",
    "USER_CONFIRMED",
    "INFERRED",
    "UNKNOWN",
    "CONTRADICTED",
}

VALID_MATURITY = {
    "planned",
    "partial",
    "implemented_static",
    "executed_scenario",
    "tested_scope",
    "deployed",
}

REQUIRED_PROFILE_KEYS = {
    "schema_version",
    "repository",
    "purpose",
    "functionality",
    "technology",
    "architecture",
    "flows",
    "decisions",
    "highlights",
    "maturity",
    "limitations",
    "references",
}

SECRET_PATTERNS = [
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub PAT", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("Hardcoded Bearer Token", re.compile(r"Bearer\s+[A-Za-z0-9._-]{24,}")),
    ("Explicit Secret Fixture Value", re.compile(r"SECRET_TOKEN_[A-Z0-9_]{8,}|SUPER_SECRET_PASSWORD_[A-Za-z0-9_]+")),
]

EVIDENCE_ID_RE = re.compile(r"\bE-\d{3,}\b")


def compute_repo_fingerprint(repo_path: Path) -> tuple[str, str]:
    """Return (revision, dirty_or_snapshot) strictly read-only."""
    git_dir = repo_path / ".git"
    head = None
    dirty = None
    if git_dir.exists():
        try:
            head = subprocess.check_output(
                ["git", "-C", str(repo_path), "rev-parse", "HEAD"],
                stderr=subprocess.DEVNULL,
                text=True,
            ).strip()
            status_lines = subprocess.check_output(
                ["git", "-C", str(repo_path), "status", "--porcelain"],
                stderr=subprocess.DEVNULL,
                text=True,
            ).splitlines()
            meaningful = [
                ln for ln in status_lines
                if ln.strip() and "__pycache__" not in ln and not ln.strip().endswith(".pyc")
            ]
            dirty = bool(meaningful)
        except Exception:
            head = None

    h = hashlib.sha256()
    for p in sorted(repo_path.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(repo_path)
        if any(part in {".git", "__pycache__", "node_modules", ".venv", ".pytest_cache"} for part in rel.parts):
            continue
        h.update(str(rel).encode("utf-8"))
        try:
            h.update(p.read_bytes())
        except OSError:
            continue
    digest = h.hexdigest()[:16]

    if head and dirty is False:
        return head, "clean"
    if head and dirty is True:
        return head, f"dirty:{digest}"
    return f"snapshot-{digest}", f"no-git:{digest}"


def collect_evidence_ids(obj, found: set[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in {"evidence_ids", "project_fact_ids"} and isinstance(v, list):
                for item in v:
                    if isinstance(item, str):
                        found.add(item)
            else:
                collect_evidence_ids(v, found)
    elif isinstance(obj, list):
        for item in obj:
            collect_evidence_ids(item, found)


def validate_mermaid(mmd_path: Path) -> list[str]:
    errors: list[str] = []
    if not mmd_path.is_file():
        return [f"Missing Mermaid file: {mmd_path.name}"]
    text = mmd_path.read_text(encoding="utf-8").strip()
    if not text:
        return [f"Empty Mermaid file: {mmd_path.name}"]
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("%%")]
    valid_headers = ("flowchart ", "graph ", "sequenceDiagram", "stateDiagram", "classDiagram", "erDiagram")
    if not lines or not lines[0].startswith(valid_headers):
        errors.append(f"{mmd_path.name}: must start with a valid Mermaid diagram header")
    if len(lines) < 3:
        errors.append(f"{mmd_path.name}: diagram has fewer than 3 non-comment lines")
    # Basic balanced bracket check per line for node labels
    for idx, ln in enumerate(lines[1:], start=2):
        if ln.count("[") != ln.count("]") or ln.count("{") != ln.count("}"):
            errors.append(f"{mmd_path.name}: unbalanced brackets on line {idx}: {ln}")
    return errors


def validate_outputs(output_dir: Path, repo_path: Path | None, check_staleness: bool) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    profile_path = output_dir / "PROJECT_PROFILE.json"
    evidence_path = output_dir / "EVIDENCE.json"
    mmd_path = output_dir / "architecture.mmd"

    if not profile_path.is_file():
        errors.append(f"Missing {profile_path}")
        return errors, warnings
    if not evidence_path.is_file():
        errors.append(f"Missing {evidence_path}")
        return errors, warnings

    try:
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in PROJECT_PROFILE.json: {exc}"], warnings

    try:
        evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in EVIDENCE.json: {exc}"], warnings

    missing_keys = REQUIRED_PROFILE_KEYS - set(profile.keys())
    if missing_keys:
        errors.append(f"PROJECT_PROFILE.json missing required top-level keys: {sorted(missing_keys)}")

    claims = evidence.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("EVIDENCE.json must contain a non-empty 'claims' list")
        claims = []

    claim_map: dict[str, dict] = {}
    for idx, claim in enumerate(claims):
        cid = claim.get("id")
        status = claim.get("status")
        if not cid or not isinstance(cid, str):
            errors.append(f"EVIDENCE.json claim[{idx}] missing string 'id'")
            continue
        if cid in claim_map:
            errors.append(f"Duplicate evidence ID in EVIDENCE.json: {cid}")
        claim_map[cid] = claim
        if status not in VALID_STATUSES:
            errors.append(f"Evidence {cid} has invalid status {status!r}")
        if not claim.get("claim"):
            errors.append(f"Evidence {cid} missing 'claim' description")

        locators = claim.get("locators", [])
        if status == "SOURCE":
            if not locators:
                errors.append(f"SOURCE evidence {cid} must have at least one locator")
            elif repo_path is not None:
                has_source_loc = False
                for loc in locators:
                    if loc.get("type") == "source":
                        has_source_loc = True
                        rel = loc.get("path", "")
                        target = repo_path / rel
                        if not rel or not target.is_file():
                            errors.append(f"SOURCE evidence {cid} points to non-existent file: {rel}")
                        else:
                            ls = loc.get("line_start")
                            le = loc.get("line_end")
                            if ls is not None or le is not None:
                                total_lines = len(target.read_text(encoding="utf-8", errors="replace").splitlines())
                                if not (isinstance(ls, int) and isinstance(le, int) and 1 <= ls <= le <= total_lines):
                                    errors.append(
                                        f"SOURCE evidence {cid} has invalid line range {ls}-{le} for {rel} (total {total_lines})"
                                    )
                if not has_source_loc:
                    errors.append(f"SOURCE evidence {cid} has no locator of type 'source'")

    # Check feature maturity enums
    for feat in profile.get("functionality", []):
        mat = feat.get("maturity")
        if mat not in VALID_MATURITY:
            errors.append(f"Feature {feat.get('id')} has invalid maturity {mat!r}")

    # Check dangling evidence IDs in PROJECT_PROFILE.json
    referenced_ids: set[str] = set()
    collect_evidence_ids(profile, referenced_ids)
    dangling = sorted(referenced_ids - set(claim_map.keys()))
    if dangling:
        errors.append(f"Dangling evidence IDs in PROJECT_PROFILE.json: {dangling}")

    # Check dangling evidence IDs in markdown/html artifacts inside output_dir
    for md_file in sorted(output_dir.rglob("*.md")):
        content = md_file.read_text(encoding="utf-8", errors="replace")
        found = set(EVIDENCE_ID_RE.findall(content))
        md_dangling = sorted(found - set(claim_map.keys()))
        if md_dangling:
            errors.append(f"Dangling evidence IDs in {md_file.relative_to(output_dir)}: {md_dangling}")

    # Revision consistency between profile and evidence
    repo_meta = profile.get("repository", {})
    prof_rev = repo_meta.get("revision")
    ev_rev = evidence.get("repository_revision")
    if prof_rev != ev_rev:
        errors.append(f"Revision mismatch: PROJECT_PROFILE.json ({prof_rev}) != EVIDENCE.json ({ev_rev})")

    # Check Mermaid syntax
    errors.extend(validate_mermaid(mmd_path))

    # Secret scan across all text files in output_dir
    for artifact in sorted(output_dir.rglob("*")):
        if not artifact.is_file() or artifact.suffix not in {".md", ".json", ".html", ".mmd", ".txt"}:
            continue
        text = artifact.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"Potential secret leak ({label}) in {artifact.relative_to(output_dir)}")

    # Optional revision/staleness verification against target repo
    if check_staleness and repo_path is not None:
        cur_rev, cur_dirty = compute_repo_fingerprint(repo_path)
        rec_dirty = repo_meta.get("dirty_or_snapshot")
        if prof_rev != cur_rev or rec_dirty != cur_dirty:
            errors.append(
                f"STALE_PROFILE: recorded ({prof_rev}, {rec_dirty}) != current repo ({cur_rev}, {cur_dirty}); "
                "re-verify affected claims before reusing"
            )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Project Intelligence outputs")
    parser.add_argument("output_dir", type=Path, help="Path to analysis output directory")
    parser.add_argument("--repo", type=Path, default=None, help="Path to analyzed target repository")
    parser.add_argument("--check-staleness", action="store_true", help="Fail if repo revision/fingerprint changed")
    parser.add_argument("--print-fingerprint", action="store_true", help="Print target repo revision and fingerprint and exit")
    args = parser.parse_args()

    if args.print_fingerprint:
        if args.repo is None:
            print("ERROR: --print-fingerprint requires --repo", file=sys.stderr)
            return 2
        rev, dirty = compute_repo_fingerprint(args.repo.resolve())
        print(json.dumps({"revision": rev, "dirty_or_snapshot": dirty}))
        return 0

    errors, warnings = validate_outputs(
        args.output_dir.resolve(),
        args.repo.resolve() if args.repo else None,
        args.check_staleness,
    )
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        print(f"FAIL: {len(errors)} validation error(s) in {args.output_dir}")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"PASS: All schema, evidence, locator, Mermaid, and hygiene checks passed for {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
