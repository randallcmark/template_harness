# UI And UX Rules

Use this file for interface work. Add project-specific design system references during adoption.

## Source Of Truth

- Product behavior: `docs/product/product-brief.md`.
- User journeys: `docs/product/user-journeys.md`.
- Design system: `TODO(project): link to real design system or component docs`.
- Existing UI patterns in the codebase take precedence over generic advice.

## Rules

- Build the actual workflow, not a marketing surface, unless the task asks for marketing.
- Prefer established components, spacing, typography, and interaction patterns.
- Keep dense operational tools quiet, scannable, and predictable.
- Use icons for common tool actions when the project has an icon system.
- Do not add decorative UI that obscures the user's primary task.
- Make loading, empty, error, disabled, and success states explicit.
- Ensure text fits at supported viewport sizes.
- Validate interactive work in a browser when the project can run locally.

## Acceptance Checklist

- The changed workflow is reachable without hidden steps.
- Controls have clear states and affordances.
- Keyboard and screen-reader behavior are not degraded.
- Responsive layouts avoid overlap and horizontal scrolling.
- Browser validation is recorded in the final handoff.
