---
name: render-qa
description: "Review rendered videos, image sequences and stills for visible defects, delivery specifications, timing, legibility, audio and encoding problems. Verify repairs."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Render QA

Inspect the exact artifact intended for use. Preserve the original. Start with the highest-consequence failure and identify where it occurs. Separate technical checks from visual and listening judgments. For a review request, report the problem and a targeted fix. For an authorized change, repair the source, regenerate the affected outputs and test again. When you are reviewing someone else's work as a critic, report and leave the repair to them.

Use this on a finished proof or export. A rough cut is about to change, so send notes on story and timing instead.

Watch or view it once as an unfamiliar viewer before running any tool. Name the subject and payoff without narration. That catches what a meter can't.

## Video checks

From this skill directory use [the local audit](scripts/audit.py) with a new results directory. Requires Python 3 and FFmpeg 6 or later, which includes ffprobe. Without them, do the checks below by eye and ear and say which technical checks were skipped. Supply expected values only when the brief establishes them.

```sh
python3 scripts/audit.py "/path/to/final.mp4" "/path/to/new-review" --expect-size 1920x1080 --expect-duration 20 --expect-fps 24 --audio required
```

Read audit.json and inspect contact-sheet.jpg. Options include `--max-bytes`, `--tolerance` in seconds and `--audio any|required|none`. Nonzero exit requires inspection. A clean decode or a contact sheet alone cannot establish creative quality. Review candidate black and frozen intervals at speed. Intentional holds, still graphics and fades often trigger them. Confirm channel layout, integrated loudness, true peak, voice clarity, lip or contact sync and tails. If audio was not heard, say so.

## What a machine misses

- Inspect the opener, punchline, final frame, all transitions, text entrances and any flagged intervals at native size. Read captions at actual phone scale and look for obscured controls.
- In 3D watch contact, collisions, handoffs, normal flips, clipping, aliasing, geometry popping, texture crawl, denoiser shimmer and camera ease. Compare a bright, dark and motion-heavy frame against the master after encoding. Confirm alpha, color transform and crop.
- For a sequence verify shot IDs, frame numbering, expected start and end, gaps, failed writes and consistency of dimensions and channels. For stills compare edges and text at 100%, then review the actual placement.
- For a web viewer compare an equivalent view, closest zoom, loading state, reduced motion, keyboard and narrow layout. Record the device or simulation used.

Report expected versus observed, shot ID if known, exact frame/time, consequence, recommended repair and retest status. After a small fix, recheck that section plus the first and last frames. Distinguish export ready for review from approved, sent or published. Do not invent a pass when the required source or viewing environment was unavailable.

## Working with the other video skills

Part of a nine-skill video toolkit. It also works on its own.

- **Take in and hand on** one shot table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. If one exists, add to it.
- **Teach as you go.** Explain a production term in a few words the first time you use it, and say what to look or listen for.
- **Order.** Last, on a finished proof or export.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, part of the [Creative Studio](https://github.com/brycestuck/agent-skills/blob/main/guides/creative-studio.md) toolkit we use and recommend to clients. The audit runs on [FFmpeg](https://ffmpeg.org/). To make it yours, save the exact sizes, lengths and file limits your channels accept and check against those. MIT licensed.
