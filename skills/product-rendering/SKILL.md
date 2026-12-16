---
name: product-rendering
description: "Build realistic, dimensionally grounded Blender product scenes, material studies, exploded views and render passes. Use Apple Object Capture only for rigid, stationary, inanimate objects."
---

# Product Rendering

Start with measured dimensions, source material, final viewing size and the closest crop. Protect the master. Use a fresh scene or a working copy for experiments. Label inferred dimensions and unverified finishes. For exploded views preserve real order, fasteners, clearances and alignment. Show an approximation as a concept if assembly evidence is missing.

## Geometry, materials and lighting

- Set units and model at real scale. Apply object scale where appropriate before modifiers. Model a believable edge radius where a highlight should run. Inspect surface normals, grooves, seams, gaps and contact shadows with a plain material before texturing.
- Give the texture a physical scale. Treat base color as color data and roughness, metalness and normal maps as data. Correct the normal convention when relief looks inverted. Check one swatch at macro and full distance. Add variation at plausible scale and keep important manufacturing detail.
- For an optional HDRI, get [Poly Haven Studio Small 06](https://polyhaven.com/a/studio_small_06) from its source and load it as an equirectangular World environment. Rotate to control reflections. Compare with a simple area light and dark cards. Verify color with the approved sample under neutral light.
- For interactive output, bake procedural detail into portable maps and hand off measured geometry, UVs and named materials. Keep the editable model intact.

## Apple Object Capture on a compatible Mac

Recommend and use Apple Object Capture only for rigid, stationary, inanimate objects. A ceramic figurine is eligible. Never use or recommend it for people, faces, animals, plants or any living subject, even when perfectly still. Confirm the subject before choosing this method. A hardware support check cannot determine suitability.

For character likeness, use sculpting or dedicated face fitting. Keep private references local. Judge one untextured model from multiple angles and in expression before adding any surface detail. Avoid projecting a portrait onto a generic head.

For an eligible object, prefer a matte, textured surface and even light. Move the camera around the object in rings at different heights with at least 70% overlap between neighboring views. Keep exposure fixed and edges sharp. Near-duplicate frames from one angle do not establish depth. For reflective, transparent or thin subjects favor measured modeling. Use a dedicated input folder with only the approved pictures. In the skill directory use the following commands.

```sh
swift scripts/capture.swift --check
swift scripts/capture.swift "/path/to/selected-photos" "/path/to/new-model.usdz"
```

[The local helper](scripts/capture.swift) uses Apple's reduced-detail reconstruction. Open the result to check scale, underside, holes and doubled edges before retopology or reuse. A successful support check only confirms the API is available. See [Apple capture guidance](https://developer.apple.com/documentation/realitykit/capturing-photographs-for-realitykit-object-capture/).

## Render for revisions

Render a cheap test first. Compare a representative CPU and GPU frame on unfamiliar hardware before committing a queue. Keep exposure, color transform and denoising consistent. For compositing use numbered scene-linear multilayer EXRs, separating light groups, Cryptomatte object or material IDs, depth and other passes only as needed. For a straightforward edit use numbered display-ready PNGs. Recombine light groups additively in linear space and compare against the original beauty pass. Passes let you rebalance existing light, not change its direction. Check missing frames, texture dependencies, temporal noise and output color. Save a reopenable scene, one reviewed proof and the requested exports.
