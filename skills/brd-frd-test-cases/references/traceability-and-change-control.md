# Connect the document, Test Cases, and evidence

Start with the current files and the user's intended change. The workbook
structure below follows the TPNA method. Retain a project’s equivalent tabs and
ID conventions when the same relationships already exist.

## Workbook structure

| Tab | Columns or contents, in working order |
| --- | --- |
| **เริ่มที่นี่ / Start here** | Product, doc/workbook revision and `CHG`, links to the BRD/FRD and tabs, how to use the sheet, active case count, covered/total requirement IDs, open decisions, fixtures and result legend. |
| **Test Cases** | Case ID, title, preconditions/test data, numbered steps, expected result/evidence, feature, actor/channel, requirement IDs, acceptance IDs, decision IDs, priority, review status, reviewer note, and in-row screenshot evidence when used. |
| **Traceability** | Requirement or AC ID, type, current requirement wording, linked case IDs, case count, open case link, doc chapter/heading. Include in-scope BR, FR, NFR, TR, and AC IDs where the project tracks them. |
| **Decisions** | Decision ID, accountable owner, question, draft assumption, confirmed answer, status, related case IDs, case count, link. Add decision date/source in the approved answer or a dedicated field. |
| **Change Log** | Change ID, date, BRD/FRD version, Test Cases version, change and reason, affected requirement/AC/decision IDs, affected cases, decision or evidence link, status. |
| **Test Results** | Run ID, case ID, execution status, actual observation, device/browser/viewport, environment and build, tester, timestamp/timezone, evidence or defect link, and open case link. |
| **Screenshots (for an agreed gallery layout)** | Run ID, case ID, step, image order, timestamp, what to see, image, original evidence link if available, open case link. One image per row. |

TPNA uses the **ภาพหลักฐาน** column on the **Test Cases** row. Include the
evidence columns in the case filter range so sorting keeps images with their
cases. When moving evidence from a gallery to case rows, update the Start Here
and Test Results links. Hide an empty legacy gallery if the user wants a
single-tab layout for cases and images.

Use the first row group for title/version and navigation, then freeze the actual
header and useful ID columns. Set filters on the real data range. Keep long
actions and expected outcomes wrapped and top aligned. Scope row resizing to the
changed range and check longest cells in the rendered workbook. Use readable text
alongside color for statuses. Protect formulas, validations, hyperlinks, and
historical rows during edits. Keep case planning statuses separate from the
execution status on each result.

## Connect each reader path

```mermaid
flowchart LR
  D["Decision D"] --> R["Requirement BR / FR / NFR / TR"]
  R --> A["Acceptance criterion AC"]
  R <--> T["Test case TC"]
  A <--> T
  T <--> X["Test result RUN + TC"]
  X <--> E["Evidence RUN + TC + step + order"]
  C["Shared change CHG"] --- R
  C --- T
```

1. **BRD/FRD to workbook.** Link the cover or use section to the active cases and
   Traceability. Put relevant case or criterion links next to the feature when
   the reviewer needs to jump there. Link evidence claims to the relevant run.
2. **Case to requirement and decision.** List exact, comma-separated IDs in their
   respective columns. Add rich text links for individual IDs where the format
   supports them. Deep-link to the actual paragraph's heading, bookmark or
   table section. Copy the heading link from the authored document or retrieve
   the real anchor from its API.
3. **Traceability to cases.** Give each tracked requirement ID one row. Derive its
   active case list and count from exact matching IDs in Test Cases. Add a jump
   to a current case or to a filtered list. Keep `covered / total` visible.
   Record deliberate exceptions and their reason, and leave missing coverage
   visible. The count of linked cases measures design coverage.
4. **Decision and change back to the artifacts.** Link decision IDs to the
   approved record and its related cases. Put one shared `CHG-NNN` in both
   artifacts and record the affected IDs. Link changes to the corresponding
   document version, relevant case rows and execution evidence if it exists.
5. **Run and evidence to case.** Match on `run ID + case ID`. Give each attachment
   a step and image order. Link Test Results to the current case or stable
   historical location, and to the evidence cell or artifact when available.
   Label a link that opens evidence from several runs as case-level evidence.
   Count images for a specific run only when the evidence identifies that run.
   Test Results should lead back through the case to the approved source.

Use named anchors/ranges or resolve the target row from the stable case ID where
the format allows. A fixed row link is safe while the row is verified. Recheck
after reordering, table expansion or replacing a source file. For a native
Google Sheet, the case tab link uses its real `#gid=…` fragment and a range for
the resolved row. Verify the link at the relevant access level whenever possible
and preserve the existing sharing settings.

## Spreadsheet formulas

Here is a Google Sheets example with a header on row 4. Test Cases has ID in A,
requirement IDs in H, ACs in I, decision IDs in J and review status in L. Replace
the ranges and retirement value with the actual layout. Use individual IDs,
including within comma-separated cells. Human-readable ID ranges can appear
in notes. If IDs contain regex metacharacters, escape the lookup or use a
normalized relation table.

**Traceability D5** lists all active cases for the requirement or criterion in
A5. Anchoring the expression between delimiters prevents `FR-REG-01` from also
matching `FR-REG-010`.

~~~text
=IF($A5="","",IFNA(TEXTJOIN(", ",TRUE,FILTER('Test Cases'!$A$5:$A$1000,'Test Cases'!$A$5:$A$1000<>"",'Test Cases'!$L$5:$L$1000<>"เลิกใช้",REGEXMATCH('Test Cases'!$H$5:$H$1000&","&'Test Cases'!$I$5:$I$1000,"(^|,)[ ]*"&$A5&"[ ]*(,|$)"))),""))
~~~

**Traceability E5** counts the results. The decision list uses the same
matching approach on Test Cases J and its own decision ID.

~~~text
=IF(D5="",0,COUNTA(SPLIT(D5,", ",FALSE,TRUE)))
~~~

**Traceability F5** resolves the first case's current 1-based row. Define
`CaseTabUrl` as a named cell containing the actual case tab URL ending in
`#gid=<case-tab-id>`. MATCH starts at A1 so the matched index equals a row number.

~~~text
=IF(D5="","",IFNA(HYPERLINK(CaseTabUrl&"&range=A"&MATCH(INDEX(SPLIT(D5,", ",FALSE,TRUE),1,1),'Test Cases'!$A$1:$A$1000,0),"เปิดเคสแรก"),"ตรวจรหัสเคส"))
~~~

**Test Results J5 for inline evidence** opens the case's image cell by case ID.
In this example the first image is in N and the source image count is in S.

~~~text
=IF(OR($A5="",$B5=""),"",IFNA(LET(caseRow,MATCH($B5,'Test Cases'!$A$1:$A$1000,0),photoCount,N(INDEX('Test Cases'!$S$1:$S$1000,caseRow)),IF(photoCount>0,HYPERLINK(CaseTabUrl&"&range=N"&caseRow,"ดูภาพของเคส ("&photoCount&")"),"")),""))
~~~

**Test Results J5 for a separate gallery** counts images for the matching run
and case, given the Run ID in A and Case ID in B on both tabs.

~~~text
=IF(OR($A5="",$B5=""),"",COUNTIFS(Screenshots!$A$5:$A$4004,$A5,Screenshots!$B$5:$B$4004,$B5))
~~~

**Start here** can show active cases, covered/total tracked requirements, and
open decisions using the same source ranges and project status values.

~~~text
=COUNTIFS('Test Cases'!$A$5:$A$1000,"<>",'Test Cases'!$L$5:$L$1000,"<>เลิกใช้")
=COUNTIFS(Traceability!$A$5:$A$1000,"<>",Traceability!$E$5:$E$1000,">0")&" จาก "&COUNTIF(Traceability!$A$5:$A$1000,"<>")
=COUNTIFS(Decisions!$A$5:$A$1000,"<>",Decisions!$F$5:$F$1000,"รอยืนยัน")
~~~

Watch real range endpoints as new rows arrive. Extend formulas, filters and
validation together. For Excel or larger packs, a link table with one
`(case_id, source_id, type)` per row supports exact joins, `COUNTIFS` and
version-appropriate native lookups. Generate a case count from unique active
IDs and handle no matches as an empty relation. Verify formula syntax and
recalculation in the actual application, including localized separators,
exports, and hyperlinks.

## Apply a coordinated change

1. Confirm the current version, latest change ID, source decisions and exact
   requirement/case links. Read the canonical artifacts and the affected
   validation/formula ranges before editing.
2. Record a change ID using the project's sequence. Identify the business
   outcome, requirement, AC and decision entries that change, and the expected
   effect on roles, data, old versions, and cases.
3. Apply the BRD/FRD change with the correct named heading and version banner.
   Preserve the author’s unrelated content and links. Keep old requirement IDs
   where the underlying contract remains. Preserve superseded IDs and their
   replacements in history.
4. Revise the corresponding case prerequisites, steps, expected evidence and
   links. Retire replaced cases while keeping their result history. Add a new
   case when there is a genuinely new condition or acceptance question.
5. Update both covers, the decision entries, Traceability wording and row
   formulas, and both change records. Note supporting runtime/artifact versions
   separately from document versions. For cross-artifact edits, read back and
   reconcile both sides of the change before saying it is complete.
6. Determine which tests need a fresh run now from the changed scope and
   authorization. Append a distinct result and retain earlier evidence.
   A change to expected behavior requires retesting that behavior. A correction
   to a result label or interpretation should retain the supporting evidence.

Update native documents and spreadsheets in place when requested and authorized.
Prefer targeted patches to rebuilding the file. Preserve paragraph/table styles,
named anchors, rich-text links, dropdown choices and formulas. When switching
between connector data and the app, compare the edited cells, visible neighbors,
and link targets. Avoid moving or regenerating live tabs to fix a few rows.

## Check the relationships

- Each in-scope requirement and AC has a linked active case or an explicit
  unresolved coverage record. Each active case's required links resolve to valid
  current IDs.
- IDs are unique within their families. Case links include the right kind of
  requirement, AC and decision. Links survive a moved case row and a renamed
  heading or tab as supported by the artifact.
- Test Results point to defined cases and a stated environment and revision.
  A screenshot maps to the correct run, case and step. Totals match the actual
  rows after excluding retired cases or duplicate attempts as appropriate.
- For affected rows verify dropdown semantics, formulas and preserved neighbor
  content. Reopen the workbook at normal zoom and follow representative links in
  both directions.
