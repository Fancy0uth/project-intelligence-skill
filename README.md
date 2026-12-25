# Project Intelligence Skill (V1)

A portable, self-contained **Agent Skill** (`project-intelligence/`) that turns any accessible code repository into a **verified, source-traceable project knowledge base** (`PROJECT_PROFILE.json`, `EVIDENCE.json`, `architecture.mmd`), then generates tailored outputs across three principle-driven modes:

- **Learn Mode**: Execution-chain learning maps, single-module source deep-dives, isolated runnable teaching demos, self-checks, and honest L1–L5 progress tracking.
- **Showcase Mode**: Audience-judgment narrative briefs, 12 original poster patterns (`S01`–`S12`), real benchmark library (`B01`–`B17`), standalone browser-editable print-ready HTML posters across 4 structurally distinct layout archetypes, timed pitch scripts, and 8-dimension quality audits.
- **Career Mode**: Evidence-based hiring principles (9 authoritative references), 5 evaluator perspectives, `C01`–`C08` + 5 domain taxonomies, strict separation of project facts / personal contribution / mastery, 6-layer JD mapping, bilingual CN/EN evidence-backed resume drafts, deep interview Q&A, and Learn-mode gap handoff.

---

## Directory Layout

```text
project-intelligence-v1/
├── README.md
├── project-intelligence/              # Self-contained installable Skill package
│   ├── SKILL.md                       # Concise entry & mode router (progressive disclosure)
│   ├── agents/openai.yaml             # Optional Codex UI metadata
│   ├── references/
│   │   ├── core/                      # analysis-workflow, project-profile-schema, evidence-rules
│   │   ├── learn/                     # learning-principles, learning-workflow
│   │   ├── showcase/                  # communication, audience, workflow, 12 patterns, B01-B17, rubric
│   │   └── career/                    # hiring, evaluator, competency, contribution, 6-layer map, resume, interview
│   ├── assets/                        # Markdown templates + editable poster-render-template.html
│   └── scripts/
│       ├── validate_skill.py          # Skill structure, frontmatter & link check
│       ├── validate_artifacts.py      # JSON, evidence IDs, source locators, Mermaid, secrets, staleness
│       └── render_poster.py           # Deterministic editable HTML poster renderer (+ optional Playwright PNG)
├── tests/
│   ├── fixtures/                      # 3 controlled git fixtures + sample AI Agent Intern JD
│   ├── run_acceptance_tests.py        # Automated acceptance verification suite
│   ├── acceptance-cases.md            # Test case mapping
│   └── test-results.md                # Full acceptance report (PASS/NOT RUN/limitations)
└── examples/                          # Real E2E outputs generated from controlled fixtures
    ├── t1-learn-mini-agent/           # Core + Learn-only (M1 deep-dive + runnable isolated demo)
    ├── t2-showcase-engineering/       # Core + Showcase-only (S05 Architecture + S11 Hackathon posters)
    ├── t3-career-agent-intern/        # Core + Career-only (full 7-file JD mapping + CN/EN resume)
    ├── t4-showcase-research/          # Core + Showcase-only (S04 Academic Evaluation poster)
    └── t5-showcase-commercial/        # Core + Showcase-only (S12 Enterprise + S10 Investor + T6/T7 audit)
```

---

## Installation & Local Invocation

> Global configuration directories were **not** modified automatically. Install only the self-contained `project-intelligence/` directory into the location matching your agent:

### 1. Antigravity (Recommended — Workspace or Global)
- **Project-scoped (safe, shareable in repo)**: Copy `project-intelligence/` to `<your-workspace>/.agents/skills/project-intelligence/`.
- **Machine-local global**: Copy `project-intelligence/` to `~/.gemini/config/skills/project-intelligence/` (after checking no existing skill will be overwritten).
- **Invoke in chat**: Describe your goal naturally or reference `project-intelligence` (e.g., *"Use the `project-intelligence` skill in Learn mode on this repository, focusing on Tool Calling; give me the learning map first."*).

### 2. Codex (Portable Format — Native Runtime Not Verified Here)
- Copy `project-intelligence/` to `<repo>/.agents/skills/project-intelligence/` or `~/.codex/skills/project-intelligence/` (per your local Codex version's skill discovery path).
- Includes optional `agents/openai.yaml` metadata.
- Invoke with `$project-intelligence` (exact syntax depends on Codex version).

---

## Helper Scripts & Validation Commands

All scripts use Python 3 standard library (only `render_poster.py --preview-png` optionally uses `playwright` if installed):

```bash
# 1. Verify Skill structure & links
python3 project-intelligence/scripts/validate_skill.py

# 2. Validate generated analysis artifacts (schema, evidence locators, Mermaid, secrets, repo staleness)
python3 project-intelligence/scripts/validate_artifacts.py <output-dir> --repo <target-repo> --check-staleness

# 3. Render a standalone editable HTML poster (and optional PNG preview if Playwright Chromium is available)
python3 project-intelligence/scripts/render_poster.py <poster-spec.json> <poster.html> --preview-png <preview.png>

# 4. Run full automated acceptance test suite
PYTHONDONTWRITEBYTECODE=1 python3 tests/run_acceptance_tests.py
```

### Editing & Printing Generated Posters
Open any generated `poster.html` directly in Chrome, Safari, Firefox, or Edge (`file://` — zero server needed):
- Click **Enable Text Editing** to edit any headline, bullet, table cell, or caption inline.
- Click **Download Edited HTML** to save your modified standalone HTML file.
- Click **Print / Export PDF** for clean print output (the editor toolbar automatically hides on print).

---

## Known Limitations (V1)

1. **No External Binary PPTX Export**: Default editable poster format is standalone HTML+CSS (plus Playwright PNG preview when Chromium is available). `.pptx` generation is not bundled in V1.
2. **Offline Verification Scope**: Acceptance testing ran on 3 controlled local fixtures; real private user repositories, live GitHub/GitLab cloning, live HTTP checks on `B01`–`B17` URLs, and native Codex runtime loading remain unverified in this environment (see `tests/test-results.md`).
3. **Read-Only Guarantee**: The skill never modifies analyzed repository files and defaults all outputs to an isolated `project-analysis/<project>-<run>/` directory.
