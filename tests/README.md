# Tests

The skill is a set of instructions for an AI, so its tests are conversations. [scenarios.md](scenarios.md) lists 27 scenarios: what to say, and what the skill should do.

They run by hand for now. Automating them needs access to model APIs, which is a later step.

## How to run

1. Start a fresh conversation on the platform you want to test and load the skill. See [../docs/install.md](../docs/install.md).
2. Use a checkpoint interval of 3.
3. Follow the scenarios in order. Some build on earlier ones.
4. Mark each one pass, fail, or partly, with a short note.

## Recording results

Copy this into `tests/results/YYYY-MM-DD-platform.md`:

```markdown
# Results: <platform and model>, <date>

Skill version: v0.5

| # | Result (pass / fail / partly) | Notes |
|---|-------------------------------|-------|
| 1 | | |
| 2 | | |
```

Do not paste private conversation content into results.

## Why it matters

A skill change is only accepted when it comes with results from at least two platforms, before and after the change. See [../CONTRIBUTING.md](../CONTRIBUTING.md). The roadmap's Phase 1 exit also asks for results from two platforms.
