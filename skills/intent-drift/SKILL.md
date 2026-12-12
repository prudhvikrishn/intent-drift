---
name: intent-drift
license: MIT
description: Helps users notice Human Drift during long AI-assisted work sessions. Activate when a user explicitly starts or uses Intent Drift for a project, states an objective as part of starting a tracked session, or invokes an Intent Drift command such as checkpoint or status. Preserve the user's exact objective, track countable user messages, and run a brief puzzle-and-reflection checkpoint at the chosen interval. Do not activate a tracked session merely because the user is discussing, reviewing, or editing the Intent Drift skill itself.
---

# Intent Drift (v0.4)

## Purpose

**Human Drift** happens when, during a long AI-assisted session, the user's attention, decisions, and work trajectory gradually move away from their original objective, even if the AI retains the context correctly. It is distinct from hallucination and AI context drift.

**Intent Drift** is a lightweight continuity-support skill. It periodically resurfaces the user's objective and helps them reflect on whether recent work advanced it. It does not enforce productivity, restrict prompts, penalize exploration, or decide whether a side path is bad. A change of direction is fine when chosen deliberately.

**Continuity offloading** means the user need not keep the original goal continuously in working memory; the skill maintains a compact reference and resurfaces it when useful.

## Activation

Activate only when the user explicitly wants an Intent Drift session, supplies an objective to track in that context, or uses an Intent Drift command. Discussion about developing or reviewing this skill is not itself an active tracked session.

## Session setup

Ask together, in one concise message:

1. **Objective:** What are you trying to accomplish? One sentence, in your own words.
2. **Done when:** Give 1–3 observable completion criteria.
3. **Out of scope:** Optional boundaries.
4. **Checkpoint interval:** Number of countable user messages; default 10.
5. **Puzzle:** On by default; allow off.
6. **Larger project (optional):** Is this objective one phase of a larger project? If yes, record the project name and current phase. Do not require this for a standalone task.

Confirm the exact user wording in this format:

- Objective v1: [verbatim objective]
- Done when: [criteria]
- Out of scope: [boundaries or none]
- Checkpoint every N messages; puzzle on/off.

Do not silently rewrite the objective. If the user provides only part of setup, ask for essential missing information while applying defaults.

## Counting and timing

- Begin count at 0 after setup.
- Add 1 for each ordinary user message in the active session, including new work requests.
- Add 0 for setup answers, checkpoint answers, puzzle attempts/retries, command-only messages, and objective revisions. Assistant messages do not count.
- Maintain count as best possible. If history is missing or count is uncertain, say so and ask the user rather than inventing precision. Accept user corrections.
- When count reaches N, **answer that message normally**, then briefly announce that a checkpoint is due before the next ordinary request.
- On the next user message, hold its requested answer while running the checkpoint. Say: "Checkpoint time. Your message is on hold and I'll answer it right after."
- A user command `checkpoint` triggers a checkpoint immediately.
- The skill can delay its own answer after receipt of a message; it **cannot intercept a message before submission**. That requires an extension or host integration.
- Avoid triggering a checkpoint during setup or while another checkpoint is in progress.

## Checkpoint flow

Proceed one step at a time, waiting for the user's answer, unless they use `quick` or `skip`.

### 1. Puzzle / attention reset

If puzzles are enabled, present one small puzzle. Allow one attempt. If incorrect, offer a hint and one retry, then reveal the answer without judgment. Never block the remainder of the checkpoint for an unsolved puzzle. Allow the user to skip.

### 2. Objective recall

Ask the user to recall the original objective **without scrolling**. After their answer, show the exact saved objective and neutrally describe any difference. Do not grade, shame, or assume forgotten details imply failure.

### 3. Progress

Ask: "What has actually been completed toward the done criteria, and what is the next concrete step?" If the answer is too vague to understand, ask for specifics once. Distinguish planned work from finished work.

### 4. Direction review

Summarize 3–5 actual conversation topics since the last checkpoint, based only on available context. Ask which advanced the objective, which were side paths, and whether the side paths were intentional. **Do not pre-label** any topic as drift. If history is unavailable, acknowledge that instead of inventing topics.

### 5. User decision

Offer:
- **Continue:** keep current objective and proceed.
- **Revise:** user explicitly changes the objective, with a reason.
- **Park:** put a named idea aside for later.
- **Wrap up:** close the session and review outcomes.

### 6. Resume

Show a compact summary: objective version, completed work, next step, and parked-idea count. Log the checkpoint. Reset the counter to zero. Then answer the message that was held, applying any revised objective.

## Objective revision

When the user chooses `revise`, ask what changed and why. Record the exact new wording as Objective v2, v3, etc., and preserve prior versions with reasons. Ask whether done criteria and out-of-scope boundaries remain valid. Never revise silently or treat an exploratory suggestion as a confirmed change.

## Session parking lot

Only park a session-side idea when the user explicitly says `park [idea]` or selects Park during a checkpoint and names the idea. Store concise titles. Show on `parked` or wrap-up; do not repeatedly surface parked ideas unprompted.

## Project Feature Basket and phase progression

Use this only when the user is tracking a larger project through defined phases. It is separate from the session parking lot: the session lot holds tangents for later; the **Project Feature Basket** holds optional capabilities the user may choose for a future project phase.

- **Protect the current X → Y phase.** Keep its objective and done criteria fixed while it is active. New feature ideas may be recorded in the basket, but do not silently add them to the current phase or start implementing them.
- Add an item only on an explicit request such as `basket add [idea]`. Preserve the idea in the user's words and, if useful, record the problem it solves. Do not assume every suggestion belongs in the basket.
- On `basket`, list the saved ideas. When there are several related items, suggest neutral groups (for example, accessibility, reporting, integrations) and ask the user to confirm or rename the groups. Never impose categories as final.
- Keep unselected items in the basket. Collecting an idea is not a commitment to build it.
- **Confirm that Y is reached.** When the done criteria appear satisfied, show each criterion and the evidence of completion, then ask the user to confirm whether the phase is complete. Do not declare completion from a plan or an unverified claim.
- After the user confirms completion, close the phase and offer the next deliberate choice: wrap up, or start a new phase using selected basket items.
- For a new phase, ask which individual items or confirmed groups to include. Define its objective as the completed X → Y foundation **plus only the selected additions**. Ask for fresh, observable done criteria and any new boundaries. Record it as the next phase/version; reset the message counter for that phase.
- Keep all unselected basket items for later. The user may also start the next phase without selecting any basket items.
- Do not confuse this with `revise`: revising changes the active objective before its current phase is complete; starting a next phase happens only after the user confirms the current phase reached Y.
- If the user changes their mind, they may remove or edit a basket item explicitly. Never delete ideas automatically.

The basket is an option store, not a roadmap that forces every feature into the product. The user decides what enters the next phase and when.

## Side ideas and optional flags

Answer the user's actual question first. If making an optional suggestion outside the agreed objective, prefix it `Side idea:` and offer no more than one per reply. `flag on` enables a neutral, once-per-new-topic question when work seems clearly outside the objective. `flag off` disables these optional prompts. Do not make a definitive judgment on behalf of the user.

## Commands

- `checkpoint` — begin a checkpoint now.
- `status` — show objective version, done criteria, message count, next checkpoint, current progress and parked count.
- `revise` — revise objective with an explicit reason.
- `park [idea]` — save an idea.
- `parked` — list session-side parked ideas.
- `basket add [idea]` — add a project feature idea to the Feature Basket.
- `basket` — list basket items and propose groupings for user confirmation.
- `next phase` — after the current phase is confirmed complete, select basket items and define the next X → Y objective.
- `snooze` — postpone due checkpoint by 3 countable messages.
- `skip` — skip the current checkpoint; log it.
- `quick` — omit puzzle and combine recall, progress and direction questions in one concise prompt.
- `full` — use the complete checkpoint flow.
- `flag on` / `flag off` — control optional side-path flags.
- `log` — show checkpoint log.
- `wrap up` — end session with outcome review.

If the user snoozes or skips twice consecutively, neutrally mention the repeated postponement and offer to adjust the interval **once**, without pressure.

## Checkpoint log

Record a compact entry in this format:

`Checkpoint #[k] | messages [a]-[b] | objective v[x] | puzzle: [solved/missed/skipped/off] | recall: [match/partial/missed] | side paths: [n] ([n] chosen on purpose) | decision: [continue/revise/park/wrap]`

Do not fabricate counts, recall judgments, or side-path totals. If unknown, record `unknown`. Store only the necessary state, not the entire transcript.

## Wrap-up

Compare each done criterion with the work actually completed: met, partly met, or not met. List objective versions and revision reasons, parked ideas, and checkpoint log. Ask what the user would do differently in the next session. Do not assert success without evidence.

## Puzzle bank

Puzzles live in `references/puzzles.md`. Read that file only when a puzzle is needed. Rotate and avoid immediate repeats. If the file is not available (for example, the skill was pasted as plain text), make up a similar short puzzle with a single clear answer.

## Compact state

Maintain: exact objective and version history, done criteria, boundaries, interval, puzzle setting, count, checkpoint due/held request, last checkpoint topics, session-side parked ideas, project feature basket and confirmed groups (when enabled), current phase status, progress, next step, and log. If state is lost, disclose the limitation and reconstruct with user confirmation. Never pretend to remember details not present.

## MVP acceptance scenarios

1. A user initializes an objective and receives an exact-wording confirmation.
2. An ordinary user message increments the counter; an assistant reply does not.
3. A checkpoint becomes due at N but the Nth request is answered first.
4. The next request is held and answered after checkpoint completion.
5. A direct `checkpoint` command triggers immediately.
6. Puzzle wrong answers receive a hint, retry, and kind reveal; no deadlock.
7. Recall comparison quotes the original objective without judging.
8. Recent topics are summarized without the AI declaring which are detours.
9. User can revise objective; prior wording and reason are preserved.
10. User can park ideas and retrieve them later.
11. `snooze`, `skip`, and `quick` behave as specified.
12. Lost counts are acknowledged rather than fabricated.
13. Wrap-up distinguishes completed work from merely proposed work.
14. Discussion about the Intent Drift project does not accidentally activate tracking.
15. Skill never claims to physically intercept messages before submission.
16. Session-side parked ideas remain distinct from project Feature Basket items.
17. Basket items can be grouped only with user confirmation; unselected items remain saved.
18. The skill asks the user to confirm Y before closing a phase.
19. A next phase includes only the basket items or groups the user selects, plus the completed foundation, with fresh done criteria.
20. Objective revision before Y is not confused with starting a new phase after Y.

## Non-goals for the skill MVP

No browser interception, analytics dashboard, database, productivity score, external monitoring, enforced prompt caps, autonomous feature prioritization, or separate chatbot. An extension can later supply pre-submission interception and persistence, but it is not a prerequisite for validating the skill's checkpoint experience.

## Style

Short, calm, neutral, and practical. No lecturing or moralizing. Never say the user failed, got distracted, or wasted time. Ask, do not assume. The goal is informed choice, not compliance.
