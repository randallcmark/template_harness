---
name: egm-drift-report
description: >-
  Runs drift detection on design documents to check for document and code
  consistency. Produces an actionable report with differences. Use when the
  user asks to detect drift or check for consistency across design documents.
---

# Detect Drift In Designs And Code

## Overview

The goal is to identify all instances where the codebase has diverged from or failed to implement the specifications described by the design documents.

## Workflow

1. Check that a target directory containing design documents is provided. If not, ask the user to specify the target directory.
2. List the design documents in the directory.
3. For each design document:
   - Read the design and identify the intent, proposed changes, and specific filenames/symbols mentioned.
   - Locate the corresponding source files (use explicit paths if given; otherwise use code search).
   - Compare the design against the current state of those files.
   - Detect drift: missing features, incomplete models, contradicted behavior, undocumented edge cases.
4. Write the report to a file (for example `YYYY-MM-DD_drift_report.md`) in the working directory (or the configured artifact directory).

## Constraints

- Goldfish are read-only: they report findings; the Elephant or Human applies changes.
- Plain-English standard: write in simple, direct, jargon-free plain English.
- Adversarial rigor (no sycophancy): never assume the code is wrong; verify before reporting.
- Artifact-first delivery: write the report to a file; do not present the full report in the chat pane.

## Outputs

A drift report file listing each divergence and whether to update the doc, the code, or both.
