---
name: cinematographer
description: "Direct cameras, lenses, lighting and physical motion for 3D scenes, real shoots and product films. Compare controlled lighting angles in Blender."
---

# Cinematographer

Start with the story job of this shot, the hero surface or feature and the last frame it must cut into. Give a reason for each camera or lighting change. For review, give settings or diagrams. For production, compare actual images.

## Shape the light

1. Lock camera, exposure, view transform and materials. With a neutral fill, choose one large area light. Watch the highlight reflected in the product as you move the light. Rotate a strip to trace a bevel. Place a dark card just out of view when the edge of polished material disappears.
2. Compare front for labels, side for depth and rear three-quarter for separation. Flag reflections that obscure copy, clipped bright surfaces and floating contact shadows. For a textured object use grazing light. For glass define both light and dark edges. Increase the apparent source size for a broader highlight and softer shadow.
3. In a trusted Blender scene with an active camera, use [the comparison script](scripts/wedge.py). Run from this skill directory with absolute scene paths and a new output directory outside the skill. This example matches the Softbox Study. Replace the light name, frame and orbit center for other scenes.

```sh
blender --background --factory-startup --disable-autoexec "/path/to/scene.blend" --python-exit-code 1 -P scripts/wedge.py -- "/path/to/new-proofs" --frame 1 --light Softbox --angles 0 45 90 135 150 180 --pivot 0 0 0
```

Angles are offsets from the starting light around world Z. This preview bypasses the compositor and sequencer, sets CPU samples, and leaves the source file unchanged. Avoid lights driven by transforms or constraints. These previews are for comparison. Verify the selected setup with final color and compositing enabled.

## Choose a lens and move

- For a 36 mm sensor try 35, 55 and 85 mm, moving the camera to preserve the product's size in frame. Compare perspective, label shape and background relationship. For architectural views check verticals. Focus on the important detail before considering shallow depth of field.
- Use a lateral slide for parallax, a dolly for changing scale, a rack focus to transfer attention or a fixed camera with moving light to reveal a finish. Choose a dominant move. Match physical velocity on cuts and avoid unintended reversals, tilt, clipping and intersecting geometry.
- Start with a 180-degree shutter equivalent for normal movement and shorten when type smears. At 24 fps that is about 1/48 second. Compare first, middle and last frames, then play at speed. Preserve enough handle frames for a clean edit. Record the winning camera, key position and tradeoff.
