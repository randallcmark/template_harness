# Agent map (experimental v3)

Read the task and [project context](docs/agent-v3/project.md); follow only relevant project references. [Workflow](docs/agent-v3/workflow.md) defines acceptance, scope and handoff. [Delegation](docs/agent-v3/delegation.md) defines when to fan out. For substantial work, use [task contract](docs/agent-v3/task-template.md). The current GitHub issue owns status; accepted repo docs own product and architecture truth; AIPCS, if available, owns reusable rationale, not the task queue.

- One lead owns the outcome, integration and evidence. Prefer a single writer; delegate bounded independent work when savings or quality warrant it. Pick the smallest capable model.
- Work through reversible blockers, fix failures introduced by the task and continue after intermediate checks. Ask only for material intent or authority decisions. Never assume authority to destroy, publish, release, deploy, spend or broaden access.
- Define an observable end-to-end result. A passing component test is not proof of the user's workflow. Test proportionally; repeat or broaden checks only with a reason or a required project gate.
- Preserve unrelated user work, clean up fixtures you created, and record exact revision, results and limitations. Never store credentials or private transcripts in GitHub or AIPCS.
- For ambiguity, use documented decisions and sensible reversible defaults. If a settled decision is unclear, verify the record; do not routinely re-ask. Escalate only when the answer would materially change the outcome.
- For mechanical validation use the project's configured runner (`python3 scripts/run-v3.py`) and the targeted `v3-validation` skill when available. The same commands run in CI. Missing or explicitly N/A checks do not establish acceptance. Handoff skill is optional; docs remain usable if the host cannot discover it.
