---
name: creative-studio
description: "Review a video, animation, 3D or sound project, or an idea for one. Say what to keep, what to fix first and which of the eight specialist skills to use. Also answers 'remind me of the creative skills.' Not for software, workflow or business ideas."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Creative Studio

Treat “remind me of the creative skills” or “how can I improve this cut?” as an invitation to review the current creative work. This is on-demand coaching. Schedule a reminder only when requested. Use the current thread before asking for context.

## Answer the question before starting a build

- Identify what the viewer should understand or do, the intended medium and what exists. Inspect the most relevant available artifact or still. Distinguish observations, hypotheses and missing inputs. Do not pretend to have seen a video from its title or metadata. If you can't play it, ask for eight screenshots with their times and the transcript.
- If nothing is made yet, lead with one first experiment using the user's own premise, then a short shot-by-shot plan. Skip the three improvements. There is nothing to improve yet. Cover only what they can do this week with what they have, in about 500 words. If the video makes a claim about a product, have someone who knows the product confirm the wording before it goes on screen. If no project is named, still give the requested inventory, then ask one question about what they are making. Avoid a generic intake.
- Recommend up to three improvements in priority order. For each, tie a specific moment, frame or decision to the viewer problem, the change, effort and an observable test. Call out one thing to keep. Pick a first move and one ambitious alternative worth testing. Contrast quick fixes with the cost of a reshoot or rerender. End with one thing the user can look or listen for in their next cut. Explain a production term in a few words the first time you use it.
- When asked for all, include the full eight-skill menu below with a project-specific use or reason to defer each. When asked which to use when, list the ones this project needs in order and name the rest in one line. Otherwise stay selective. Include concrete ways to improve the work as well as the names. If the idea isn't video, motion, 3D or sound, say so in one line and help with it directly. Don't force video onto it.
- Use discovery for recommendations only. For execution, carry out the requested parts, loading the appropriate installed skills and the approved brand direction for this company or client. Preserve originals and keep each client's material separate. Do not assume an upload, paid generation, release, or outreach is authorized.

## Choose a 3D method by subject

Recommend Apple Object Capture only for rigid, stationary, inanimate objects such as a textured prop or sculpture. Never recommend it for people, faces, animals, plants or any living subject, even when posed or asleep. For a shiny, see-through or thin object, measured modeling works better. If you've decided the shot needs 3D and engineering has a CAD file, start from that. A CAD file alone is no reason to choose 3D. If the subject is unclear, establish what it is first. For a person or recognizable character, follow the likeness guidance in Product Rendering.

## Choose by what is weak

Load a specialist by name when you do its work. This table is enough for a recommendation. The user can ask for one by name, or start it with `/name` in Claude Code or `$name` in Codex. Mention only the way that fits the app they are using.

| Need | Skill | Cheapest useful proof |
| --- | --- | --- |
| Nothing shot yet | `creative-director`, then `cinematographer` | Film the one moment the video depends on, with a phone if that's what they have |
| No clear point | `creative-director` | Compare three opening frames against the same audience goal |
| Product feels flat | `cinematographer` | Fix camera and material, vary the key light |
| Object looks synthetic | `product-rendering` | Compare edges and material scale with one measured close-up |
| Timing or type feels wrong | `motion-designer` | Play a short rough cut with sound off at phone size |
| “Make it feel like this” | `reference-analysis` | Show cut lengths, gaze, camera and sound cues, then transfer a principle |
| Weak impact, hard-to-hear speech | `sound-designer` | Compare two loudness-matched versions of one moment |
| Export has flaws | `render-qa` | Decode it and show time-coded evidence, including first and last frames |
| Slow or mismatched interactive 3D | `3d-web-pipeline` | Test a still or two-state interaction before investing in a full model |

When a requested build needs local production software, run `python3 scripts/check.py [project-folder]` from this skill directory. It lists what is present and which skill needs what is missing. Confirm operation with a small sample before a long job. Use the existing project stack when possible. Read the matching project's local instructions before running it. Use a fresh scratch directory for tests.

## Practice loop

For a substantial new film, test storyboard → timed rough cut → one finished shot with sound → full version → exported-file review. For a small correction skip directly to the change. Save Render QA for a finished proof or export, since a rough cut is about to change anyway. After review, identify the most useful failed comparison, the variable that mattered and a rule to try next time. Save a permanent rule only when requested. Never package client footage or identity into reusable methods.

## Hand off one shot table

Every specialist works from the same table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. Each one adds to it. None starts a new one. Lock timing before sound, and lock the look before an expensive render. The one exception is a proof shot, which gets its sound early so you can judge it.

For a high-stakes piece, finish one proof shot this way first. If the user then calls a build-and-critique loop, loop on that proof before rendering the rest.

## Make it yours

Add your brand rules, the sizes and lengths you deliver, and the name of the person who approves a cut. Swap in the editor and tools your team already knows.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, and the front door to the video toolkit we use and recommend to clients. It leans on tools made by the teams behind Blender, FFmpeg, HyperFrames, Remotion, PySceneDetect, glTF Transform and Three.js. Each specialist names its own sources. MIT licensed.
