---
name: egm-review
description: >-
  Reviews a design with fresh Goldfish subagents across multiple stages
  (zoom-out, comprehension, design critic, structural, style, implementation
  readiness, codebase details). Writes each stage's findings to a report file
  and pauses for the human. Use when a design is ready for review.
---

# EGM Review: Multi-Stage Goldfish Review

## Overview

This skill reviews a design document against the live code in fresh, stateless subagent contexts. It provides a lot of feedback by design; take what is relevant and ignore the rest. A review does not replace tests or human judgment.

## Delegation

A Goldfish runs in a fresh context with no conversation history. Spawn each subagent with your harness's subagent tool. Each subagent reads its persona file in `agents/` (for example `agents/egm-zoom-out.md`) before reviewing. Pass the prompt verbatim and wait for the report. If your harness cannot spawn fresh-context subagents, stop and tell the user that a review in the same context is not a Goldfish review.

## Workflow

1. Read the target design document and the referenced source files.
2. Run the review stages in order: zoom-out, comprehension, design critic, structural, style, implementation readiness, codebase details.
3. Each stage writes its findings to a report file (for example `zoom_out_report.md`, `comprehension_report.md`, `critic_report.md`, and so on) in the working directory (or the configured artifact directory).
4. Stop after each stage and report the file path. The human decides which findings to address, then continues.

## Constraints

- Goldfish are read-only and stateless: they report findings; the Elephant or Human applies changes.
- Artifact-first delivery: write reports to files; do not present the full report in the chat pane.
- Plain-English standard: write in simple, direct, jargon-free plain English.
- Adversarial rigor (no sycophancy): never agree by default; surface what is wrong, missing, or risky before highlighting merits.

## Outputs

Report file(s) under the working directory (or the configured artifact directory), one per stage.
