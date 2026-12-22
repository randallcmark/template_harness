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
- `docs/harness/`: harness v2 proposal and the Elephant-Goldfish method.
- `skills/`: EGM skill definitions (one `SKILL.md` per skill).
- `agents/`: EGM persona definitions.
- `scripts/`: mechanical checks that keep the harness honest.

## Adoption Sequence

Apply the template to an existing project in phases.

### Phase 1: Make The Map Accurate

1. Copy the template files into the project.
2. Fix `AGENTS.md` routes if the project uses different paths.
3. Fill `docs/product/product-brief.md`.
4. Fill `docs/architecture/index.md`.
5. Fill `docs/agent/validation.md` with real commands.
6. Run `bash scripts/validate-harness.sh`.

### Phase 2: Capture Boundaries

1. Document current subsystem boundaries (see `docs/architecture/boundaries.md`).
2. List allowed and disallowed dependencies.
3. Add an architecture decision record for major existing choices.
4. Record unenforced boundary gaps in `docs/quality/technical-debt.md`.

### Phase 3: Make Validation Legible

1. Ensure install, lint, test, and smoke commands are copy-pasteable.
2. Add fixtures or scripts for common workflows.
3. Document browser validation for UI projects.
4. Record missing validation in technical debt.

### Phase 4: Add Mechanical Enforcement

1. Add checks for broken docs and placeholders.
2. Add project-specific architecture or import checks.
3. Add CI jobs for stable validation commands.
4. Promote repeated review comments into lint, test, or script rules.

### Phase 5: Maintain

1. Review `docs/quality/quality-score.md` on cadence.
2. Retire stale execution plans.
3. Close resolved debt entries.
4. Keep `AGENTS.md` short.

## Adoption Standard

A project is ready to use this harness when:

- `bash scripts/validate-harness.sh` passes.
- `docs/product/product-brief.md` describes the real product.
- `docs/architecture/index.md` describes the actual architecture.
- `docs/agent/validation.md` contains commands that work on a clean checkout.
- Current known gaps are recorded in `docs/quality/technical-debt.md`.
- No `TODO(project)` markers remain in product or architecture docs.

## Optional experimental v3

Try the [standalone experimental harness](experiments/v3/README.md) in a separate project or trial worktree. The existing root v1/v2 adoption and validation are unchanged.
