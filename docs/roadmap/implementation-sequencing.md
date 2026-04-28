# Harness Adoption Sequence

Use this sequence when applying the template to an existing project.

## Phase 1: Make The Map Accurate

1. Copy the template files into the project.
2. Fix `AGENTS.md` routes if the project uses different paths.
3. Fill `docs/product/product-brief.md`.
4. Fill `docs/architecture/index.md`.
5. Fill `docs/agent/validation.md` with real commands.
6. Run `bash scripts/validate-harness.sh`.

## Phase 2: Capture Boundaries

1. Document current subsystem boundaries.
2. List allowed and disallowed dependencies.
3. Add an architecture decision record for major existing choices.
4. Record unenforced boundary gaps in `docs/quality/technical-debt.md`.

## Phase 3: Make Validation Legible

1. Ensure install, lint, test, and smoke commands are copy-pasteable.
2. Add fixtures or scripts for common workflows.
3. Document browser validation for UI projects.
4. Record missing validation in technical debt.

## Phase 4: Add Mechanical Enforcement

1. Add checks for broken docs and placeholders.
2. Add project-specific architecture or import checks.
3. Add CI jobs for stable validation commands.
4. Promote repeated review comments into lint, test, or script rules.

## Phase 5: Maintain

1. Review `docs/quality/quality-score.md` on cadence.
2. Retire stale execution plans.
3. Close resolved debt entries.
4. Keep `AGENTS.md` short.
