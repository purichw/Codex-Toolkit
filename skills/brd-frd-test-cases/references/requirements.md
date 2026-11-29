# Write the BRD and FRD

## Decide what counts as a source

| Source | What to take from it |
| --- | --- |
| The owner's latest explicit confirmation or approved decision record | Product rules, scope, acceptable tradeoffs, and approval conditions. Capture the source and date. |
| Current BRD/FRD, policies, and an agreed template | Existing requirements, owners, terminology, IDs and document structure. |
| Current app source, service contracts, deployed behavior and test evidence | What is implemented or observed. Record the exact environment and version when it matters. |
| Mockups, reference screenshots, prose, and attached examples | The parts the owner adopted and the intended states. Record any inferred data or interactions as assumptions. |
| Preliminary assumptions and open choices | A decision entry with the options or working default, accountable owner, impact, and confirmation status. |

Reconcile disagreements between scope, the implemented behavior, and the latest
decision with dates and IDs. Preserve the earlier scope in the change history
when it helps readers trace a correction. A mockup's example content is evidence
of presentation. Business values, data retention, access, and source of truth
need their own contract.

## Use stable requirement types

| Type | What to write | Example ID |
| --- | --- | --- |
| **BR** | Outcome, audience, actor responsible, policy or business constraint, value to the owner | `BR-03` |
| **FR** | Observable system behavior by feature, role, condition and state | `FR-REG-02` |
| **AC** | A verifiable circumstance and result the owner will accept | `AC-REG-02` |
| **NFR** | A quality requirement with a measurable boundary and context where useful | `NFR-01` |
| **TR** | Migration, operation, rehearsal, cutover, rollback, or transition into service | `TR-06` |
| **D** | The accountable decision, confirmed answer or working assumption, date and source | `D-08` |

Keep IDs stable in headings or near the exact paragraph they identify. Adopt the
existing naming scheme if present. A functional requirement can support several
business outcomes and criteria. Several cases can verify one criterion. Numeric
suffixes belong to their own families.

## Structure of the document

Use one combined document when the business and functional contracts are reviewed
together. When separate BRD and FRD documents already exist, keep the links and
owner responsibilities at each level.

- **Front matter.** Product and purpose, intended readers, revision/date/change
  ID, current review status, short owner summary, and links to Test Cases and
  Traceability. Define the domain terms that affect a decision.
- **Per feature.** Use the topical comparison below. Keep rules near the flow they
  govern. Shared roles, data, or integration contracts can live once and be
  referenced by ID from affected features.
- **Cross-cutting topics.** Record scope exclusions, data lifecycle and ownership,
  roles/access, service error and persistence contracts, accessibility, reliability,
  performance, and operations or transition when relevant. Use a small diagram
  where it makes actors, writes, acknowledgment, and retries easier to understand.
- **Review and delivery.** Decisions, open items, key coverage links, and change
  log. Put dated validation evidence in a release/evidence section with links to the
  exact run. Keep test acceptance, release readiness and owner sign-off readable.

### Copyable topic pattern

~~~markdown
## 06 | Result and receipt

### As-Is | Current behavior and evidence

Describe what a named role can do today. Include the observed revision or
source where it distinguishes current behavior from a fixture or old design.

### To-Be | Agreed outcome

#### BRD | Outcome, scope, and owner

**BR-03** Each eligible participant can recover the same prize receipt.
Booth staff verify the result using the register.

#### FRD | Behavior, data, and exceptions

**FR-CLAIM-02** After the server confirms an award, the participant can
reopen the receipt from their account. Retrying the same confirmed request
returns its existing receipt and does not reserve another item.

**AC-CLAIM-01** Confirm the award, interrupt the response, and retry using
the same request ID. The participant sees the original receipt, the stock
decreases once, and the staff register shows one award.

See **D-08** for the visibility rule and link to its decision record.
~~~

Match the actual numbering and headings. For a small project, combine the front
matter, a few topical sections, decisions, and changes. For a larger project,
group chapters by workflow and include an outline that helps each role find its
requirements.

## Make requirements implementable

- **BRD.** Say who uses the capability, why it is needed, the authorized roles or
  owners, the boundaries of the work, and the evidence the business will review.
  Keep justified metrics and constraints where the decision relies on them.
- **FRD.** Describe start state, actor, trigger, input validation, sequence, state
  transitions, confirmed persistence, visible output, and when permissions are
  evaluated. Include confirmation/cancel, empty and unavailable states, retry,
  refresh or cross-device return, historical data compatibility, and staff audit
  when they affect the contract.
- **Data and API.** Define identifiers and source of truth, who can see which
  fields, confirmed vs pending states, date/timezone, defaults and error recovery.
  Specify how repeated or conflicting requests behave where the action can change
  data. Keep integration error codes and the UI explanation traceable to an
  expected condition.
- **NFR and AC.** Include the scenario, actor/load, units and measurement window,
  evidence source and target. A useful performance criterion names the
  percentile, workload, each operation, and where timing starts and stops.
  A responsive criterion names role, route, viewport, browser, interaction, and
  observable boundaries. When a recovery target combines multiple providers or
  faults, require evidence from the same required scenario.
- **TR.** Record prerequisites, prepared environments, who runs the transition,
  what is verified before and after, recovery or rollback evidence, and the exit
  condition. Preserve differences among shipping the build, opening the business
  activity, and final acceptance.

| Vague wording | Measurable wording |
| --- | --- |
| The app is fast during the event. | With 20 concurrent users, p95 for each specified write is at most 2.00 s from request to confirmed response, including archival acknowledgment. The restored ledger contains every confirmed operation once. |
| Admin fits on mobile. | On Firefox at 320 × 568 CSS px, a long ID wraps without truncation and the document width equals the viewport. Closing the detail dialog restores focus and scroll position. |
| The prize appears correctly. | With a stocked special prize at 100% in the rehearsal pool, the recorded award, visible wheel segment and staff register all refer to the same result. |

The numbers illustrate the level of precision. Use the target approved for the
current project.

## Review and format

Use the project's language and user-facing terms. Set real heading styles and
an outline for deep documents, consistent date/version metadata, native tables
and lists, and descriptive source links. Give action, state and evidence columns
enough width. Preserve edited wording, the document structure and link anchors
outside the affected chapters. Inspect the rendered page or native document
where a formatting change affects users. Verify representative headings and
links at normal zoom.

Before sign-off, ask whether each open decision changes build behavior or the
ability to accept. Record the source and time for confirmed decisions. Keep
release results historical and connect them to the appropriate test run.
