# Portfolio ZIP package v1

Prepare these entries at the archive root.

- `case-study.json` holds `version: 1`, `project`, and an optional `existingPortfolioUrl`.
- `media/` holds the images referenced by the manifest. Use lowercase names with letters, numbers, hyphens or underscores. JPG, PNG and WebP are supported up to 5 MiB per image. Keep the ZIP under 40 MiB.
- `sources.md` records the evidence for the project status, where the facts and screenshots came from, and which outcomes, quotes, images, and logos are approved. It is a handoff record for the reviewer.

## Project identity and core copy

Use a stable lowercase hyphenated `project.id` of at most 96 characters. Reuse the existing ID when updating a card. Supply the matching `https://deepxworks.com/studio/portfolio/<id>` in `existingPortfolioUrl` when that URL is known. The importer checks that the ID in a supplied URL matches the manifest and has a record in the saved DeepX draft.

For a new project, use an unused ID and omit `existingPortfolioUrl`. Confirm an
existing draft record when the request is to update a project. An update with
an unmatched ID needs an explicit add or replace decision. For an anonymized
case, use an approved neutral slug and filenames. Review the source files at
full size because the gallery's lightbox displays them directly. Flatten
redaction into the images and review embedded metadata and supplied public
links before packaging.

Populate `title`, `description`, `detail`, and `imageAlt` as nonempty `{ "th": "...", "en": "..." }` values. The description is the short card summary and detail is the overview. Use a short description of the image when one exists. Set `image` to the cover path, or `""` for a text-first case, and use `"50% 50%"` as the default focal point. Set `website` to a public HTTPS project link or `""` and `category` to `web`, `mobile`, `game`, `food`, `business`, or `internal`.

Choose `status` based on what the project materials substantiate.

- `delivered` applies when the agreed work was handed over or put into use. A design-only handoff qualifies when that was the agreed scope. State the work directly in both languages, such as “ออกแบบและพัฒนาระบบนัดหมาย” and “Designed and built a booking system.”
- `prototype` describes a version made for testing or demonstration. Describe what the prototype exercises and which parts of the scope it covers.
- `concept` describes a proposal or illustrative design. Use language that explains the idea and its intended use.

Optional `listing` includes bilingual `industry`, `clientName`, `clientLogo` as a media path or empty string, `technologies` as a string array, `year` as four digits or empty, and optional `tags`.

## Directory card copy

Write a recognizable `title` and a self-contained one-sentence `description` for TH and EN. Describe the product and what it lets people do. Use `detail` for the fuller brief, role, and approved outcome.

| Card | Title | Summary |
| --- | ---: | ---: |
| Featured (pinned) | 64 characters | 105 characters |
| Standard (unpinned) | 52 characters | 88 characters |

Apply each maximum per language. Count graphemes after trimming and replacing consecutive whitespace with a single space. Spaces count, and a Thai letter with combining marks counts as one grapheme. JavaScript `Intl.Segmenter` with `granularity: "grapheme"` gives the count used by the CMS with current browsers. The display cap includes any ellipsis, and narrow cards may shorten either field further to fit two lines. The detail page and search use the full saved values.

Use standard limits when placement is undecided. An operator sets the pinned project in **Product Studio → หน้ารวมผลงาน → โปรเจกต์แนะนำ**. The recommended first page shows that project once. Desktop gives it a wide row and tablet or mobile places it first in the grid.

Lead `listing.tags` with up to two short capability labels worth showing after the product type. The directory shows up to three distinct chips total, in product type, work tag, and technology order. The full tag and technology lists remain searchable.

## Case study sections

Include `caseStudy.enabled` for the detail page. Optional `coverEnabled`, `overviewEnabled`, `websiteEnabled`, and `contactEnabled` can hide individual surfaces.

- `context` has `enabled`, bilingual `scope` and `duration`. The facts use the project category and any available client name, year, and duration. Write scope as one responsibility per line with plain text. The layout draws the checks beside the responsibilities.
- `challenge`, `solution`, `process`, `deliverables`, and `features` use `{ enabled, items }`. Each row has a stable `id`, `enabled`, bilingual `title` and `description`. For deliverables and features also add `icon`, for example `window`, `layers` or `chart`.
- `screens` uses `{ enabled, items }` with `id`, `enabled`, bilingual `title`, `image` such as `media/screen-01.webp`, and bilingual `imageAlt`. Item order is display order.
- `impact` rows use `id`, `enabled`, bilingual `value` and `label`, `icon`, and `verified`.
- `technologies` rows use `id`, `enabled`, bilingual `title`, and `icon`.
- `related` rows use `id`, `enabled`, and an existing `projectId` in DeepX Portfolio. Use confirmed IDs.
- `testimonial` has `enabled`, `approved`, and bilingual `quote`, `name` and `role`. The public page displays approved testimonials on delivered projects.
- `trustNote` has `enabled` and a bilingual `body`.

Follow the [schema](case-study.schema.json) for exact value types. Give each
row a unique ID within its section. Before packing, validate the entire JSON
and check section IDs. Check optional placement keys and zoom ranges at the
same time. The packer checks core fields, paths, signatures and size. The CMS
importer validates the final bundle and saves the incoming record as a draft.
Carry forward approved fields, media, visibility and framing for an update.

## Optional image framing

Use the complete source image for the cover and screenshots. Optional `project.imageFraming` can specify independent settings for `studio`, `grid`, `list`, `featured`, and `hero`. Each placement accepts `desktop` for desktop and tablet and `mobile` for widths below 768 px. Each setting has `fit` (`contain` or `cover`), integer `x` and `y` (0–100), and integer `zoom` (100–200). Use `contain` with `zoom: 100` for product screenshots whose edges carry information. Use `cover` when a deliberately framed crop suits the placement. An unspecified mobile setting inherits an explicitly configured desktop setting.

Portfolio Grid and List use 1.92:1 frames and the featured card uses 16:9.
They fill their frames by default. Check the site header, focal subject and
credits in each. The Studio card and detail-page cover of an enabled case
study default to showing the whole source. Use an explicit override only
where the asset needs its own framing.

A `screens` row accepts `imageFraming` with the same `desktop` and `mobile` settings for its thumbnail. The larger viewer displays the source image with its original framing.

Keep any public credit with the approved image or the localized screen title so
it survives import. `sources.md` is the handoff record for the editor. Verify
logos, text, and embedded credits remain readable in each frame. The same
`desktop` settings can produce a different crop in a tablet's narrower card.
Check both directory modes and the featured placement when it applies. Include
the current framing overrides when an update should retain them.

## Icons and presentation

Use the named symbol that best represents each deliverable, feature, result, or technology.

| Purpose | Supported keys |
| --- | --- |
| Product and delivery | `laptop`, `window`, `phone`, `pin`, `citizen`, `report`, `document`, `images`, `layers`, `box`, `briefcase`, `download` |
| Results and capabilities | `chart`, `users`, `team`, `leaf`, `shield`, `clock`, `workflow`, `target`, `palette`, `languages`, `clipboard`, `search`, `brain`, `rocket` |
| Technology | `cloud`, `database`, `code`, `settings`, `atom`, `link`, `globe` |

Previously exported `monitor`, `file`, `file-text`, `image`, `scan`, `map`, `smartphone`, `translation`, and `shield-check` still resolve to their matching symbol. An unknown key uses the generic cube.

Supply the cover, approved project and client marks, and images of the actual deliverables in the ZIP. Studio provides the page artwork, heading styles, cards, section icons, carousel controls, process numbers, and consultation banner. Provide screen captions as short feature names. In each language, keep a result value such as `+70%` or `Faster onboarding` distinct from the label that explains it.
