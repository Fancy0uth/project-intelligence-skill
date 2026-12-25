# Learn Mode: First Principles & Mastery Model

## 1. First Principles of Codebase Learning

The goal of studying a codebase is **not** reading every file, memorizing syntax, or generating a bloated wall of documentation. The goal is building an actionable mental model that lets the learner:
- explain how the system works end-to-end,
- locate and diagnose defects,
- safely modify behavior, and
- transfer mechanisms to new engineering tasks.

Three foundational learning mechanisms govern Learn Mode:

1. **Whole-to-Part Framing**: Establish system purpose, boundaries, and macro architecture before zooming into subsystems or functions.
2. **Execution-Path & Knowledge-Dependency Ordering**: Sequence modules by actual runtime execution chains and conceptual prerequisites so control flow, data flow, and concepts reinforce each other—never recite the directory tree alphabetically.
3. **Active Recall & Practice Feedback**: Reading an explanation does not equal mastery. Learners verify understanding through restatement, tracing unseen inputs, debugging edge cases, making small targeted modifications, and reproducing core mechanisms in isolation.

### Learner Adaptation
- Calibrate to the learner's background, available time, and goal (quick onboarding, deep source reading, interview defense, or independent reproduction).
- For learners who already know programming fundamentals but have not independently built e.g. an AI Agent runtime, focus directly on core runtime mechanisms and real execution paths, filling foundational gaps only on demand instead of prescribing a blanket syllabus.

---

## 2. Five-Level Mastery Model (L1 – L5)

| Level | Observable Capability | Verification Task |
|---|---|---|
| **L1 — Can Introduce** | Explain project goal, core capabilities, and actual tech stack in own words | 60-second verbal/written summary without reading notes |
| **L2 — Can Walkthrough** | Draw macro architecture and trace one concrete input end-to-end without a long doc | Whiteboard/Mermaid sketch + step-by-step call trace on a new input |
| **L3 — Can Explain** | Explain underlying principles, failure modes, key data structures, and design trade-offs | Answer probing "why / what if" questions grounded in source |
| **L4 — Can Modify** | Locate relevant files independently, implement a small behavioral change, and verify it | Complete a scoped change exercise + describe/run verification |
| **L5 — Can Reproduce** | Rebuild the core mechanism in a clean, isolated minimal implementation and test it | Build & run a standalone minimal demo reproducing the mechanism |

### Strict Rating Discipline
- **Never** mark a module or skill as "mastered" solely because the learner read a generated guide or because AI wrote code in a Vibe Coding repo.
- Ratings must cite explicit evidence: a user-completed verification task, a verified code modification/demo, or an explicitly labeled self-assessment (`USER_CONFIRMED`, noting self-report limitation).
- Practical recommendation: target **L3** for important portfolio/interview projects, advancing to **L4/L5** for core competencies the user intends to own deeply.

---

## 3. Methodological References

- **codebase-learning** (<https://github.com/shuaibilx/codebase-learning>): Source-linked, resumable modular curriculum with isolated minimal demos.
- **understand-codebase** (<https://github.com/Orchardseed/understand-codebase-skill>): Fast onboarding focused on real runtime execution paths rather than static file tours.
- **Codebase Explorer** (<https://github.com/ayo4code/Codebase-Explorer>): Build a global mental model first, then dive into high-signal modules.
- **ECC Code Tour** (<https://github.com/affaan-m/ECC/tree/main/skills/code-tour>) & **Microsoft CodeTour** (<https://github.com/microsoft/codetour>): Navigable walkthroughs anchored to exact file paths and line numbers (optional integration).

*Note*: Always respect target repository licenses and attribution; avoid copying large verbatim blocks of third-party code into public learning materials.
