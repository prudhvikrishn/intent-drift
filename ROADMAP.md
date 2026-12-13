# Intent Drift Roadmap

**Status:** Phase 1, skill v0.5.

Intent Drift is built in phases. Each phase has a fixed scope and a written exit condition. Ideas that arrive during a phase go into the feature basket and do not change the current phase.

## Principles

- Finish the core before adding features.
- Features are built only when a real user needs them.
- The user owns the objective and every change of direction. The same applies to this project: scope changes are chosen at phase boundaries, not picked up along the way.
- `skills/intent-drift/SKILL.md` has a length budget of 250 lines. Adding an instruction means shortening or removing another.

## Phase 1: The skill (v0.3 to v1.0)

**Scope:** the conversational skill, a set of instructions given to an LLM. No code, no extension.

**Exit conditions for v1.0**

- [x] A license is chosen (MIT).
- [x] The README states the limits, including that a skill cannot intercept a message before it is submitted.
- [x] The skill is packaged in the open Agent Skills format and checked by the official validator in CI.
- [ ] The scenarios in `tests/scenarios.md` pass on at least two platforms, with results recorded in `tests/results/`.
- [ ] The skill has been used on real tasks, with notes on what worked, what was skipped, and what annoyed the user.
- [ ] Feedback received so far has been collected and sorted.
- [ ] A recorded sample session replaces the illustrative example in `examples/`.

**During this phase:** ideas are added to the feature basket. None are built.

## Phase 2: The browser extension

**Starts only after Phase 1 exits.**

**Why:** a skill cannot block a message before it is submitted and cannot count reliably. An extension can supply both. It implements the checkpoint behavior already specified in the skill and does not redefine it.

**Scope of the first version**

- Chrome, Manifest V3, one AI website first (ChatGPT).
- Record the objective, count submitted prompts, pause the next submission at the threshold, run the checkpoint, support objective revision.
- Local storage only. No full conversation transcripts.
- Site-specific logic kept in one adapter, so a site update means editing one place.

**Milestones**

1. Load the extension, save an objective, detect one submission without breaking the site.
2. Count exactly once per message (Enter key and send button), surviving page reloads.
3. Pause the next submission when the checkpoint is due.
4. Checkpoint UI, retries, revision, resume.

**Exit conditions:** counting is accurate in testing, the checkpoint blocks submission on the supported site, unit tests cover the counting and checkpoint logic, and the limits are documented.

**Not in this phase:** other AI sites, analytics, scoring, a standalone app.

**Open question to check:** some agent tools can run code on every prompt submission (hooks). That might give reliable counting without a browser extension for those tools. This has not been verified.

## Feature basket

The basket holds ideas that are not part of the current phase. It is different from the parking lot inside the skill, which belongs to the person using the skill.

**How to add:** open an issue from a template. Feature requests and skill changes get the `basket` label.

**How an item leaves the basket (reviewed at the end of each phase)**

1. At least one real user needs it. The maintainer's own trial notes count as a user.
2. It fits the purpose: it helps users notice or choose their direction. General productivity features do not.
3. For a skill change, it comes with a test scenario and passes on at least two platforms.
4. It fits inside the length budget.

Items that do not meet these stay in the basket. That is allowed and costs nothing.

## Later phases

Each later phase is built from the basket and planned the same way: written scope, written exit condition, review at the end. Candidates such as other AI sites or research evaluation are built only if the basket review selects them.
