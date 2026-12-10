# Elephant-Goldfish Method (EGM) — Usage Within This Harness

Source: https://github.com/google/elephant-goldfish-model (Apache-2.0)

## Philosophy

Design with an elephant. Review with a goldfish. The elephant holds project context and drafts; goldfish are stateless, fresh-context reviewers; the human decides and approves.

This method is an alternative to the default doc-rules workflow of this template. It may be used instead of, or alongside, that workflow. The method's constraints are summarized in "Method constraints" below; the full skill and persona definitions live in `skills/` and `agents/`.

## Roles

| Role | Definition | Constraint |
| --- | --- | --- |
| Elephant (root agent) | Holds the conversation context, explores the idea, and drafts. | May write files for briefs, drafts, and reports. Must get explicit human approval at step transitions in the draft workflow. |
| Goldfish personas | Stateless reviewers with no conversation history. Each runs in a fresh context with read-only access. | Read-only: no file writes, no refactors. Must be spawned as fresh subagents. |
| Human | Decides trade-offs and approves designs. | EGM does not replace human oversight. |

## Core workflow

1. **Brainstorm** (`egm-brainstorm`): clarify the concept, spawn a Goldfish swarm to stress-test it, produce a structured `concepts_brief.md`.
2. **Draft** (`egm-draft`): turn the brief into a design doc section by section, with explicit human approval at each step transition.
3. **Review** (`egm-review`): multi-stage Goldfish review of the design against the code (clarity, completeness, self-containment, implementation readiness).
4. **Resolve** (`egm-resolve`): work through review findings and agree on changes.
5. **Implement**: after the design is approved, implement it. EGM is not opinionated about implementation skills; add project skills for that phase.

Additional skills: `egm-review-loop` (configurable reviewer group), `egm-drift-report` (compare designs with code), `egm-bootstrap` (document existing codebases).

## Skills

| Skill | File | Purpose | Output |
| --- | --- | --- | --- |
| `egm-brainstorm` | `skills/egm-brainstorm/SKILL.md` | Interactive ideation; clarifying questions plus Goldfish stress-test; iterative refinement. | `concepts_brief.md` |
| `egm-draft` | `skills/egm-draft/SKILL.md` | Draft a design doc section by section. | `design_draft.md` (saved as a design under `docs/designs/` when complete) |
| `egm-review` | `skills/egm-review/SKILL.md` | Multi-stage Goldfish review of a design. | Review report file(s) |
| `egm-resolve` | `skills/egm-resolve/SKILL.md` | Resolve findings from a completed review. | Updated design or report with `Status: resolved` |
| `egm-lite` | `skills/egm-lite/SKILL.md` | Fast-track small iterations, spec revisions, refactors, bug fixes. | None (conversation) |
| `egm-drift-report` | `skills/egm-drift-report/SKILL.md` | Compare design documents with current code. | Drift report file |

## Personas

| Persona | File | Responsibility |
| --- | --- | --- |
| Synthesizer | `agents/egm-synthesizer.md` | Coordinates parallel Goldfish reviewers, deduplicates findings, compiles reports. |
| Zoom Out | `agents/egm-zoom-out.md` | High-altitude simplicity, minimalism, YAGNI, codebase reuse. |
| Comprehension | `agents/egm-comprehension.md` | Naive-reader audit: undefined terms, comprehension gaps. |
| Design | `agents/egm-design.md` | Hostile design critic: architecture, scalability, infrastructure economics, unmitigated risks. |
| Structural | `agents/egm-structural.md` | Structural layout and formatting validation. |
| Style | `agents/egm-style.md` | Copy editing: clarity, precision, brevity. |
| Implementation Readiness | `agents/egm-implementation-readiness.md` | Verify implementation plans are unambiguous and actionable. |
| Codebase Details | `agents/egm-codebase-details.md` | Audit docs against actual codebase implementation. |
| Inventive Catalyst | `agents/egm-inventive-catalyst.md` | Find system-level contradictions (TRIZ). |

## Method constraints

These constraints apply to all EGM skills except `egm-lite` (which is a fast protocol) and apply in addition to the existing harness rules.

- **Goldfish isolation**: a Goldfish runs in a fresh context with no conversation history. Spawn each reviewer as a fresh subagent (see the skill files). If the harness cannot spawn fresh-context subagents, stop the review and tell the user that a review in the same context is not a Goldfish review.
- **Read-only Goldfish**: Goldfish personas have no write access. They report findings; the Elephant or Human applies changes.
- **Artifact-first delivery**: never present large briefs, drafts, or reports in the chat pane. Write them to files and share the file path.
- **Plain-English standard**: write briefs, specs, summaries, and reports in simple, direct, jargon-free plain English. Explain technical mechanisms concretely. Do not summarize away substance or use buzzwords or decorative adverbs.
- **Adversarial rigor (no sycophancy)**: never agree by default. Stress-test ideas before affirming. Never parrot user framing. Never use validating adjectives ("brilliant", "great", "correct", "perfect", "excellent", "spot-on") or apologies when corrected. State corrected technical logic and trade-offs directly.
- **Human gates**: in the draft workflow, confirm with the user and achieve explicit agreement at each step transition. Do not save the document or move to the next step without the user's explicit go-ahead.

## Invocation notes

Skill and persona files are host-agnostic. Invocation uses the host skill mechanism (for example the `egm-` skill names). Subagent spawning uses the harness's subagent tool; each persona file lists its `name` in frontmatter for hosts that register named subagents. Where a host has no named personas, spawn a general-purpose subagent and tell it to read the persona file first.

## Attribution

Elephant-Goldfish Model is an open-source project by Google, licensed under Apache-2.0. The persona and skill definitions in this repo are adapted from that project; the method description is summarized from its documentation.
