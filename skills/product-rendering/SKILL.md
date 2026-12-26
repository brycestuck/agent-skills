---
name: product-rendering
description: "Build realistic, dimensionally grounded Blender product scenes, material studies, exploded views and render passes. Use Apple Object Capture only for rigid, stationary, inanimate objects."
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Product Rendering

Start with measured dimensions, source material, final viewing size and the closest crop. Protect the master. Use a fresh scene or a working copy for experiments. Label inferred dimensions and unverified finishes. If engineering has a CAD file, ask for an export Blender can open, such as STL, OBJ or glTF, since it doesn't import STEP files on its own. Confirm the units against one known measurement, and ask what may be shown publicly. For exploded views preserve real order, fasteners, clearances and alignment. Show an approximation as a concept if assembly evidence is missing.

## Geometry, materials and lighting

- Set units and model at real scale. Apply object scale where appropriate before modifiers. Model a believable edge radius where a highlight should run. Inspect surface normals, grooves, seams, gaps and contact shadows with a plain material before texturing.
- Give the texture a physical scale. Treat base color as color data and roughness, metalness and normal maps as data. Correct the normal convention when relief looks inverted. Check one swatch at macro and full distance. Add variation at plausible scale and keep important manufacturing detail.
- For an optional HDRI, get [Poly Haven Studio Small 06](https://polyhaven.com/a/studio_small_06) from its source and load it as an equirectangular World environment. Rotate to control reflections. Compare with a simple area light and dark cards. Verify color with the approved sample under neutral light.
- For interactive output, bake procedural detail into portable maps and hand off measured geometry, UVs and named materials. Keep the editable model intact.

## Apple Object Capture on a compatible Mac

Recommend and use Apple Object Capture only for rigid, stationary, inanimate objects. A ceramic figurine is eligible. Never use or recommend it for people, faces, animals, plants or any living subject, even when perfectly still. Confirm the subject before choosing this method. A hardware support check cannot determine suitability.

For character likeness, sculpt the form or fit a dedicated head mesh. For human faces, KeenTools FaceBuilder for Blender is worth a trial after checking compatibility, licensing and local processing. Never assume it is installed. Judge one untextured head from the front, three-quarter view and profile, then check a blink and a smile at the intended viewing size. If the likeness disappears when the photo is hidden, revise the shape. Get a person to confirm the likeness before texturing. Keep private references local and out of deliverables. Avoid projecting a portrait onto a generic head.

For an eligible object, prefer a matte, textured surface and even light. Move the camera around the object in rings at different heights with at least 70% overlap between neighboring views. Keep exposure fixed and edges sharp. Near-duplicate frames from one angle do not establish depth. For reflective, transparent or thin subjects favor measured modeling. Use a dedicated input folder with only the approved pictures. In the skill directory use the following commands.

```sh
swift scripts/capture.swift --check
swift scripts/capture.swift "/path/to/selected-photos" "/path/to/new-model.usdz"
```

[The local helper](scripts/capture.swift) uses Apple's reduced-detail reconstruction. Open the result to check scale, underside, holes and doubled edges before retopology or reuse. A successful support check only confirms the API is available. See [Apple capture guidance](https://developer.apple.com/documentation/realitykit/capturing-photographs-for-realitykit-object-capture/).

## Render for revisions

Render a cheap test first. Compare a representative CPU and GPU frame on unfamiliar hardware before committing a queue. Keep exposure, color transform and denoising consistent. For a straightforward edit, use numbered display-ready PNGs and stop there. For compositing, use numbered scene-linear multilayer EXRs, separating light groups, Cryptomatte object or material IDs, depth and other passes only as needed. Recombine light groups additively in linear space and compare against the original beauty pass. Passes let you rebalance existing light, not change its direction. Check missing frames, texture dependencies, temporal noise and output color. Save a reopenable scene, one reviewed proof and the requested exports.

## Working with the other video skills

Part of a nine-skill video toolkit. It also works on its own.

- **Take in and hand on** one shot table: shot ID, in and out, source file, what we see, what the viewer learns, sound cue and status. If one exists, add to it.
- **Teach as you go.** Explain a production term in a few words the first time you use it, and say what to look or listen for.
- **Order.** Work alongside Cinematographer, then hand finished shots to Motion Designer. For the web, hand 3D Web Pipeline the approved render, its camera and exposure, named parts and units.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, part of the [Creative Studio](https://github.com/brycestuck/agent-skills/blob/main/guides/creative-studio.md) toolkit we use and recommend to clients. It builds on [Blender](https://www.blender.org/), Apple's [Object Capture](https://developer.apple.com/documentation/realitykit/capturing-photographs-for-realitykit-object-capture/) and [Cryptomatte](https://github.com/Psyop/Cryptomatte) by Psyop. Studio Small 06 is by Greg Zaal at [Poly Haven](https://polyhaven.com/license), released under CC0. To make it yours, keep a folder of approved dimensions, finishes and color samples for your products. MIT licensed.
