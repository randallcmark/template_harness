# Bounded delegation

Default one accountable lead. Parallelism pays only when tasks have independently useful outputs or benefit from fresh context. No permanent agent roles or forced swarm.

| Situation | Default |
| --- | --- |
| Small, sequential or same mutable surface | Sol-grade single lead/implementer |
| Feature with independent work | Astra-grade lead for design/integration; Sol-grade workers where suitable |
| Read-heavy discovery, tests or docs | Smallest competent worker; parallel only if distinct questions |
| High-risk design or independent verification | One or two fresh-context read-only reviewers, selected for relevant risk |

Model names describe capability levels, not fixed IDs or entitlement. Use supported models; do not silently substitute expensive or remote paid compute. No model access guarantees. If delegation is unavailable, perform the work sequentially and label self-review correctly. Do not pretend a same-context review is independent.

Before spawning, specify: objective, source revision and relevant docs; input/output/interface contract; allowed files/tools and side effects; validation and deliverable; time/retry budget; integration owner. Default to no nested fanout, at most three simultaneous workers, fewer if coordination cost exceeds benefit. Read-only reviewers receive accepted criteria and pinned artifact, not the builder's persuasive reasoning. They return evidence, severity, concrete correction and uncertainty; they do not write changes. Assign one writer per branch/worktree and no overlapping mutable surfaces. Workers can return work as commits on task branches. Lead integrates in dependency order, resolves overlap, and runs combined acceptance. If a shared contract must change, stop the dependent slice, coordinate the change first, then resume. Guard the source revision against stale results.

Review findings: fix within approved scope; reject with a reason if contradicted by evidence; escalate material decisions. No mandatory second review after every correction. Record actual delegation and independent review used versus unavailable, not planned agent counts.
