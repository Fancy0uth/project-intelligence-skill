# Showcase Mode Workflow

Ground every Showcase deliverable in the verified `PROJECT_PROFILE.json` and `EVIDENCE.json`. Never invent numbers, benchmarks, customers, or screenshots to make a poster look fuller.

---

## 1. Eight-Step Showcase Pipeline

1. **Clarify Context & Constraints**:
   - Confirm audience, purpose, medium (poster / one-pager / pitch script), dimensions/orientation, spoken duration, language, audience technical level, confidentiality boundaries, and any official conference/competition rules.
   - Declare minor defaults explicitly as assumptions; ask before making high-risk disclosure or branding decisions.
2. **Filter from Unified Project Profile**:
   - Select **1 primary claim** and a compact set of evidence-backed supporting facts tailored to what the audience must judge (`audience-model.md`).
   - Explicitly list what facts are **excluded** (to keep cognitive load low) and what **data gaps** exist.
3. **Write `showcase/SHOWCASE_BRIEF.md`**:
   - Audience judgment goal, core narrative thesis, included vs. excluded facts, evidence ID mapping (`E-xxx`), chosen pattern ID(s) (`S01`–`S12`), layout archetype, visual plan, and data gaps.
4. **Select Pattern(s) from `S01`–`S12`**:
   - Match trigger conditions and evidence availability in `poster-patterns.md`.
   - When two substantially different angles are viable (e.g., `S05` engineering architecture vs. `S11` hackathon demo), document the rationale or present both options clearly.
   - Never choose a pattern whose required evidence is completely absent unless the missing data is explicitly marked `Pending Verification` or switched to a factual qualitative pattern.
5. **Design Visual Hierarchy & Draft `showcase/POSTER_CONTENT.md`**:
   - Define title, subtitle, reading order, visual centerpiece, concise section copy, diagram/table specs, direct data labels & units, and honest caveats/limitations.
   - Verify source of any screenshot; mark conceptual visuals explicitly; generate QR codes **only** when the target URL is real, verified, and authorized.
6. **Render Editable Deliverable (`showcase/poster.html`) & Pitch Script (`showcase/PITCH_SCRIPT.md`)**:
   - Build a structured JSON spec and run `scripts/render_poster.py` to generate a standalone, zero-server, in-browser editable, print-ready HTML poster (`poster.html`).
   - If Playwright/headless browser rendering is available in the environment, render a real preview (`poster-preview.png` and/or `poster-preview.pdf`) and visually inspect it for overlap, clipping, contrast, and readability.
   - Generate `PITCH_SCRIPT.md` calibrated to requested duration (e.g., 30 s / 1 min / 3 min), keeping every spoken claim 100% consistent with `POSTER_CONTENT.md` and `EVIDENCE.json`.
7. **Run Quality Gate (`showcase/SHOWCASE_QUALITY.md`)**:
   - Score all 8 dimensions in `quality-rubric.md` (0–2 each) and check all 4 blocking failure criteria.
   - If any blocking issue or layout defect is found, fix the spec/source, re-render, and re-verify.
8. **Deliver Transparently**:
   - Report all generated files, verified vs. unverified items, editing/printing instructions, and honest status of any unsupported formats (e.g., PPTX/PDF not generated if tool absent). Never pass off plain text or wireframes as a finished poster.

---

## 2. Output Layout

```text
<output-dir>/showcase/
├── SHOWCASE_BRIEF.md
├── POSTER_CONTENT.md
├── poster-spec.json        # Structured input used for deterministic rendering
├── poster.html             # Real standalone editable, print-ready HTML poster
├── poster-preview.png      # Included only when rendering tool is available & verified
├── PITCH_SCRIPT.md         # Spoken script matching target duration
└── SHOWCASE_QUALITY.md     # Rubric scoring, factual audit, rendering check, limitations
```

### Handling Other Media (PPT, Portfolio, Video Script)
- Only generate additional formats when requested. Follow the target medium's structure (`communication-principles.md`) rather than slicing a poster into slides.
- If a requested binary export format (e.g., `.pptx`) is unavailable in the current environment, state that clearly, deliver the editable HTML/Markdown outline instead, and mark `.pptx` as unavailable/not generated.
