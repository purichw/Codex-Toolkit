# Toolchain and integration

## Select tools by job

| Need | Candidate and output |
| --- | --- |
| Painted poses with distinct silhouettes, turns, or strong foreshortening | Use frame-by-frame art in Krita or generate a small set of poses and clean them as needed. Export transparent image frames and pack a runtime atlas. [Krita animation](https://docs.krita.org/en/user_manual/animation.html) |
| Pixel-art sprites and cycles | Use Aseprite or LibreSprite to author at native resolution. Verify the export format and editor terms for the chosen tool. [Aseprite](https://www.aseprite.org/) · [LibreSprite](https://libresprite.github.io/) |
| Reusable 2D motion, skins, or hand and foot targets | Use a rig when silhouettes can be deformed cleanly. OpenBone is one external option. Godot projects can use Skeleton2D inside the engine. Try the exact export and runtime pair. Use replacement drawings for angles or joints that the rig cannot represent cleanly. [OpenBone](https://openbone.io/) · [Godot 2D skeletons](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html) |
| Multi-view character or articulated prop | Model, rig, and animate in Blender. Test animated glTF/GLB import in the chosen engine, or render sprites from the game's fixed cameras for a 2D runtime. [Blender glTF exporter](https://docs.blender.org/manual/en/5.1/addons/import_export/scene_gltf2.html) |
| Explorable 3D environment or orbit viewer | Use the existing scene tools and runtime. A Blender mesh export can carry authored geometry while the renderer supplies water, foliage, light and atmosphere. Check the actual boundary below. |
| Modular 2D levels, entity placement, or collision authoring | Use the existing map editor, or consider Tiled or LDtk for a new workflow. Export one level through the intended loader before drawing the whole tileset. [Tiled layers](https://docs.mapeditor.org/en/stable/manual/layers/) · [LDtk](https://ldtk.io/) |
| Existing Phaser web game | Load a sprite sheet or texture atlas and drive animation from the gameplay state. For an external rig, prove runtime compatibility or bake its motion to frames. [Phaser animations](https://docs.phaser.io/phaser/concepts/animations) |

Check current upstream docs for the exact tool and version when adding a dependency. Verify editor cost, redistribution terms for the game runtime, supported exports, and the ability to automate the actual edit or bake. When no budget is set, start with tools already available to the user or free tools that meet the brief. If several projects share a name, identify the repository before choosing. When practical, prefer a format and workflow the project can reopen and rebuild.

## Prove the asset contract

- **Frames** need stable IDs, original canvas size and trim offset (or an untrimmed shared canvas), intended timing, and the relevant pivots or contact points. Keep one scale across standing, airborne, and compressed poses. Confirm the game displays the packed atlas at the same pivot as the source preview.
- **Rigs** need an approved rest pose, deliberate pivots and skin overlap, correct near/far draw order, and animation limits for each joint as appropriate. Test the deepest bend, widest reach, and a loop seam. Inspect the deforming outline at the neck, shoulder, elbow, hip, and knee. Use constraints or replacement art where a joint visibly collapses.
- **Levels** need a shared unit scale and origin across artwork, collision, markers, and moving props. Check the first import for layer order, seam padding, real surface coverage, and player visibility at the camera bounds.

## Character playback

Match the source, exported asset and running game at the same pose, camera and on-screen size. Find the first stage where the character changes. If the exported pose looks right in isolation, reproduce the actual state transition with the game's normal input and playback speed.

- **Drawings and 2D rigs** — Step through the turn or blink. Check replacements, masks, layer swaps and the anchors of trimmed frames. Watch for flipped emblems, jumping pupils or a missing in-between.
- **3D characters** — Compare rest and the difficult combined pose. Inspect the relevant joint weights, morph targets, corrective drivers or baked animation, eye targets, hair attachments and shading normals after import. Check which controls the runtime actually evaluates. Where detail levels switch, cross the boundary both ways during the action.

Retest at the closest supported view and ordinary play distance when they differ. Judge the outline and intended action at gameplay scale even when only the close-up exposes a facial defect.

## Explorable 3D scenes

1. Identify the editable master, the exporter, the packaged input and the loader. Protect unique masters and use a separate working copy for tools that overwrite files. Check where each script writes. An isolated build directory may still share source inputs.
2. Match units, axes, origin, normals, vertex colour, UV requirements, material names and texture colour spaces to the real importer. Check that a newly introduced attribute survives export and is consumed by the runtime. If geometry and moving effects meet, share the same path or anchors so the surfaces stay aligned.
3. Inspect the mesh with a simple material, then with the final shaders, lights, environment, reflections and lens. Judge foreground depth at the actual camera distance. Check contacts such as a tree meeting rock, water clearing a ledge or a support meeting the ground.
4. Compare matched before and after views with the same camera, aim, time, lighting, viewport and drawing buffer. For a full turn, inspect the primary directions plus the transitions and least convincing reverse view. Revisit the same pose after a complete turn with time held. A seam or floating contact can disappear in a single attractive still.
5. For performance work, time the same motion on the same hardware without capture overhead. Separate frame-time distribution and visible stalls from a momentary FPS reading. Record resolution changes explicitly. A smaller buffer is a different quality setting. For a web bundle, compare transfer size, decoded memory and runtime cost separately.

## Diagnose at the layer where the defect occurs

| What you see | What to compare |
| --- | --- |
| A wrong shape while paused | Check the source pose or deformed mesh against adjacent frames and the identity reference. Fix anatomy, composite overlaps, or draw order in the artwork or rig. |
| One-frame flash, shift, or unexpected pose | Compare source playback, packed frame IDs and origins, and the runtime state trace. Check missing or duplicated frames, clip resets on repeated updates, and world/render sampling across the seam. |
| Sliding feet while running, floating hands, or a sudden snap | Overlay the active contact in world space. For an intentional slide, measure the heel gap perpendicular to the floor and allow travel along it. Compare stride phase to distance traveled, prop anchors to hand pose, and release timing to gameplay velocity. Blend a visual offset or transition only where it preserves the correct contact. |
| Scene seam, blocked route, or ambiguous obstacle | Inspect the stitched art and a collision overlay independently. Use the game camera to check readability during approach, action, and exit. |
| Good front view, flat side or changing silhouette | Move the camera with time frozen. Inspect edge-on thickness, back faces, occlusion, billboard orientation and distance-based detail switches. |
| Highlight stretches, reflection slides or water floats off a ledge | Shift the aim off centre and compare the scene with and without the reflection pass. Check projection and clipping, then the path and mesh contact with effects paused. |
| Frame counter moves but the scene is blank or frozen | Check the final displayed frame, post-processing input and context state. Confirm the intended live canvas reacts to input. Distinguish a recovery still from an interactive frame. |

Capture the corrected behavior in the game and the key pose at which it used to fail. Inspect nearby incoming and outgoing frames and test relevant speed or input changes. Expand to the shared variants that use the same changed art, rig, or runtime contract when the task covers them.
