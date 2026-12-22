# Trying v3 against your current workflow

Hypothesis: explicit bounded delegation and outcome-based verification reduce owner's time and rework at comparable quality without increasing aggregate quota unnecessarily. This is not a benchmark result.

Use fresh sessions and independent trial worktrees/branches from the same baseline, not live production. Adopt the respective template alone in each. Keep source revision (apart from template), model tiers, task prompt, allowed inputs, environment, time/quota caps and acceptance fixture equivalent. Use the same owner-approved acceptance rubric before either run. Change only the task protocol; avoid feeding one arm the other's intermediate results. Rotate order across several paired tasks to reduce warm-cache/order bias. If setup differs, record it.

## Suggested task pair
1. Routine: choose an existing small input-validation bug with a reproducible behavior. Same failing fixture and required CI, same model, no architecture rewrite.
2. Feature: in a small existing CLI add an optional output filter with a specified flag, unchanged default behavior, invalid-input error and documented example. Both arms must demonstrate the actual command using the same fixture and show the default still works. Independent tests/docs may be parallel after agreeing the interface; one integrator owns implementation. No production deployment.
3. Optional high-risk: design-only review of a synthetic migration preserving existing data; compare selective fresh reviewer versus the usual review flow, never execute against live data.

## Scorecard (one row per run)
| Arm/revision | Task | Model tiers/actual workers | Accepted outcome / criteria passed | Owner time & interventions | Elapsed | Aggregate tokens or quota (if observable) | Rework / retries | Unverified / deviations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Count distinct material owner questions/approvals and how often owner repeats a settled decision; note actual follow-through versus intermediate stop. Count actual total usage across agents, not only lead; mark unavailable rather than estimate. Record merge-ready outcome separately from a passing intermediate test. Use anonymized synthetic data where possible. Judge quality first (acceptance and no regression); then owner time, rework, quota and elapsed. Do not infer a win from speed, number of commits, or worker count. A small trial identifies useful follow-up, not general superiority.
