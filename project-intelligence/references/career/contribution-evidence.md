# Personal Contribution, Attribution & Mastery Verification

This rule set is critical for **Vibe Coding**, AI-assisted projects, forked repositories, course templates, and team projects.

---

## 1. Three Independent Dimensions (Never Conflate)

1. **Project Capability (`PROJECT_PROFILE` / `EVIDENCE.json`)**: What the repository actually implements and whether it was statically verified or runtime-tested.
2. **Personal Contribution (`CONTRIBUTION_CHECK.md`)**: What the user personally scoped, designed, implemented, debugged, tested, integrated, or reviewed—versus work done by teammates, upstream forks, third-party libraries, or AI tools.
3. **Personal Mastery (`L1`–`L5`)**: Whether the user can actually explain, trace, defend trade-offs, modify, or reproduce the code during a live technical interview.

### Hard Red Lines
- A feature existing in the repo does **not** prove the user designed or wrote it.
- Git commit author metadata and file timestamps are clues (`evidence_supported` hints), **not** standalone proof of independent engineering authorship, seniority, or mastery.
- **AI collaboration honesty**: Using AI coding assistants is legitimate modern development, but personal contribution must distinguish what the user actually owned (requirements, architecture decisions, verification, bug fixing, manual edits, prompt/review iterations) from raw unreviewed AI output.
- Never package upstream fork code or third-party library features as custom personal engineering.
- Never inflate a personal learning repo or prototype into a "production system serving users".
- **When personal contribution is unconfirmed**: Do **not** generate first-person action claims ("Architected…", "Independently built…", "Led…") as ready-to-submit resume bullets. Instead:
  1. Present **objective project facts** (`Project implements…`),
  2. Emit a structured confirmation checklist in `CONTRIBUTION_CHECK.md`, and
  3. Show conditional draft bullets clearly marked `[Pending Personal Contribution Confirmation]`.

---

## 2. Contribution & Mastery Record Schema

Record each role-relevant module or feature using these fields (also mirrored optionally in `PROJECT_PROFILE.json -> contributions`):

| Field | Allowed Values / Description |
|---|---|
| `component_or_feature` | Specific module or capability name |
| `project_fact_ids` | Linked `E-xxx` evidence IDs proving the code/behavior exists |
| `contribution_status` | `unknown` / `user_confirmed` / `evidence_supported` (git/docs clue, still requires confirmation before solo claim) |
| `contribution_role` | Exact activities performed by user (requirements, design, coding, review, debugging, testing, integration) + explicit unknowns |
| `mastery_status` | `unassessed` / `L1` / `L2` / `L3` / `L4` / `L5` (from observed Learn tasks or labeled self-report—never auto-assumed) |
| `attribution` | `unknown` / `individual` / `team` / `third_party` / `ai_assisted` |
| `safe_claim` | Defensible phrasing allowed right now; unconfirmed ownership strictly excluded |

---

## 3. Automatic Handoff to Learn Mode

Whenever a high-relevance job competency maps to a real project feature where `mastery_status` is `unassessed` or below `L3`:
- Flag it in `LEARNING_GAPS.md` as an **Interview Defense Risk**.
- Generate a targeted **Learn Mode** study & verification task (pointing to exact files/symbols in the repo) so the candidate reaches at least `L3` (explain + trade-offs) before putting the bullet on a live resume.
