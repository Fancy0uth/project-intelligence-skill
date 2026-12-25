# Project Profile: <Project Name>

> **Repository**: `<root_or_url>`  
> **Revision / Snapshot**: `<revision>` (`<dirty_or_snapshot>`)  
> **Analyzed At**: `<ISO-8601 timestamp>`  
> **Scope / Depth**: `<scope>` / `<scan | working | deep>`  
> **Machine-Readable Counterparts**: `PROJECT_PROFILE.json`, `EVIDENCE.json`, `architecture.mmd`

---

## 1. Project Positioning & Business Logic

- **Project Type**: `<CLI / Web / Library / Agent System / RAG / ...>`
- **Target Users**: `<users>`
- **Problem Statement**: `<problem>` (`[E-001]`)
- **Core Capabilities & Maturity**:

| ID | Capability | Maturity | Evidence | Limitations |
|---|---|---|---|---|
| F-001 | `<name>` | `implemented_static / tested_scope / ...` | `E-002` | `<caveats>` |

---

## 2. Verified Technology Stack

| Component / Dependency | Declared In | Actually Used in Source? | Role | Evidence |
|---|---|---|---|---|
| `<pkg>` | `<manifest>` | `Yes / No (unused)` | `<usage>` | `E-003` |

---

## 3. System Architecture

- **C4 Perspective Applied**: `<Context / Container / Component>`
- **System Boundary**: `<boundary>`
- **Architecture Diagram**: See `architecture.mmd`

| Component ID | Component | Responsibility | Inputs -> Outputs | State Ownership | Evidence |
|---|---|---|---|---|---|
| COMP-01 | `<name>` | `<role>` | `<in> -> <out>` | `<state>` | `E-004` |

---

## 4. Core Execution Chains

### Flow 1: `<Flow Name>` (`static_source` / `runtime_observed`)

| Step | Node | Location (`path:symbol:lines`) | Responsibility & Data | Branches / Errors | Evidence |
|---|---|---|---|---|---|
| 1 | `<node>` | `src/file.py:fn:10-25` | `<desc>` | `<edge cases>` | `E-005` |

- **Uncertain / Dynamic Edges**: `<list or None>`

---

## 5. Key Technical Highlights

### HL-01: `<Title>` (`<classification>`)
- **Problem / Goal**: ...
- **Technical Difficulty / Constraints**: ...
- **Design Choice**: ...
- **Key Implementation**: ... (`E-007`)
- **Observable Result / Verification**: ...
- **Limitations / Trade-offs**: ...

---

## 6. Design Decisions & Trade-offs

| ID | Topic | Choice | Basis (`SOURCE`/`DOCUMENTED`/`INFERRED`) | Rationale & Trade-offs | Evidence |
|---|---|---|---|---|---|
| DEC-01 | `<topic>` | `<choice>` | `<basis>` | `<notes>` | `E-006` |

---

## 7. Verification, Maturity & Limitations

- **Overall Stage**: `<prototype / working_mvp / tested_library / production_evidenced>`
- **Verification Runs**:
  - Command: `<cmd>` | Status: `<passed / failed / not_run / blocked>` | Scope: `<scope>` (`E-008`)
- **Deployment Evidence**: `<none or exact evidence>`
- **Known Limitations, Unknowns & Contradictions**:
  - `LIM-01` (`<category>`): `<description>` (`E-009`)
