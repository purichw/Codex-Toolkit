# Prompts and art direction

## Brief the character before a batch

Choose a reliable identity reference and label its role when attaching it. Use separate references for a pose, camera, rendering style, or scene composition when they supply better evidence. When references disagree, state which one controls each detail. Reuse the accepted identity reference through the series. For a new character, establish a readable silhouette, face and outfit, and the views the game actually needs.

Give the prompt the gameplay camera, facing, character size and silhouette, color and line treatment, and stable proportions. Describe anatomy as connected chains from collar and shoulder to hand, and from hip to foot. Keep the near and far limbs identifiable as they occlude each other. Guide foreshortening by the camera angle and measured character proportions. A tilted or compressed pose still uses the same underlying body lengths.

## Prompt one action as a sequence

Write a short sequence of poses with a reason for each. Give the lead-in, where the weight or effort shifts, the actual contact, and how the next state starts. Define the intended cadence, relevant heel or palm, and near and far limb visibility. Specify full-body framing and image requirements when the output needs to pack into a sprite atlas. Generate a small, coherent batch around the difficult motion before expanding.

For a side-view runner sliding under a low sign, a working prompt could read:

> Draw four sequential full-body poses of the approved runner, facing right in the gameplay camera. Keep the face, outfit, head scale, and limb lengths consistent. Pose 1 drops the hips and extends the lead heel toward the floor. Poses 2 and 3 keep that heel skimming the floor and the rear knee folded low beneath the body. The torso reclines and the rear hand steadies the weight. Pose 4 draws the lead foot back underneath so the push into the next stride reads. Keep the settled silhouette under the supplied clearance line. Output isolated poses with transparent limb gaps and generous margins.

For rigged motion, turn the same brief into keyed joint poses, contact targets, layer order, and timing. For a cycle, check both planted steps and the last-to-first transition. For interactions, check approach, touch, hold, release, and the first recovery pose. A character can brake, tire, or resume in several ways. Use the states the game actually exposes.

## Prompt scenery from a playable layout

Provide the route or blockout as the geometry reference. Describe camera angle, horizon, scale, light, palette, depth layers, and the feature the player should see before each meaningful input. Give the generator a separate job for each layer that needs its own parallax, occlusion, or transparency. For backgrounds behind HUD or a busy route, reserve calmer contrast where the runner, hazards, or prompts need to read.

For a continuous track, use one aligned master per layer where practical, then slice deterministically with the runtime's padding rules. For modular tiles, specify edge profiles, repeating features, scale, and light continuity. Test assembled joins, including the collision or traversal layer. Keep gameplay geometry editable even when a painted master provides its appearance.

## Brief an explorable environment

Start with the real entry view, lens, orbit target, allowed height range and nearest zoom. Mark which reference controls the silhouette, lighting and material quality. Treat unseen sides as design decisions. Establish a plan view or simple shared blockout before requesting extra angles. Use the same landmarks, spacing, ground levels, light direction and water path across views.

For a floating garden, a brief for one additional study might read

> Use the supplied blockout for camera position, depth and scale. Show the garden from the far side of the broken aqueduct at low evening light. Preserve the narrow arch, its two stone supports and the stream that crosses the terrace before spilling over the outer lip. Reveal the shaded underside and root contact as the arch turns edge-on. Keep the sun fixed in world space. Design the unseen rock striations freely within that silhouette. Leave the foreground clear enough to judge the spillway.

Use a new angle to answer a specific uncertainty, such as whether the water has a source or a tower still reads behind the ridge. Check each proposed view against the same geometry before accepting it. Reserve distant plates for regions with negligible parallax. Keep foreground edges, overhangs, contact shadows and moving water convincing at the closest reachable distance.

For additional asset families, describe shared material age, density, scale range, shape variation and transitions to adjacent surfaces. Test a small cluster and its boundary in the scene before expanding the biome.

## Review generated frames before packing

Check identity, proportions, joint connections, outlines, skin and fabric color, and whether the hand or foot actually reaches its target. Inspect side by side at the intended game size and zoom in on defects. Compare adjacent poses for stray limbs, clipped hair, background residue, and changes in apparent scale. Validate cell order, dimensions, alpha, and frame count from the files. Fix art defects in the source or replace the affected pose before calibrating pivots and timing.
