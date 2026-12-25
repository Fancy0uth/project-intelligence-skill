# Showcase Quality Report: mini-agent-runtime (`S05` & `S11`)

> **Rubric Disclaimer**: Scored against Project Intelligence V1 internal `quality-rubric.md` (0–2 per dimension), not an external conference rubric.

## 1. Blocking Checks
- [x] **No Factual Fabrication**: Every claim links to `E-001`–`E-009`; zero invented latency/LLM metrics; unused `pydantic` and planned SSE disclosed explicitly.
- [x] **No Secret Leak**: Verified clean via `validate_artifacts.py`.
- [x] **Deliverable Opens & Edits Cleanly**: `poster.html` (S05) and `poster-hackathon.html` (S11) render standalone with in-browser `contenteditable` editing, download, and print CSS.
- [x] **Visual Render Check**: Rendered via Playwright Chromium to `poster-preview.png` and `poster-hackathon-preview.png` and visually inspected (zero horizontal overflow, zero clipping/overlap).

## 2. Eight-Dimension Scores

| Dimension | Score (0–2) | Notes |
|---|---|---|
| 1. Audience Fit | 2 | S05 centers on component topology & execution chain for engineers; S11 centers on working CLI demo & built-vs-roadmap split for hackathon judges |
| 2. Information Hierarchy | 2 | Bilingual long title wraps cleanly; clear visual entry point and reading order |
| 3. Visual Evidence | 2 | Real verified SVG topology (`S05`) and real captured CLI JSON output (`S11`) with exact file/line locators |
| 4. Factual Credibility | 2 | Strict separation of `SOURCE`, `RUNTIME`, `DOCUMENTED`, and `UNKNOWN` |
| 5. Visual Consistency | 2 | Consistent typography, spacing, and non-decorative badges |
| 6. Readability & Accessibility | 2 | High contrast, explicit text status pills (not color-only) |
| 7. File & Render Quality | 2 | Standalone HTML + Playwright PNG preview inspected |
| 8. Venue / User Constraints | 2 | Default landscape A1/16:9 assumptions explicitly documented |

## 3. Format Limitations
- Editable HTML (`poster.html`, `poster-hackathon.html`) and PNG previews delivered.
- `.pptx` binary export was **not** generated (`python-pptx` is not installed in this environment).
