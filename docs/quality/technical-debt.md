# Technical Debt

Track known gaps here so agents can improve the system incrementally.

## Active Debt

| ID | Area | Problem | Impact | Suggested Fix | Status |
| --- | --- | --- | --- | --- | --- |
| TD-001 | Harness adoption | Project-specific placeholders remain. | Agents cannot rely on the harness yet. | Replace `TODO(project)` markers and run validation. | Open |
| TD-002 | EGM method | `egm-bootstrap` and `egm-review-loop` are documented in the EGM method doc but have no local skill files. | Agents must consult the upstream EGM plugin for those skills. | Add skill files under `skills/` in a follow-up. | Open |

## Cleanup Rules

- Prefer small targeted cleanup PRs.
- Link debt items to execution plans when work is complex.
- Remove or close debt entries when the fix lands.
- Promote recurring debt into validation checks.
