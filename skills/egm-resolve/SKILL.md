---
name: egm-resolve
description: >-
  The Elephant resolution skill. Ingests flat deficiency reports from
  concurrent Goldfish reviewers, applies agreed fixes for PROPOSE FIX
  items, and presents interactive negotiation checkpoints. Use after a
  completed review to work through findings.
---

# Goldfish Review: Resolve

## Overview

This skill works in the persistent conversation session that generated the target document (the Elephant) so earlier reasoning is available. It parses flat deficiency reports from Goldfish reviewers and manages interactive negotiation checkpoints.

## Inputs

The caller or orchestration driver provides:

- `TargetFile`: path to the target document.
- `LineRange`: exact line numbers, or `full file`.
- `FindingsList`: aggregated flat list of findings from Goldfish reviewers.

## Workflow

1. Read the target document and the findings list.
2. Classify each finding as Blocker, Major, or Nit.
3. For each finding, decide on a fix (apply it yourself or propose it).
4. Present negotiation checkpoints to the user: one question or request at a time; wait for the user's response before proceeding.
5. Write the agreed changes back to the target document.

## Constraints

- Goldfish are read-only: they reported findings; the Elephant or Human applies changes.
- Adversarial rigor (no sycophancy): never agree by default; challenge weak fixes.
- Plain-English standard: write in simple, direct, jargon-free plain English.
- Artifact-first delivery: write changed documents to files; do not present large content in the chat pane.

## Outputs

Updated target document, with review findings marked as resolved.
