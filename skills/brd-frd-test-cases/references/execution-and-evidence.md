# Run cases and record the evidence

## Prepare a run

Use the approved scope and environment. Set a unique run ID and record the
effective BRD/FRD and case revisions, actual build SHA or deployment ID, target
URL, test account roles, data/fixture version, devices/engines and clock or
timezone. Distinguish the URL that served the build from a source branch or
planned release.

For isolated tests, verify the fixture and the boundary before a write or fault
injection. Test each role using an authorized account. Capture observations in
its actual browser, service, data store or operator workflow. Keep production
checks within the project's approved smoke scope. Treat a seeded demo,
intercepted response, isolated provider rehearsal, and live deployment as
distinct evidence sources.

## Record one result per run and case

| Status | Evidence needed |
| --- | --- |
| **Pass / ผ่าน** | Every required assertion for the stated case and run scope is verified. |
| **Fail / ไม่ผ่าน** | An observed result contradicts an expected assertion. Keep the actual result and defect reference. |
| **Partial / ผ่านบางส่วน** | Some required assertions are verified and the remaining required checks are identified. An observed mismatch is recorded as a failure. |
| **Blocked / ติดเงื่อนไข** | A prerequisite prevented the required check. Identify the dependency, and retain any prior result separately. |
| **Not run / ยังไม่รัน** | Execution has not started. |
| **Skipped / ข้าม** | The check was deliberately left out of the run plan. Record why and any approval required by the project. |

Follow the existing workbook's allowed values. In TPNA the native validation
uses «ติดเงื่อนไข» for cases with unresolved coverage. When a case was checked
in part, put «ผ่านบางส่วน» and the exact checked and pending conditions in
Actual. If the workbook supports both statuses, use the separate values.
Case-review labels such as «ร่าง», «ยืนยันแล้ว», and «เลิกใช้» remain authoring
metadata.

For results, capture identifier, actual, comparison with expected, scope,
status, timestamp, tester and supporting evidence. Use a separate attempt/run
ID for retests. When testing a matrix, store each browser, size, role or state
as a detail row and aggregate required checks into the parent result. Retain
the failing observation and its fix verification. Avoid repeating the expected
sentence in the actual column. Show what was measured and where. For a percentile target,
state the calculation method and sample size, keep the failed responses in the
record, and report the result for each required operation.

### Evidence by assertion

| Assertion | Collect |
| --- | --- |
| Visual or responsive | Actual route/state, real browser and version, OS/profile, CSS width/height, relevant screenshot and measured geometry when needed. Label engine-only runs, emulated viewports and physical devices accurately. |
| Interaction or accessibility | Action sequence, focus and keyboard behavior, control/dialog state, and any relevant requests. Use a screenshot to show the visible state alongside the observation. |
| API, permissions and data | Scoped request/response status, authorized view, sanitized correlation ID, before/after record counts or stored IDs, and environment. Keep raw personal data and authentication material out of evidence files. |
| Concurrency and performance | Participant count, start/stop boundaries, sample size, distribution metric by operation, successful/failed requests, and durable results or duplicate checks. State the network/device profile where it affects the metric. |
| Durability and failover | Record the writer, archive, fault boundary, sequence or digest, and destination used for recovery. Compare confirmed records and duplicate counts. Time resumed writes, restore, and UI update using their own start/end points. |
| Release | Intended source, CI result, build ID, actual alias or served revision, exact smoke scope, and environment. Verify the public endpoint after promotion when release is requested. |

### Screenshots and attached evidence

- Capture the exact state that proves the relevant step. Include enough context
  to identify the route, role, state, and visible issue. Preserve full-context
  images for narrow-screen and viewport findings. Use a detail crop in addition
  when needed.
- Name or index images by run, case, step, and order. Write a short caption
  explaining what to inspect. Capture comparable before/after states for a fixed
  defect. Redact private values, tokens, and personally identifying content.
- Attach images in the workbook the user will open. For same-row delivery,
  match by stable case ID and insert the images into cells on that row. In
  TPNA use **ภาพหลักฐาน** on **Test Cases**. If a case has several images, use
  adjacent cells or a readable group in that row. Record each image's step,
  order, run or source, build, browser, and viewport where applicable. Use an
  authorized original link when that is the agreed evidence format. Preserve
  sharing permissions.
- Reopen the saved workbook and inspect representative rendered images. For a
  bulk attachment, reconcile both the image content and its cell address
  against the case mapping after saving. Check for empty cells, missing groups,
  and images on the wrong row. A fresh export of the edited workbook can help
  audit placement. For a live Google Sheets delivery, verify the live sheet
  itself. For Excel delivery, open the delivered .xlsx after export.
- Keep source observations, artifacts and exports together under the
  authorized evidence location. Preserve access boundaries and use focused
  evidence rather than automatic screenshots for every API assertion.
- Report how many source images were attached, how many cases they cover, and
  which cases or groups lack source evidence. If several images share a cell,
  count source images and occupied cells separately during verification.

## Reconcile and report

For a full run, account for every active case exactly once in the chosen rollup.
Keep each rerun in history and choose the relevant attempt for the requested
revision and environment. Sum the reported categories back to the active
count. Review earlier evidence separately when its revision differs and record
the reason if code equivalence supports carrying it forward. A retest queue
should identify new passes, newly checked partial items, and rows reviewed using
prior evidence.

Report the relevant versions, actual run counts, uncovered assertions, and
links to requirements, cases and proof. A browser smoke, a UAT release, a
disaster recovery rehearsal and sign-off each have their own scope. Retain the
target and conditions in any statement of readiness.
