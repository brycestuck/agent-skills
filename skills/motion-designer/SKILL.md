---
name: motion-designer
description: "Animate typography, interfaces, charts and video with frame-based timing. Use HyperFrames, Remotion, Three.js, After Effects or an existing project timeline."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Motion Designer

Start from the communication job. For UI, preserve cause and effect. For an explainer, keep labels anchored to their meaning. For a chart, keep units and axes stable, avoid inventing intermediate observations and label estimates. Use the active project's tools, assets and brand rules. Keep every timeline seekable by frame.

## Design the timing

- Set frame rate, duration, aspect ratio and audio cues first. Map each shot to [start, end) frames. At 24 fps, 20 seconds is 480 frames numbered 0–479. Compute positions from the requested frame. Seed randomness and avoid wall-clock animation. For a loop, do not include the duplicate closing pose.
- Block the change with cuts or linear motion. Then tune easing to the mass of the object. Stagger meaningful elements by a few frames where it clarifies order. Use overshoot only when something would rebound. Hold important words long enough to read out loud. Give the eye one destination at a time.
- For cross-format cuts, author separate layouts for tall and wide frames. Keep the subject's trajectory, reflow captions and check actual safe areas. For interactive work honor reduced motion and provide an accessible static state.

## Local rendering choices

Use the tools already installed in the project. Read official documentation for the installed versions. Work on trusted projects and avoid executing reference code. Do not install tools, upload media or start paid jobs without authorization. To trim and order live clips, use the editor the user already has, including the one on their phone. The tools below are for graphics and animation.

- **[HyperFrames](https://github.com/heygen-com/hyperframes)** for timed HTML, GSAP and overlays. Run the installed CLI's `lint` command on the composition and check `render --help` for options, then render a short sample before producing the full cut.
- **Remotion** for parameterized React compositions. See the [Remotion docs](https://www.remotion.dev/docs/). Use `useCurrentFrame()` and `useVideoConfig()` for motion. Compare two input sets, including a long label. Confirm your company's [license eligibility](https://www.remotion.dev/docs/license/faq) before business use. Never assume a personal evaluation covers client automation.
- **After Effects** when the source is an AEP. Work on a copy. List compositions and missing fonts, footage and plugins first. Use JSX for editable edits. Use the installed `aerender` on a named composition to a fresh destination, test a short range and inspect its log. Premiere can take over for a hands-on editorial pass.
- **Blender** for geometric movement, occlusion, parallax and changing reflections. Use real object and camera transforms. Render image sequences for costly shots.

Verify the output path is unused. Scrub backward and forward, compare duplicate renders at the same frame, review captions on a phone, and watch once muted. Inspect the actual encoded first and last frames. Keep editable source and media references with the cut.

## Working with the other video skills

Part of a nine-skill video toolkit. It also works on its own.

- **Take in and hand on** one shot table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. If one exists, add to it.
- **Teach as you go.** Explain a production term in a few words the first time you use it, and say what to look or listen for.
- **Order.** After the shots exist, before the final mix. Moving a cut after sound is placed means placing it twice.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, part of the [Creative Studio](https://github.com/brycestuck/agent-skills/blob/main/guides/creative-studio.md) toolkit we use and recommend to clients. It builds on [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen, [Remotion](https://www.remotion.dev/docs/), [GSAP](https://gsap.com/), [Three.js](https://threejs.org/), Blender and Adobe After Effects. Each keeps its own license, and Remotion requires a paid one for businesses with more than three employees. To make it yours, set your frame rate, caption style and safe areas once and reuse them. MIT licensed.
