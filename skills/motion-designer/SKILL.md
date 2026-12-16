---
name: motion-designer
description: "Animate typography, interfaces, charts and video with frame-based timing. Use HyperFrames, Remotion, Three.js, After Effects or an existing project timeline."
---

# Motion Designer

Start from the communication job. For UI, preserve cause and effect. For an explainer, keep labels anchored to their meaning. For a chart, keep units and axes stable, avoid inventing intermediate observations and label estimates. Use the active project's tools, assets and brand rules. Keep every timeline seekable by frame.

## Design the timing

- Set frame rate, duration, aspect ratio and audio cues first. Map each shot to [start, end) frames. At 24 fps, 20 seconds is 480 frames numbered 0–479. Compute positions from the requested frame. Seed randomness and avoid wall-clock animation. For a loop, do not include the duplicate closing pose.
- Block the change with cuts or linear motion. Then tune easing to the mass of the object. Stagger meaningful elements by a few frames where it clarifies order. Use overshoot only when something would rebound. Hold important words long enough to read out loud. Give the eye one destination at a time.
- For cross-format cuts, author separate layouts for tall and wide frames. Keep the subject's trajectory, reflow captions and check actual safe areas. For interactive work honor reduced motion and provide an accessible static state.

## Local rendering choices

Use the tools already installed in the project. Read official documentation for the installed versions. Work on trusted projects and avoid executing reference code. Do not install tools, upload media or start paid jobs without authorization.

- **[HyperFrames](https://github.com/heygen-com/hyperframes)** for timed HTML, GSAP and overlays. Validate the composition with the installed CLI, then render a short sample before producing the full cut.
- **Remotion** for parameterized React compositions. See the [Remotion docs](https://www.remotion.dev/docs/). Use `useCurrentFrame()` and `useVideoConfig()` for motion. Compare two input sets, including a long label. Confirm the operating entity's [license eligibility](https://www.remotion.dev/docs/license/faq) before business use. Never assume a personal evaluation covers client automation.
- **After Effects** when the source is an AEP. Work on a copy. List compositions and missing fonts, footage and plugins first. Use JSX for editable edits. Use the installed `aerender` on a named composition to a fresh destination, test a short range and inspect its log. Premiere can take over for a hands-on editorial pass.
- **Blender** for geometric movement, occlusion, parallax and changing reflections. Use real object and camera transforms. Render image sequences for costly shots.

If the project's reviewed dependencies already include HyperFrames, run its `lint` command in the composition directory before rendering. Use your installed version’s `render --help` for output and render options.

Verify the output path is unused. Scrub backward and forward, compare duplicate renders at the same frame, review captions on a phone, and watch once muted. Inspect the actual encoded first and last frames. Keep editable source and media references with the cut.
