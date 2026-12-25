# Twelve Poster Narrative & Layout Patterns (S01 – S12)

These 12 patterns are **distinct information-hierarchy and evidence-organization strategies**, not 12 color skins. Patterns may be selected singly or combined (e.g., `S05 + S11` for an engineering-heavy hackathon). All 12 are original structural specifications informed by `benchmark-library.md`.

Each pattern maps to one of four distinct structural rendering archetypes supported in `scripts/render_poster.py`:
- `academic_grid` (3-column research & evaluation layout)
- `engineering_arch` (central topology/execution-chain canvas + flanking component/trace bands)
- `commercial_pitch` (asymmetric executive/investor one-pager hierarchy with KPI/evidence strip & decision ask)
- `hackathon_demo` (interactive prototype/user-journey hero stage + innovation/rubric/honest-status cards)

---

## S01 — Classic Academic Research (`academic_grid`)
- **Purpose**: Communicate a complete research study with transparent problem, method, experiments, and limitations.
- **Audience**: Academic conference attendees, research peers, faculty reviewers.
- **Trigger Conditions**: Repository contains research algorithm/model + reproducible evaluation or experimental script/results.
- **Narrative Sequence**: Research Problem & Motivation → Method / Formulation → Experimental Setup & Results → Conclusions & Limitations.
- **Content Regions**: Title/Authors/Affiliation header; Col 1 (Problem, Motivation, Dataset); Col 2 (Method Pipeline Diagram + Key Formulation); Col 3 (Results Table/Chart, Ablation/Analysis, Limitations, References/QR).
- **Required Evidence**: Real method source (`SOURCE`), dataset/baseline specification, actual experimental results (`RUNTIME` or verified report) — or explicit `Pending Verification` if unexecuted.
- **Hero Visual**: Method pipeline diagram paired with primary results table/chart.
- **Size/Orientation Constraints**: Standard A0/A1 landscape (default) or portrait per venue CFP.
- **Layout Archetype**: `academic_grid` (balanced 3-column academic flow).
- **Risks / Anti-Patterns**: Dense paper-style paragraphs (see B06 warning); claiming SOTA without baseline parity; omitting negative results/limitations.
- **Benchmark IDs**: `B04`, `B05`, `B06`, `B07`, `B08`, `B10`, `B11`.

## S02 — Core Conclusion / Finding-First (`academic_grid` — conclusion hero variant)
- **Purpose**: Lead immediately with a single verified takeaway so passersby grasp the main finding in 5 seconds.
- **Audience**: Busy conference attendees, interdisciplinary researchers, poster hall browsers.
- **Trigger Conditions**: Project has one strong, clearly verified empirical finding or key design result supported by solid evidence.
- **Narrative Sequence**: Core Finding / Conclusion Banner → Direct Supporting Evidence → Method Summary → Implications & Limitations.
- **Content Regions**: Oversized Conclusion Headline Banner; Center Hero Evidence Panel; Left Supporting Method Strip; Right Implications, Limitations & QR.
- **Required Evidence**: Verified experimental or empirical outcome directly backing the headline claim (`RUNTIME` or verified artifact). **Do NOT select S02 if no verified result exists.**
- **Hero Visual**: Bold takeaway statement paired immediately with the decisive visual/chart.
- **Size/Orientation Constraints**: Landscape A0/A1 strongly preferred for wide headline band.
- **Layout Archetype**: `academic_grid` (`variant: "conclusion_hero"`).
- **Risks / Anti-Patterns**: Manufacturing a bold headline when evidence is preliminary or untested; burying caveats.
- **Benchmark IDs**: `B02`, `B07`.

## S03 — Algorithm & Method Deep-Dive (`academic_grid` — wide center method)
- **Purpose**: Explain a novel or technically intricate algorithm, mechanism, or pipeline step-by-step.
- **Audience**: ML/systems researchers, algorithm engineers, technical reviewers.
- **Trigger Conditions**: Core value lies in a non-trivial algorithm, protocol, or multi-stage pipeline rather than UI or business model.
- **Narrative Sequence**: Known Bottleneck → Core Mechanism → Step-by-Step Pipeline → Verification & Boundary Conditions.
- **Content Regions**: Header; Left narrow column (Problem & Constraints + Input Spec); Wide Center column (Large Algorithm/Method Diagram + Pseudocode/Key Equations); Right column (Output Comparison, Complexity/Limits, Verification).
- **Required Evidence**: Verified algorithm implementation (`SOURCE`), exact inputs/outputs, boundary conditions, and test/eval evidence.
- **Hero Visual**: Large central method flowchart with concrete input-to-output transformation callouts.
- **Size/Orientation Constraints**: Landscape preferred to give center pipeline adequate horizontal span.
- **Layout Archetype**: `academic_grid` (`variant: "method_center"`).
- **Risks / Anti-Patterns**: Abstract boxes that hide actual data structures or formulas; pretending a wrapper around an off-the-shelf API is a new algorithm.
- **Benchmark IDs**: `B05`, `B08`, `B09`.

## S04 — Experimental Evaluation & Benchmark (`academic_grid` — data-dominant)
- **Purpose**: Foreground rigorous benchmarking, ablation studies, or comparative evaluation.
- **Audience**: Evaluation committees, research peers, applied scientists deciding whether to adopt a method.
- **Trigger Conditions**: Repository includes benchmark harness, baselines, datasets, and measured metric outputs.
- **Narrative Sequence**: Evaluation Objective → Experimental Setup & Baselines → Primary Quantitative Results → Error/Ablation Analysis & Caveats.
- **Content Regions**: Header; Top/Left Setup & Baseline Parity Card; Dominant Center-Right Results Charts/Tables with direct labels and units; Bottom Error Analysis & Threats to Validity.
- **Required Evidence**: Real baseline definitions, dataset/split details, exact metric definitions & units, verified numeric runs. **Zero fabricated charts permitted.**
- **Hero Visual**: Directly labeled comparison chart + structured metric table with units and sample sizes.
- **Size/Orientation Constraints**: Landscape A0/A1 or wide screen slide/sheet for legible data tables.
- **Layout Archetype**: `academic_grid` (`variant: "eval_focus"`).
- **Risks / Anti-Patterns**: Cherry-picking metrics, missing units or baselines, drawing synthetic bars when runs failed or were skipped.
- **Benchmark IDs**: `B05`, `B06`, `B08`.

## S05 — System Architecture & Runtime Topology (`engineering_arch`)
- **Purpose**: Make a complex software/agent system immediately intelligible through its real boundaries, components, and execution flow.
- **Audience**: Software engineers, tech conference attendees, architecture reviewers, technical portfolio readers.
- **Trigger Conditions**: Multi-module engineering system, agent runtime, backend service, or developer tool.
- **Narrative Sequence**: System Goal & Boundary → Macro Architecture Topology → Component Responsibilities → Concrete Execution Chain & Maturity.
- **Content Regions**: Engineering Header (Stack + Maturity Badge); Wide Central Architecture Topology Canvas (real components + directional edges); Side Component Specs; Bottom End-to-End Execution Trace Strip + Trade-offs & Verified Scope.
- **Required Evidence**: Verified component boundaries, directional calls/data flows (`SOURCE`), runtime trace anchors, honest maturity tags.
- **Hero Visual**: Clean central topology diagram mapping real code components and data flow.
- **Size/Orientation Constraints**: Landscape (16:9 / A1 / A0) optimal for topology readability.
- **Layout Archetype**: `engineering_arch`.
- **Risks / Anti-Patterns**: Copying folder trees instead of runtime components; showing planned microservices as implemented; hiding failure/fallback paths.
- **Benchmark IDs**: `B01`, `B03`.

## S06 — Engineering Technical Case Study (`engineering_arch` — problem/solution split)
- **Purpose**: Present a concrete engineering problem, design constraints, chosen solution, and verified impact or trade-offs.
- **Audience**: Senior engineers, engineering managers, tech meetups, portfolio reviewers.
- **Trigger Conditions**: Project solves a distinct engineering bottleneck (e.g., context overflow, tool validation, latency, reliability).
- **Narrative Sequence**: Engineering Pain Point → Constraints & Why Naive Fails → Implemented Solution → Verified Behavior / Trade-offs.
- **Content Regions**: Header; Top Split Banner (Before/Problem vs After/Solution Mechanism); Center Key Implementation & Execution Path; Bottom Verified Results / Qualitative Comparison + Known Limits.
- **Required Evidence**: Real problem context, source-verified mechanism, real before/after data (if unavailable, use factual structural/flow comparison only).
- **Hero Visual**: Side-by-side problem vs. implemented architecture/mechanism comparison.
- **Size/Orientation Constraints**: Landscape or tall portrait one-pager.
- **Layout Archetype**: `engineering_arch` (`variant: "case_split"`).
- **Risks / Anti-Patterns**: Inventing "40% faster" numbers without benchmark runs; framing library installation as engineering innovation.
- **Benchmark IDs**: `B01`, `B03`.

## S07 — Product Visual-First Showcase (`hackathon_demo` — UI hero)
- **Purpose**: Show users or expo visitors immediately what the product looks like and does through real interface evidence.
- **Audience**: Product expo visitors, potential users, design/product reviewers.
- **Trigger Conditions**: Project has an interactive UI, CLI visual output, or verified real screenshots/demo.
- **Narrative Sequence**: Product Positioning → Hero Interface / Real Demo → Core Capabilities → Practical Value & Try-It Link.
- **Content Regions**: Crisp Product Header; Dominant Center Hero Screenshot / Real Output Frame (explicitly tagged `Real Screenshot` or `Conceptual — Not Yet Implemented`); 3–4 Short Capability Callouts; Access/QR Footer.
- **Required Evidence**: Real implemented interface or real captured output; any conceptual wireframe must carry an unmistakable disclaimer.
- **Hero Visual**: Large annotated real screenshot or captured terminal/app run.
- **Size/Orientation Constraints**: Portrait or landscape poster / booth standee.
- **Layout Archetype**: `hackathon_demo` (`variant: "visual_hero"`).
- **Risks / Anti-Patterns**: Passing off AI-generated mockups as working UI; cluttering the hero image with internal tech-stack jargon.
- **Benchmark IDs**: `B03`, `B11`, `B15`.

## S08 — User Journey & Workflow Story (`hackathon_demo` — step-by-step strip)
- **Purpose**: Walk non-technical or product-focused audiences through how a user accomplishes a real task from start to finish.
- **Audience**: Prospective users, UX/HCI reviewers, product stakeholders.
- **Trigger Conditions**: Value is clearest as a multi-step interaction sequence (input → workflow → output).
- **Narrative Sequence**: User Pain Point → Scenario Context → Step-by-Step Usage Flow (3–5 steps) → Tangible User Benefit.
- **Content Regions**: Persona & Pain Header; Horizontal 3–5 Step Visual Journey Track with concrete step artifacts; Right/Bottom Outcome & Access Panel.
- **Required Evidence**: Verified user workflow paths in actual code; never fabricate user quotes or satisfaction scores.
- **Hero Visual**: Numbered sequential workflow strip showing concrete user inputs and system responses.
- **Size/Orientation Constraints**: Wide landscape works best for horizontal journeys; vertical timeline for portrait.
- **Layout Archetype**: `hackathon_demo` (`variant: "user_journey"`).
- **Risks / Anti-Patterns**: Including unimplemented steps as if seamless; fabricating customer testimonials.
- **Benchmark IDs**: `B11`.

## S09 — Startup Pitch Poster (`commercial_pitch` — pitch layout)
- **Purpose**: Communicate a venture-style product thesis concisely for demo days, accelerators, or founder booths.
- **Audience**: Accelerator judges, startup community, early adopters, angel investors.
- **Trigger Conditions**: Commercial product or venture prototype pitched at a demo day or startup event.
- **Narrative Sequence**: Clear Value Proposition → User Pain & Solution → Product Proof & Differentiation → Real Progress / Traction → Next Milestone.
- **Content Regions**: High-Impact Value Proposition Banner; Left Problem/Solution + Product Visual; Right Differentiation, Verified Progress/Traction Strip, Business Model (if real) & Next Step.
- **Required Evidence**: Real product capability (`SOURCE`/`RUNTIME`) and strictly real commercial/user evidence; mark pre-revenue/pre-traction honestly.
- **Hero Visual**: Crisp value proposition paired with real product proof and structured differentiation grid.
- **Size/Orientation Constraints**: Landscape booth poster or portrait standee.
- **Layout Archetype**: `commercial_pitch`.
- **Risks / Anti-Patterns**: Fabricating TAM/revenue/customers; claiming YC/Sequoia certification; burying what actually works today.
- **Benchmark IDs**: `B12`, `B13`, `B14`, `B15`, `B16`.

## S10 — Investor One-Pager (`commercial_pitch` — executive one-pager)
- **Purpose**: Provide a crisp, scannable, diligence-ready single-page brief for investor review.
- **Audience**: Angel investors, VCs, corporate venture leads.
- **Trigger Conditions**: Investor outreach, follow-up diligence, or pitch competition handout.
- **Narrative Sequence**: One-Line Positioning → Customer & Market Context → Product & Business Model → Verified Evidence/Traction → Team, Risks & Specific Ask (if authorized).
- **Content Regions**: Executive Masthead; Asymmetric 2-Column One-Pager (Left: Problem, Product/Tech Moat, Business Model; Right: Verified KPI/Evidence Box, Competitive Context, Team & Ask/Status with explicit `Not Provided / Pre-Launch` markers where applicable).
- **Required Evidence**: Verified code/product facts + user-supplied & authorized business/team/financial materials only. Missing commercial fields must be omitted or explicitly labeled unavailable.
- **Hero Visual**: Scannable KPI/Evidence summary strip adjacent to concise contextual narrative.
- **Size/Orientation Constraints**: Portrait A4/Letter or landscape 1-page printable HTML/PDF.
- **Layout Archetype**: `commercial_pitch` (`variant: "one_pager"`).
- **Risks / Anti-Patterns**: Inventing financial projections, customer pipelines, or funding asks; leaking private investor terms without authorization.
- **Benchmark IDs**: `B13`, `B14`.

## S11 — Hackathon & Competition Showcase (`hackathon_demo` — competition layout)
- **Purpose**: Maximize clarity for fast-moving judges evaluating originality, working prototype execution, and impact.
- **Audience**: Hackathon judges, competition mentors, peer builders.
- **Trigger Conditions**: Hackathon submission, demo booth, or 3-minute competition pitch.
- **Narrative Sequence**: Hook & Problem → Innovation / Angle → Real Working Demo & Architecture → Implemented vs. Roadmap → Potential Impact & Rubric Match.
- **Content Regions**: Bold Pitch Header + Track Tag; Left-Center Working Prototype Flow / Demo Proof; Right Panel (Innovation Points, Under-the-Hood Verified Stack, Judging Criteria Alignment); Bottom Honest Scope Bar (Built Today vs. Next Steps).
- **Required Evidence**: Working MVP proof (`SOURCE`/`RUNTIME`), explicit separation of built features vs future ideas, official competition rubric if given.
- **Hero Visual**: Working prototype flow/demo proof framed beside concise judging-rubric highlights.
- **Size/Orientation Constraints**: Landscape 16:9 / A1 (easily projected or viewed on laptop/booth).
- **Layout Archetype**: `hackathon_demo`.
- **Risks / Anti-Patterns**: Passing off slides or roadmap as live features; ignoring official judging criteria; unreadable tiny code dumps.
- **Benchmark IDs**: `B15`, `B16`, `B17`.

## S12 — Enterprise Business & Executive Briefing (`commercial_pitch` — enterprise briefing)
- **Purpose**: Help internal leadership or business stakeholders evaluate operational value, delivery readiness, and resource decisions.
- **Audience**: Engineering VPs, product directors, enterprise executives, business sponsors.
- **Trigger Conditions**: Internal project review, pilot readout, quarterly leadership update, or resource request.
- **Narrative Sequence**: Current Business Workflow Pain → Objective → Implemented Solution → Delivery Status & Verified Results → Risks & Decision Ask.
- **Content Regions**: Executive Summary Header (Status + Confidentiality Tag); Left Current State vs. Solution Flow; Right Delivery Readiness Matrix (Implemented / Tested / Pending), Verified Outcomes (expected benefits clearly labeled `Expected — Unmeasured`), Risks & Decision Needed.
- **Required Evidence**: Verified internal workflow/implementation status, explicit confidentiality scope, real pilot numbers if any (never present projected ROI as realized savings).
- **Hero Visual**: Clean operational workflow comparison + readiness & decision scorecard.
- **Size/Orientation Constraints**: Landscape 16:9 or printable A4/A3 executive sheet.
- **Layout Archetype**: `commercial_pitch` (`variant: "enterprise_brief"`).
- **Risks / Anti-Patterns**: Leaking sensitive internal credentials/URLs; conflating expected ROI with measured outcomes; drowning executives in class names.
- **Benchmark IDs**: Informed by communication & audience models (`audience-model.md`, `B12`).
