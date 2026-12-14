---
name: deepx-resource-export
description: Curate reusable resources from code and assets actively used by a website, mobile app or other project for the private DeepXWorks Resource Library. Use when asked to shortlist resources, export or import a reviewed packet, or reuse a library resource. Also applies to "คัดทรัพยากรเข้าคลัง DeepX".
---

# Curate resources for DeepXWorks

The destination is the internal Resource Library at `/admin/resources`. One resource should help a future project implement a proven approach, make a decision, or avoid a documented failure.

## Choose the requested action

- **Shortlist.** Inspect the current project and recommend candidates with a reason, evidence and reuse status. Keep this to a review when the user asks for advice first.
- **Export.** Select eligible items and deliver a local packet with `selection.json`, the selected files and `handoff.md`. A source project can do this without library access or credentials.
- **Import.** When the user authorizes a reviewed selection, follow [intake and reuse](references/intake-and-reuse.md) to verify ownership, check for equivalents, import the missing items and confirm they open.
- **Reuse.** When a project asks to adapt an existing resource, use its reviewed version and apply the [reuse steps](references/intake-and-reuse.md#adapt-a-resource-in-another-project).

Public project case studies use `deepx-portfolio-export`. This skill applies to internal reusable material.

## Select and prepare

1. Require evidence of actual use for every candidate. Start at a normal route, screen, command or workflow in the project's current implementation, then follow it to the code, asset or behavior used there. Record a source path, revision and the entry point that uses it. Trace early work from the branch or build the user actually scoped. Read the [selection guide](references/selection.md) for examples across web, mobile and other projects.
2. For each eligible item, ask **Where will it help again?** **What establishes how it behaves?** **What would an adopter have to change?** **Is it cleared for internal, cross-project reuse?** Prefer about 3–5 strong picks for an initial pass. A project can supply fewer, including zero. Give derived guides and tests the same active source pointer as the behavior they document.
3. Keep the canonical source once. Read the source project's import ledger and handoff before shortlisting; a completed receipt supersedes an older packet's pending status. Check file hashes for exact copies and compare purpose, behavior and version across filenames, screenshots, themes and releases. Skip unchanged resources already imported. Check the supplied inventory or authorized library access before exporting another item for the same use; missing local export files do not establish remote absence. Propose new evidence for the existing resource or a deliberate new version when the implementation materially changed. If the library lookup is unavailable, flag it for the receiver without erasing recorded import history.
4. Create one resource per reusable subject. Make its first file readable in the library when the format allows. Include a short use case, adaptation notes, evidence and a source pointer. Use synthetic fixtures or approved sanitized media. Check visible content, filenames, metadata, links, text layers and archive members as applicable. Keep restricted or unresolved items at the source and describe the blocker without copying the material.
5. Follow the [packet contract](references/packet.md). Place a reviewed set of local files in the packet, generate SHA-256 entries with [prepare_selection.py](scripts/prepare_selection.py), and run its check mode. Run the official importer dry run as well when the DeepX checkout is available. A file passing either check establishes format and integrity. Reuse rights and functional evidence require their own review.

## Handoff

Deliver the packet folder and manifest paths, the selected resource IDs, their verification levels, and any rights or duplicate decisions that still need an operator. If there are no eligible resources, deliver the shortlist with the reasons and omit the import packet. Reports should name the checks that actually ran.

Keep source edits, transfers between chats, publishing and production import within the user's authorized scope. When that scope already includes the specific import, proceed through the existing intake path after checking the target and selection.

After a verified import, preserve a durable source-project receipt using the
[completion steps](references/intake-and-reuse.md#record-completed-imports).
Link it from project maps and, when skill maintenance is authorized, the project
onboarding skill. Keep concrete IDs and project history in those project-owned
records, not this generic skill. Do not mutate the reviewed packet to change its
historical status.
