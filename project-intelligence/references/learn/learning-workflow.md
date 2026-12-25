# Learn Mode Workflow (L0 – L6)

Always ground Learn outputs in the verified `PROJECT_PROFILE.json` and `EVIDENCE.json` from Core Analysis.

---

## 1. Staged Execution Flow

| Stage | Action | Deliverable |
|---|---|---|
| **L0: Goal Calibration** | Identify learner goal (quick onboard / source deep-dive / interview prep / reproduction), current skill baseline, time budget, and target scope. | Goal & scope header in `LEARNING_MAP.md` |
| **L1: Global Mental Model** | Present business purpose, C4-informed architecture, entrypoints, environment/run commands, and macro reading order from `PROJECT_PROFILE`. | Overview section + `architecture.mmd` reference |
| **L2: Learning Map Design** | Order modules by execution chain and conceptual dependency; specify per-module objectives, prerequisites, and target mastery level (L1–L5). | `learn/LEARNING_MAP.md` |
| **L3: Current Module Deep-Dive** | Produce one focused module guide with exact source anchors, data structures, control/data flow, branches, error handling, and trade-offs. | `learn/modules/<module-slug>.md` |
| **L4: Isolated Minimal Practice** | Build a self-contained teaching demo or modification exercise in `learn/demos/`—never editing the target repo's source code. Explicitly state simplifications vs real code. | `learn/demos/<demo-file>` + run command (if environment allows) |
| **L5: Mastery Verification** | Provide active verification tasks ("can explain / can modify / can verify") with clear acceptance rubrics and self-check prompts. | `learn/SELF_CHECK.md` |
| **L6: Resumable Progress & Gap Sync** | Record completed modules, unverified tasks, open questions, mastery status (default `unassessed` until user completes tasks), and next module. Feed discovered knowledge gaps back to Profile / Career mode. | `learn/PROGRESS.md` |

---

## 2. Progressive Generation Rules

1. **Default pacing**: On an initial whole-repo Learn request, deliver **L0–L2** (global overview + `LEARNING_MAP.md` + initial `PROGRESS.md`) first, and wait for user confirmation before generating detailed modules—**never** dump all modules in one turn.
2. **Targeted requests**: If the user explicitly names a specific subsystem or execution chain (e.g., *"focus on Tool Calling and give me the map plus module 1"*), deliver the scoped map plus that requested module without forcing an unrelated full-repo syllabus.
3. **Never auto-upgrade mastery**: Initialize every module in `PROGRESS.md` as `not_started` or `reading_in_progress` with mastery `unassessed`. Only update mastery after concrete learner responses or completed exercises.

---

## 3. Single-Module Content Contract

Every file under `learn/modules/<module-slug>.md` MUST include all 10 elements:

1. **Learning Objectives & Prerequisites**: Target mastery level and concepts assumed/needed.
2. **Role in System & Business Flow**: Where this module sits in `architecture.mmd` and why it matters.
3. **Source Entrypoints & Reading Order**: Real relative paths, symbols, verified line numbers, and step-by-step reading order (`E-xxx`).
4. **Inputs, Outputs & Data Structures**: Concrete types, schemas, or payload shapes observed in code.
5. **Guided Code Walkthrough & Core Principles**: Key logic explained step by step with conceptual grounding.
6. **Control Flow, Branches, Loops & Failure Modes**: Termination conditions, error paths, retries, edge cases, and runtime limits.
7. **Design Decisions & Trade-offs**: Explicitly tag each rationale as `SOURCE`/`DOCUMENTED` vs `INFERRED` vs open discussion.
8. **Isolated Minimal Demo or Exercise**: Standalone teaching code/task under `learn/demos/` (never altering target repo) with explicit diff notes vs production implementation.
9. **Active Mastery Checks ("Explain / Modify / Verify")**: Concrete questions, a trace exercise on a fresh input, and a scoped behavior-change challenge.
10. **Source Backlinks & Verification Status**: Summary of `SOURCE`, `RUNTIME`, and `UNKNOWN` items covered in this module.

---

## 4. Output Layout

```text
<output-dir>/learn/
├── LEARNING_MAP.md
├── PROGRESS.md
├── modules/
│   └── <current-module>.md
├── demos/                 # Only when practice demo is created; isolated from target repo
└── SELF_CHECK.md
```

**Minimum required delivery**: Global project mental model, execution-driven `LEARNING_MAP.md`, and (when requested/confirmed) at least one deep-dive module with verifiable practice/self-check tasks and `PROGRESS.md`.
