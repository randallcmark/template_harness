# Validation

This file is the authoritative validation contract for the project. Keep commands copy-pasteable and runnable from the repository root.

## Harness Validation

Run this after changing harness docs or adopting the template into a project:

```sh
bash scripts/validate-harness.sh
```

## Project Validation

Replace these placeholders during adoption:

```sh
TODO(project): command that installs dependencies
TODO(project): command that runs formatting checks
TODO(project): command that runs lint checks
TODO(project): command that runs unit tests
TODO(project): command that runs integration or smoke tests
```

If a project does not have one of these layers, write `Not applicable` with the reason and record the gap in `docs/quality/technical-debt.md`.

## Validation Standard

Before proposing completion:

- Run the narrowest relevant tests during implementation.
- Run the full documented validation set before final handoff when feasible.
- If validation fails, fix the cause or clearly report the failure.
- If validation cannot run, explain why and record any persistent gap.

## UI Validation

For UI work, include a browser-level check when the project has a runnable app:

- Start the local app according to project docs.
- Exercise the changed workflow.
- Check desktop and mobile widths when layout is affected.
- Capture screenshots or describe the inspected states when useful.

## Performance And Reliability Validation

When the task changes startup, background jobs, data access, retries, caching, or external calls, validate with project-specific smoke tests and inspect logs where available. If the project lacks logs or smoke tests for the changed path, record that gap.
