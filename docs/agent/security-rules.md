# Security Rules

Use this file for authentication, authorization, secrets, data handling, dependency, deployment, and network changes.

## Rules

- Do not weaken auth, authorization, isolation, or validation to make a task pass.
- Do not log secrets, tokens, credentials, or sensitive personal data.
- Validate untrusted input at boundaries.
- Prefer allowlists over blocklists for sensitive operations.
- Keep secret names in docs; keep secret values out of the repository.
- Treat dependency and supply-chain changes as security-sensitive.
- Record security tradeoffs in an execution plan or architecture decision record.

## Required Review Points

For security-sensitive work, check:

- Who can access the changed path?
- What data crosses the boundary?
- What happens on malformed input?
- What is logged?
- What external systems are called?
- What tests or checks prove the intended constraint?

## Escalation

Ask for human judgment when a task requires changing security posture, accepting a new class of risk, bypassing validation, or handling credentials not already documented for local development.
