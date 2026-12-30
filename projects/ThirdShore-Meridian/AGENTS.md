# Third Shore · The Meridian

> Public archive. Paths refer to the Meridian project root, not Codex Toolkit.
> Check the current handoff for scope and the private release plan for deployment targets.

Start with the latest owner request and the Thai handoff (`HANDOFF.md`). Use README (`README.md`) for controls, code ownership and local commands. The current commission stops at **Step 5**, the western dome and waterfall. The first deployment is recorded separately from the owner's visual verdict. Wait for the owner's instruction to start Step 6.

## Identify the working tree

- The active Mac checkout is `~/Projects/ThirdShore-Meridian`. A fresh clone may have another name. Check the root, `git status --short --branch`, remote, branch, recent commit, island inputs (`source/heron.json`) and viewer (`web/main.js`) before editing. The older `ThirdShore` directory can point to the same remote and contain pending work.
- For a new chat, use `$elsewego-new-chat` with `thirdshore` or `meridian` when installed. A missing active checkout is a reason to locate it. Never fall back to the coast, Refinement, its separate web release, the Blender proof or Reborn. Treat those as read-only R&D unless the owner names a different scope.
- Plan substantive changes in Thai under `planning/` before implementation. Share intent, exclusions, affected files, sequence, comparison views, failure diagnosis, recovery and stop rule. Keep planned work and results distinct. A focused correction needs only a proportionate plan. Preserve unrelated edits and check the final diff and status.

## Protect the island

- Maintain one continuous 3D scene with world-space lighting, geometry, water and reflections. Preserve zoom towards the selected point followed immediately by orbit around the island. Keep the 270° west entry and 0° Home view distinct. No substitution of a reference painting or flat model for the running scene.
- Preserve `source/shore.blend` even though Git ignores it. Art procedures (`source/ART.md`) describe a separate authoring copy, the Node dependency and the files Blender and Python can overwrite. `MERIDIAN_RUN` isolates only build output. Review new exports before updating packed inputs, digests and related tests together.
- For environment production or motion repair use `$game-art-production` when installed. Apply its explorable environment guidance to one landmark and its surroundings. Compare the shared geometry, exported mesh and live material at the intended zoom. For example, isolate the waterfall lip and its rock shelf before extending a fix around the island. Keep the scene-only scope.
- For external visual assets use `$open-game-assets` where available. Record the specific file, permitted delivery, credit, transformation and renderer use. Keep authored landmarks and silhouettes. Check near and distant views, movement and actual cost before adopting a new input.
- Keep research files, local receipts, QA captures, development switches and authoring sources outside the public build. Missing local builds and expanded assets are expected after cleanup. Keep unique masters, references and pending work. Check paths and get approval for destructive or broad actions under the owner's rules. Prior cleanup and release approvals have ended.

## Match the reference in Blender Cycles before moving art to Three.js

**For new or revised island art, reach the reference quality in Cycles before baking for delivery or integrating the change into the web viewer.** Keep the current viewer as the baseline. Documentation, controls and other work that leaves the art unchanged can use the existing evidence.

1. **Match the shot.** Use the reference inventory (`HANDOFF.md`) and camera presets (`web/interface.js`). Start Step 5 with `target-west.png` at 270° and check `target-front.png` at 0° for continuity. Include a close view of the waterfall lip and an adjacent angle that exposes the rock shelf. Label inferred views. Use one connected scene throughout.
2. **Prove the art in Cycles.** Work on a separate Blender copy. Use Blender Desktop for inspection, Python for repeatable edits and an available, authorized Blender MCP connection where useful. Render the actual geometry with the intended materials, lighting, atmosphere and a representative water state. Compare the reference and Cycles render side by side at display size and in detail. Check silhouette, scale, stone and foliage variation, contact shadows, reflected light, water breakup and cloud depth. If the image falls short of the reference, stop the web handoff, fix the scene in Blender and render again. If either image is missing, record the gap and leave the art pending.
3. **Preserve the benchmark.** Save the matched render, source revision, camera pose and field of view, focus, resolution, lighting, scene time and colour settings outside the public build. Record the verdict and remaining differences separately from owner approval. For the existing west study use 1672 × 941 at 2.2 seconds.
4. **Transfer the detail selectively.** Test baked indirect light, ambient occlusion or high-to-low normal detail on one landmark first. The exporter (`art/build.py`) currently omits UVs, cameras and lights. For UV-based bakes, verify the required UV sets, map colour spaces and shader sampling through the exported GLB and browser before scaling up. Avoid double lighting. Keep silhouettes and parallax in geometry. Let Three.js animate water, spray, foliage and clouds, and compute view-dependent reflections.
5. **Check the real viewer.** Compare Reference → Cycles → Three.js in regular Chrome with matched framing, lighting, time and drawing resolution. Inspect the final image after tone mapping, then zoom and orbit past the landmark in both directions. If detail disappears on the web, isolate the exported mesh, materials, lighting and post-processing in that order. Once the image holds up, measure frame times, transfer size and memory. Recheck the same views after each optimization. A Cycles still alone cannot establish web quality or motion.

## Verify the changed surface

- For text and skill changes check the references, commands, routing and relevant validators. Avoid rebuilding the scene just to edit documentation.
- For a viewer change use the relevant checks (`checks/`) plus actual frames in the owner's regular Chrome profile. Never start a separate automated Chrome. Inspect the opening, the wide view, a stationary close-up and motion. Check the dome, foliage, waterfall lip and reflections at an off-centre aim. For orbit changes include both directions across 359° ↔ 1° and the view after zoom. Compare all four sides when claiming whole-island quality.
- Report visual quality, interaction, performance and technical results separately. Record actual buffer dimensions and matched runs. Keep the live FPS counter, timed comparisons, emulation, physical devices and owner acceptance separate. Document first failures and retests. Report missing historical evidence honestly.
- For loading or delivery changes check the ordinary preview and both injected failures on a separate local server. Confirm a visible first frame, fallback, retry and working input. A running frame counter alone cannot rule out a black frame.

## Release only on request

Follow the release plan (`planning/launch.th.md`). Verify the authenticated GitHub account, author and committer, private repository, Vercel account, deployment team, project, production branch and alias independently against that plan. Verify a clean release candidate with the locked dev dependencies, `npm run verify`, browser checks and `git diff --check`. Treat a push to the production branch as a deployment trigger. Avoid duplicate deployments and force pushes. Check the exact SHA, cloud build and promotion, then compare the live files with the tested inventory and inspect the real site. A rollback requires the owner's authorization.
