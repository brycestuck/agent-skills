# Agent Skills

A few skills I use every day in Codex and Claude Code. Each one is a folder with a `SKILL.md` and supporting references, so it works anywhere that supports the Agent Skills format.

| Skill | What it does | How to use it |
| --- | --- | --- |
| [Half an Idea](skills/half-an-idea/SKILL.md) | Turns a rough thought into a minimum-sufficient brief, asks at most one question, and then does the work. It returns a reusable prompt only if you ask for one. | Explicit only: `/half-an-idea` or "wrangle this idea for me" |
| [Gauntlet Loop](skills/gauntlet-loop/SKILL.md) | Pushes an ambitious goal through specialist builders and independent critics, measured against a real benchmark, until the work stops improving. | Explicit only: `/gauntlet-loop`. It can use a lot of capacity. |
| [AI Ambition Coach](skills/ai-ambition-coach/SKILL.md) | Places an idea or workflow on a ten-level AI adoption ladder, explains why, and lays out stronger pathways with copyable prompts. | `/ai-ambition-coach`, or ask whether an idea is ambitious enough with AI |
| [Code Compass](skills/code-compass/SKILL.md) | Audits code against approved product goals, evaluates coding-agent instructions, and reviews proposed features for fit. | `/code-compass`, or ask for a product and architecture alignment review |
| [Check Your Six](skills/check-your-six/SKILL.md) | Reviews who can see, change or share data. Explains what can ship, what should wait and what changed since the last security review. | `/check-your-six`, or ask “Can we open this pilot to customers? What still needs checking?” |
| [Creative Studio](skills/creative-studio/SKILL.md) | Reviews a video idea or rough cut, picks what to keep and what to fix first, and recommends the right specialist from the [nine-skill video toolkit](guides/creative-studio.md). | `/creative-studio`, or ask “What would you change first in this cut?” |
| [Game Development](skills/game-development/SKILL.md) | Turns a game idea into a playable first minute. For an existing game, it helps you find out why a jump feels unfair, a camera lurches, or a scene stutters. | `/game-development`, or ask “Play this level. Can you tell why you missed that jump?” |

## Install

### Claude Code

Add this repository as a plugin marketplace, then install the skills:

```text
/plugin marketplace add brycestuck/agent-skills
/plugin install agent-skills@brycestuck-skills
```

Or copy any skill folder into `~/.claude/skills/` for personal use, or into `.claude/skills/` inside a project.

### Claude apps

Zip a single skill folder (for example `skills/gauntlet-loop`) and upload it as a custom skill in Claude's settings.

### Codex and other agents

Copy the skill folder into your agent's skills directory, for example [`~/.agents/skills/` in Codex](https://learn.chatgpt.com/docs/build-skills). Each skill includes `agents/openai.yaml` metadata for Codex.

## Credits

- **Gauntlet Loop** adapts Matt Shumer's Gauntlet Loop method. Original sources are listed in [source-notes.md](skills/gauntlet-loop/references/source-notes.md).
- **AI Ambition Coach** builds on [The Eight Levels of AI Adoption](https://every.to/guides/the-eight-levels-of-ai-adoption) by Mike Taylor, Laura Entis, and Claude, and [The Next Two Levels of AI Adoption](https://every.to/also-true-for-humans/the-next-two-levels-of-ai-adoption) by Mike Taylor, both published by Every. The skill paraphrases the framework and adds its own coaching method.
- **Check Your Six** draws on Adam Shostack’s four questions, OWASP and NIST guidance, and public skills from OWASP, Trail of Bits and OpenAI. [See the sources and how they shaped the review](skills/check-your-six/references/sources.md).
- **Creative Studio** draws on the work of the teams behind [Blender](https://www.blender.org/), [HyperFrames](https://github.com/heygen-com/hyperframes), [Remotion](https://www.remotion.dev/docs/), [FFmpeg](https://ffmpeg.org/) and [PySceneDetect](https://www.scenedetect.com/). The [video guide](guides/creative-studio.md) shows where each fits.
- **Game Development** adapts the playtest brief in [PJ Accetturo’s GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae). [Wood](https://x.com/woodxbt/status/2132507125611893195), [Thomas Ricouard](https://developers.openai.com/blog/how-to-build-games-with-astra) and [Matt Shumer](https://x.com/mattshumer_/status/2132208873868292126) shaped how it uses footage, performance measurements and independent reviews. [See the creators, examples and tests](skills/game-development/references/source-lessons.md).

These skills are independent projects. No affiliation or endorsement is implied.

## License

[MIT](LICENSE). The license covers the skill text and files in this repository. It does not grant rights to the underlying frameworks, which belong to their authors.
