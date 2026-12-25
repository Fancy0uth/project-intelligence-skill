# Six-Layer Project-to-Role Mapping & Career Workflow

## 1. Six-Layer Mapping Architecture

Every career claim must trace cleanly across six layers:

| Layer | Question Answered | Output Artifact |
|---|---|---|
| **1. Job Demand** | What actual work tasks does this role require? | `ROLE_ANALYSIS.md` |
| **2. Competency** | Which general (`C01`–`C08`) & domain competencies enable that work? | `ROLE_ANALYSIS.md` |
| **3. Project Fact** | What real implementation exists in the repository? | `PROJECT_PROFILE.json` / `EVIDENCE.json` |
| **4. Personal Action** | What did the candidate personally design, build, debug, or verify? | `CONTRIBUTION_CHECK.md` |
| **5. Evidence / Outcome** | What do source, diffs, tests, evals, or user confirmation prove—and what are the limits? | `CAPABILITY_MAPPING.md` |
| **6. Communication** | How should this be expressed in a resume, 30–180 s pitch, and deep Q&A? | `RESUME_PROJECT.md`, `INTERVIEW_PITCH.md`, `INTERVIEW_QA.md` |

---

## 2. Capability Mapping Table Contract (`career/CAPABILITY_MAPPING.md`)

Required columns:

```text
Job Task | Competency ID | Project Fact | Personal Contribution & Mastery |
Evidence ID / Locator | Verified Outcome & Limitations | Match Status |
Recommended Expression | Confirmation / Learn Gap Action
```

### Four Match Statuses
- `direct-supported`: Real project implementation + verified evidence + confirmed personal contribution directly support the competency.
- `partial`: Project covers part of the competency (e.g., local prototype without scale/eval), or only adjacent mechanics exist.
- `needs-confirmation`: Real project fact exists, but personal contribution, attribution, or mastery level is not yet confirmed (or runtime evidence is missing).
- `not-evidenced`: Current repository does not supply evidence for this job requirement. (**Note**: "not evidenced in this repo" never means "candidate lacks the skill"—it simply means this project cannot prove it.)

---

## 3. Ten-Step Career Mode Workflow

1. **Confirm Positioning**: Target role/JD, seniority level (e.g., Intern vs New Grad vs Senior), language (CN/EN/bilingual), desired deliverables (resume-only vs full career suite), and candidate contribution context.
2. **Reverse-Extract Role Demands** (`ROLE_ANALYSIS.md`): Identify concrete work tasks, hard vs preferred requirements, and explicitly marked `INFERRED` duties.
3. **Select High-Relevance Project Slices**: Query `PROJECT_PROFILE.json` for the highest-signal modules tied to target competencies; avoid listing irrelevant boilerplate.
4. **Audit Personal Attribution & Mastery** (`CONTRIBUTION_CHECK.md`): Separate repo facts from personal actions and mastery (`contribution-evidence.md`).
5. **Structure Engineering Stories**: For each key slice, organize `Problem -> Constraints -> Decision -> Implementation -> Verification/Outcome -> Trade-offs/Limits`.
6. **Build Six-Layer Mapping** (`CAPABILITY_MAPPING.md`): Assign match statuses (`direct-supported` / `partial` / `needs-confirmation` / `not-evidenced`) with exact `E-xxx` locators.
7. **Draft Resume Descriptions** (`RESUME_PROJECT.md`): Follow `resume-writing.md`; produce CN, EN, or bilingual output strictly constrained by confirmed evidence.
8. **Build Interview Materials** (`INTERVIEW_PITCH.md`, `INTERVIEW_QA.md`): Follow `interview-workflow.md` for layered pitches and source-anchored probing questions.
9. **Classify Gaps & Connect Learn Mode** (`LEARNING_GAPS.md`): Distinguish (a) missing project feature, (b) missing test/eval evidence, (c) unverified personal mastery, and (d) role mismatch; assign concrete Learn-mode or benchmark tasks.
10. **Final Quality Audit**: Verify every resume bullet and interview answer is role-relevant, factual, defensible under follow-up, and free of unconfirmed ownership or fabricated metrics.

---

## 4. Output Layout & Minimal-Request Rule

Full Career Mode suite:
```text
<output-dir>/career/
├── ROLE_ANALYSIS.md
├── CAPABILITY_MAPPING.md
├── CONTRIBUTION_CHECK.md
├── RESUME_PROJECT.md
├── INTERVIEW_PITCH.md
├── INTERVIEW_QA.md
└── LEARNING_GAPS.md
```

**Scope discipline**: If the user requests *only* resume bullets, deliver `RESUME_PROJECT.md` (with inline evidence references and mandatory personal-confirmation items) rather than dumping all seven files unasked. Deliver the full suite when a complete Career Mode analysis is requested.
