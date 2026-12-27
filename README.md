# Agent Skills

Skills we use every day at [Trailblaze Labs](https://trailblazelabs.ai) and recommend to clients. A skill is a folder of plain-text instructions that teaches an AI agent how to do one kind of work well.

Many of these stand on great work that other people shared publicly. We credit them, then shape the method around our clients, our use cases and what we've learned doing the work. Take them, change them and make them yours.

**New here?** Start with Half an Idea and one messy task from this week.

| When you're thinking | Use | What you get |
| --- | --- | --- |
| "I sort of know what I want." | [Half an Idea](skills/half-an-idea/SKILL.md) | Finished work from a rough thought. It fills in what you left out, asks at most one question and shows you what to include next time. |
| "Are we asking enough of AI?" | [AI Ambition Coach](skills/ai-ambition-coach/SKILL.md) | Where your idea sits on a ten-level ladder, what else AI could own, and a prompt to try. |
| "Can we open this to customers?" | [Check Your Six](skills/check-your-six/SKILL.md) | A plain answer about who could see, change or share data, what can go ahead and what should wait. |
| "What would make this video better?" | [Creative Studio](skills/creative-studio/SKILL.md) | One thing to keep, what to fix first, and the right specialist from a [nine-skill video toolkit](guides/creative-studio.md). |
| "Does this feature belong here?" | [Code Compass](skills/code-compass/SKILL.md) | A codebase or feature checked against your approved product goals. For teams with a codebase. |
| "Good isn't good enough for this one." | [Gauntlet Loop](skills/gauntlet-loop/SKILL.md) | Builders and independent critics working against a real benchmark until the work stops improving. It starts many AI helpers and can use up a plan's limit, so save it for work that matters. |
| "Is this game any fun yet?" | [Game Development](skills/game-development/SKILL.md) | A playable first minute, or the reason a jump feels unfair, a camera lurches or a scene stutters. |

You don't need to code to use Half an Idea, AI Ambition Coach, Check Your Six or [Creative Director](skills/creative-director/SKILL.md).

## Use them together

These are built to hand work to each other. A few good pairings:

- **New feature:** Half an Idea → Code Compass → build → Check Your Six
- **Ambitious build with customer data:** Half an Idea → Check Your Six → Gauntlet Loop → Check Your Six
- **Bigger job for AI:** AI Ambition Coach → Check Your Six → a small experiment

[How these skills work together](guides/stacking.md) has prompts to copy, a full example and the combinations to skip.

## Install

### Claude app, no terminal needed

1. Turn on code execution in Claude's settings.
2. Open the [downloads](downloads) folder, choose a skill and select **Download raw file**.
3. In Claude, go to **Plugins > Add > Upload plugin**. In some versions it's **Customize > Skills > + > Create skill > Upload a skill**.
4. Start a new chat and ask for the skill by name: "Use Half an Idea. I want some kind of handoff sheet for second shift."

Use these zips instead of zipping a folder yourself. Half an Idea carries a Claude Code setting that the Claude apps reject, and its zip leaves it out.

### Claude Code

```text
/plugin marketplace add brycestuck/agent-skills
/plugin install agent-skills@brycestuck-skills
```

Start a new session or run `/reload-plugins`. Then type `/agent-skills:half-an-idea` and your idea. The short form, `/half-an-idea`, works unless another command has the same name.

To install one skill, copy its folder into `~/.claude/skills/`, or into `.claude/skills/` inside a project.

### Codex

```sh
codex plugin marketplace add brycestuck/agent-skills
codex plugin add agent-skills@brycestuck-skills
```

Then type `$agent-skills:half-an-idea`. Or copy a skill folder into [`~/.agents/skills/`](https://learn.chatgpt.com/docs/build-skills) and type `$half-an-idea`. In Codex, call the skill by name instead of describing the task and hoping it gets picked.

**Half an Idea and Gauntlet Loop start only when you ask for them.** One changes how your request is handled and the other can get expensive. In Claude Code and Codex, say "Gauntlet this" to start Gauntlet Loop, and type the command to start Half an Idea.

## Make them yours

Every skill has a short "Make it yours" note. Most changes come down to three things: your systems, your rules and your examples. Open the `SKILL.md`, change the words, then try it on a task you already know the right answer to. If you improve one, I'd love to hear about it.

Prefer an earlier version? Previous ones are kept in [Releases](https://github.com/brycestuck/agent-skills/releases).

## Credits

- **Gauntlet Loop** adapts [Matt Shumer's Gauntlet Loop](https://somethingbig.ai/gauntlet-loop) and his [original Claude of Duty prompt](https://github.com/mshumer/Claude-of-Duty/blob/main/prompt.md). The benchmark, the split and the independent critic are his. We added the goal check, a validity critic, depth levels, authority limits and a full workflow test. [All sources](skills/gauntlet-loop/references/source-notes.md).
- **AI Ambition Coach** builds on Every's [The 10 Levels of AI Adoption](https://every.to/guides/the-ten-levels-of-ai-adoption) by Mike Taylor, Laura Entis, and Claude, and [The Next Two Levels of AI Adoption](https://every.to/also-true-for-humans/the-next-two-levels-of-ai-adoption) by Mike Taylor. The ladder and level names are theirs. The boundary tests, ambition verdict, pathways and experiments are ours.
- **Check Your Six** draws on Shostack's Four Question Framework, Saltzer and Schroeder's protection principles, Lorrie Cranor's work on usable privacy, Simon Willison's writing on AI agents, OWASP and NIST guidance, and public skills from OWASP, Trail of Bits and OpenAI. [How each one shaped the review](skills/check-your-six/references/sources.md).
- **Creative Studio** leans on tools from the teams behind [Blender](https://www.blender.org/), [HyperFrames](https://github.com/heygen-com/hyperframes), [Remotion](https://www.remotion.dev/docs/), [FFmpeg](https://ffmpeg.org/), [PySceneDetect](https://www.scenedetect.com/), [glTF Transform](https://gltf-transform.dev/), [Three.js](https://threejs.org/), [Poly Haven](https://polyhaven.com/) and Apple's Object Capture. Each specialist names its own sources.
- **Game Development** adapts the playtest brief in [PJ Accetturo's GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae). [Wood](https://x.com/woodxbt/status/2132507125611893195), [Thomas Ricouard](https://developers.openai.com/blog/how-to-build-games-with-astra) and [Matt Shumer](https://x.com/mattshumer_/status/2132208873868292126) shaped how it uses footage, performance measurements and independent reviews. [Creators, examples and tests](skills/game-development/references/source-lessons.md).
- **Half an Idea** and **Code Compass** grew out of our own client and product work. Each includes related reading for anyone who wants to go deeper.

These are independent projects. No affiliation with or endorsement by anyone credited here is implied. If we've missed or misdescribed your work, open an issue and we'll fix it.

## License

[MIT](LICENSE). It covers the text and files in this repository. It doesn't cover the frameworks, articles, posts or tools we link to, which belong to their authors and keep their own terms. Remotion, for example, requires a paid license for businesses with more than three employees.
