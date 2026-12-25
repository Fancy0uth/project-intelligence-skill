# Project Profile & Evidence Ledger Schema (V1)

All modes share a single source of truth stored in `PROJECT_PROFILE.json` and `EVIDENCE.json`, accompanied by the human-readable `PROJECT_PROFILE.md` and `architecture.mmd`.

---

## 1. `PROJECT_PROFILE.json` Minimal Schema

```json
{
  "schema_version": "1.0",
  "analyzer_version": "project-intelligence-v1.0",
  "repository": {
    "name": "repo-name",
    "root_or_url": "/abs/path/or/url",
    "revision": "git-sha-or-snapshot-id",
    "branch": "main-or-detached-or-none",
    "dirty_or_snapshot": "clean | dirty:<sha256-prefix> | no-git:<sha256-prefix>",
    "analyzed_at": "2026-12-25T16:30:00+08:00",
    "scope": "full-repo | subsystem:<name> | flow:<name>",
    "depth": "scan | working | deep"
  },
  "purpose": {
    "project_type": "e.g. Python Agent Runtime / CLI / RAG Evaluation Pipeline",
    "target_users": ["..."],
    "problem_statement": "...",
    "summary": "...",
    "evidence_ids": ["E-001"]
  },
  "functionality": [
    {
      "id": "F-001",
      "name": "Feature name",
      "description": "What it actually does",
      "maturity": "planned | partial | implemented_static | executed_scenario | tested_scope | deployed",
      "evidence_ids": ["E-002"],
      "limitations": "..."
    }
  ],
  "technology": {
    "languages": ["Python 3.13"],
    "frameworks_and_libraries": [
      {
        "name": "stdlib",
        "declared_in": "pyproject.toml",
        "actually_used": true,
        "usage": "Core runtime",
        "evidence_ids": ["E-003"]
      }
    ],
    "external_services": []
  },
  "architecture": {
    "c4_level_applied": "Component (System Context merged for single-process CLI)",
    "system_boundary": "...",
    "diagram_file": "architecture.mmd",
    "components": [
      {
        "id": "COMP-01",
        "name": "Component Name",
        "responsibility": "...",
        "inputs": ["..."],
        "outputs": ["..."],
        "state_ownership": "...",
        "dependencies": ["COMP-02"],
        "evidence_ids": ["E-004"]
      }
    ],
    "connections": [
      {
        "from": "COMP-01",
        "to": "COMP-02",
        "protocol_or_call": "Python method call",
        "data_flow": "...",
        "evidence_ids": ["E-004"]
      }
    ]
  },
  "flows": [
    {
      "id": "FLOW-01",
      "name": "Representative execution chain",
      "trace_type": "static_source | runtime_observed",
      "steps": [
        {
          "order": 1,
          "node": "Entrypoint -> Parser",
          "path": "src/app.py",
          "symbol": "main",
          "line_start": 10,
          "line_end": 32,
          "responsibility": "...",
          "inputs_outputs": "...",
          "branches_or_errors": "...",
          "evidence_ids": ["E-005"]
        }
      ],
      "uncertain_edges": []
    }
  ],
  "decisions": [
    {
      "id": "DEC-01",
      "topic": "...",
      "choice": "...",
      "rationale": "...",
      "basis": "SOURCE | DOCUMENTED | USER_CONFIRMED | INFERRED",
      "alternatives": ["..."],
      "tradeoffs": "...",
      "evidence_ids": ["E-006"]
    }
  ],
  "highlights": [
    {
      "id": "HL-01",
      "title": "...",
      "classification": "routine_integration | engineering_improvement | complex_implementation | research_contribution | unverified_potential",
      "problem_goal": "...",
      "difficulty_constraints": "...",
      "design_choice": "...",
      "key_implementation": "...",
      "observable_result_verification": "...",
      "limitations_tradeoffs": "...",
      "evidence_ids": ["E-007"]
    }
  ],
  "maturity": {
    "overall_stage": "prototype | working_mvp | tested_library | production_evidenced",
    "verification_runs": [
      {
        "command": "pytest -q",
        "status": "passed | failed | not_run | blocked",
        "scope": "unit tests",
        "summary": "...",
        "evidence_ids": ["E-008"]
      }
    ],
    "deployment_evidence": "none | <described evidence>"
  },
  "limitations": [
    {
      "id": "LIM-01",
      "category": "gap | risk | unknown | contradiction | security",
      "description": "...",
      "evidence_ids": ["E-009"]
    }
  ],
  "contributions": [
    {
      "component_or_feature": "...",
      "project_fact_ids": ["E-002"],
      "contribution_status": "unknown | user_confirmed | evidence_supported",
      "contribution_role": "...",
      "mastery_status": "unassessed | L1 | L2 | L3 | L4 | L5",
      "attribution": "unknown | individual | team | third_party | ai_assisted",
      "safe_claim": "..."
    }
  ],
  "references": [
    {
      "source": "README.md",
      "kind": "repo_doc | source_code | supplementary | external_url",
      "reliability_note": "..."
    }
  ]
}
```

---

## 2. `EVIDENCE.json` Minimal Schema

```json
{
  "schema_version": "1.0",
  "repository_revision": "git-sha-or-snapshot-id",
  "analyzed_at": "2026-12-25T16:30:00+08:00",
  "claims": [
    {
      "id": "E-001",
      "claim": "Atomic factual statement about the project.",
      "status": "SOURCE | RUNTIME | DOCUMENTED | USER_CONFIRMED | INFERRED | UNKNOWN | CONTRADICTED",
      "locators": [
        {
          "type": "source | doc | command | test_output | git | user_input",
          "path": "relative/path/in/repo.py",
          "symbol": "ClassName.method_name",
          "line_start": 40,
          "line_end": 57
        }
      ],
      "scope": "What slice or condition this claim covers",
      "limitations": "Explicit caveats, untested branches, or contradicting evidence"
    }
  ]
}
```

---

## 3. Integrity Constraints (Enforced by `scripts/validate_artifacts.py`)

1. Every `evidence_ids` entry in `PROJECT_PROFILE.json` (and every `E-xxx` citation in downstream docs where validated) **must** resolve to an existing `claims[].id` in `EVIDENCE.json`.
2. Every `claims[].status` must be one of the 7 valid enum values.
3. Every `SOURCE` claim must include at least one `source` locator with a real relative `path` that exists in the analyzed repository; if `line_start`/`line_end` are supplied, they must be verified `1 <= line_start <= line_end <= file_line_count`.
4. `repository.revision` in `PROJECT_PROFILE.json` must match `repository_revision` in `EVIDENCE.json`.
5. `contributions` is kept strictly separate from `functionality` and `claims`: code existence never populates `contribution_status: "user_confirmed"`.
6. When reusing a profile, if the repository's current HEAD or file fingerprint differs from `repository.revision` / `dirty_or_snapshot`, the validator flags `STALE` so affected claims must be re-verified.
