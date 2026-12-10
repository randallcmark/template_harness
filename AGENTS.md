# Agent Instructions

This file is a map, not a manual. Keep it short enough to stay in context.

## Start here

1. Read this file.
2. Read `docs/agent/index.md`.
3. Read only the deeper docs relevant to the task.
4. For complex work, create or update an execution plan in `docs/exec-plans/active/`.

## Operating Rules

- Do not invent product behaviour.
- Do not make broad refactors without an execution plan.
- Prefer small, reviewable changes.
- Update docs when behaviour changes.
- Run the project’s documented validation commands before proposing completion.
- If the agent gets stuck, improve the harness: add the missing doc, command, check, or route.
- Treat repository-local knowledge as the system of record. External context must be captured in docs before it is relied on.
- Preserve user work. Do not revert unrelated changes.

## Routing

For a full routing table see `docs/agent/index.md`. Quick reference:

- Product work → `docs/product/`
- Architecture work → `docs/architecture/`
- UI work → `docs/agent/ui-ux-rules.md`
- AI work → `docs/agent/ai-feature-rules.md`
- Security work → `docs/agent/security-rules.md`
- Validation → `docs/agent/validation.md`
- Docs maintenance → `docs/agent/doc-maintenance.md`
- Quality cleanup → `docs/quality/`
- Harness v2 proposal → `docs/harness/v2-proposal.md`
- EGM method and skills → `docs/harness/egm-method.md`, `skills/`, `agents/`
