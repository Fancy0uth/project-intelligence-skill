# Resume Project Writing Principles (CN / EN / Bilingual)

## 1. PAR & STAR Are Narrative Tools, Not Evidence Substitutes

- Use **MIT PAR** (Project, Action, Result) and **Harvard Resume** clarity principles to structure concise bullets, and **Amazon STAR** (Situation, Task, Action, Result) for behavioral/interview storytelling.
- Never fabricate the "Action" (if personal ownership is unconfirmed) or the "Result" (if no test/metric/outcome exists) just to fill a template slot.

---

## 2. Bullet Structure Formula

### When Personal Contribution Is Confirmed (`user_confirmed`)
```text
[Specific Personal Action Verb] + [Role-Relevant Problem / Subsystem]
+ [Concrete Technical Mechanism or Design Choice]
+ [Verified Outcome / Artifact / Scope] (+ [Real Quantitative Metric ONLY if verified])
```

### When Personal Contribution Is NOT Yet Confirmed (`unknown` / `evidence_supported` only)
- Present an **Objective Project Statement** first (third-person, repo-scoped), followed by a clearly labeled **`[Draft Pending Confirmation]`** template showing which ownership facts the candidate must verify before moving it onto a resume.
- **Example (Hypothetical Illustration Only)**:
  - *Weak / Generic*: "Used LangChain, FAISS, and Embeddings to build a knowledge base."
  - *Safe Objective Fact (pre-confirmation)*: "Repository implements document chunking, hybrid retrieval, context assembly, and source-citation validation (verified in `src/...`, unit tests passing; no retrieval accuracy benchmark recorded)."
  - *Confirmed Personal Bullet (only AFTER user confirms scope)*: "Implemented source-citation verification in the RAG answer pipeline to flag unsupported claims against retrieved chunks, verified with 12 unit test cases covering missing and conflicting citations." (Notice: zero fabricated "reduced hallucination by X%"!)

---

## 3. Language-Specific Craft

| Language | Style Guidelines | Avoid |
|---|---|---|
| **Chinese (中文)** | Crisp, natural engineering phrasing; keep standard English technical terms (`Agent Loop`, `Tool Calling`, `Hybrid Retrieval`, `JSON Schema`) without awkward literal translation | Empty fluff ("深度赋能", "全面主导", "业界领先"), buzzword lists |
| **English** | Strong, accurate action verbs (`Implemented`, `Designed`, `Refactored`, `Verified`, `Built`, `Debugged` — scaled honestly to actual role); active voice; concise clauses (1–2 lines per bullet) | Word-for-word translation from Chinese, inflated verbs (`Architected enterprise-scale…` for a student prototype) |
| **Bilingual** | Keep technical claims, scope, and evidence IDs 100% consistent across CN and EN versions | Having EN claim higher ownership or metrics than CN |

---

## 4. Mandatory Pre-Delivery Resume Checklist

1. Does every bullet map to an explicit `E-xxx` evidence ID in `EVIDENCE.json`?
2. Are all unconfirmed personal contributions separated from ready-to-use first-person bullets?
3. Are all numbers real, scoped, and verifiable (zero fabricated percentages, latency drops, or user counts)?
4. Can the candidate trace every single mentioned mechanism back to real source lines in an interview?
5. Are seniority tone and claims calibrated honestly (e.g., Intern / New Grad vs Senior)?
