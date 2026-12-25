# Learn Mode Templates

Use the relevant section below for each generated file under `learn/`.

---

## Template A: `learn/LEARNING_MAP.md`

```markdown
# Learning Map: <Project Name>

- **Learning Goal**: <quick onboard / deep source reading / interview prep / reproduction>
- **Target Scope**: <full repo or specific execution chains>
- **Assumed Baseline**: <stated assumptions or user background>
- **Recommended Target Mastery**: <e.g., L3 Explain for core paths, L4 Modify for target module>
- **Source Profile Revision**: `<revision>` (`PROJECT_PROFILE.json`)

## 1. Global Mental Model
- **What it does**: ... (`E-001`)
- **Macro Architecture**: See `../architecture.mmd`
- **Primary Entrypoints**: `path:symbol:lines` (`E-002`)
- **How to Run / Verify Locally**: `<command or Not Executed reason>`

## 2. Execution-Driven Learning Route

| Order | Module | Prerequisite | Core Execution Chain Covered | Source Anchor | Target Level |
|---|---|---|---|---|---|
| M1 | `<Module Name>` | None | `<Entry -> Core -> Output>` | `src/...` (`E-xxx`) | L3 |
| M2 | `<Module Name>` | M1 | `<...>` | `src/...` (`E-xxx`) | L3/L4 |

## 3. Recommended Next Step
Start with **M1 (`<Module Name>`)**. Confirm to proceed or specify another module.
```

---

## Template B: `learn/modules/<module-slug>.md`

```markdown
# Module <N>: <Module Name>

- **Objectives**: By completing this module you should reach **<L2/L3/L4>**: ...
- **Prerequisites**: ...
- **Evidence Basis**: `E-xxx` (Static `SOURCE` / Observed `RUNTIME` / Unverified `UNKNOWN`)

## 1. Role in Architecture & Business Flow
...

## 2. Source Reading Order
1. `path/to/file.py:symbol` (L10-L35) — `<why start here>` (`E-xxx`)
2. ...

## 3. Inputs, Outputs & Key Data Structures
...

## 4. Walkthrough & Core Mechanism
...

## 5. Branches, Loops, Edge Cases & Limitations
...

## 6. Design Choices & Trade-offs
- **Observed Choice (`SOURCE`)**: ...
- **Documented Rationale (`DOCUMENTED`) / Hypothesis (`INFERRED`)**: ...
- **Trade-offs & Alternatives**: ...

## 7. Isolated Minimal Practice Demo
- **Demo File**: `../demos/<demo_file>` (isolated; target repo untouched)
- **Differences from Real Implementation**: ...
- **Run Command**: `<command>` (Verification status: `<executed output or not_run>`)

## 8. Mastery Checks ("Explain / Modify / Verify")
1. **Explain (L2/L3)**: ...
2. **Trace New Input (L2/L3)**: ...
3. **Modify & Verify (L4)**: ...

## 9. Verification Boundaries
- Verified via `SOURCE`: ...
- Verified via `RUNTIME`: ...
- Unverified / `UNKNOWN`: ...
```

---

## Template C: `learn/PROGRESS.md`

```markdown
# Learning Progress: <Project Name>

> **Rule**: Modules are never marked mastered merely from reading or AI code generation.
> Update mastery level only after completing concrete verification tasks.

| Module | Status | Current Mastery | Evidence of Mastery | Open Questions / Knowledge Gaps |
|---|---|---|---|---|
| M1: `<name>` | `in_progress` | `unassessed` | None yet (awaiting user completion of SELF_CHECK) | `<gaps>` |
| M2: `<name>` | `not_started` | `unassessed` | — | — |

## Next Action
- Complete `SELF_CHECK.md` tasks for M1, or reply with your trace/answers to assess L2–L3.
```

---

## Template D: `learn/SELF_CHECK.md`

```markdown
# Self-Check & Mastery Rubric: <Module Name>

| Check ID | Target Level | Task | Passing Criteria | Status |
|---|---|---|---|---|
| SC-01 | L1/L2 | Trace input `<X>` through the execution chain without looking at notes | Identifies exact entrypoint, state transition, and return path | `pending_user` |
| SC-02 | L3 | Explain why `<design choice>` is used and what fails under `<edge case>` | Accurately cites mechanism + concrete trade-off | `pending_user` |
| SC-03 | L4 | Modify `<isolated demo>` to add `<small behavior>` and test it | Behavior verified by test output; explains how it maps to real repo | `pending_user` |
```
