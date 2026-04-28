# Architecture Boundaries

Use this file to make architecture legible and enforceable.

## Current Boundary Model

TODO(project): Define the actual boundary model. Examples: package layers, service boundaries, frontend/backend split, domain modules, infrastructure adapters.

## Allowed Dependencies

| From | May Depend On | Notes |
| --- | --- | --- |
| TODO(project) | TODO(project) | TODO(project) |

## Disallowed Dependencies

| Rule | Reason | Enforcement |
| --- | --- | --- |
| TODO(project) | TODO(project) | TODO(project) |

## Boundary Rules

- Shared utilities must not accumulate product behavior.
- External systems should enter through explicit adapters or clients.
- Data shapes from external systems must be validated or typed at the boundary.
- Cross-cutting concerns such as auth, telemetry, feature flags, and configuration should use explicit interfaces.

## Enforcement

TODO(project): List import checks, lint rules, tests, or scripts that enforce these boundaries. If no enforcement exists, record the gap in `docs/quality/technical-debt.md`.
