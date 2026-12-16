---
name: reference-analysis
description: "Break down an existing video by timestamp, camera, edit, lighting and sound. Use shot detection to extract techniques and propose an original treatment."
---

# Reference Analysis

Use for learning from an existing cut. Start with an authorized local file, upload or approved reference. Do not upload private media to another service. When your agent supports video inspection, use it to verify visual and audio cues against the source. If only a description is available, label the analysis as a hypothesis. Analyzing a work does not grant reuse rights.

## Build a map

Use [the local detector](scripts/shots.py) for a long cut, many edits or a timing question. Run it from the skill directory with a new results path.

```sh
python3 scripts/shots.py "/path/to/input.mp4" "/path/to/new-analysis"
```

This requires PySceneDetect 0.7.x, NumPy and OpenCV. Read shots.csv or shots.json and inspect the numbered contact sheets. Timecodes are candidates. Lower `--threshold` for missed soft cuts or raise it for overcounted flashes. Set `--min-seconds` shorter for a fast montage. Check variable-frame-rate timing in a player. Distinguish a light flash, pan, dissolve, match cut and continuous shot. Check the seconds on each side of boundaries and listen through the transition.

## Turn observations into choices

For a useful sample of beats record time range, attention target, composition, camera versus object motion, apparent key direction, sound lead or lag and why it changes the story. Separate measured durations from estimated lens, lighting and technique. Describe what holds still and what is deliberately omitted. Report the first point of confusion before cataloging polish.

Choose two principles that support this project's audience. Translate each into a different subject, blocking, transition, palette and sound cue. For example, a product reveal timed to a latch can become a data point settling just before a spoken conclusion. Propose an inexpensive A/B test. Do not imply identical equipment or recreate a protected scene. Return specific timestamps and an original application, plus the map if useful.
