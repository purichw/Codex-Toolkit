# Resource packet contract

Use a local folder the current user can access. The source project can choose its normal output directory. A packet contains reviewed assets, their import manifest and a concise human handoff.

```text
deepx-resources-example-admin/
  selection.json
  handoff.md
  files/
    draft-confirmation.md
```

Use readable Markdown for guidance, PDF where document layout matters, images for visual references, and JSON for structured material. Include an original that someone can edit when they have the rights to reuse it. The library previews PNG, JPEG, WebP, PDF, Markdown, text, JSON and MP3. A plain ZIP is displayed under the export area. Use an archive when adopting the work requires several files together, and provide a meaningful readable record if people need to find and assess it in the primary category. Use an authorized source link for formats such as SVG, code or PPTX unless supplying an approved companion archive. Flat records are independent in the current importer, so use related titles and tags when two files belong together.

## File-level manifest

The official importer takes a nonempty JSON array. Each entry has one file and all the fields below. Author the reviewed input array with these fields, then let the helper fill `sha256` from the shipped bytes. The illustration below is an input row.

```json
[
  {
    "id": "example-admin-draft-confirmation-v1",
    "title": "ยืนยันผลบันทึกร่างหลังคำตอบขาดหาย",
    "description": "แนวทางสำหรับ CMS ที่มีฉบับร่างร่วม พร้อมกรณีทดสอบคำตอบขาดหายและ revision เก่า",
    "category": "engineering",
    "project": "Example Admin",
    "version": "1.0.0",
    "attribution": "Example Admin · synthetic reference",
    "tags": ["security-reliability", "draft save", "revision conflict", "บันทึกร่าง", "reference-only"],
    "file": "files/draft-confirmation.md"
  }
]
```

| Field | Contract |
| --- | --- |
| `id` | Unique lowercase slug up to 100 characters. Prefer `<project>-<topic>-v1` for a first version and preserve its family on later versions. |
| `title` · `description` | Nonblank, up to 180 and 600 characters respectively. State the actual use case in the description. |
| `category` | `design`, `ux-qa`, `engineering`, `ai-research` or `operations`. |
| `project` · `version` · `attribution` | Nonblank, up to 100, 40 and 160 characters respectively. Use a stable approved project name and give the source credit. The packet version can differ from its source commit. |
| `tags` | Up to 12 nonblank tags, each up to 40 characters. Prefer one collection slug and a few terms people really search for. |
| `file` | Relative path inside the packet. Filename starts with a letter or number and contains only ASCII letters, digits, dots, underscores or hyphens (120 characters total). File size is 1 byte through 10 MiB. Supported extensions are `png`, `jpg`, `jpeg`, `webp`, `pdf`, `txt`, `md`, `json`, `mp3` and `zip`. |
| `sha256` | 64 lowercase hexadecimal characters matching the final file. Set on every exported entry. |

The importer derives file type, size and storage key. Collection is also derived, with exact collection tags supported. Pick a collection from the current library's `resource-library-model.ts` and `cms_browse_resources`. Examples include `website-packs` or `iconography` for design, `ux-quality` for UX, `components` or `security-reliability` for engineering, `evaluation-data` for AI, and `business-process` for operations. Useful search terms can be in Thai and English when the project uses both. Include a descriptive topic tag because search indexes metadata and filenames, while the rendered file contains the detailed explanation.

## Make and check the packet

Prepare the reviewed input JSON separately from the deliverable folder. Put the selected files and `handoff.md` in the packet first. From this skill directory, run the helper with the packet and reviewed JSON paths.

```sh
python3 scripts/prepare_selection.py "/path/to/packet" --from-review "/path/to/reviewed-items.json"
python3 scripts/prepare_selection.py "/path/to/packet" --check
```

The helper works locally with Python 3. It verifies portable file paths, format, bounds and SHA-256. It rejects repeated IDs and identical files across the selection. A second generation of the exact selection succeeds. Write a changed selection to a fresh packet. The official DeepX dry run remains the authority for import compatibility.

## Short resource template

For a guide, component recipe or workflow, adapt this structure to the actual item. For an image or other original, keep its use and provenance in its metadata and handoff, or link its approved companion guide.

```md
# <Resource title>

## Use when

<Problem, consumer and expected result.>

## How to adapt

<Inputs, implementation or workflow, and points that vary by project.>

## Check before reusing

<Acceptance criteria, evidence or clear verification limits.>

## Source and reuse

<Approved project, current code or asset path, commit/version, where the product uses it, credit and reuse terms.>
```

## Operator handoff

Use this format for `handoff.md` so the operator can review the exact selection without project history.

```md
# DeepX Resource Library handoff

Source project and revision — <name and revision>
Scope — <review only or requested import, with target if known>

| Resource ID | Use case | Current product use | Evidence and limits | Reuse rights and credit | Adaptation |
| --- | --- | --- | --- | --- | --- |
| <id> | <why it earns a place> | <source path/revision and route, screen, command or call site> | <verified level and pointer> | <basis for reuse> | <dependency or change> |

## Overlap and holds

<Canonical matches, known versions, pending lookup or reasons for omitting candidates.>

## Checks

<Local validation run and receiver checks still needed.>
```

Summarize omitted candidates without copying restricted content. Record the source of the rights decision so an operator can review it later.
