---
name: sound-designer
description: "Design, time, mix and check dialogue, music, room tone and sound effects for video, motion graphics and product experiences."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Sound Designer

Determine whether the message is carried by voice, the physical interaction, music or silence. Identify delivery channel, timebase, available rights and desired emotional arc. For advice, provide a timed cue sheet. For an edit, preserve original tracks and deliver the requested mix plus useful stems.

## Put cause and effect on the timeline

For each cue record time or frame, visual cause, onset, peak, tail, source, mix priority and whether to omit. Establish dialogue or the principal sound first. Lay a quiet bed of room tone underneath live edits. Design one or two unmistakable tactile moments before adding music. Choose a music edit that resolves. Leave deliberate quiet before a key event.

A desk button may have a tiny contact, a lower body impact on bottom-out, a quieter return and a brief room reflection. Vary repeated taps subtly. Link rhythm to real motion. A mechanical click often belongs on the contact frame, while an ambience can lead a picture cut. At 24 fps and 48 kHz one frame spans 2,000 samples. For fractional rates calculate each cue from its absolute timestamp to avoid drift.

## Mix and verify

1. Prefer owned recordings, approved libraries or original synthesis. Check the correct audio account, rights, consent and cost before using a hosted voice, music or effects generator. A supplied voice recording alone does not authorize cloning.
2. Keep an uncompressed working mix, commonly 48 kHz WAV for video. Clear space for speech with arrangement and level rides first. Use gentle fades on discontinuities. Check for clipped attacks and missing tails, and leave room for codec peaks.
3. Follow the platform's actual delivery spec. If absent, measure integrated loudness and true peak, state your working target and avoid claiming platform compliance. For online video, about -14 LUFS (average loudness) with true peaks below -1 dBTP is a common starting point. For a measurement pass run `ffmpeg -hide_banner -nostdin -i "mix.wav" -af ebur128=peak=true -f null -`. For normalization, measure before applying gain and remeasure the encoded result.
4. Listen at normal and quiet levels, check mono compatibility and a phone-sized speaker where available. Compare effects-on and effects-off at matched loudness. Check speech against music, sync near both ends, stereo balance, hiss, abrupt fades and end silence. Use a local player or audio inspection tool without changing system volume. Report which listening checks actually happened. A meter cannot judge intelligibility.

## Working with the other video skills

Part of a nine-skill video toolkit. It also works on its own.

- **Take in and hand on** one shot table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. If one exists, add to it.
- **Teach as you go.** Explain a production term in a few words the first time you use it, and say what to look or listen for.
- **Order.** After picture timing is locked, before Render QA.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, part of the [Creative Studio](https://github.com/brycestuck/agent-skills/blob/main/guides/creative-studio.md) toolkit we use and recommend to clients. Loudness checks use the `ebur128` filter in [FFmpeg](https://ffmpeg.org/), based on the EBU R 128 standard. To make it yours, list your licensed music and effects sources and the loudness target your channels ask for. MIT licensed.
