# Workflow artifacts

`projects/<project-id>/` contains the durable state for one product idea:

- `intake.md` — source mode and original input.
- `research.md` — public-app observations or interview findings.
- `product-brief.md` — user-approved product decisions and MVP.
- `design-brief.md` — user-approved screen, component, state, and visual decisions.
- `technical-foundation.md` — selected stack and hosting.
- `implementation-plan.md` — phases and acceptance checks.
- `bootstrap.md` — application workspace and scaffold evidence for adapters that write it.
- `progress.md` — implementation progress and focused test evidence.
- `verification.md` — acceptance evidence.
- `deployment.md` — approved target, live URL/revision, and production health evidence.
- `workflow-input.md` — optional prepared answers consumed by autopilot instead of an interactive interview.
- `interview.md` — literal answers and completeness evidence from the full-interview entry point.
- `autopilot-log.md` — completed autopilot stages, validation evidence, and blockers.

A later workflow stage reads earlier artifacts instead of recreating decisions from chat.
