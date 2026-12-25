# Showcase Brief: mini-agent-runtime (Audience Comparison: Tech Conf vs. Hackathon)

- **Source Profile Revision**: `3628b5c59733831621e68195ed54d30876351e01` (`../t1-learn-mini-agent/PROJECT_PROFILE.json`)
- **Official Venue / Competition Rules**: None supplied — using V1 default landscape A1/16:9 poster & 3-minute pitch assumptions.
- **Confidentiality**: Controlled local fixture; safe for demonstration, zero private keys.

---

## 1. Audience-Driven Narrative Comparison (`SHOW-01`)

| Dimension | Option A: Tech Conference / Engineers (`S05` — Primary Rendered) | Option B: Hackathon Judges (`S11` — Secondary Rendered) |
|---|---|---|
| **Audience Judgment** | Is this architecture clean, inspectable, and technically worth adopting/extending? | Does a working prototype exist right now, what is the clever engineering angle, and what is built vs roadmap? |
| **Core Claim** | Decoupled 3-component Python agent runtime enforcing bounded execution, structured tool-error recovery, and system-pinned context pruning (`E-002`–`E-004`). | Working local agent loop prototype running offline deterministic tool execution with hard step-cap safety — built today with zero external framework lock-in (`E-001`, `E-007`, `E-008`). |
| **Hero Visual** | Central verified SVG component topology + 4-step source-anchored execution chain (`engineering_arch`). | Working prototype CLI output & 4-step user journey + Built-Today vs Planned-Roadmap honest split (`hackathon_demo`). |
| **Excluded Facts** | No commercial TAM, no fabricated latency/throughput numbers, no unbuilt streaming SSE sold as working (`E-006`, `E-009`). | Low-level dataclass field definitions omitted from main stage to preserve judge scannability. |
| **Benchmark Principles** | `B01` (visual hierarchy & clarity), `B03` (domain-aligned flow visual) — original V1 layout, no copied artwork. | `B15` (real working prototype over mockups), `B17` (clear execution & innovation rubric alignment). |

---

## 2. Data Gaps & Anti-Fabrication Policy

- **No live LLM benchmark latency/cost metrics (`E-009`)**: Omitted from numeric charts; stated explicitly as local deterministic runtime (`scripted_model`) with 3/3 passing unit tests (`E-007`, `E-008`).
- **Unused `pydantic` manifest entry (`E-005`)**: Disclosed honestly under limitations rather than claiming schema validation is complete.
