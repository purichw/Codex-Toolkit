# Derive executable Test Cases

## Work from decisions to coverage

1. Read the relevant `BR`, `FR`, `NFR`, `TR` and `AC` entries and their decisions.
   Identify the starting state and the last observable outcome that matters to
   the user or operator.
2. List the business branches and breakpoints that change that outcome. Cover a
   complete journey from entry to the downstream register or report when teams
   depend on the same record.
3. Choose the smallest case or parameterized suite that can produce a clear
   acceptance result. Expose the required browser, viewport, role, fixture, and
   rule combinations as rows in a matrix when their results need to be tracked
   independently.
4. Assign stable `TC-AREA-NN` IDs. Keep existing IDs for revisions to the same
   intent. Give a new ID to a new behavior or separate acceptance decision.
   Retain superseded rows and references for the history.
5. For each case, ask what observation could disprove the expected result. Add
   that check and the appropriate evidence type. Verify the relationship to the
   exact requirement text before adding IDs to the case.

## Case template

| Field | What the next tester needs |
| --- | --- |
| Case ID and title | Name one scannable outcome and the distinguishing condition. |
| Preconditions and data | Environment, actor/role, starting state, fixture characteristics, relevant settings and dependencies, any consent or authorization. Use reproducible identifiers or parameter names. |
| Numbered steps | Actions in the order they occur, including where to take measurements, how to retry, and where to observe each result. |
| Expected result and evidence | Observable text, state, response, focus, duration, record count or IDs, proof to compare, and the expected absence of a side effect where relevant. |
| Feature and actor/channel | Journey and surface, such as participant browser, Admin, API, or storage. |
| Requirement, AC and decision IDs | The exact contract statements the case exercises. Several IDs can share the row. |
| Priority, review status and reviewer note | Use the project scale. Capture version/change reference and unresolved review questions with the case. |

Example for a stored award retry

1. Prepare an eligible synthetic account and a pool with known stock in isolated UAT.
2. Confirm the spin and interrupt delivery of the response after the server commits.
3. Retry the original request with its existing request ID.
4. Compare the reopened user receipt, the staff register, and the stock ledger.

Expected evidence is one award ID in all authorized views, one inventory
decrement, and one final result after reload. Note the proof needed to establish
commit timing. Blocking the response in the browser proves client recovery at
that boundary. A storage outage or failure inside the transaction needs its own
case and fixture.

## Choose variations that can change the result

| Risk | Candidate cases or matrix dimensions |
| --- | --- |
| Form, navigation, and UI state | Valid/invalid and boundary inputs, confirmation and cancel, focus/keyboard, disabled or retry state, long Thai text and identifiers, narrow/short viewports, mobile vs desktop, loading/empty/error states, reduced motion. |
| Identity and roles | Signed out, explicitly permitted role, denied role, old data, upgrade or account recovery with the same identity, expired session with a controlled clock, activity access from another tab or device. |
| Rewards, money, capacity or counts | Zero/single/exhausted stock, boundary values, parallel operations, saved result vs animated display, expiry, duplicate requests, staff inventory or report reconciliation. |
| Randomness | Verify the entire eligible set and exclusions against server inputs, use a controlled boundary fixture for deterministic checks, and compare the committed result with display and inventory. A short historical sample shows observed outcomes. Claims about probability need the implementation and appropriate evidence. |
| Shared authoritative data | Same actor on two devices, stale form conflict, ordering and cutoff, in-flight vs confirmed writes, retry with the same record ID, audit and export consistency. |
| API and storage | Input/output contract, access by role, unsupported data, after-commit response loss, failure inside a transaction, archive failure after commit, restore and provider failover when required. |
| Performance | Defined concurrency and operations, timing endpoints, fixture and network, percentile per required operation, failure rate and durable results. |
| Deployment and operations | Build provenance, scope of environment data and demo fixtures, smoke coverage, migration checks, continuity and rollback rehearsal at the agreed scope. |

Use the project contract to select cases. Distinguish cross-browser
availability, visual fit, accessibility, and full interaction in the test
plan. A screenshot can prove a rendered state. Keyboard behavior, race
conditions and durability need observations at their own boundaries.

## Cases that deserve explicit boundaries

- **State-dependent results.** Briefly describe how to reach each prerequisite
  and what output the tester should record before the action. Use two separate
  accounts, pool states, or roles when reuse would make the outcome ambiguous.
- **Timing.** State the start event, end event, number of observations and
  target. For concurrent writes, record each required route or wave. Where the
  criterion concerns a visible update, measure it from the specified
  acknowledgment point and verify persisted data independently.
- **Multiple mechanisms.** A database transaction rollback, a committed but
  unconfirmed record, a lost success response, an automatic standby switch,
  and a restore into an empty database answer different questions. Parameterize
  only when the expected evidence, failure boundary, and owner decision remain
  clear.
- **Browser/device coverage.** Name required combinations and the assigned action
  per combination. Say whether a physical device, viewport emulation in a real
  browser, or an engine-only runner is acceptable.
- **Operational or external proof.** Make required booth handover, payment,
  partner response, or physical stage output explicit. An application result
  can be observed and reported independently while the outside step is pending.
- **Data isolation.** Provide an authorized synthetic fixture for actions that
  create records, hand out prizes, alter eligibility or settings, or induce a
  fault. Preserve other environments and unrelated user records.

## Review the draft cases

Review with the acceptance and implementation owners against the current spec.
Resolve ambiguities in the requirement or decision record, add any missing
fixture and explicit measurements, and leave the result fields for execution.
The authoring status and priority use the workbook's existing validation
values. A reviewed case may still be waiting for its first run.
