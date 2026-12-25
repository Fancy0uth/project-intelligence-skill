# Showcase Audience & Judgment Model

Before choosing a template or writing copy, map the audience's core decision criteria. Official conference, competition, or organizer guidelines **always override** default templates; when no formal rules are provided, declare defaults explicitly as assumptions.

| Audience / Occasion | Core Judgment They Must Make | Prioritize Showing | De-emphasize or Exclude | Typical Pattern IDs |
|---|---|---|---|---|
| **Academic Conference / Research Peers** | Is the research question valid, the method sound, and the evaluation rigorous? | Research motivation, method diagram, baselines, experimental setup, quantitative results with units, limitations, citations | Marketing slogans, unverified SOTA claims | `S01`, `S02`, `S03`, `S04` |
| **Tech Conference / Engineers** | Is this design sound, interesting to learn from, or worth adopting? | System architecture, real execution chain, core mechanisms, design trade-offs, test/reliability status, repo/open-source entry | Long market narratives, purely decorative illustrations | `S05`, `S06`, `S03` |
| **Hackathon / Competition Judges** | Is the idea compelling, does a real prototype work, and does it meet judging criteria? | Concrete pain point, differentiator, real working demo/flow, actual implementation vs roadmap, explicit alignment with rubric | Pretending unbuilt roadmap items already work | `S11`, `S07`, `S05` |
| **Startup Pitch** | Is there a real user need, differentiated product, and credible path forward? | User & pain point, product solution, differentiation, business model, real market/usage evidence, milestones, team | Low-level source code details irrelevant to business judgment | `S09`, `S07`, `S08` |
| **Investors / Diligence** | Does this team and product merit deeper due diligence? | Problem/solution clarity, market & competition, verified traction/evidence, team credibility, key risks, specific ask (only if authorized & real) | Fabricated TAM/revenue/financial projections, fake customer logos | `S10`, `S09` |
| **Enterprise Executives / Business Stakeholders** | Does this solve a business problem, what is its real delivery status, and what decision is needed? | Current workflow pain, proposed solution, verified outcomes/pilot status, rollout plan, risks, concrete decision ask | Unnecessary low-level code trivia or buzzword flexing | `S12`, `S06` |
| **Product Expo / Prospective Users** | What problem does this solve for me, how do I use it, and should I try it? | Real UI/interface, step-by-step user journey, concrete use cases, practical value, verified access link/QR | Internal architecture jargon, dependency lists | `S07`, `S08` |
| **Technical Portfolio** | Are the project outcomes, engineering judgment, and personal contributions credible? | Representative hero visual, verified capabilities, architecture/engineering decisions, evidence links, honest attribution | Unconfirmed team/company secrets, inflated ownership claims | `S05`, `S06`, `S07` |

## Official Rules Precedence
- If the user provides a conference CFP (e.g., NeurIPS/CVPR/CHI/VIS size & orientation rules), hackathon judging rubric, or company slide/poster template, map every section explicitly to those requirements in `SHOWCASE_BRIEF.md`.
- Never claim a default layout "conforms to NeurIPS/IEEE/YC official standards" unless actual requirements were supplied and verified line-by-line.
