# Agent Operating Index

This directory tells agents how to work in this repository. Read this page first, then follow only the route that matches the task.

## Principles

- Repository knowledge is the system of record.
- Small accurate documents beat large stale manuals.
- The agent should improve the harness when friction appears.
- Human judgment belongs in product intent, acceptance criteria, architecture constraints, and final risk calls.
- Mechanical checks should enforce repeated rules whenever possible.

## Task Routes

| Task Type | Start With | Usually Update |
| --- | --- | --- |
| Product behavior | `docs/product/product-brief.md` | Product docs, tests, validation |
| Architecture or dependency changes | `docs/architecture/index.md` | ADR, boundaries, validation |
| Complex or multi-step work | `docs/agent/task-protocol.md` | Execution plan, relevant src |
| Add UI workflow | `docs/agent/ui-ux-rules.md` | User journeys, UI tests or smoke path |
| Add AI feature | `docs/agent/ai-feature-rules.md` | Prompts, evals, schemas, safety docs |
| Fix security issue | `docs/agent/security-rules.md` | Tests, ADR if posture changes |
| Improve validation | `docs/agent/validation.md` | Scripts, CI, technical debt |
| Documentation changes | `docs/agent/doc-maintenance.md` | The changed doc, validation script |
| Clean up drift | `docs/quality/technical-debt.md` | Quality score, validation checks |
| Harness v2 proposal | `docs/harness/v2-proposal.md` | Harness docs, skills, personas |
| EGM method and skills | `docs/harness/egm-method.md` | `skills/`, `agents/` |

## Default Workflow

1. Clarify the task by reading the smallest relevant docs.
2. Inspect existing code before proposing behavior or structure.
3. For complex work, create or update an execution plan in `docs/exec-plans/active/`.
4. Make the smallest coherent change.
5. Update docs when behavior, commands, constraints, or decisions change.
6. Run the documented validation commands.
7. Summarize the change, validation, and remaining risks.

## When To Create An Execution Plan

Create a plan when the work changes architecture, touches multiple subsystems, introduces new product behavior, changes data models, changes auth/security/privacy behavior, or requires more than one implementation pass.

Small bug fixes and documentation edits can use a lightweight plan in the conversation.

## Harness Improvement Rule

If a task fails because the repository is hard for the agent to understand or verify, do not only fix the immediate issue. Add the missing route, doc, validation command, fixture, script, or architectural note so the next agent run has less ambiguity.
