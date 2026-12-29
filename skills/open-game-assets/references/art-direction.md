# Preserve identity while reusing material

Use these as worked examples. Follow the current project's handoff and inspect the running camera. Keep shipped inputs, untested candidates and historical studies separate.

## Example: floating island

**Camera test**: orbit an island at different heights and zoom levels. Use the opening reference to guide composition, then design the unseen sides and underside. Keep the defining landmarks, silhouette, water path and lighting original. A material sample can supply grain without dictating the landscape.

**Cheapest discriminating trial** — choose one secondary face beside the waterfall that can be seen at the closest allowed zoom. If the silhouette collapses with plain shading, fix the planes, undercuts, light or contact. If it reads well but looks uniformly plastic, try a single band of scanned roughness. Preserve the authored mineral tint, geometry, splash mask and light. Compare at the opening distance before committing a map. Skip detail that disappears in every supported view.

**Orbit checks**: inspect the opening, back, underside and edge-on views. Cross the wraparound in both directions and drag immediately after zooming to the closest point. Keep lighting in world space. Check foreground contact, reflections and mist against different backgrounds. Return to the opening with time frozen, then run time with the camera fixed to distinguish parallax from animation. Inspect the weakest view and portrait framing separately.

**Material and export checks**: trace each shipped texture to the shader that reads it. A height map and linear luminance can occupy different channels in one texture. Preserve the packing, credits and original inputs. Verify that the exporter provides the attributes the shader needs, such as UVs or vertex colours. A separate build output directory may not isolate the editable master or expanded mesh. Work on an authorized copy, verify all output paths and compare the result in the actual renderer.

## Candidates from the earlier review

Item pages and [Poly Haven asset terms](https://polyhaven.com/license) checked 2026-12-28. Listings show CC0. Recheck the chosen files and any dependencies. Counts describe the listed source, not shipped geometry or measured performance.

| Candidate | Useful part | Protect against |
| --- | --- | --- |
| [Seaside Rock](https://polyhaven.com/a/seaside_rock) · Dimitrios Savva · 2 m across | Roughness variation on secondary stone | Coastal color and scanned wetness overriding the waterfall |
| [Rock Face](https://polyhaven.com/a/rock_face) · Dario Barresi, Greg Zaal · 2.4 m | Crevices or fine height detail | Wrong physical scale, visible repetition and competing strata |
| [Fern 02](https://polyhaven.com/a/fern_02) · Rico Cilliers, Rob Tuytel · 6K triangles listed | Study leaf grouping or adapt partial fronds | Repeated clumps, flat edge-on leaves and root gaps |
| [Coastal Cliff 01](https://polyhaven.com/a/coastal_cliff_01) and [02](https://polyhaven.com/a/coastal_cliff_02) | Study cut planes or bake a selected secondary patch if geometry is needed | Importing an entire coastline, its sky-facing grass, unseen backs or dense mesh |
| [Coast Rocks 01](https://polyhaven.com/a/coast_rocks_01) and [02](https://polyhaven.com/a/coast_rocks_02) | Secondary boulders or local erosion detail | Borrowing the original tide line, path or ground as island geography |

**Importer checks**: confirm the active pipeline supports the required material channels before committing to a model. Keep anchors, movement and collision independent of vertex order. Include identical controls in blind reviews and report uncertainty.

## Example: illustrated town

Derive the camera projection, proportions, edge radius relative to size, palette, shadow softness, ground contact and detail density from the approved art. One candidate tree beside an approved tree reveals more than a folder of matching downloads. Change crown masses, trunk proportions, materials and shadows as a family. Verify a group, then the boundary between districts before scaling. Preserve the distinctive architecture and sightlines.

If a fixed-camera 2D game remains the target, a reusable 3D master can yield consistent background tiles or sprites. Match crop, pivot, pixels per unit, shadow plane, overlap and occlusion at gameplay scale. Avoid assuming a runtime migration. For a truly orbitable scene, check depth and back views in geometry.

## Adaptation checks when authorized

- Keep a clean source, provenance and versioned recipe. Prefer the least invasive useful edit, from borrowing one mask to retopology and high-to-low baking. Keep untrusted embedded scripts disabled. Remove captured lighting where the world supplies it.
- Check units, axis, origin, normals, UV seams, tangent orientation, material channels and alpha at leaf edges. Treat base color and numerical data maps according to the target [color pipeline](https://threejs.org/manual/pages/color-management.html). Avoid packing new data into an occupied channel.
- For [glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), use the [Khronos validator](https://github.com/KhronosGroup/glTF-Validator) locally where available. Check external buffers and textures, IDs, anchor agreement, bounds, required extensions and the actual loader separately. Format validity alone cannot certify scene fit.
- Simplify according to projected size while preserving holes and silhouette. Test zoom both ways. Place repeats with stable seeds and slope, exposure, moisture, wind and exclusion zones. Keep art-directed exceptions. Verify the exported result can be reproduced and rolled back independently.
