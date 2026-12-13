# Changelog

Versions refer to the skill specification in `skills/intent-drift/SKILL.md`. Dates are when the change reached `main`.

## v0.5 — 2026-12-13

Added
- `pause` and `resume` commands: stop counting and checkpoints without ending the session.
- `unpark [idea]` command. Parked ideas and groups are edited or removed only when the user asks.
- `intent-drift-help` skill: a one-shot command reference.
- `tests/`: a scenario script for testing the skill by hand on any platform, with a results format.
- `scripts/check_help_sync.py` and a GitHub Actions workflow that runs the official `skills-ref` validator.
- Project files: `ROADMAP.md`, `CONTRIBUTING.md`, issue templates, and an illustrative example session.

Changed
- Reaching the done criteria now shows each criterion with its evidence before asking the user to confirm.
- A next phase may bring in no parked ideas.
- The acceptance scenarios moved from `SKILL.md` to `tests/scenarios.md`, so they no longer load on every use.

## v0.4 — 2026-12-12

- The parking lot becomes the basket. Similar parked ideas are grouped only with the user's confirmation.
- Reaching the done criteria asks the user to confirm completion. `next phase` starts "previous objective plus chosen items" with new done criteria.
- Revising stays separate: it is for changing direction before completion.

## v0.3 — 2026-12-09

- First public specification: objective setup, counting, checkpoint flow, objective revision, parking lot, commands, log, wrap-up.
- 2026-12-12: moved into the open Agent Skills layout, added the MIT license and the install guide.
