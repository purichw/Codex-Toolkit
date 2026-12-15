# Loading Screen standard

Apply these defaults across projects when a full-screen startup loader is in
scope. Follow explicit user overrides. Reuse the project's shared loader and
brand assets. Keep ordinary pages, inline spinners, button feedback and
background refreshes outside the startup timing and viewport rules.

## 1. Entry and timing

- Show the branded opening on first web entry through any supported URL,
  including a deep link, and on every browser reload, even with a warm cache.
- Start loading the destination in parallel. Count **at least 3 seconds** from
  the first complete loader frame with its required fonts and artwork visible.
  Begin the successful exit at the later of these two moments — 3 seconds after
  that frame or the instant the destination is ready. Do not restart the timer
  when the app mounts. On failure, follow section 5 immediately.
- For internal navigation, use an appropriate skeleton or local loading state
  only while needed. Skip the opening and its minimum, including on in-page
  menu, language and anchor changes.

## 2. First paint, readiness and progress

- Deliver loader markup, critical styles and early requests for its fonts and
  artwork in the initial HTML. Show it independently of React, app JavaScript
  and CMS responses. Keep a single stable frame through application startup.
  Prevent flashes of blank, unstyled, stale or placeholder content.
- Define readiness per destination. Check required JavaScript and interactions,
  initial data or CMS hydration, applied CSS, required fonts, critical first-view
  images and backgrounds, and a stable styled layout. Exclude unrelated requests
  and below-fold media. A mounted shell or skeleton alone cannot signal ready.

### Simulated progress (Fake Progress)

Use the CoverMate curve by default for the startup loader, including when the
total work is unknown. Show a percentage and a matching visual indicator in
the project's style. Describe the operation as preparing the page. Never claim
the percentage measures bytes downloaded or use it for actual file transfers.

- **0–90%.** Start at 0% when the complete loader appears. Advance linearly
  over the first 3 seconds, even if the destination is ready earlier.
- **90–99%.** If still waiting, slow down smoothly toward 99%. Use elapsed
  time from the same start throughout. Keep the value monotonic within an
  attempt and cap it at 99% while pending.
- **100%.** Only when the minimum has elapsed and the destination is ready,
  stop progress updates, set 100%, let it paint, then reveal the page.
  Never wait for the curve to reach 99%. A timer alone cannot signal Ready.
- **Failure.** Freeze below 100% and show retry immediately. Ignore late
  success callbacks from a failed attempt. Start a fresh attempt at 0% on retry.

For elapsed milliseconds `ms` since the first complete frame, use this pending
value for the indicator and round down for both the visible and accessible
percentage. The 7-second constant controls deceleration only.

```js
const pending = ms < 3000 ? ms / 3000 * 90 : 90 + 9 * (1 - Math.exp(-(ms - 3000) / 7000))
```

## 3. One visible viewport

- Fit the complete composition on desktop, tablet and phone in portrait and
  landscape, including narrow phones and short landscape. Account for dynamic
  viewport height and safe areas. Keep status, progress, pause controls when
  present, slow messages and retry visible without scrolling, overlap or clipping.
- Recompose groups, tighten spacing and reduce decorative artwork before
  reducing readable type. Never mask overflow with `overflow: hidden` or scale
  down the entire screen. Preserve accessible text enlargement and allow reflow
  or scrolling if enlargement requires it. Restore normal page scroll on exit.

## 4. Identity, language and motion

- Match the destination's brand and theme from the first frame. Preserve sharp,
  correctly proportioned logos and artwork. Use the active language for status
  and recovery in every supported locale. Prevent visible font swaps and layout
  jumps during the transition to the ready page.
- Use smooth, purposeful motion. With reduced motion, keep the artwork and
  track still while the percentage updates under the same readiness rules.
  Give the progress bar a localized accessible name and current value. Reserve
  the polite live region for status changes so it does not announce every tick.
  Hide decorative art from screen readers.

## 5. Slow loading, failure and retry

- Show a clear localized update when loading runs long. Set a bounded wait
  for stalled dependencies and offer a reachable retry. Avoid endless spinners.
- On confirmed critical failure, show recovery immediately, even during the
  3-second minimum. Keep incomplete content covered and progress below 100%.
  Make retry work by touch and keyboard, restore focus appropriately and
  restart the failed work for the intended destination. Keep recovery usable
  even if the main application script fails.

## 6. Verification

For a new implementation, exercise these cases in the running product. For a
targeted change, select the affected cases. Record timings for behavior claims
and inspect actual renders for visual claims.

| Case | Observable result |
| --- | --- |
| Direct entry, deep link and reload on fast or cached loads | Branded first paint. Even if ready at 0.5 s, expect about 45% at 1.5 s and 100% no earlier than 3 s. Check that 100% paints before exit. |
| Simulated progress while pending | Hold readiness past 10 s. Expect about 90% at 3 s and 95% at 10 s, with no regression or premature 100%. Release readiness and verify completion without waiting for 99%. |
| Slow network or delayed critical resources | Hold app JavaScript to inspect initial HTML. Delay required data, CSS, fonts or images past 3 s. No premature 100%, reveal, font swap or jump. If ready at 5 s, exit then without another minimum. |
| Internal navigation | No opening replay or artificial wait. Any skeleton clears on readiness. |
| Critical failure and stalled request | Distinguish a slow request from failure. On failure the percentage freezes below 100% even if a late success arrives. Restore the resource, retry from 0% and verify completion, focus and scrolling. |
| Responsive and accessible states | Inspect desktop, tablet and mobile in both orientations, including narrow and short views with long localized text, slow and error controls. Check fit, logo quality, transition, reduced motion and enlarged text access. |
