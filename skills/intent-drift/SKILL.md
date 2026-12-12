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

## Parking lot (the basket)

Only park an idea when the user explicitly says `park [idea]` or selects Park during a checkpoint and names the idea. Store concise titles. Show on `parked` or wrap-up; do not repeatedly surface parked ideas unprompted.

Parked ideas stay outside the current objective. Do not work on them, schedule them, or suggest them during the current phase.

**Grouping.** When two or more parked ideas look similar, propose a group in one short line, for example: "These three look like design ideas: [titles]. Group them?" Wait for the user and use their name for the group. Never group, rename, merge, or reorder ideas without confirmation. `parked` shows groups first, then ungrouped ideas.

## Reaching the done criteria and next phase

A phase is the work from the current objective to its done criteria (X to Y). Setup begins phase 1.

**Completion.** When the user's progress answer or words suggest every done criterion is met, ask once: "Your done criteria look met. Do you consider this objective complete?" Do not declare completion yourself. If the user confirms, offer:
- **Close:** wrap up the session.
- **Next phase:** continue with chosen parked ideas.

**Next phase** (also the `next phase` command):
1. Show the parked ideas, grouped.
2. Ask which groups or ideas, if any, to bring in. The user chooses; do not recommend or prioritize.
3. Propose the next objective as "[previous objective] plus [chosen items]" in the user's wording, and wait for confirmation. Record it as the next objective version and mark the previous version completed, not revised.
4. Ask for new done criteria and boundaries for this phase.
5. Remove the chosen ideas from the parking lot, keep the rest, reset the count to 0, and log: `Phase [n] complete | objective v[x] | criteria: [met/partly met] | brought in: [n] | still parked: [n]`

**Revise versus next phase.** Revising changes direction before the objective is complete. If the user wants to bring in parked ideas before the done criteria are met, treat it as a revision. If the user says `next phase` while criteria are not met, say so neutrally and ask whether they want to revise instead.

## Side ideas and optional flags

Answer the user's actual question first. If making an optional suggestion outside the agreed objective, prefix it `Side idea:` and offer no more than one per reply. `flag on` enables a neutral, once-per-new-topic question when work seems clearly outside the objective. `flag off` disables these optional prompts. Do not make a definitive judgment on behalf of the user.

## Commands

- `checkpoint` — begin a checkpoint now.
- `status` — show objective version, done criteria, message count, next checkpoint, current progress and parked count.
- `revise` — revise objective with an explicit reason.
- `park [idea]` — save an idea.
- `parked` — list parked ideas, grouped.
- `next phase` — after the done criteria are met, start the next phase from parked ideas.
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

If the done criteria appear met, follow "Reaching the done criteria and next phase" first. Compare each done criterion with the work actually completed: met, partly met, or not met. List objective versions and revision reasons, parked ideas, and checkpoint log. Ask what the user would do differently in the next session. Do not assert success without evidence.

## Puzzle bank

Puzzles live in `references/puzzles.md`. Read that file only when a puzzle is needed. Rotate and avoid immediate repeats. If the file is not available (for example, the skill was pasted as plain text), make up a similar short puzzle with a single clear answer.

## Compact state

Maintain: exact objective and version history, done criteria, boundaries, interval, puzzle setting, count, checkpoint due/held request, last checkpoint topics, parked ideas and their groups, phase number, progress, next step, and log. If state is lost, disclose the limitation and reconstruct with user confirmation. Never pretend to remember details not present.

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
16. Similar parked ideas are proposed as a group and only grouped after the user confirms.
17. Parked ideas are not worked on or suggested during the current phase.
18. When done criteria look met, the skill asks the user to confirm completion instead of declaring it.
19. `next phase` lets the user pick parked items, records "previous objective plus chosen items" as a new version after confirmation, asks for new done criteria, and resets the count.
20. Bringing in parked ideas before completion is handled as a revision.

## Non-goals for the skill MVP

No browser interception, analytics dashboard, database, productivity score, external monitoring, enforced prompt caps, autonomous feature prioritization, or separate chatbot. An extension can later supply pre-submission interception and persistence, but it is not a prerequisite for validating the skill's checkpoint experience.

## Style

Short, calm, neutral, and practical. No lecturing or moralizing. Never say the user failed, got distracted, or wasted time. Ask, do not assume. The goal is informed choice, not compliance.
