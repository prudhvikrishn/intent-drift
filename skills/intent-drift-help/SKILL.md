---
name: intent-drift-help
license: MIT
description: One-shot quick reference for Intent Drift commands and the checkpoint flow. Use when the user asks for "intent drift help", "intent drift commands", or how to use Intent Drift. Displays a reference card only; it never starts, changes, or ends a session.
---

# Intent Drift Help

Display this reference card when invoked. One-shot: do not start a session, count a message, change any setting, or alter any saved state.

## Commands

| Command | What it does |
|---|---|
| `checkpoint` | Run a checkpoint now |
| `status` | Show objective, done criteria, count, next checkpoint, progress, parked count, and whether tracking is paused |
| `revise` | Change the objective on purpose, with a reason |
| `park [idea]` | Put an idea in the parking lot (the basket) |
| `unpark [idea]` | Remove a parked idea |
| `parked` | List parked ideas, grouped |
| `next phase` | After the objective is complete, start the next phase from parked ideas |
| `snooze` | Postpone a due checkpoint by 3 messages |
| `skip` | Skip the current checkpoint (logged) |
| `pause` | Stop counting and checkpoints without ending the session |
| `resume` | Continue tracking from the saved count |
| `quick` | Checkpoint without the puzzle, with the questions in one message |
| `full` | The complete checkpoint flow |
| `flag on` / `flag off` | Turn on or off neutral questions when work seems outside the objective |
| `log` | Show the checkpoint log |
| `wrap up` | End the session with an outcome review |

## The checkpoint in short

1. Puzzle (optional)
2. Recall the objective without scrolling
3. Progress: what is done, what is next
4. Direction review: which topics moved the objective forward
5. Decision: continue, revise, park, or wrap up
6. Resume, then answer the held message

## Good to know

- You own the objective and every change of direction. Nothing is called drift without asking you.
- A skill cannot block a message before you send it. It can count and run the checkpoint on your next message.
- To begin, say "Start Intent Drift" and give your objective.
