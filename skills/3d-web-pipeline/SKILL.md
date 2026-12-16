---
name: 3d-web-pipeline
description: "Convert Blender models to optimized glTF or GLB for Three.js, diagnose material and lighting differences, and test mobile performance and fallback behavior."
---

# 3D Web Pipeline

Start from a protected Blender master or original GLB. Identify what the visitor needs to inspect, the closest zoom, target devices and any selection, assembly or animation behavior. For a single view, lead with an optimized still and consider loading interactive geometry only when requested.

## Preserve the useful structure

- Make a clean export copy. Check units, scale, pivot points, object names, transforms, winding, UV seams, tangents and animation clips. Preserve separate meshes and stable names used by picking or variant logic. Export only approved visible objects and resources.
- Prefer glTF-compatible Principled materials. Bake procedural textures and scale-sensitive detail where needed. Use sRGB base color and emissive maps, data-space roughness, metalness and normals. Verify the exported glTF in a fresh loader. Rebuild World and area lights in the viewer. Compare equivalent HDRI, rotation, camera, exposure, tone mapping and output color before blaming the mesh.
- Use a baseline screenshot and record file size, triangles, draw calls, decoded texture memory and load time where available. Choose the bottleneck first. A 4K RGBA texture can occupy about 64 MiB before mipmaps even if its compressed file is tiny.

## Test one change at a time

For an existing self-contained GLB, choose a fresh destination. From the project directory run the example below.

```sh
GLTF="./node_modules/.bin/gltf-transform"  # requires @gltf-transform/cli in this project
"$GLTF" inspect source.glb
"$GLTF" optimize source.glb web.glb --compress meshopt --no-simplify --no-join --no-flatten
"$GLTF" validate web.glb
"$GLTF" inspect web.glb
```

The example reduces risk to structure but still requires a behavior check. For precision parts, test compression alone and measure deviation. Try smaller maps before mesh simplification if textures dominate. Match the [Three.js loader](https://threejs.org/docs/pages/GLTFLoader.html) and decoder to the extension. With Meshopt, import GLTFLoader and MeshoptDecoder from the same Three.js release and call `new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)`. A validator may skip compressed data.

## Review the actual viewer

Check full frame, closest detail, labels, shadows, roughness, transparency and seams side by side. Run animations and verify each interaction still selects the correct part. Test constrained network and small-screen layouts, page scrolling, keyboard, reduced motion, context loss and a missing asset. Provide an accessible poster and useful fallback. Measure with a cold load and steady interaction. Retain the smallest version that passes, explain any visible tradeoff and distinguish simulated viewport from physical device.
