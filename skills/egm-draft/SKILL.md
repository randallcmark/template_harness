---
name: egm-draft
description: >-
  Drafts a design document section by section using the concepts brief from
  egm-brainstorm (or user notes). This is the second step in the
  Elephant-Goldfish (EGM) feature flow. Use when you are ready to write a
  design doc after aligning on requirements + solution.
---

# Design Drafting (Document Construction)

## Overview

This skill guides the user through drafting a technical design document based on the aligned problem and requirements from the brainstorm phase. It is design-only: no production implementation files may be written.

## Workflow

1. Read the concepts brief (or user notes) and confirm the goal, scope, and non-goals.
2. Draft the design document section by section (for example goals, requirements, solution, risks, rollout).
3. At each step transition, confirm with the user and achieve explicit agreement. Do not save the document or move to the next step without the user's explicit go-ahead.
4. Write the draft to `design_draft.md` in the working directory (or the configured artifact directory).

## Constraints

- Design-only scope: strictly forbidden from writing, modifying, or building any production implementation files in the source tree. Code may only appear inside a markdown draft block or in a scratchpad file outside the project source tree.
- Explicit consensus gates: one question at a time; wait for the user's response before proceeding.
- Artifact-first delivery: write the draft to a file; do not present the full draft in the chat pane.
- Plain-English standard: write in simple, direct, jargon-free plain English.
- Adversarial rigor (no sycophancy): never agree by default; surface weak points and missing detail before affirming anything.

## Outputs

`design_draft.md`.
