---
name: game-art-production
description: "Design, produce and integrate characters, gameplay animation, level art and interactive 3D environments. Use for character sheets, turnarounds, stylized faces, likeness across poses, sprite atlases, rigs, tilesets, explorable worlds, 360° orbit scenes or matching artwork and motion in the running game or 3D viewer. ใช้กับงานภาพเกม แผ่นแบบตัวละครหลายมุม ปั้นตัวละครให้ตรงต้นแบบ รักษาหน้าตาตอนขยับ และฉากสามมิติที่สำรวจได้แม้ไม่มีตัวละคร"
---

# Game Art Production

## Identify the subject

Use the requested deliverable to choose the work. A brief, plan or critique can end with an actionable diagnosis or specification. Generate or integrate assets when the request covers production. For a character, start with identity and the hardest action. For a level, start with the playable route. For an explorable environment, start with the viewer's camera path and the landmarks it reveals. Keep a scene-only commission free of invented characters, progression and other game systems.

## Own the art direction

Start from the user's requested experience, the game's real camera and controls, and any approved art. Identify which details the user has committed to, such as character identity, screen perspective, or a required animation set. Treat examples and stock assets as inputs to judge against that goal. Decide the remaining design, poses, timing, composition, and production method. State consequential assumptions when they affect the result. Ask for direction when a choice would materially change the project or needs authorization.

For commissioned artwork that benefits from generation, write and run the prompts yourself when suitable tools are available. Use [Prompts and art direction](references/prompts-and-art-direction.md) for new artwork or motion repair. If an asset fails review, diagnose the specific pose, layer, or contact and revise it. If targeted edits keep producing the same defect, try a different method on that pose before generating the rest. Hand the user a targeted asset brief only when the request is for a brief or obtaining the asset needs their involvement.

## Choose the production method

When researching techniques, search the web and local references in English first. Use the artist's or engine's terms, such as `character turnaround`, `corrective blend shapes` or `sprite atlas trimming`. Add Thai or another source language for local subjects, exact names or gaps. Summarize in Thai by default and keep useful English terms.

Choose drawn frames, a 2D rig, a combination of the two, or 3D based on the poses, camera, number of variants, and target runtime. Use existing project tools and asset contracts when they can achieve the result. When choosing tools or changing an export path, read [Toolchain and integration](references/toolchain-and-integration.md). Distinguish flaws present in the source art from flaws introduced by packing, playback, animation state, camera, or physics before proposing an engine change.

For a new or uncertain pipeline, prove one representative case in the target runtime first. Use a character performing its hardest interaction, a route crossing a tricky level join, or a camera sweep around a focal landmark with its nearest surface and moving effects. Finish the requested scope after that check. For a focused correction, patch the affected frames, transition, or scene section and check the places that use it.

## Author an explorable environment

- For an orbit or free camera, [brief a connected scene](references/prompts-and-art-direction.md#brief-an-explorable-environment). Distinguish the reference views from inferred geometry. Preserve one spatial arrangement through turns, approaches and reverse views. Put real depth where parallax, shadows, reflections or picking reveal it.
- Choose the smallest useful intervention. Check silhouette, scale, contacts and lighting before adding texture detail. Use the [environment export and diagnosis guide](references/toolchain-and-integration.md#explorable-3d-scenes) when moving assets into the renderer or isolating a visual defect.
- When a third-party model or material is involved, use `$open-game-assets` if available for sourcing and rights. Keep the visual decision here. Compare the adapted asset at the same camera position and scale as its neighbours.

## Author for gameplay

- When building a character seen from multiple angles, [check or build the turnaround](references/prompts-and-art-direction.md#character-turnaround) before detailed art, rigging or batch production. [Preserve the design across poses](references/prompts-and-art-direction.md#preserve-character-identity). When a face changes only in play, [check the exported character](references/toolchain-and-integration.md#character-playback) before resculpting or redrawing.
- Keep identity and proportions consistent across views and between consecutive poses. Map each relevant action to its anticipation, contact, weight transfer, recovery, and exit. Set timing from when the action actually fires in play.
- Use a stable root, scale, and facing. For actions that touch the world, align the relevant sole, hand, or prop socket to the actual contact. Make motion states, collider clearance, and visual poses agree.
- Design the level around the path, hazards, and player decisions. Give traversable surfaces, entrances, and interactables readable edges in the real camera. Keep decorative art behind or clear of those cues.
- Export in the format the game loads. Generate any requested contact sheet from the runtime frames and label frame order, timing, and anchors that the game actually uses.

## Verify in the running game or viewer

For character and gameplay work, inspect key poses beside the reference and watch transitions and loop seams at play speed, then step through suspicious frames. Verify camera, controls, and contact in the actual scene at a representative target size. When asked to play a full route, use the normal entry point and play through to the result. Use automated replay or simulations to reproduce specific states, and report those checks as such. For assets-only work, validate the exported package and preview it at the intended in-game scale.

For an explorable scene, compare the entry, closest useful view and weakest reachable angle. Move through their transitions in both directions. Freeze scene time while moving the camera, then hold the camera while motion runs. Check the actual final image after lighting and post-processing. For a full orbit, include the wraparound and an uninterrupted turn after zooming. Scale checks to the affected area.

Report the checks performed and any visible difference or unfinished requirement. Separate art fidelity, interaction, motion and measured rendering cost. Label concept views, offline renders, runtime frames and fallback images by their actual source. Provide the playable entry point or requested assets, and show a relevant frame or recording when it documents the result.
