# Intent Drift

**A continuity layer for AI-assisted work that helps users notice Human Drift.**

## The problem: Human Drift

During long conversations with an AI or large language model, users can gradually move away from their original objective. The AI may retain the context and each suggestion may be reasonable, yet the user keeps accepting additional features, refinements, and integrations. Hours later, the original deliverable may still be unfinished.

This is **Human Drift**. It is different from AI hallucination and AI context drift: the model can remember the original goal while the user's attention, decisions, and work trajectory gradually move elsewhere.

## The approach

Intent Drift is a lightweight continuity layer—implemented first as a conversational skill, with a browser extension as a possible later integration. It keeps the user's original objective available as a reference and periodically prompts a deliberate reflection.

A checkpoint follows this sequence:

1. Pause the conversational flow.
2. Present a small puzzle as a brief attention reset.
3. Ask the user to recall the original objective.
4. Ask what has actually been completed and what comes next.
5. Help the user review recent topics and distinguish objective-advancing work from side paths, without judging either.
6. Let the user choose to continue, revise the objective, park ideas, or wrap up.

Intent Drift does not restrict exploration, impose prompt limits, punish changes of direction, or decide the user's priorities. It makes unintentional deviation visible so the user can choose deliberately.

## Continuity offloading

The user should not have to keep the original objective continuously in working memory. Intent Drift maintains a compact reference to the objective, success criteria, progress, revisions, and parked ideas, then brings that reference back at suitable checkpoints.

## Current status

The current behavioural specification is **Intent Drift Skill v0.5**. See [skills/intent-drift/SKILL.md](skills/intent-drift/SKILL.md).

The skill can pause its own response after a checkpoint becomes due, but a normal prompt-based skill cannot physically intercept a message before it is submitted to the AI. Pre-submission interception requires a browser extension or host-level integration and is not part of the skill's capability.

## MVP principles

- The user owns the objective and all direction changes.
- New ideas are not inherently drift.
- Do not label a topic as a side path without asking the user.
- Keep state compact; do not duplicate or retain full conversation transcripts.
- Be transparent when the count or session state is uncertain.
- Prefer a small, reliable checkpoint flow over dashboards, scoring, or project-management features.

## Installation

Intent Drift works with Claude, Claude Code, ChatGPT and Codex, Gemini, and any tool that accepts custom instructions. See [docs/install.md](docs/install.md) for the steps for each one.

## Customizing

A skill is plain text, so you can change your own copy. Add your own rules at the end of your copy of `SKILL.md`, for example a different default checkpoint interval or your own puzzles in `references/puzzles.md`. Keep changes in a separate section so you can tell them apart from the original and update later. Customizations should keep the core principles above: the user owns the objective, and nothing is labelled as a side path without asking.

Have an idea or feedback? Open an issue from a template. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap, testing and contributing

- The plan is in [ROADMAP.md](ROADMAP.md): finish the skill first, then build a browser extension that can block a message before it is sent.
- The skill is tested by hand with the scenarios in [tests/scenarios.md](tests/scenarios.md).
- Changes to the skill need test results from two platforms. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Repository contents

- `skills/intent-drift/SKILL.md` — the conversational behaviour specification.
- `skills/intent-drift/references/puzzles.md` — puzzle bank used by the checkpoint.
- `skills/intent-drift-help/SKILL.md` — optional one-shot command reference.
- `tests/` — scenario script for testing the skill by hand, and a results format.
- `examples/` — an illustrative example session.
- `docs/install.md` — installation steps for each platform.
- `scripts/check_help_sync.py` — checks that the help skill lists every command.
- `ROADMAP.md`, `CONTRIBUTING.md`, `CHANGELOG.md` — plans, how to contribute, version history.
- `.github/` — issue templates and the CI check.
- `LICENSE` — MIT license.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Prudhvi Krishna Dupakuntla.
