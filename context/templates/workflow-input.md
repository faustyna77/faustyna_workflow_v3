# Faustyna workflow input

Use this Markdown contract only when you already know the answers. Otherwise start `/faustyna-interview <project-id>` and let it generate this file. Every section must contain a concrete answer or `not-applicable` / `null`; do not leave placeholders or store credentials.

## Source

- source_mode: `guided-interview` or `inspiration-link`
- source_url: literal public URL or `null`
- initial_intent: one-sentence product goal

## Product and user

- Target user
- Problem
- Current alternative and cost
- Product premise
- Domain decision

## MVP

- Main user flow
- Functional requirements
- Non-goals
- Adapted patterns and deliberate differences

## Design

- Screens and navigation
- Components and UI states
- Responsive and accessibility requirements
- Visual direction or Figma URL

## Technical foundation

- Frontend and runtime
- Backend/API and background work
- Data, auth, files, and integrations
- Tests and quality gates
- CI/CD and monitoring
- Hosting, region, budget, and deployment target

## Autopilot scope

- scope: `planning`, `through-verify`, or `through-deploy`

## Execution authorization

- bootstrap: `yes` or `no`
- implementation: `yes` or `no`
- application_workspace: literal path or `null`

## Test deployment authorization

- deployment_environment: `test`, `staging`, or `production`
- auto_deploy: `yes` or `no`
- deployment_provider: exact provider or `null`
- deployment_project: exact app/project/service identifier or `null`
- deployment_branch: exact Git branch or `null`
- deployment_region: exact region or `null`
- deployment_cost_limit: maximum cost or `null`
- expected_deployment_url: expected test/staging URL or `null`
- on_deployment_mismatch: `stop`

`auto_deploy: yes` is valid only for `test` or `staging` when every deployment field is concrete and the target matches exactly. `production` always requires current confirmation in the conversation. Never store tokens, passwords, or API keys.

## Open questions and constraints

- Known open decisions, legal/privacy constraints, deadline, budget, integrations, and risks.
