# Portable workflow contract

This file is the agent-agnostic source of truth for the Faustyna workflow. The canonical executable description is `.agents/skills/faustyna-workflow/SKILL.md`.

## Lifecycle

```text
start → research → shape → design → stack → plan → bootstrap → implement → verify → deploy
```

Every arrow means a file-based handoff. A stage may not silently replace the output of an earlier stage with chat context.

## Full-interview entry point

`interview` is the recommended single entry point for a new project. It creates a complete `workflow-input.md` and `interview.md` from one structured user interview, then hands off to autopilot. It can continue through implementation and verification when authorized, and can auto-deploy only an exact authorized test/staging target. Production, a mismatch, missing data, or a new paid service require current confirmation.

## Brief-first autopilot

`autopilot` is an optional orchestration mode, not a lifecycle stage. It reads `workflow-input.md`, creates the normal artifacts in order, and may proceed from `start` through `plan` without asking questions already answered in the file. It may continue through `verify` only when the input explicitly authorizes bootstrap and implementation. It auto-deploys only an exact authorized test/staging target; production, a mismatch, missing data, or a new paid service require current confirmation.

## Platform adapters

- Hermes loads project skills from `.hermes/skills/`; after `hermes skills trust .` and a fresh session, request a skill by name in a normal message, for example: `Use the faustyna-interview skill for project <project-id>. Start the full interview now.` Hermes does not expose project skills as custom `/faustyna-*` commands.
- Claude Code uses `.claude/skills/`; invoke `/faustyna-interview <project-id>` or any individual `/faustyna-*` stage.
- OpenCode uses `.opencode/commands/` for the `/faustyna-*` commands and `.agents/skills/faustyna-workflow/` as their portable implementation.
- Cursor discovers `.cursor/skills/` and `.agents/skills/`; use its `/` skill menu to select `faustyna-interview` or another `faustyna-*` skill.
- Codex CLI and ChatGPT Codex discover the portable skill under `.agents/skills/`; select `faustyna-workflow` with `/skills`, then request an `interview` or another workflow stage. They do not guarantee a custom `/faustyna-*` command.
- Herdr is an agent workspace/orchestrator, not the reasoning agent. Run a supported agent inside Herdr; that agent loads the appropriate adapter.
- Any Agent Skills-compatible host can follow the portable core when its project instructions point to it.

## Security boundary

Research public inspiration without bypassing authentication or copying code/brand assets. Deployment, production writes, paid API usage, and design-canvas writes require explicit user confirmation.
