# Select resources that earn a place

## Prove actual use first

The source requirement is **อยู่ในโค้ดและถูกใช้งานจริง**. Trace each candidate to the current implementation and record how it is used. A file found in the repository or output folder, a recent timestamp, or a visually similar screenshot cannot establish usage by itself.

| Project | Evidence to record |
| --- | --- |
| Website or web app | Route or rendered state, owning source, and the link from that code to the component, asset or behavior. For CMS media, use the active content record and its render path when accessible. |
| iOS, Android or desktop app | Screen, navigation entry or supported feature plus the source file, asset catalog reference or bundle declaration that makes it available. |
| Service, CLI or other system | Supported endpoint, command, job or workflow, the implementation responsible for it, and the test or invocation that demonstrates the behavior where available. |

Prefer the current released build when it is known. A user-scoped branch, internal tool or beta build can also supply resources from working features. Record the actual revision, environment and evidence level. A traced code path establishes implementation use in that revision. A production label requires deployment or runtime evidence.

Start with entry points and maintained source. Consult reference files, screenshots or old output only after finding a current source connection. Keep current canonical code and asset sources ahead of stale exports, backup folders, discarded mocks, unreferenced files and duplicate build output. When an image is generated for delivery, establish its link to the approved original or generating source. When a current use cannot be established, leave that candidate out of the packet.

## What to look for

| Library category | Candidate | What makes it reusable |
| --- | --- | --- |
| `design` · แบรนด์และดีไซน์ | Approved icon family, original illustrations, layout kit, motion asset or slide template | Editable or high-quality original, how to use it, supported themes or placements, previews and usage rights |
| `ux-qa` · UX และ QA | Multi-step import, accessible control, error recovery, multilingual copy pattern, regression scenario | Normal and failure states, observed or reproducible evidence, acceptance criteria and applicable devices or locales |
| `engineering` · วิศวกรรม | Component, schema, validation rule, transaction pattern, migration lesson or recovery runbook | Pinned implementation, inputs and outputs, integration dependencies, limits and a focused test or reproduction |
| `ai-research` · AI และชุดประเมิน | Prompt with an output schema, evaluation rubric, licensed or synthetic dataset, reusable model comparison | Model and setup, representative and adversarial cases, how outputs were judged, observed failures and data provenance |
| `operations` · ธุรกิจและการทำงาน | Intake brief, handoff checklist, event workflow or acceptance template | People and decision points, blank or synthetic example, exceptions and conditions for completion |

Start with material where a second use is easy to name or where the project paid to learn a failure mode. A strong source is often a stable shared component, a recurring issue with a regression test, or a decision that saved work across multiple screens. Stop after a useful shortlist for the requested scope. Expand a group when its entries solve genuinely different problems or the user requests full coverage.

## Make the review decision

| Decision | Evidence |
| --- | --- |
| **Ready to reuse** | Supported by an implementation check, an appropriate visual inspection for design assets, or a reviewed workflow. The artifact says what was checked, where, and against which version. |
| **Reference** | A guide, design example or decision drawn from an active implementation with clear limits. Record the current usage and the parts that remain untested for cross-project adoption. |
| **Hold** | Reuse permission, actual use, origin or necessary redaction is unresolved. Keep the candidate in the review notes, with any sensitive details removed. |
| **Skip or link** | Existing canonical entry covers the behavior, the material requires the original project's context, or the expected second use is unclear. Point to an authorized canonical source when it helps. |

Check who owns the underlying code, font, illustration, screenshot, data or text. A private library still shares with other project teams. Record the basis for reuse from the project's ownership, applicable license or explicit permission. Keep required credits and license terms with any derivative. Use fixtures that contain synthetic names, account records, contacts, identifiers and metrics where the original data is sensitive. Check document text and attachments as well as pixels. Private source pointers may disclose client identities, organization names or signed URLs. Use safe project aliases and shareable provenance when needed.

## Keep one canonical entry per reusable subject

1. Collapse exact copies by SHA-256. Prefer the approved original that the current project uses or generates from.
2. Compare variants that differ in bytes. A component used on several screens is one resource. Group its crops, thumbnails, responsive views, theme variants and re-encodes as supporting material when they document the same use. A separate library entry should have its own reuse case.
3. Compare against the library by use case and resource family as well as file name. Add evidence to a canonical family when another project uses the same thing. Create a new version when the guidance, contract or supported use materially changes, and identify the current version for future reuse.

## Examples

### Engineering and QA from one CMS incident

The reusable engineering resource is **Confirming a shared draft after a lost write response**. Include expected revision checks, a read-back decision table, the conflict behavior, and cases for a committed write with a missing response and a stale revision. Record the checked repository revision and the layout of the authoritative workspace API. Add a separate QA entry only if it supplies a runnable regression that a QA consumer needs independently. The original incident logs can stay in their authorized project.

### Design from a shipped interface

Choose a filter-chip interaction by tracing the live listing or a scoped working app screen to its rendered component. Include supported states, overflow, keyboard access and wrapping where another project can adapt them. Use one safe preview, the source revision, and an approved design source when it matches the implementation. Include the approved icon artwork used by the product when adopting the artwork is the purpose.

### Operations from an event system

Keep a reusable registration-to-check-in workflow when it documents roles, exception handling and audit expectations. Illustrate with a synthetic event, attendance list and QR values. Preserve the real participant list and production identifiers in the source project.

### AI evaluation from an active workflow

Trace the active workflow to its extraction prompt and JSON schema. Pair them with a minimal synthetic test corpus and an evaluator that detects missing or unsupported fields. State the sample size, model, date and observed failure modes so future users can judge the evidence.
