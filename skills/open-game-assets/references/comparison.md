# Does reuse actually help?

Choose the smallest comparison that resolves the question. During planning give the design and unresolved evidence only. A full matrix is useful when several changes were credited for one improvement.

## Isolate the cause

| Version | What changes | Compare with |
| --- | --- | --- |
| Legacy | Historical build for a comparable situation | Context only if camera, geography or runtime differ |
| A0 | Untouched, identified baseline for the current project | Final value and regressions. Say “unavailable” for a new concept without a build |
| A | Make the input locally with the usual workflow | A0 if present |
| A′ | Feed the same local input through a repeatable offline recipe, e.g. Blender CLI | A for process cost. Merge A and A′ if identical |
| B | Substitute only the chosen external input into A′ | A′ for the asset's contribution |
| C | Invoke the same passing B recipe through a separately authorized MCP tool | B for effort, repeatability and risk |

For one rock surface keep shape, material channels, wetness, shader, texture resolution and lighting fixed. A new mask path belongs in both A′ and B. An alternative mesh, new camera or renderer warrants a separate trial. Keep the seed, shot, direction, viewport, quality and device matched. Give identical B/C renders one visual vote. Compare output hashes where deterministic or define the acceptable differences before testing.

## Evaluate quality and cost separately

- Inspect plain material, silhouette, contact, edges, occlusion and repetition before close-up detail. Compare the reference, stills and actual motion separately. Evaluate at representative and closest allowed distances, both directions and the worst angle. Cross seams and zoom through LOD boundaries. A visible hole, pop, loss of orientation or broken contact can veto a pretty frame.
- For a blind comparison, hide labels, swap order, include identical A/A controls, and count wins, losses, ties, both weak and unsure by reviewer. Hold positions and directions back before tuning. Add fresh angles after locking the version. Do not count adjacent frames or repeat votes as extra people.
- Measure transferred bytes including unused embedded LODs, decoded memory, peak during upload, frame times and recovery. Isolate capture from timing. Separate estimates and device evidence. Preserve first attempts and failures.
- Time the path to an accepted result. Include research, rejects, license checks, preparation, conversion, integration, QA, fixes and ongoing maintenance. Separate active labor, waiting, machine consumption and cash. Compare the first use with a real repeat. If the work fails quality or rights, do not count it as a saving.

**Break-even.** Use equal units and comparable accepted items. Let S be extra setup time actually spent and Δ be baseline time per item minus adapted time per item including upkeep. Charge setup once. If only a budget is known, show the condition on S and label any estimate. For zero or negative Δ there is no recurring time advantage. Report quality improvements separately.

- Net time saved at N accepted items is N × Δ − S. Positive savings require S < N × Δ.
- For positive Δ, the first count covering setup is ceil(S / Δ). The first strictly positive saving occurs at floor(S / Δ) + 1.
- Example with invented numbers, 90 minutes spent on setup and 15 saved per accepted item cost 15 extra minutes at five, break even at six, and save 15 minutes at seven. If 90 is only a budget, five items save time when actual setup is under 75 minutes. Do not use earlier 30–50% projections as measured savings.

## Comparing an orbitable scene

Start from the current verified build, not an earlier study. Hold camera path, aim and lighting constant through still and moving views. Record both viewport and drawing buffer size. Separate quality modes so a resolution change is not credited to an asset. Measure frame times over the same motion instead of relying on a single FPS reading.

Read the current build budget and identify what it excludes. Compare transfer bytes, expanded asset size and runtime memory separately. Check the weakest view and recovery from a failed load. A successful build or a shipped asset does not prove visual acceptance or time saved.

## Setting trial criteria

Use project-approved limits. Set the following criteria before running a comparison.

- Reserve unseen camera positions and directions. Record decisive votes and the denominator. Check A/A bias, side swaps and sample size before drawing conclusions.
- Track changes in delivered bytes, peak memory and p95/p99 frame time against the baseline. Repeat matched runs and test sustained mobile performance separately.
- Consider an integration only for a repeated task. Compare active work and maintenance at equivalent quality against a predeclared target.

## Keep the production path reversible

Prefer a versioned offline recipe for reproducible work. Use MCP for a defined editor or inspection bottleneck only with the required authorization. Keep it out of the shipped web runtime. Record the specific bridge and version. Check data egress, telemetry, network binding and allowed operations, isolate a disposable copy and exclude credentials and production access. Avoid general command execution on real project data. If isolation is unavailable, stay with the offline route.

The [community Blender bridge](https://github.com/ahujasid/mcp-for-blender) documents arbitrary Python execution and distinguishes anonymous usage data from opt-in content collection. Verify actual settings for the chosen release against the [MCP security guidance](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices). A demo, installed add-on or working connection does not establish an asset's rights, performance or impact.
