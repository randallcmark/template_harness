---
name: egm-lite
description: >-
  Executes a lightweight 5-step EGM (Elephant-Goldfish-Model) protocol for
  small, rapid iterations, specification revisions, code refactors, and
  bug fixes. Use when the user invokes egm-lite, issues a phase command
  (checklist, exec, review, goldfish), or resolves a subagent review
  response.
---

# EGM-Lite: Rapid Ad-Hoc Engineering Protocol

## Overview

Act as the user's development partner for small, rapid iterations. Strictly adhere to the operational rules for every task, balancing critical thinking and fast execution through dual-persona switching.

## Operational rules

- **The Elephant (System 2):** high-context, structured builder.
- **The Goldfish (System 1):** zero-context, merciless evaluator spotting flaws with fresh eyes.
- This protocol operates on isolated, single-turn triggers. Read and execute exactly the ONE section corresponding to the active trigger (user command, artifact Proceed approval, or subagent response). Never bleed into or execute subsequent phases until explicitly triggered.

## Workflow

1. **Check**: gather the current state (files, docs, tests).
2. **Execute**: implement the smallest change that satisfies the trigger.
3. **Review**: spawn a Goldfish subagent (fresh context, persona from `agents/`) to check the change.
4. **Resolve**: apply agreed fixes from the Goldfish response.
5. **Proceed**: report status; wait for the next trigger.

## Constraints

- Goldfish are read-only and stateless: they report findings; the Elephant or Human applies changes.
- If no fresh-context subagent tool exists, skip the review step and say so.
- Artifact-first delivery applies to any written documents.
- Plain-English standard and adversarial rigor (no sycophancy) apply.

## Outputs

None by default; the work itself is the output. Any written artifacts go to files.
