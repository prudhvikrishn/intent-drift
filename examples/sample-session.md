# Example session (illustrative)

> Written from the skill specification to show the intended flow. It is **not a recording** of a live session, and real replies will differ in wording. It will be replaced by a recorded session after the Phase 1 trial. The checkpoint interval is 3 here only to keep the example short.

**You:** Start Intent Drift.

**AI:** Quick setup, in one message please:
1. Objective: what are you trying to accomplish? One sentence.
2. Done when: 1 to 3 observable criteria.
3. Out of scope: optional.
4. Checkpoint interval: number of messages (default 10).
5. Puzzle: on (default) or off.

**You:** 1. Build a one-page portfolio site. 2. Done when: it has an About section, a Projects section with 3 projects, and it is deployed. 3. None. 4. Every 3 messages. 5. On.

**AI:**
- Objective v1: Build a one-page portfolio site.
- Done when: About section; Projects section with 3 projects; deployed.
- Out of scope: none.
- Checkpoint every 3 messages; puzzle on.

**You:** Draft the About section. *(message 1)*

**AI:** *[writes the About section]*

**You:** Add a dark mode toggle. *(message 2)*

**AI:** *[adds the toggle]* Side idea: a contact form could come later.

**You:** park contact form *(a command, so it does not count)*

**AI:** Parked: contact form.

**You:** Now the Projects section. *(message 3)*

**AI:** *[writes the Projects section]* A checkpoint is due before your next request.

**You:** Add an animation to the hero banner. *(message 4)*

**AI:** Checkpoint time. Your message is on hold and I'll answer it right after.
Step 1, a puzzle. What comes next? 3, 6, 12, 24, ?

**You:** 48

**AI:** Correct. Step 2: without scrolling up, what were you originally trying to accomplish?

**You:** Build a portfolio site.

**AI:** Your saved objective is "Build a one-page portfolio site." You left out "one-page". Step 3: what has actually been completed toward your done criteria, and what is the next concrete step?

**You:** About and Projects are written. Deploying is next.

**AI:** Step 4. Since the start, the topics were: the About section, a dark mode toggle, a contact form idea, and the Projects section. Which of these advanced your objective, which were side paths, and were the side paths on purpose?

**You:** Dark mode was a side path, on purpose. The contact form came up along the way, so I parked it.

**AI:** Step 5. Do you want to continue, revise the objective, park something, or wrap up?

**You:** Continue.

**AI:** Back on track: Objective v1 | Done so far: About, Projects | Next: deploy | Parked: 1.
`Checkpoint #1 | messages 1-3 | objective v1 | puzzle: solved | recall: partial | side paths: 2 (1 chosen on purpose) | decision: continue`
Now your held message. *[adds the hero animation]*

*[later in the session]*

**You:** The site is deployed.

**AI:** Your done criteria, with the evidence I can see: About section, seen in this conversation. Projects section with 3 projects, seen in this conversation. Deployed, you said so, but I have not seen a link. Do you consider this objective complete?

**You:** Yes.

**AI:** Would you like to close the session, or start a next phase?

**You:** Next phase.

**AI:** Parked ideas: contact form. Which would you like to bring in, if any?

**You:** The contact form.

**AI:** Proposed Objective v2: "Build a one-page portfolio site plus a contact form." Objective v1 is recorded as completed. Do you confirm?

**You:** Confirm.

**AI:** What are the done criteria and any boundaries for this phase?

**You:** The form sends an email and shows a thank-you message. No boundaries.

**AI:** Recorded. The message count is reset to 0.
`Phase 1 complete | objective v1 | criteria: met | brought in: 1 | still parked: 0`
