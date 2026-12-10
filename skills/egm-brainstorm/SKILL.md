---
name: egm-brainstorm
description: >-
  Interactive ideation and brainstorming skill for the Elephant-Goldfish
  Model (EGM). Clarifies half-baked concepts, spawns fresh-context Goldfish
  reviewers to stress-test them, and iteratively refines a structured
  concepts brief. Produces concepts_brief.md.
---

# EGM Brainstorm: Interactive Multi-Lens Ideation & Refinement

## Overview

This skill is the upstream conversational brainstorming engine for EGM. It turns a half-baked or raw concept into hypotheses by combining interactive clarifying questions with an automated Goldfish review. The outcome is an iteratively refined brief (`concepts_brief.md`) that leads into `egm-draft` or review with peers.

## Delegation

A Goldfish runs in a fresh context with no conversation history. Spawn each subagent with your harness's subagent tool. Each subagent reads its persona file in `agents/` (for example `agents/egm-zoom-out.md`) before reviewing. Pass the prompt verbatim and wait for the report. If your harness cannot spawn fresh-context subagents, stop and tell the user that a review in the same context is not a Goldfish review.

## Workflow

1. Ask clarifying questions about the raw concept until the goal, scope, and constraints are clear.
2. Spawn Goldfish subagents to stress-test the concept against the current repo docs.
3. Collect findings, refine the concept, and repeat until the brief is stable.
4. Write the result to `concepts_brief.md` in the working directory (or the configured artifact directory).

## Constraints

- Artifact-first delivery: write the brief to a file; do not present the full brief in the chat pane.
- Plain-English standard: write in simple, direct, jargon-free plain English.
- Adversarial rigor (no sycophancy): never agree by default; surface what is missing or risky before affirming anything.
- Goldfish are read-only and stateless: they report findings; the Elephant or Human applies changes.

## Outputs

`concepts_brief.md`.
