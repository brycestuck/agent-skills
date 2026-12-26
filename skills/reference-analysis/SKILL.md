---
name: reference-analysis
description: "Break down an existing video by timestamp, camera, edit, lighting and sound. Use shot detection to extract techniques and propose an original treatment."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Reference Analysis

Use for learning from an existing cut. Start with an authorized local file, upload or approved reference. Do not upload private media to another service. When your agent supports video inspection, use it to verify visual and audio cues against the source. If only a description is available, label the analysis as a hypothesis. Analyzing a work does not grant reuse rights.

## Build a map

Use [the local detector](scripts/shots.py) for a long cut, many edits or a timing question. Run it from the skill directory with a new results path.

```sh
python3 scripts/shots.py "/path/to/input.mp4" "/path/to/new-analysis"
```

This requires PySceneDetect 0.7.x, NumPy and OpenCV. In a virtual environment, install them with `python3 -m pip install "scenedetect>=0.7,<0.8" opencv-python numpy`. For a short clip, noting the cuts by hand works fine. Read shots.csv or shots.json and inspect the numbered contact sheets. Timecodes are candidates. Lower `--threshold` for missed soft cuts or raise it for overcounted flashes. Set `--min-seconds` shorter for a fast montage. Check variable-frame-rate timing in a player. Distinguish a light flash, pan, dissolve, match cut and continuous shot. Check the seconds on each side of boundaries and listen through the transition.

## Turn observations into choices

For a useful sample of beats record time range, attention target, composition, camera versus object motion, apparent key direction, sound lead or lag and why it changes the story. Separate measured durations from estimated lens, lighting and technique. Describe what holds still and what is deliberately omitted. Report the first point of confusion before cataloging polish.

Choose two principles that support this project's audience. Keep the principle and change what makes the original recognizable: its subject, staging, palette, transitions or sound. For example, a product reveal timed to a latch can become a data point settling just before a spoken conclusion. Propose an inexpensive A/B test. Do not imply identical equipment or recreate a protected scene. Return specific timestamps and an original application, plus the map if useful.

## Working with the other video skills

Part of a nine-skill video toolkit. It also works on its own.

- **Take in and hand on** one shot table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. If one exists, add to it.
- **Teach as you go.** Explain a production term in a few words the first time you use it, and say what to look or listen for.
- **Order.** Before Creative Director, when someone says "make it feel like this." Hand over two principles with timestamps, not a copy of the shot list.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, part of the [Creative Studio](https://github.com/brycestuck/agent-skills/blob/main/guides/creative-studio.md) toolkit we use and recommend to clients. Shot detection uses [PySceneDetect](https://www.scenedetect.com/) by Brandon Castellano, with OpenCV and NumPy. To make it yours, keep a short library of references your team admires and why each one works. MIT licensed.
