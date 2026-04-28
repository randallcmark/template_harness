# AI Feature Rules

Use this file when the product includes AI calls, prompts, tools, retrieval, evaluation, or agentic workflows.

## Rules

- Treat prompts, tool contracts, evals, and model assumptions as product code.
- Keep prompts and policies versioned in the repository when possible.
- Do not rely on undocumented model behavior for correctness.
- Validate data at external and model boundaries.
- Make failure modes explicit: refusal, timeout, malformed output, tool failure, partial result, and retry exhaustion.
- Capture model choices, cost assumptions, and latency expectations in docs or config.
- Add evals or fixtures for behavior that must remain stable.

## Required Docs For AI Work

For substantial AI features, document:

- Goal and user-facing behavior.
- Model or provider dependency.
- Prompt or instruction location.
- Tool contracts and schemas.
- Evaluation method.
- Safety, privacy, and security constraints.
- Observability and debugging path.

## Validation

Run deterministic tests for parsing, schemas, tool contracts, and fallback paths. Run live-model tests only when the project explicitly supports them and credentials are available.
