# Rendered QA And Evidence

Scope this to current acceptance criteria and touched risks. It is not a required
whole-site audit for every visual edit. A checklist is a memory aid, not proof
that the composition is good or users prefer it.

## Capture Readiness

- Render the intended route, auth/data state and overlays. Use bounded,
  state-specific readiness: loaded fonts, decoded visible media, expected data
  and controls. Do not equate a vanished spinner with correct content.
- Record source/build identity, browser/engine, viewport, DPR/zoom, route,
  data/fixture identity, scroll and state. Match these for before/after work.
- Preserve earlier-state evidence before edits when comparison is required.
  A baseline reconstructed later must be labeled as a reproduction.
- Use `$snapshot` automatically. Include parent context and enough page coverage
  for the claim. A local crop cannot certify the whole page.
- Open the captured image. Record which image/state was actually reviewed;
  capture success, a saved path, or a checksum is not visual inspection.
- After a relevant late edit, recapture. Reuse only when all relevant sources,
  assets, content and conditions still match.

## Inspect The Composition

Check the [composition pass](composition-and-calibration.md), not only isolated
CSS values. Identify entry point, reading sequence, grouping, visual weight,
density, media crop and the actual task/action. Inspect full-page rhythm when
that is in scope. Do not invent a required number of defects.

## Required Checks, When Applicable

| Surface | Evidence needed |
| --- | --- |
| Geometry | No unintended overlap/clipping/page overflow; meaningful text survives long-content/narrow states. Local two-dimensional scroll remains usable. |
| Typography | Correct loaded font/weight/script coverage; navigation and essential text readable at normal viewing size and proportional to the page. Consistent role scale, readable measure, stable wrapping and no clipped combining marks; no tiny-type fix for crowded navigation. |
| Alignment | Check painted controls, groups and parent edges. Card icons and short headings share a centered axis. In a populated table, each heading and its row values, including secondary lines, share a center or a common leading/trailing edge. Verify alignment at the affected widths. |
| Dropdowns | One arrow inside the painted trigger with vertical centering, consistent trailing inset, and text clearance. Match hit area to field. Check affected narrow/date-picker variants and relevant engines. Exercise the longest selected value, reach the last option, and verify keyboard selection and focus return. |
| Buttons/fields | Check full label and icon inside the painted button with balanced gaps and real neighboring badges/actions at the narrowest affected width. Inspect default, hover and keyboard focus. Short-code fields suit their data and peer single-line controls share a coherent size variant. |
| Shared components | In-scope consumers actually use the planned shared owners and necessary variants. No unused shared file masking active page copies; verify representative affected states. |
| Color | Measured actual foreground/background pairs, including tint/alpha; non-color state meaning. Use the accessibility reference, not "all UI is 3:1." |
| Product fit | Direction/system preserved; meaningful authorized content/fixtures with provenance in evidence. No permanent filler lines, unrelated content, developer labels, unsupported real-service claims, dead controls or unauthorized capability removal. |
| Interaction | Exercise keyboard/focus, click/touch, transitions, return paths, open dropdowns and relevant loading/error recovery. For carousels verify swipe, active controls and pause/resume when autoplay exists, without control-driven banner growth. A screenshot alone is insufficient. |
| Loading Screen | Use the [startup and recovery checks](loading-screen.md#6-verification) for first paint, simulated progress on fast and slow loads, readiness before 100%, navigation, one-viewport fit, failure and retry. |
| Filtered collections | Use real labels and enough entries to expose wrapping and hidden choices. Select a category, delay a refresh, reach zero matches, and reset. Check reachability, result-area stability and focus. |
| File/media previews | Open representative supported formats. Inspect reference-image fit and local zoom, readable document structure and reachable downloads. Open a nested picker and press Escape, or return from an archive member to the prior item and focus, where applicable. |
| Data/Admin | Actual supported editor/save/reopen/render contracts; delayed response must not clobber dirty data. See product-redesign-contracts.md. |
| Responsive | Real long content reflows; mobile groups recompose before shrinking text. Hero copy and imagery survive resizing; sticky rails reserve space through lower sections. Check relevant widths, input models, scrolling, fixed controls and actual engines for platform claims. |
| Assets/runtime | Sharp logos and contrast on actual header/footer backgrounds; theme reaches affected loading/auth/overlays and states. Check media/font loading, fallback behavior and console/request errors. Do not hide errors by retrying until green. |
| Accessibility | Semantic names/roles, focus and keyboard, contrast, targets, text enlargement/reflow and reduced motion as scoped. |

## Defect To Repair Record

For substantive or repeated corrections, keep a compact record:
```text
Observation + image/state:
Hypothesis + discriminating check:
Owner/source change:
Matched after evidence:
Affected behavior/neighbor regression:
Result / remaining limitation:
```
Fix practical defects and re-render. A passing CSS assertion only proves the
assertion, not the desired visual effect. When required checks fail, diagnose
whether the cause is application behavior or harness/readiness. Keep failure
evidence, fix the causal problem and rerun affected checks. Do not weaken gates,
fabricate data, or extend arbitrary sleeps to manufacture a pass.

When asked to retain a lesson, add the smallest reusable check to its owning
skill reference. Name the content, width, or interaction that exposed the defect
and the observable pass condition. Keep project-specific evidence in its project.

## Verdict

- **VERIFIED:** every required acceptance check for the named scope passed;
  visual evidence is current and actually inspected, and behavior claims have
  executed behavior evidence.
- **PARTIAL:** some required states/checks/evidence are missing or not run.
- **BLOCKED:** a prerequisite prevents required verification.
- **FAIL:** any required check failed. Disclosing it does not make it acceptable.

Failure takes precedence over missing evidence. Narrow the claim honestly, not
the original acceptance criteria. Optional polish may be disclosed without
blocking; an untested requirement may not be relabeled optional after the run.

Use a concise result with scope, evidence, failures/missing checks and limitations.
Do not claim compliant accessibility, user preference, faster completion or
general quality improvement from a static render.

## Machine Evidence Gate

[../evals/evidence.py](../evals/evidence.py) validates a manifest against an
explicit required-state matrix and current source/image hashes. It rejects
missing files, stale captures, wrong conditions, unreviewed images and failed
required checks. It does not inspect pixels, choose the right test matrix, or
prove a reviewer told the truth. Human/agent visual judgment stays separate.
Small edits may record the same facts compactly without a JSON manifest.
