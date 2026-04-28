# Architecture Index

This directory is the system map for the project. Replace placeholders during adoption.

## System Summary

TODO(project): Describe the product's architecture in 5-10 sentences. Include runtime shape, major services, primary data stores, and deployment model.

## Subsystems

| Subsystem | Purpose | Owner Doc |
| --- | --- | --- |
| TODO(project) | TODO(project) | TODO(project) |

## Architecture Routes

- Boundaries and dependency rules: `docs/architecture/boundaries.md`.
- Decision records: `docs/architecture/decisions/`.
- Product behavior: `docs/product/product-brief.md`.
- Quality gaps: `docs/quality/technical-debt.md`.

## Dependency Policy

TODO(project): State package manager, dependency approval expectations, and any dependency constraints.

## Change Rules

- Do not introduce a new architectural pattern without an execution plan.
- Do not add a cross-subsystem dependency without checking boundary rules.
- Prefer boring, inspectable technologies unless the project has a documented reason otherwise.
- Add or update an architecture decision record for durable tradeoffs.
