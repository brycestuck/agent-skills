---
name: game-development
description: "Design, build, debug and playtest games. Turn an idea into a playable first minute, tune controls and camera movement, diagnose frame drops, or turn a reference into a practical test. For anything a player controls. Trailers and footage belong to the video skills."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Game Development

**Start with what the player will try. Judge the result by what they can do, notice and learn.**

Read the project’s instructions and preserve its style, controls, saved progress and target hardware. For a plan, describe the experiment and the evidence you already have. For a build, run the test if you can. If the game won’t run here, say what blocked you and give the shortest way to reproduce the test.

For supporting work on access, saves, controllers or updates, test the affected path into play, through interruption and back. Stay within the requested scope. Get approval before spending money or publishing a build.

## 1. Pick one moment

For a new game, get to one playable decision with simple shapes and the real controls. If there is no project or engine yet, build one HTML file that opens in a browser. For an existing game, play the affected route first. Find the first point where the experience breaks. Save that baseline.

Draft a short brief in plain language and let the user correct it. These five questions adapt [PJ Accetturo’s GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae).

- **Desire.** What will make someone reach for the controls?
- **Choice.** What could they do differently on a second attempt?
- **Signal.** What will they see, feel or hear that explains the result?
- **Recovery.** How do they continue, try again or leave? What carries over?
- **Test.** What two attempts would show that their choice mattered? What must stay unchanged?

**Example.** A paper airplane needs to catch a gust to clear a wall. Let the player see the leaves bend before the gust arrives. Start twice from the same point and bank at different times. If a player clips the wall, can they see what to change before the next attempt?

A performance fix can protect an existing choice. A quiet discovery can reward curiosity without a win or a loss. Give a new mode a distinct reason to play it.

## 2. Make it work in play

Build the smallest complete interaction, including recovery. Use the same start and change one input. Try the obvious mistake. For a visual change, hold input and camera fixed and vary one treatment. For a hitch, follow the whole route through the bad moment and beyond it.

Let one simulation event drive the result and its cues. Keep scoring and progress independent of presentation. Protect control, readability and contact when reducing visual cost. Expand only after the small version works.

Use the [field tests](references/field-tests.md) for the affected systems.

## 3. Decide what earned its place

Watch the run at normal speed from the player's camera with the interface visible. Locate the most consequential defect, isolate its cause and replay the same test after the fix. For close calls, compare unlabeled clips with a fresh reviewer when available. Stop at the agreed target or budget and name any remaining issue.

A test can establish that retry works. To learn whether people *want* to retry, give a new player the controls without coaching. Watch what they choose next. If nobody has played it, leave that question open.

Name the one thing this test taught you about the player. Then report the verdict, the shortest way to play, what changed, what evidence supports it and what remains untested. Distinguish human play, automated input, staged scenes and rendered footage.

## Learning from another game

Use the [source notes and examples](references/source-lessons.md) when studying another game. They credit the creators behind the playtesting, visual and engineering techniques used here. Keep the transferable technique and the test that could disprove it. Keep game-specific settings and results in the project.

## Stacking it with other skills

- **With a build-and-critique loop.** Loop on one moment, not the whole game. Give the critic the starting state, inputs, build, device, pass condition and what must stay unchanged. Then replay it here with the controls in hand.
- **With the video skills.** Use them for trailers, cutscenes and captured footage. A shot that looks great in a trailer still has to pass the player’s camera.
- **With a security review.** Bring one in before accounts, purchases, chat or shared saves reach real players.

## Make it yours

Swap in your engine, target devices and performance budget. The same method works for training simulations and interactive demos: pick one decision the learner has to make and test whether the second attempt goes better.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider. The five questions adapt PJ Accetturo’s GAME.md, and many tests grew out of work shared by Thomas Ricouard, Matt Shumer, Wood and others. [Full credits and links](references/source-lessons.md). The turn-based test, the business uses and the way the pieces fit together are ours. MIT licensed.
