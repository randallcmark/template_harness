# Harness Engineering Notes

Source: OpenAI, "Harness engineering: leveraging Codex in an agent-first world", published February 11, 2026.

URL: https://openai.com/index/harness-engineering/

## Applied Ideas

- Keep `AGENTS.md` short and use it as a map.
- Treat repo-local docs as the system of record.
- Use progressive disclosure: agents read only the docs relevant to the task.
- Capture execution plans, decisions, and technical debt in versioned files.
- Make applications and validation legible to agents through scripts, tests, logs, browser checks, and local tooling.
- Enforce repeated architecture and taste rules mechanically where possible.
- Treat agent failure as a signal that the harness is missing context, tools, or checks.
- Maintain the harness continuously to reduce drift.

## Template Interpretation

This template does not assume a specific stack. It provides placeholders for project-specific product facts, architecture boundaries, validation commands, and maintenance checks. Those placeholders must be replaced during adoption.
