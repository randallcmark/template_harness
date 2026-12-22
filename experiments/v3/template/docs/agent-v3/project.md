# Project context

Complete once on adoption, and update only when durable project facts change.

- Adopted template revision: TODO(project)
- Product outcome/non-goals and authoritative product document: TODO(project)
- Architecture boundaries / decision records: TODO(project)
- Clean setup and scoped validation commands: TODO(project)
- Actual user entry point / end-to-end validation: TODO(project)
- Execution environment, safe dependencies and operational restrictions: TODO(project)
- Where evidence is stored / retention and how to recover: TODO(project)
- Project-specific authority / approval limits: TODO(project)

Use paths or links to existing authoritative docs instead of duplicating their contents. Do not put credentials here. If an existing rule differs from v3, preserve the stricter applicable authority and reconcile the experiment scope with the owner.

## Validation contract
Configure root `validation.json` for setup, build, check (lint/type checks), test, smoke. See [runner](../../scripts/run-v3.py). Each stage is either {"status":"run","commands":[["program","arg"],["another-program"]]} or {"status":"not_applicable","reason":"specific explanation"}. Unconfigured stages cause failure, before executing any commands. Commands run from checkout root; no implicit shell. Keep each safe, repeatable and noninteractive for clean CI. Prefer scripts committed to the repo over complex inline commands. If a stage needs private credentials, scarce GPU or macOS, use a separately approved runner/job or explicitly explain the limitation and separate acceptance path; N/A is not proof. The installed workflow defaults to Ubuntu, with read-only repository permissions, no secret dependency and a 15-minute timeout. Change runner/platform to match real project requirements before adoption. Review workflow and commands before pushing (CI can execute repo code). Never configure deployment or production mutation in these stages.
