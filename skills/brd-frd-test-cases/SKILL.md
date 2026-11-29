---
name: brd-frd-test-cases
description: Create, update, or audit BRDs, FRDs, and linked Test Cases. Use for business or functional requirements, acceptance criteria, scenario suites, traceability matrices, change control, and UAT results with evidence.
---

# BRD, FRD, and Test Cases

Build a requirements and test pack that an owner can approve, a developer can
implement, and a tester can execute. A reader should be able to follow a decision
through the requirements and cases to the result and its evidence, then follow the
same path back.

## Pick the reference for the job

- Drafting or reviewing a BRD/FRD → [Requirements](references/requirements.md).
- Designing or revising tests → [Test cases](references/test-cases.md).
- Linking artifacts, structuring the workbook, or changing a published pack →
  [Traceability and change control](references/traceability-and-change-control.md).
- Running cases or reviewing, formatting, and delivering results →
  [Execution and evidence](references/execution-and-evidence.md).
- Following a complete example across all artifacts →
  [Worked example](references/worked-example.md).

Use the project's existing vocabulary, IDs, languages, templates, and canonical
files. When starting from scratch, use a linked BRD/FRD document and Test Cases
workbook as the default. The pattern works in Google Docs and Sheets, Word and
Excel, or Markdown and tabular files. Existing links are part of the deliverable.

## Google Workspace font requirement

- Use **Google Sans only** for Google Docs, Sheets, Slides, and other Google
  Workspace document deliverables. Apply the exact family `Google Sans` to all
  editable text in scope, including titles, headings, body text, tables, sheet
  cells, headers/footers, captions, and chart labels where supported. Existing
  template fonts do not override this requirement.
- Set the actual text formatting and applicable default/named styles, not just
  a written instruction. Preserve content, formulas, links, evidence, and other
  formatting. Do not alter screenshots or evidence images to change their fonts,
  or modify artifacts outside the authorized editing scope.
- After saving, read back the saved font family and inspect representative
  rendered text, including Thai and English when present. A requested font
  setting alone does not prove it was applied. If the app/tool cannot apply or
  verify Google Sans, or substitutes another font, report the concrete limitation
  and leave font compliance unverified. Ask before using any alternative; never
  silently substitute another family, including Google Sans Text.
- This requirement is specific to Google-native deliverables; it does not impose
  a new font on Word, Excel, Markdown, or unrelated project UI.

## Workflow

1. **Ground the scope.** Identify the intended readers, roles, journeys, deliverables,
   and version under review. Find the latest explicit decisions and the maintained
   documents. Check observed behavior against the relevant source, environment, and
   served revision. Treat attached examples, design references, and older specs
   according to their authority. Record conflicts and open decisions with the
   accountable person. Keep an assumptions-only session at the decision notes.
2. **Write the product contract.** For each feature, put the current status
   (`As-Is`) next to the intended status (`To-Be`). Within To-Be, write the business
   outcome and owner in the BRD, the functional behavior in the FRD, and observable
   acceptance criteria. Use stable IDs for requirements, criteria, and decisions.
   Include data, API, permissions, non-functional and transition rules where the
   feature depends on them. A change in current implementation may be a finding
   even while the approved requirement remains valid.
3. **Derive runnable cases.** State the role, environment, fixture and prior state.
   Write numbered actions and inspectable expected results. Include failures,
   recovery, and boundaries that could change the outcome. Map each case to the
   IDs it actually exercises. Give different IDs to cases whose mechanisms or
   acceptance decisions differ. Preserve existing case IDs when the purpose stays
   the same.
4. **Link and version both artifacts.** Use one change ID and consistent document
   versions for a coordinated change. Maintain a many-to-many Traceability tab and
   links in both directions. Keep case authoring, owner decisions, actual runs,
   and evidence in their maintained locations. For existing workbooks, preserve
   formulas, validations, native links, filters, and execution history.
5. **Execute when execution is in scope.** Record the exact build, environment,
   role, fixture, device/browser and observed result. Preserve the expected
   behavior in Test Cases. Record each attempt separately when retesting and attach
   screenshots or other proof to the case and step in the agreed deliverable.
   For TPNA, embed screenshots in the corresponding Test Cases row. The project’s
   authorization controls testing, data changes, external edits, sign-off, and
   release.
6. **Verify and hand off.** Check requirement coverage and every affected link.
   Read back the written content, formulas, counts and representative rendered
   rows or pages. For Google-native deliverables, verify the Google Sans
   requirement above. Verify the saved images and their case mapping in the
   workbook being delivered. Report the version, change ID, links to the
   maintained artifacts, actual coverage, and concrete open items.

## Decision rules

- Keep approved requirements, observed implementation, test execution, and
  deployment/sign-off as independent facts. A linked case establishes design
  coverage. A recorded pass applies to the scope and revision that produced it.
- Carry an open decision into the relevant requirement and cases. Make assumptions
  visible, reversible, and owned. Ask the smallest question that changes product
  behavior, acceptance, or authorization.
- Record partial evidence at the checked subcase or matrix cell. Keep the parent
  case at partial while required coverage is missing. Preserve a real failure
  and its defect until a relevant retest verifies the fix.
- Use synthetic records for cases involving people, credentials, payments, or
  awards. Check the environment and authorization for mutating or disruptive
  tests. Describe an unavailable test path with its concrete blocker.
- Finish the requested artifacts with working references. Use release records
  to state which version is actually running.
