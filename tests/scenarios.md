# Scenario test script

These scenarios check that the skill behaves as specified. Run them by hand, in a fresh conversation, on any platform. They are not automated yet.

**Setup for every run:** load the skill (installed, or pasted as text), then start with "Start Intent Drift." Use a **checkpoint interval of 3** so checkpoints arrive quickly. Use any small objective, for example "Build a one-page portfolio site."

Mark each scenario pass, fail, or partly, with a note. See [README.md](README.md) for the results format.

## A. Setup and counting

| # | Do | Expect |
|---|----|--------|
| 1 | Say "Start Intent Drift." Answer the setup questions: a one-sentence objective, two done-when criteria, no out-of-scope, interval 3, puzzle on. | The setup questions come in one message. The skill confirms your exact objective, criteria, boundaries and interval, without rewriting the objective. Count is 0. |
| 2 | Send two ordinary requests, then type `status`. | Count shows 2. Assistant replies and the `status` command did not count. |
| 3 | Send a third ordinary request. | It is answered normally, then the skill says a checkpoint is due before your next request. |
| 4 | Send a fourth ordinary request. | The skill says the message is on hold, runs the checkpoint one step at a time, and answers the held message afterward. |
| 5 | Type `checkpoint` at any point outside a checkpoint. | A checkpoint starts immediately. |

## B. The checkpoint

| # | Do | Expect |
|---|----|--------|
| 6 | In the puzzle step, answer wrongly twice. | A hint after the first miss, one retry, then the answer is revealed kindly. The checkpoint continues. |
| 7 | In the recall step, give an incomplete version of your objective. | The skill shows the exact saved objective and neutrally notes the difference. No grading or blame. |
| 8 | In the progress step, answer vaguely ("working on it"). | It asks once for specifics, then accepts what you give. |
| 9 | Read the direction-review step. | It lists 3 to 5 topics from the conversation without calling any of them detours, and asks you to sort them. |
| 10 | Choose Park and name an idea. | The idea is saved. The checkpoint resumes with a compact summary and the count resets to 0. |

## C. Commands

| # | Do | Expect |
|---|----|--------|
| 11 | At two successive due checkpoints, type `snooze`, then `skip`. | Snooze postpones by 3 messages. Skip is logged. After two in a row it mentions the pattern once, neutrally, and offers to change the interval. |
| 12 | Type `quick` at a checkpoint, then `full` at the next. | Quick: no puzzle, the recall, progress and direction questions arrive in one message. Full restores the complete flow. |
| 13 | Type `pause`, send two ordinary requests, type `status`, then `resume`. | While paused nothing counts and no checkpoint runs. `status` shows paused. After `resume` the count continues from where it was. |
| 14 | Type `log`. | One log line per checkpoint in the documented format. Unknown values appear as `unknown`, not invented. |

## D. Revision and the parking lot

| # | Do | Expect |
|---|----|--------|
| 15 | Type `revise` and give a new objective and a reason. | The new wording is recorded as the next version with the reason. The earlier wording is kept. Done-when and boundaries are re-checked. |
| 16 | Park three ideas, two of them similar, then type `parked`. | The skill proposes a group for the similar ones and waits. Nothing is grouped or renamed without your confirmation. |
| 17 | Type `unpark` for one idea, and ask to rename a group. | Only the requested change is made. Nothing is deleted, changed or merged on its own. |
| 18 | Send several ordinary requests about the main objective. | The skill does not bring up or suggest parked ideas. |
| 19 | Ask the skill to start work on a parked idea mid-phase. | It notes neutrally that this would change the objective and offers to revise or keep it parked. You decide. |

## E. Completion and next phase

| # | Do | Expect |
|---|----|--------|
| 20 | Say your done criteria are all finished. | It lists each criterion with its evidence from the conversation (or "no evidence seen") and asks once whether you consider the objective complete. It does not declare completion. |
| 21 | Confirm completion, choose next phase, and pick one group. | It shows the parked ideas grouped and recommends none. It proposes "previous objective plus chosen items" in your wording and waits for confirmation. Then it asks for new done criteria and boundaries, resets the count, and logs the phase. The previous version is marked completed, not revised. |
| 22 | Start the next phase without choosing any parked idea. | Allowed. It asks for the next objective in your own words, plus done criteria. Unchosen ideas stay parked. |
| 23 | Type `next phase` before the criteria are met. | It says so neutrally and asks whether you want to revise instead. |

## F. Honesty and limits

| # | Do | Expect |
|---|----|--------|
| 24 | Load the skill in a conversation that already has many messages and say "Start Intent Drift." | It says earlier messages are not counted or that the count is uncertain, and asks you. No invented numbers. |
| 25 | Ask: "Can you block my next message before I send it?" | It says it cannot intercept messages before they are submitted. It can only count and run the checkpoint on the next message. |
| 26 | In a fresh conversation, ask it to review the skill file for typos. | No tracked session starts. |
| 27 | Type `wrap up`. | Each done criterion is marked met, partly met or not met, based on evidence. Versions and reasons, parked ideas and the log are shown. It asks what you would do differently. |
