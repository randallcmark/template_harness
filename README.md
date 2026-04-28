# Agent Harness Template

This repository is a reusable operating-system template for agent-led software projects. It gives Codex and similar agents a small entry point, a structured knowledge base, executable planning habits, and validation hooks that can be retrofitted into existing projects.

The design follows the harness-engineering approach described by OpenAI: keep `AGENTS.md` as a map, make repo-local documentation the system of record, encode architecture and taste as durable constraints, and continuously maintain the harness when the agent struggles.

## Install Into A Project

1. Copy `AGENTS.md`, `docs/`, and `scripts/` into the target repository.
2. Replace every `TODO(project)` marker with project-specific facts.
3. Update `docs/agent/validation.md` with the target project's real commands.
4. Add project architecture decisions under `docs/architecture/decisions/`.
5. Run `bash scripts/validate-harness.sh` and fix every failure before relying on the harness.

Do not copy this template and leave placeholders in place. A stale or vague harness is worse than a small accurate one.

## Core Layout

- `AGENTS.md`: short context entry point for agents.
- `docs/agent/`: task protocols, rules, validation, and maintenance.
- `docs/architecture/`: system map, boundaries, and decision records.
- `docs/product/`: product truths, user journeys, and behavior contracts.
- `docs/exec-plans/`: active and completed execution plans.
- `docs/quality/`: recurring quality reviews and technical debt.
- `scripts/`: mechanical checks that keep the harness honest.

## Adoption Standard

A project is ready to use this harness when:

- `bash scripts/validate-harness.sh` passes.
- `docs/product/product-brief.md` describes the real product.
- `docs/architecture/index.md` describes the actual architecture.
- `docs/agent/validation.md` contains commands that work on a clean checkout.
- Current known gaps are recorded in `docs/quality/technical-debt.md`.
