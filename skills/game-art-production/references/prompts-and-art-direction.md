# Prompts and art direction

## Brief the character before a batch

Choose a reliable identity reference and label its role when attaching it. Use separate references for a pose, camera, rendering style, or scene composition when they supply better evidence. When references disagree, state which one controls each detail. Reuse the accepted identity reference through the series. For a new character, establish a readable silhouette, face and outfit, and the views the game actually needs.

Give the prompt the gameplay camera, facing, character size and silhouette, color and line treatment, and stable proportions. Describe anatomy as connected chains from collar and shoulder to hand, and from hip to foot. Keep the near and far limbs identifiable as they occlude each other. Guide foreshortening by the camera angle and measured character proportions. A tilted or compressed pose still uses the same underlying body lengths.

## Character turnaround

Use an existing approved sheet when available. For a new multi-view character, adapt this brief to the actual camera set. A fixed side-view sprite may need only the playable facings. For a directional atlas, include the diagonals the game displays.

> Show one character from the approved design in four full-length views on one baseline, front, front three-quarter, true profile and back. Turn the same neutral pose as a unit. Keep head size, limb lengths, costume layers, hair volume, colors and equipment attachment points consistent. Separate the hands from the torso, include the feet, and use even light on a simple background. Show an additional opposite view for asymmetric equipment.

Compare crown, eyes, chin, shoulders, hips, knees and soles on common guides. Use close-ups for head turns, expression changes or hidden fastenings. For a roster, line up characters and key props at one world scale. Keep generated or inferred details provisional. If the views disagree, resolve the construction against the controlling artwork before rigging. For 3D, reproduce the views from one actual model at blockout and after relevant design changes. Check the game lens separately. See [Blender Studio's model sheet workflow](https://studio.blender.org/blog/automatic-model-sheets/).

## Preserve character identity

1. Identify the features players use to tell characters apart. In a small sprite this might be the outline, stance and color breaks. In a dialogue close-up it might be cheek volume, eyelid curve and a lopsided smile. Match the approved art at each required scale. Mark the character's own left and right before mirroring a pose.
2. Build from one accepted design. For a drawn turn, carry the centerline, eye line, jaw and hair masses through the intermediate drawings. For 3D, match the camera's distance and field of view before comparing the untextured head with the drawing. Check the profile and a three-quarter view where relevant. A shared mesh or rig can save work if the distinct forms and ages survive.
3. Compare rest, the hardest expression or action, and the transition in between. Check the lids against the eyes, cheek lift against the mouth and the jaw against the neck where visible. Sculpt a corrective shape for a failing combination or draw a replacement pose where a 2D rig loses volume. Test a different reachable pose after the fix. Keep asymmetric details on the correct side after a turn or a flip.
4. For a fixed camera, a pose-specific drawing, silhouette adjustment or edited shading normal can preserve the intended design. Check the next pose and every affected camera mode, including replays or previews where available. A fix tied to one view can break a free camera.

For unfamiliar styles, compare an artist's [2D to 3D breakdown](https://80.lv/articles/stylized-character-from-2d-to-3d), [peer critique of facial planes](https://polycount.com/discussion/235208/30-day-stylized-female-face-challenge-looking-for-feedback) or the [GDC presentation on art-directed shading and poses](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf). Use the example closest to the actual defect to design a test. Distinguish personal studies and forum advice from documented production techniques.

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
