# Showcase Quality Rubric & Blocking Checks

> **Note**: This 0–2 rubric is an internal Project Intelligence V1 quality checklist informed by `benchmark-library.md` (e.g., IEEE VIS, MIT CommLab, YC). It is **not** an official scoring rubric of any external conference or competition.

---

## 1. Eight Evaluation Dimensions (0 = Fail, 1 = Needs Improvement, 2 = Meets Standard)

| Dimension | 0 (Fail) | 1 (Needs Improvement) | 2 (Meets Standard) |
|---|---|---|---|
| **1. Audience Fit** | Core claim misses what the audience needs to judge | Partially aligned; includes distracting off-audience details | Primary claim, tone, and evidence align directly with audience judgment model |
| **2. Information Hierarchy** | Wall of text; unclear entry point or reading order | Main title clear, but section order or density causes friction | Primary takeaway legible at a glance; concise copy; unmistakable visual reading flow |
| **3. Visual Evidence** | Purely decorative graphics or misleading/unlabeled charts | Visuals exist but lack clear labels, units, or direct connection to claims | Architecture/flow/interface/chart directly explains real mechanism or verified result with accurate labels, units, and baselines |
| **4. Factual Credibility** | Any fabricated metric, fake customer, or unverified claim stated as fact (**BLOCKER**) | Minor ambiguity between verified fact and hypothesis | Every claim traces cleanly to `EVIDENCE.json`; missing metrics/screenshots explicitly marked; honest limitations included |
| **5. Visual Consistency** | Clashing alignment, uneven padding, cluttered ornament | Mostly tidy with minor spacing/typography inconsistencies | Cohesive alignment, spacing, color hierarchy, typography, whitespace, and clear focal anchor |
| **6. Readability & Accessibility** | Tiny text, poor contrast, or status encoded solely via color | Readable at close range but cramped or tight on long CN/EN titles | Crisp typography at target dimensions, strong contrast, non-color status cues (badges/labels), handles long titles cleanly |
| **7. File & Render Quality** | File fails to open, overlaps, clips, or overflows (**BLOCKER**) | Opens and edits, with minor visual balance tweaks needed | Opens cleanly without a server, editable text/blocks preserved, zero overlap/clipping verified on render/inspection |
| **8. Venue / User Constraints** | Violates explicit user/venue rules on size, disclosure, or rubric | Follows most constraints; assumptions partially documented | Matches all supplied venue/rubric constraints, or clearly declares defaults as assumptions when none supplied |

---

## 2. Mandatory Blocking Failure Conditions

A high total score **cannot** override a blocking failure. Delivery is **BLOCKED / FAIL** until fixed if **any** of the following occurs:

1. **Factual Fabrication or Distortion**: Invented benchmarks, synthetic result charts, unverified claims presented as verified, or conceptual mockups disguised as real screenshots.
2. **Secret or Confidentiality Leak**: Exposed API keys, tokens, internal private URLs, PII, or unauthorized proprietary data.
3. **Broken or Uneditable Deliverable**: `poster.html` cannot open cleanly in a standard browser or strips away editable source structure.
4. **Severe Layout Defect**: Overlapping text blocks, clipped headlines/tables, broken SVG/diagram bounds, or overflowing panels discovered during render inspection.

---

## 3. Quality Audit Workflow

1. Run `scripts/validate_artifacts.py` to check evidence IDs and secret hygiene.
2. Open/render `poster.html` (using Playwright screenshot capture when available, or inspect DOM/CSS structure and note preview limitation if no headless browser is available).
3. Record per-dimension scores (0–2), blocking check pass/fail, factual traceability notes, and any unverified limitations in `showcase/SHOWCASE_QUALITY.md`.
4. If any blocking check fails or any dimension scores `0`, revise `poster-spec.json` / template, re-render, and re-audit before delivery.
