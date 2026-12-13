# Installing Intent Drift

Intent Drift is a skill: a folder named `intent-drift` containing `SKILL.md` and a `references/` folder. Get it by cloning this repository or downloading it from GitHub, then use the folder `skills/intent-drift`.

There is also an optional one-shot help skill in `skills/intent-drift-help`. Install it the same way if you want a command reference inside your AI tool.

How you add it depends on the platform. The steps below come from each platform's own documentation as of December 2026. Platforms change their menus, so check the linked help page if a step does not match.

## Claude (claude.ai)

Custom skills are available on the Free, Pro, Max, Ultra, Team, and Enterprise plans. Code execution must be turned on first.

1. Turn on **Code execution and file creation** in Settings, under Capabilities. On Team and Enterprise plans, an owner controls this under Organization settings, in Plugins & skills.
2. Zip the `intent-drift` folder itself, not just the files inside it. The folder name must match the skill name, `intent-drift`.
3. Click **Plugins** in the sidebar (or go to claude.ai/plugins), choose **Add**, then **Upload plugin**, and upload the zip.
4. If your sidebar still says **Customize**, go to Customize, then Skills, click **+**, choose **Create skill**, then **Upload a skill**.
5. Make sure the skill is toggled on.

Help page: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Claude Code

Copy the `intent-drift` folder into one of these locations:

- Personal, available in all your projects: `~/.claude/skills/intent-drift/`
- Single project: `.claude/skills/intent-drift/` inside that project

Claude Code loads the skill when your request matches its description, or you can start it with `/intent-drift`.

Docs: [Claude Code skills](https://code.claude.com/docs/en/skills)

## ChatGPT and Codex

ChatGPT's skills use the same `SKILL.md` format. According to OpenAI's skills documentation, standalone skills are supported in the ChatGPT desktop app, the Codex CLI, and the Codex IDE extension. Codex looks for skills in `.agents/skills` in a project and in `$HOME/.agents/skills`. Skills can also be shared with others by packaging them as a plugin.

The documentation does not describe a manual upload step for ChatGPT on the web. If you use the web version, use the plain-text method at the end of this page.

Docs: [Build skills in ChatGPT](https://learn.chatgpt.com/docs/build-skills)

## Gemini (Gems)

Gemini does not use the skill folder format. Create a Gem instead.

1. Go to gemini.google.com, open **Settings**, then **Gems**, then **New Gem**.
2. Name the Gem, for example "Intent Drift".
3. In the instructions box, paste the content of `SKILL.md` starting from the line `# Intent Drift`. Leave out the block at the very top between the `---` lines.
4. Optional: under **Knowledge**, click **Add files** and upload `references/puzzles.md`.
5. Click **Save**. The preview does not save the Gem for you.

Help page: [Get started with Gems](https://support.google.com/gemini/answer/15235603)

## Any other AI tool: plain text

Paste the content of `SKILL.md` (from `# Intent Drift` onward) into the tool's system prompt, custom instructions, or the first message of a conversation. Pasting does not load `references/puzzles.md`, so the skill will make up its own puzzles. That is expected and the checkpoint still works.

## Limits to know about

- A skill cannot block a message before you send it. It can count, remind, and run the checkpoint on the next message. Blocking a message needs a browser extension, which is a later phase of this project.
- Counting messages is best effort. The skill will say so when it is unsure, and you can correct the count.
