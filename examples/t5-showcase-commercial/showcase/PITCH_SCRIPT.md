# Pitch Script: collab-product-app (90-Second Executive Readiness Briefing)

1. **0:00–0:25 (Status Headline)**: `collab-product-app` is currently an early local prototype consisting of two Python scripts—a JSON task store (`tasks.py`) and a weekly blocked-task markdown summary generator (`report.py`) (`E-001`, `E-002`). It is **not** pilot-ready today.
2. **0:25–0:60 (Audit Findings)**: Source verification surfaced three governance items before any rollout: README claims of Slack SSO, Stripe billing, and a 99.99% SLA are contradicted by the codebase (`E-003`); zero automated tests or measured ROI metrics exist (`E-006`); and credential-like entries in `.env.fixture` must be removed from version control (`E-005`).
3. **0:60–1:30 (Decision Ask)**: We ask leadership to decide whether to fund a scoped 2-week hardening sprint (automated tests, database persistence, clean docs) and define concrete pilot metrics before investing in Slack or enterprise integrations (`E-006`).
