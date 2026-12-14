---
name: game-art-production
description: Design, produce, and integrate game characters, gameplay animations, and level art. Use for character or movement sheets, sprite atlases, skeletal rigs, playable scenes and tilesets, or when game art and motion need to match a reference in the running game.
---

# Game Art Production

## Own the art direction

Start from the user's requested experience, the game's real camera and controls, and any approved art. Identify which details the user has committed to, such as character identity, screen perspective, or a required animation set. Treat examples and stock assets as inputs to judge against that goal. Decide the remaining design, poses, timing, composition, and production method. State consequential assumptions when they affect the result. Ask for direction when a choice would materially change the project or needs authorization.

Write and run the generation prompts yourself when suitable tools are available. Use [Prompts and art direction](references/prompts-and-art-direction.md) for new artwork or motion repair. If an asset fails review, diagnose the specific pose, layer, or contact and revise it. If targeted edits keep producing the same defect, try a different method on that pose before generating the rest. Hand the user a targeted asset brief only when the request is for a brief or obtaining the asset needs their involvement.

## Choose the production method

Choose drawn frames, a 2D rig, a combination of the two, or 3D based on the poses, camera, number of variants, and target runtime. Use existing project tools and asset contracts when they can achieve the result. When choosing tools or changing an export path, read [Toolchain and integration](references/toolchain-and-integration.md). Distinguish flaws present in the source art from flaws introduced by packing, playback, animation state, camera, or physics before proposing an engine change.

For a new or uncertain pipeline, prove it with one representative character and a short playable sequence that includes its hardest interaction. Inspect the result inside the target engine, then finish the requested asset and level scope. For a focused correction, patch the affected frames, transition, or scene section and check the places that use it.

## Author for gameplay

- Keep identity and proportions consistent across views and between consecutive poses. Map each relevant action to its anticipation, contact, weight transfer, recovery, and exit. Set timing from when the action actually fires in play.
- Use a stable root, scale, and facing. For actions that touch the world, align the relevant sole, hand, or prop socket to the actual contact. Make motion states, collider clearance, and visual poses agree.
- Design the level around the path, hazards, and player decisions. Give traversable surfaces, entrances, and interactables readable edges in the real camera. Keep decorative art behind or clear of those cues.
- Export in the format the game loads. Generate any requested contact sheet from the runtime frames and label frame order, timing, and anchors that the game actually uses.

## Verify in the game

Inspect key poses beside the reference and watch transitions and loop seams at play speed, then step through suspicious frames. Verify camera, controls, and contact in the actual scene at a representative target size. When asked to play a full route, use the normal entry point and play through to the result. Use automated replay or simulations to reproduce specific states, and report those checks as such. For assets-only work, validate the exported package and preview it at the intended in-game scale.

Report the checks performed and any visible difference or unfinished requirement. Provide the playable entry point or requested assets, and show a relevant frame or recording when it documents the result.
