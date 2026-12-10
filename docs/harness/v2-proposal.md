# Harness v2 Proposal: Rules for Modern Agentic Harnesses and the Elephant-Goldfish Method

Status: Draft

## 1. Purpose

This proposal re-evaluates the legacy harness rules in this template against modern agentic development harnesses and more capable models. It proposes a v2 that is additive: the existing harness is kept, and the v2 adds routing, skill definitions, persona definitions, and docs for using the Elephant-Goldfish Model (EGM) as an alternative method.

## 2. Current state

The template is a documentation-routing harness:

- `AGENTS.md` is a short map; `docs/agent/index.md` routes task types.
- Long-lived facts live under `docs/` (agent rules, architecture, product, quality).
- `scripts/validate-harness.sh` mechanically checks required files, stale routes, empty markdown, and warns about `TODO(project)` markers.
- Product and architecture facts are still placeholders (`TODO(project)`), so the template is un-adopted.

## 3. Gap analysis

### 3.1 Legacy assumptions

- The harness assumes a single conversational context and a single model.
- The harness has no notion of skills, subagents, personas, or plugin manifests.
- The rules do not define artifact-first delivery (write briefs, drafts, and reports to files, not to the chat pane).
- The rules do not define a plain-English standard or adversarial rigor (never agree by default, no sycophancy).
- The rules do not require fresh-context, read-only reviewer subagents.
- Validation only checks file presence; it does not check the structure of skill or persona files.

### 3.2 Modern agentic harness capabilities

Modern agentic harnesses (Claude Code skills, Codex plugins, Antigravity plugins, the OpenAI Agent Skills format, and similar) provide:

- Skill discovery via `SKILL.md` files with frontmatter (`name`, `description`).
- Named subagents with persona files (frontmatter `name`, `description`).
- Plugin manifests for host-specific install and capability detection.
- Host-specific command forms (for example `/egm:` prefixes) and subagent tool names that differ per host.
- Artifact directories and instruction files (`AGENTS.md`, `CLAUDE.md`) as context carriers.

### 3.3 More capable models

More capable models can:

- Run multi-step tool loops and longer reasoning chains.
- Orchestrate subagents and fan out independent reviews.
- Hold a long conversation context.

They still need explicit rules about:

- Human approval gates for design decisions.
- Read-only, stateless (fresh-context) reviewer subagents.
- Artifact-first delivery.
- Plain-English communication and adversarial rigor.
- Validation at model and tool boundaries.

## 4. Requirements for v2

R1. Keep the existing harness intact; changes are additive.
R2. Routing docs (`AGENTS.md`, `docs/agent/index.md`) must mention the v2 artifacts.
R3. EGM is an alternative method; it must not replace the existing rules.
R4. Skills must be machine-discoverable: one `skills/<name>/SKILL.md` per skill, with `name` and `description` frontmatter.
R5. Goldfish personas must be read-only and stateless (fresh context, no conversation history).
R6. All artifacts (briefs, drafts, design drafts, and reports) are written to files, not presented in the chat pane.
R7. The plain-English standard and adversarial rigor (no sycophancy, no banned adjectives or apologies) apply to EGM interactions as well.
R8. `scripts/validate-harness.sh` checks the new skill and persona files and the new harness docs.

## 5. Proposed v2 (additive changes)

| Change | Path | Description |
| --- | --- | --- |
| v2 proposal | `docs/harness/v2-proposal.md` | This document. |
| EGM method | `docs/harness/egm-method.md` | Method description: roles, workflow, skills, personas, constraints, attribution. |
| Skill definitions | `skills/<name>/SKILL.md` | `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-resolve`, `egm-lite`, `egm-drift-report`. |
| Persona definitions | `agents/<name>.md` | Goldfish personas: synthesizer, zoom-out, comprehension, design, structural, style, implementation-readiness, codebase-details, inventive-catalyst. |
| Routing updates | `AGENTS.md`, `docs/agent/index.md` | Route to the v2 proposal and the EGM method. |
| README core layout | `README.md` | Mention `skills/`, `agents/`, and `docs/harness/`. |
| Validation extensions | `scripts/validate-harness.sh` | Check the new skill and persona files and the new harness docs. |

## 6. Elephant-Goldfish method (summary)

The full method, roles, workflow, skills, personas, constraints, and attribution are specified in `docs/harness/egm-method.md`.

Summary: EGM is "design with an elephant, review with a goldfish". The elephant (the root agent with conversation context) explores the idea and drafts; goldfish (fresh-context subagents with persona files) review designs against the code and challenge assumptions; the human decides and approves. Core skills: `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-resolve`, `egm-lite`, `egm-drift-report`. Additional skills: `egm-review-loop`, `egm-bootstrap`.

## 7. Alternatives considered

(a) Evolve in place (chosen). Keeps the existing template, satisfies "do not replace the existing harness".
(b) Structure the entire harness afresh as a new repo at the GitHub root. Rejected for now: the user wants to keep the existing harness; a new repo would duplicate the template.

## 8. Risks and open questions

- Skill and persona content is adapted from EGM (Apache-2.0); attribution is recorded in the method doc.
- Hosts without fresh-context subagent tools cannot run Goldfish reviews; the method must stop in that case.
- The template is un-adopted; the v2 must not require adoption to be valid.
- Whether to also add `egm-bootstrap` and `egm-review-loop` as skill files is deferred; they are documented in the method doc.

## 9. Acceptance criteria for the v2

- All files listed in section 5 exist, are non-empty, and pass `bash scripts/validate-harness.sh`.
- Routing in `AGENTS.md` and `docs/agent/index.md` points to `docs/harness/v2-proposal.md` and `docs/harness/egm-method.md`.
- The validation script fails if a required skill, persona, or harness doc is missing.
