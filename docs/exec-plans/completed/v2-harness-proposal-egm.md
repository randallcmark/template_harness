# Execution Plan: Harness v2 — Modernize Rules and Integrate the Elephant-Goldfish Method

Status: Completed

Owner: Agent

Created: 2026-12-10

Last Updated: 2026-12-10

## Goal

Re-evaluate the legacy harness rules in this template against modern agentic development harnesses and more capable models, and propose a v2 that, within the existing template path and structure:

1. contains an updated harness proposal, and
2. adds the skills and method for using the Elephant-Goldfish Model (EGM) within that harness.

The existing harness is kept; the v2 is additive.

## Non-Goals

- Do not replace or restructure the existing harness files (`AGENTS.md`, `docs/agent/`, `docs/architecture/`, `docs/product/`, `scripts/validate-harness.sh`) beyond additive routing updates.
- Do not adopt EGM as the only method; it is an alternative method that may be used instead of or alongside the default doc-rules workflow.
- Do not implement any product code, stack, or configuration for EGM; this repo has no product.

## Context

- Current repo: the agent harness template (`AGENTS.md`, `README.md`, `docs/`, `scripts/validate-harness.sh`).
- EGM source: https://github.com/google/elephant-goldfish-model (Apache-2.0), studied locally at `/tmp/egf`.
- EGM model: "Design with an elephant. Review with a goldfish." The elephant holds project context and drafts; goldfish are stateless, fresh-context reviewers; the human decides and approves.

## Acceptance Criteria

- An updated harness proposal exists at `docs/harness/v2-proposal.md` and states the v2 design, gap analysis, requirements, and the recommendation to evolve in place.
- A method doc for using EGM within this harness exists at `docs/harness/egm-method.md`.
- Skill definitions exist under `skills/` (one `SKILL.md` per skill) for the core EGM skills: `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-resolve`, `egm-lite`, `egm-drift-report`.
- Persona definitions exist under `agents/` for the Goldfish roles.
- `AGENTS.md` and `docs/agent/index.md` route to the new docs.
- `scripts/validate-harness.sh` checks the new skill and persona files and the new harness docs.
- `bash scripts/validate-harness.sh` passes.

## Plan

1. Create this execution plan.
2. Write the updated harness proposal at `docs/harness/v2-proposal.md`.
3. Write the EGM method doc at `docs/harness/egm-method.md`.
4. Create skill definitions under `skills/` and persona definitions under `agents/`.
5. Update routing in `AGENTS.md` and `docs/agent/index.md`; update `README.md` core layout.
6. Extend `scripts/validate-harness.sh` to check the new files.
7. Run the validation script and fix failures.

## Progress Log

- 2026-12-10: Created plan.
- 2026-12-10: Added `docs/harness/v2-proposal.md` and `docs/harness/egm-method.md`.
- 2026-12-10: Added skill definitions under `skills/` (egm-brainstorm, egm-draft, egm-review, egm-resolve, egm-lite, egm-drift-report).
- 2026-12-10: Added persona definitions under `agents/`.
- 2026-12-10: Updated routing in `AGENTS.md` and `docs/agent/index.md`; updated `README.md` core layout.
- 2026-12-10: Extended `scripts/validate-harness.sh` to check skills, personas, and harness docs.
- 2026-12-10: `bash scripts/validate-harness.sh` passes.

## Decisions

- Evolve in place (additive) rather than creating a new repo at the GitHub root, because the user wants to keep the existing harness.
- New top-level directories: `skills/` (skill definitions), `agents/` (Goldfish personas), `docs/harness/` (v2 proposal and EGM method).

## Validation

Commands to run before completion:

```sh
bash scripts/validate-harness.sh
```

## Risks

- Skill and persona content is adapted from EGM (Apache-2.0); keep attribution in the method doc.
- Over-claiming EGM capability for hosts that cannot spawn fresh-context subagents; the method must stop the review in that case.
- The template is un-adopted (`TODO(project)` markers remain); the v2 must not require adoption to be valid.
