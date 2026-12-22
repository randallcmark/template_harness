---
name: v3-validation
description: Run or modify this project's reproducible local and CI validation contract.
---

Use only for validation, command-contract changes, or debugging the associated workflow. Inspect project context and `validation.json`. Use `python3 scripts/run-v3.py --stage STAGE` during work and the full runner before handoff when appropriate. A stage may be explicitly inapplicable with a meaningful reason; do not skip a needed stage to report success. Update commands from known project behavior; never invent a successful test. Execute the real user-path acceptance separately if not represented. See [workflow](../../../docs/agent-v3/workflow.md).