# Interview Pitch & Technical Probing Workflow

## 1. Layered Project Pitch (`career/INTERVIEW_PITCH.md`)

Generate pitches calibrated to time budget, keeping every claim strictly consistent with `PROJECT_PROFILE.json`, `CONTRIBUTION_CHECK.md`, and `RESUME_PROJECT.md`:

| Version | Target Setting | Structure |
|---|---|---|
| **30-Second Pitch** | Recruiter screen / elevator opener | 1-line problem & project → honest personal role (or objective project scope if pending) → single strongest verified mechanism/result |
| **1-Minute Overview** | Standard interview opener | Problem & users → macro architecture & core flow → 1 key engineering challenge & solution → verified status & honesty boundary |
| **3-Minute Deep Walkthrough** | Hiring manager / technical deep-dive | Problem & constraints → architecture + end-to-end execution trace → 2 concrete engineering decisions & trade-offs → verification/testing approach → known limitations & next steps |

---

## 2. Technical Probing Question Taxonomy (`career/INTERVIEW_QA.md`)

Prioritize realistic follow-up questions that technical interviewers actually ask to test genuine ownership:

1. **Architecture & Boundaries**: Why decompose the system into these components? Where does state live?
2. **Concrete Execution Trace**: Walk me line-by-line through what happens when input `X` arrives—including failure paths.
3. **Core Data Structures & Protocols**: What exact payload/schema passes between step A and step B? Why?
4. **Why / Trade-offs & Alternatives**: Why choose mechanism A over alternative B? What breaks if constraints change?
5. **Failure Modes & Edge Cases**: What happens on malformed inputs, infinite loops, timeouts, missing tools, or empty retrieval results?
6. **Testing, Evaluation & Observability**: How did you verify correctness? What isn't tested yet, and how would you evaluate quality systematically?
7. **Scaling & Evolution**: What is the first bottleneck if concurrency, context length, or corpus size grows 10x?
8. **Personal Decisions & Attribution**: Which specific decision or bug fix did *you* own versus teammates or AI tools?

---

## 3. Reference Answer Integrity Rules

Every reference answer in `INTERVIEW_QA.md` MUST visibly separate three tags:
- **`Verified Basis (`E-xxx`)`**: Exact source file/symbol, observed behavior, or confirmed fact the candidate can cite.
- **`Unverified / Honesty Boundary`**: What the repository does *not* currently implement or measure—coach the candidate to state this candidly rather than bluffing.
- **`Discussion / Improvement Direction`**: Thoughtful engineering next steps clearly framed as *"if we extended this, I would…"*—never stated as already implemented.
