# Worked example from the TPNA method

This example uses a conference reward flow and fictional fixtures. Use the IDs
and thresholds as examples of the method. Adopt the decisions confirmed for
the current project.

## 1. Capture decisions and requirements

In the Gold wheel topic, As-Is describes which result and receipt the user and
Admin can inspect on the selected build. To-Be contains the agreed policy and
criteria below. Put the API acknowledgment rules and quality targets in their
own chapters and link them from the affected actions.

| ID | Contract |
| --- | --- |
| `D-08` | The event owner confirms Admin may change per-prize rates during the event. Staff retain the internal identifier for reconciliation and the special public receipt uses the prize category. |
| `D-09` | The event owner confirms the write and recovery targets. An acknowledgment means the saved operation is durable. |
| `BR-03` | An eligible participant can see their award and booth staff can reconcile the same saved result. |
| `FR-GOLD-04` | Apply the latest committed rate and stock in the same draw transaction. A saved win is displayed on a gift segment and appears in the booth register. A recorded no-prize result appears on a star. The receipt can be reopened from the same participant account. |
| `AC-GOLD-03` | With stock available, verify a 100% gift result and a 0% special rate using eligible fixture accounts. Compare the committed result, shown segment, receipt visibility and staff record. |
| `FR-API-02` | When the archive cannot acknowledge a source-committed write, return the defined unavailable state and keep the operation pending. Retrying the same request after recovery returns the one committed result. |
| `AC-API-01` | Pause the isolated archive after a source write can commit. Observe 503 and the same external confirmed revision. Retry the original request after recovery and compare the one visible record, award or credit, and archived sequence. |
| `NFR-01` | With 20 concurrent participants, each specified write and each quiz wave has p95 ≤ 2.00 s from request to response including archive acknowledgment. Recover every confirmed operation once from the named archive. |
| `AC-NFR-01` | Check Admin identity wrapping and focus return on Firefox 320 × 568 and the remaining approved browser/viewport combinations. Visible document width equals the viewport. Every required interaction has evidence in the matrix. |
| `TR-06` | Rehearse primary failure while using writable standby and the locked archive in one isolated run. A new write is confirmed within five minutes and all confirmed operations recover without duplicates. |

Record the decision date, owner and source when confirmed. Labels such as
`NFR-01` and `TC-NFR-02` belong to different ID sequences.

## 2. Build cases with links

The examples below are compressed for reading. The real workbook uses
prerequisite, numbered steps and expected result cells and links individual IDs to
their maintained headings.

| Case | Prerequisite and actions | Inspectable outcome | Links |
| --- | --- | --- | --- |
| `TC-GOLD-12` | Dedicated UAT accounts and stocked per-day pool. 1. Commit a 100% gift rate and draw as an eligible participant. 2. Compare pointer, receipt and staff register. 3. Set the special rate to 0% and repeat with a separate eligible account. | Gift outcome is recorded and lands on gift under 100%. Under 0% the no-prize outcome lands on a star, with no phantom receipt or inventory change. The special public receipt shows its category. | `BR-03`, `FR-GOLD-04`, `AC-GOLD-03`, `D-08` |
| `TC-PROD-16` | Isolated source and archive. 1. Record confirmed position and request ID. 2. Pause archive writing and submit the eligible action. 3. Observe pending source and public response. 4. Restore archive and retry with the original request ID. | 503 while the confirmed position is unchanged. Retry exposes the one saved result and advances the archive with no duplicate. | `FR-API-02`, `AC-API-01`, `D-09` |
| `TC-NFR-02` | 20 fictional accounts, a healthy archive, eligible pools. 1. Run concurrent signup, each quiz wave, tree submission and wheel actions. 2. Measure p95 for each. 3. Reconcile the confirmations, retry as planned and restore into a separate empty database. | Every required operation meets the target and every confirmed result is present once in recovered data. Record the actual archive and build. | `NFR-01`, `D-09` |
| `TC-NFR-18` | Long synthetic participant ID, permitted Admin roles, real browsers with configured viewports. 1. Open the table at Firefox 320 × 568. 2. Open details, change tab and dismiss with Escape. 3. Repeat the relevant interactions in the approved matrix. | No full-page horizontal overflow or truncated ID and details return focus to the originating row. Record each required combination. | `AC-NFR-01` |
| `TC-DR-03` | Isolated primary, writable standby, locked object archive, and target for restore. 1. Record sealed source before the authorized fault. 2. Disconnect primary and time the first new acknowledgment on standby. 3. Verify archive positions and restore confirmed records from both sides of the fault. | Exactly one active writer, ≤5 minutes to a new confirmed write, and intact restored set. | `TR-06`, `NFR-01`, `D-09` |

The Traceability view lists both `TC-NFR-02` and `TC-DR-03` from `NFR-01`. It
shows the active case count and link to a case row. `TC-DR-03` contributes
recovery coverage for `NFR-01`. The per-operation percentile is checked in
`TC-NFR-02`. The decision view lists the related cases from `D-09`. Actual results can open the case, which links back to
the BRD/FRD heading and decision.

## 3. Record realistic result boundaries

Example run and build labels identify the fixture and revision for each row.
These rows illustrate how comparable evidence is recorded.

| Run | Case and status | Actual observation and remaining scope |
| --- | --- | --- |
| `UAT-20261129-FIXTURE-A` | `TC-GOLD-12` · Pass | The saved 100% result appeared on the gift, and the 0% result appeared on a star. Checked the receipt and register. Store images for both states. |
| `UAT-20261129-ARCHIVE-A` | `TC-PROD-16` · Pass | The configured regional archive was paused. A pending source row and HTTP 503 were observed at the previous confirmed position. After recovery, replay with the same ID exposed one result. |
| `UAT-20261129-LOAD-A` | `TC-NFR-02` · Pass | 20 concurrent participants. The slowest required write had p95 1.409 s. Confirmed results matched the empty-database restore from the regional archive. Retain the operation-level timing file. |
| `UAT-20261129-FIXTURE-A` | `TC-NFR-18` · Partial | Firefox 320 × 568 measured document width 320, and focus returned after Escape. Remaining required browser/interaction pairs await verification. Link the checked matrix row and screenshot. |
| `UAT-20261129-DR-A` | `TC-DR-03` · Blocked | A run with both the required locked archive and writable standby is unavailable. Keep results from the independent archive and standby checks with their own run IDs. |

In the `TC-NFR-18` Test Cases row, embed the screenshot in **ภาพหลักฐาน**.
Its note can identify run `UAT-20261129-FIXTURE-A`, step 2, image 1,
and «Firefox 320×568 หลังปิดรายละเอียด โฟกัสกลับแถวเดิม». The Test Results
entry for that run links to the evidence cell.

## 4. Update the pack together

A change record can read `CHG-016`, BRD/FRD `0.9.6`, Test Cases `0.9.6`, and
«เพิ่มหลักฐานรหัสยาวในทะเบียน Admin และบันทึกขอบเขตผลทดสอบคลังสำรอง». Link the
affected `AC-NFR-01` and `TC-NFR-18` and the retest row. Keep the old result.
Update the version banner and Traceability excerpt, then check the actual heading,
case link and evidence key. Record any deployment status in the handoff for the
deployment that was verified.
