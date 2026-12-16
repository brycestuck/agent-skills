# Creative Studio: a practical AI video stack

Start with the weakest part of the cut, not another tool. If the opening doesn't make sense, a better camera move won't fix it. If the piece works muted but the voice disappears under music, skip the rerender and fix the mix.

## Start here

**Already have a cut?** Give your agent the actual MP4 and the goal. Ask Creative Studio what to keep, what to change first, and which skill to bring in. Ask it to cite timestamps and distinguish what it actually watched or heard from what it inferred.

**Starting from scratch?** Pick one thing the viewer should understand or do. Make a rough 10–20 second cut. Finish one shot *with sound* before spending credits, filming again, or rendering the full piece.

## What to stack

| You're making | Start with | Add when it earns its keep |
| --- | --- | --- |
| Talking-head clip or founder reel | [Creative Director](../skills/creative-director/SKILL.md) → your editor → [Sound Designer](../skills/sound-designer/SKILL.md) → [Render QA](../skills/render-qa/SKILL.md) | [Reference Analysis](../skills/reference-analysis/SKILL.md) for pacing; [Motion Designer](../skills/motion-designer/SKILL.md) for captions and graphics |
| Software demo or explainer | Creative Director → Motion Designer → Sound Designer → Render QA | Use a screen recording for real behavior; choose [HyperFrames](https://github.com/heygen-com/hyperframes) for timed HTML overlays or [Remotion](https://www.remotion.dev/docs/) if you already work in React. You don't need both. |
| Product film or CGI spot | Creative Director → [Product Rendering](../skills/product-rendering/SKILL.md) + [Cinematographer](../skills/cinematographer/SKILL.md) in [Blender](https://www.blender.org/) → Sound Designer → Render QA | Add [3D Web Pipeline](../skills/3d-web-pipeline/SKILL.md) only if someone needs to manipulate or inspect the model online. A good still may do the job. |

[Creative Studio](../skills/creative-studio/SKILL.md) is the front door. All eight specialists can also be used on their own. The skills provide direction and a few optional local helpers; they don't install apps or include tool subscriptions, footage, fonts, or audio rights.

## Build a first cut: a 20-second product demo

Say you want to show how a desk dial lets you switch outputs without opening a menu. Use your own footage or an original model. The first cut doesn't need a logo animation, ten angles, or a voice clone.

| Time | What the viewer sees | What to hand off |
| --- | --- | --- |
| 0–3s | A cursor hunts through a menu; cut to a hand reaching for the dial. | Creative Director: one sentence about the problem and a timed shot list. |
| 3–8s | The dial clicks and the output changes on screen. | Cinematographer: compare two angles at the same exposure. Motion Designer: put the label on the exact change, not a beat early. |
| 8–15s | Repeat from a wider angle so the viewer can follow the action. | Sound Designer: place the click on contact. Compare with and without music at matched loudness. |
| 15–20s | Hold on the result long enough to read it. | Render QA: watch the encoded file at phone size, muted and with sound. Verify the first and last frame, label readability and sync. |

At each handoff keep the same brief, shot IDs, timing, and reference files. Change one variable at a time so you know what's making the cut better. If a reference gives you an idea, borrow the principle, not the footage or a frame-for-frame recreation. If you add a video generator, use it for a specific missing shot: approve a still, generate a short motion test, then check continuity against the shots it must cut into. Keep real product claims grounded in footage or verified behavior.

### Copy this into your agent

```text
Use Creative Studio to help me improve this 20-second demo for [audience].
By the end, I want viewers to understand [one thing]. My inputs are [files].
Start with the actual footage. Tell me one thing to keep, the biggest
problem with a timestamp, and the cheapest test to fix it.

Then use Creative Director for a timed shot list. Bring in Motion Designer
for the rough cut, Sound Designer for a cue sheet, and Render QA for the
export. Add another skill only if you can tell me what problem it solves.
Keep originals untouched. Stop after one proof shot with sound so I can
review it before we spend money or render the whole piece.
```

## Install the skills, then pick your tools

Clone the repo (or download it from GitHub) and copy the **folders**, not just the Markdown. Run the following from the root of the downloaded repo. For [Codex](https://learn.chatgpt.com/docs/build-skills), use your user-level skills directory; for [Claude Code](https://code.claude.com/docs/en/skills), change the first line to `dest="$HOME/.claude/skills"`. The loop skips skills you already have instead of overwriting them.

```sh
dest="$HOME/.agents/skills"
mkdir -p "$dest"
for skill in creative-studio creative-director cinematographer product-rendering motion-designer reference-analysis sound-designer render-qa 3d-web-pipeline; do
  if [ -e "$dest/$skill" ] || [ -L "$dest/$skill" ]; then
    printf 'Skipped existing skill: %s\n' "$skill"
  else
    cp -R "skills/$skill" "$dest/"
  fi
done
```

In Codex, start with `$creative-studio`. In Claude Code, use `/creative-studio` after a direct folder install. In another agent, use its supported skill directory, or attach the relevant instructions and ask it to use them. The [repo README](../README.md#install) also covers the Claude Code marketplace.

- **Basic kit:** an agent, an editor or renderer you know, and optionally [FFmpeg](https://ffmpeg.org/) for media checks.
- **Reference timing:** add [PySceneDetect](https://www.scenedetect.com/) and the Python dependencies listed in the Reference Analysis skill if you need shot detection.
- **3D handoff:** use Blender for geometry and lighting. Add [glTF Transform](https://gltf-transform.dev/) and [Three.js](https://threejs.org/) for web delivery only.
- **Inventory:** run `python3 skills/creative-studio/scripts/check.py` from the repo root. It reports what is visible on your path or in the current Python environment. Test a small file to verify the tool actually works.

None of these steps requires uploading private material, licensing someone else's footage, cloning a voice, or paying for generation. Use media you have rights to, agree on hosted-tool costs before running them, and review the actual final export.
