---
name: sound-designer
description: "Design, time, mix and check dialogue, music, room tone and sound effects for video, motion graphics and product experiences."
---

# Sound Designer

Determine whether the message is carried by voice, the physical interaction, music or silence. Identify delivery channel, timebase, available rights and desired emotional arc. For advice, provide a timed cue sheet. For an edit, preserve original tracks and deliver the requested mix plus useful stems.

## Put cause and effect on the timeline

For each cue record time or frame, visual cause, onset, peak, tail, source, mix priority and whether to omit. Establish dialogue or the principal sound first. Lay a quiet bed of room tone underneath live edits. Design one or two unmistakable tactile moments before adding music. Choose a music edit that resolves. Leave deliberate quiet before a key event.

A desk button may have a tiny contact, a lower body impact on bottom-out, a quieter return and a brief room reflection. Vary repeated taps subtly. Link rhythm to real motion. A mechanical click often belongs on the contact frame, while an ambience can lead a picture cut. At 24 fps and 48 kHz one frame spans 2,000 samples. For fractional rates calculate each cue from its absolute timestamp to avoid drift.

## Mix and verify

1. Prefer owned recordings, approved libraries or original synthesis. Check the correct audio account, rights, consent and cost before using a hosted voice, music or effects generator. A supplied voice recording alone does not authorize cloning.
2. Keep an uncompressed working mix, commonly 48 kHz WAV for video. Clear space for speech with arrangement and level rides first. Use gentle fades on discontinuities. Check for clipped attacks and missing tails, and leave room for codec peaks.
3. Follow the platform's actual delivery spec. If absent, measure integrated loudness and true peak, state your working target if needed and avoid claiming platform compliance. For a measurement pass run `ffmpeg -hide_banner -nostdin -i "mix.wav" -af ebur128=peak=true -f null -`. For normalization, measure before applying gain and remeasure the encoded result.
4. Listen at normal and quiet levels, check mono compatibility and a phone-sized speaker where available. Compare effects-on and effects-off at matched loudness. Check speech against music, sync near both ends, stereo balance, hiss, abrupt fades and end silence. Use a local player or audio inspection tool without changing system volume. Report which listening checks actually happened. A meter cannot judge intelligibility.
