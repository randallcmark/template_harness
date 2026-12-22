# Experimental harness v3

A self-contained alternative to the root template (v1 plus optional v2 Elephant-Goldfish). It is an experiment, not a replacement or proven speedup. No runtime, new service, paid API, or Codex configuration is required.

## Adopt for an experiment
Start with a clean, separate project checkout or trial worktree. From the template checkout run:

```sh
python3 experiments/v3/install.py /path/to/trial-project
```

The installer preflights destinations, refuses existing files and symlinked paths, and copies only `template/`. It never modifies the root v1/v2 harness or overwrites project content. For existing adopted repos, reconcile conflicting instructions manually in a separate branch; do not layer both templates' operating rules. Install from a reviewed revision. Record that revision in the project context file, fill its project-specific facts, then run `python3 scripts/validate-v3.py --adopted` from the trial checkout. Configure validation.json and review the included GitHub Actions workflow before pushing. Run python3 scripts/run-v3.py to execute the same configured commands as CI. Commit the framework-only adoption before implementation. For a greenfield project, resolve product intent and choose validation commands before marking it ready. No adoption into any current project is implied.

## Experiment
See [evaluation guide](experiment.md). Begin a normal Codex session in the trial checkout. Use exactly the same goal, clean baseline, model budget and acceptance criteria for your comparison arm. V3 is about choosing delegation by task shape; do not ask the agent to simulate a swarm.

## Executable parts
- `.agents/skills/` includes narrow validation and handoff skills for Codex; docs still work standalone.
- `validation.json` is stack-agnostic, intentionally unconfigured; the Python runner rejects incomplete contracts and propagates failures. No fake passing tests.
- `.github/workflows/v3-validation.yml` runs the same project contract and adoption check on clean Ubuntu CI. Alter runner/platform or introduce approved separate jobs when necessary. No deploy/publish stages.
- Python 3 standard library only. For a simple CLI sample, set setup/build/check to explicit N/A with justification, test to real unit test argv, smoke to an end-to-end command or script that asserts its result. A mere exit-zero command does not prove the requested behavior.

## Template entry points
- [AGENTS.md](template/AGENTS.md)
- [Workflow](template/docs/agent-v3/workflow.md)
- [Delegation](template/docs/agent-v3/delegation.md)
- [Project context](template/docs/agent-v3/project.md)
- [Execution contract](template/docs/agent-v3/task-template.md)
- [Worked example](experiment.md)

## Design sources
OpenAI's [harness engineering case study](https://openai.com/index/harness-engineering/), [multi-agent deployment guidance](https://developers.openai.com/api/docs/guides/deployment-checklist#use-multi-agent-for-parallel-work), [Astra skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), and [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex). We adapt their principles rather than requiring any model or host feature. This experiment retains the existing template's repository legibility and fresh-review ideas without mandatory multi-stage gates.

Run `python3 experiments/v3/selftest.py` from the template repository to exercise adoption, an actual disposable CLI fixture, and failure propagation. It cleans the temporary trial directory; it does not use agent inference or prove improved workflow outcomes.
