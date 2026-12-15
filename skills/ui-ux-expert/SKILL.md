---
name: ui-ux-expert
description: Design, implement, refine, and visually verify user-facing screens, components, flows, decks, documents, and prototypes. Use for loading screens, hierarchy, visual craft, responsive behavior, interaction states, design-system fit, or reference-led UI work. Not for purely backend, data, CLI, or non-visual tasks.
---

# UI/UX Expert

Improve the actual rendered experience, preserve what already works, and state
the limits of the evidence. Source inspection or a completed checklist is not
proof of visual quality.

## User Defaults — Check First

- **Readable, proportional type.** Navigation must not look tiny beside the
  page. Use a consistent scale by role, not one size for everything. When a
  header is crowded, change its layout or breakpoint instead of shrinking the
  navigation text. Verify actual Thai/Latin text at normal viewing size.
- **Centered card identity.** Center each card's icon and short heading on the
  same axis on desktop and mobile. Long headings or reading-heavy copy may use
  leading alignment; ordinary wrapping is not an excuse to abandon centering.
  Do not blanket-center long prose, form contents, tables or independent actions.
- **Field value alignment.** Use leading alignment for editable names, titles,
  addresses, search terms, notes, phone numbers, email addresses, and URLs.
  Place the placeholder and entered value on the same edge. Center short,
  predictable values in compact fields read individually, such as counts,
  fixed-format dates, and short codes. Use trailing alignment for amounts or
  numeric columns intended for magnitude comparisons, with the heading and
  values on the same edge. Choose field label alignment separately based on the
  form grid. Apply alignment through shared control variants and verify it with
  loaded fonts, real content, and narrow fields. Check the empty and populated
  states using the [form and table preferences](references/user-preferences.md#forms-and-tables).
- **Plan reuse before pages.** Identify shared dropdowns, cards, banners and
  their necessary variants before implementing repeated screens; do not wait
  for inconsistent page copies to accumulate. See [Shared Components](#shared-components).
- **Balanced controls.** Center button labels/icons vertically, keep icon gaps
  and neighboring actions comfortably spaced, and size fields for their data.
  Center standalone upload/media action groups within their image, card or
  panel, including choose/replace/remove actions beneath a preview.
  Single-line inputs, selects and date triggers should share coherent heights.
  Check the full label and icon inside the painted control with real neighboring
  content at the narrowest affected width, including hover and focus.
  See [component contracts](references/components.md) for checks and exceptions.
- **Center labels beside an edge icon.** In a closed dropdown or horizontal
  button with one edge icon, default to centering the label between the opposite
  inner border and the icon's nearest edge. A wide variant may center the label
  between both inner borders if its widest supported label still has the
  component's usual gap to the icon or its reserved area and enough padding on
  both sides. Keep the axis stable as the selection changes. Mirror for leading
  and trailing icons and for RTL, and preserve the icon's inset and vertical
  centering. Use the [fit test and example](references/components.md#centering-between-both-borders).
  Apply any project-defined cutoff to the rendered field width, including its
  borders. CheewaKuti uses the space beside the icon at widths up to and
  including 128 CSS px and the full field above that width for closed dropdowns
  and steppers.
- **Shared baseline for numbers and units.** In a numeric field or stepper,
  center the value and unit as one group on the control's intended horizontal
  axis. Keep the number vertically centered in the field and place the unit
  on the same typographic baseline. Thai consonants, vowels, and marks use
  their natural positions in that font. Inspect rendered glyphs after fonts
  load at the target zoom, since a native input and a label can paint at
  different heights within their line boxes. CheewaKuti uses this rule for
  `เตียง` and `รูป` in the bed and patient fields. Check resting and focused
  states, different digit counts, and clearance beside narrow stepper buttons.
- **Table details align with their column headings.** Center compact values and
  secondary lines on the same axis as their heading. When a column needs leading
  or trailing alignment, apply that alignment and inset to both the heading and
  its rows. Verify actual text positions in a populated table after fonts load.
- **Consistent spacing.** Give related content a clear grouping rhythm: page
  gutters, panel insets, section gaps and label-to-field gaps each have a shared
  role. Diagnose both cramped joins and oversized empty areas; repair their
  common owner and verify the rendered narrow/medium/wide composition. In
  Admin/CMS headers, check the notice-to-toolbar/first-label transition as well
  as padding inside the notice; do not fix one by enlarging the other. See
  [spacing and grouping](references/user-preferences.md#spacing-and-grouping).
- **Loading Screen (หน้าจอโหลด).** Whenever asked to design, implement, change
  or review a full-screen loader, read and apply the [Loading Screen standard](references/loading-screen.md)
  without waiting for the user to repeat it. On first web entry through any URL
  and on reload, show the branded loader from initial HTML. Load in parallel.
  Use CoverMate-style simulated progress (Fake Progress) by default. Show 0–90%
  over 3 seconds, then ease toward 99% while waiting. Show 100% and reveal only
  after both the minimum and actual destination readiness. Freeze on failure
  and offer retry. Keep internal navigation fast. Fit the complete loader,
  progress and recovery controls in one viewport, even in short landscape.
  Support reduced motion. For a scoped visual fix, preserve existing
  behavior and check only the affected risks.

These are explicit user preferences, not universal design laws. Read
[user-preferences.md](references/user-preferences.md) for type starting sizes,
card exceptions, existing form/table alignment rules and observable checks.
An explicit task-specific direction takes precedence; do not silently ignore
these defaults because old implementation happens to differ.

## Direction And Scope

1. Follow current instructions and scope. Use explicit visual direction/brand,
   then the maintained product system and project guidance, then fallbacks.
   Read relevant design contracts and owners; clarify consequential conflicts.
   Keep project-specific themes in the project.
2. Preserve accessibility, behavior, data and permissions. A mockup is not a
   complete feature/data schema or permission to remove supported capabilities.
3. Copy [tokens.css](tokens.css) only when no brand, production UI, local system
   or supplied direction exists. It defines properties, not a reset. Adapt type,
   density and roles together; one unknown brand field does not justify replacement.
4. Read only task-relevant references. Examples are not universal thresholds.
5. Match effort to risk: micro-edit → focused diff and contextual render; shared
   component → affected consumers/states; redesign → complete in-scope flow and
   composition. Track all deliverables without expanding a tiny edit.

Ask one focused question only if missing audience, direction, or task context
would materially change the result. Otherwise proceed with a stated assumption.
Use available specialists for their risk, not an automatic chain of every skill.
If a referenced skill/tool is unavailable, use the linked local guidance and
report the limitation; never claim it was invoked.

## Working Loop

1. **Understand:** read the reference and owner; identify the task, source of
   truth, constraints and acceptance criteria. Preserve a before render if needed.
2. **Diagnose:** inspect the rendered surface and computed geometry/type/state.
   "Amounts wrap" is evidence; "needs whitespace" is a hypothesis. Use
   [design-judgment.md](references/design-judgment.md) for ambiguous choices.
3. **Choose:** make the smallest causal repair. Compare alternatives only for
   consequential new structure, not clear references or tiny edits.
4. **Build one slice:** resolve content, type, composition, media and important
   states through the planned shared owners; verify that slice before multiplying
   screens. Keep genuine page differences in composition or deliberate variants.
5. **Render and repair:** inspect actual browser/app/deck/PDF output with loaded
   fonts/assets and intended data. Fix hierarchy before polish; revise a failed
   hypothesis instead of stacking overrides. Track material defects as
   observation → cause → owner fix → matched after evidence → regression check.
6. **Close:** re-render after the final visual edit and follow
   [qa-checklist.md](references/qa-checklist.md). Verify every acceptance criterion
   or mark it failed/missing. A screenshot path or DOM assertion is not a review.

## Craft And Interaction

- Make the actual task prominent. Quiet scanning/comparison suits operational
  tools; editorial, public and playful experiences may need different density
  and art direction. Do not make every domain look like the fallback gallery.
- Use coherent type, spacing, color and component roles, not arbitrary quotas
  for fonts, accents, weights, cards or primary buttons. Hierarchy must survive
  without color. Preserve deliberate brand choices within applicable constraints.
- Theme and asset changes include affected header/footer, loading, auth, overlays
  and interaction states. Check sharp logos and contrast on their actual surfaces;
  use [craft defaults](references/craft-defaults.md) for asset/theme checks.
- Use meaningful authorized content or coherent mock data, never filler just to
  occupy space. Record fixture provenance in handoff/test evidence, not automatic
  developer-facing labels in the product. See
  [content rules](references/contextual-rules.md#representative-content) for the
  boundary between an authorized simulation and claims about a real service.
- Let content reflow and containers grow; preserve deliberate image crops and
  space for sticky sidebars. Recompose mobile layouts rather than miniaturizing
  desktop. Read [responsive guidance](references/responsive-web-design.md#content-banners-and-sticky-regions)
  for hero, shortcut-grid and TOC constraints.
- Apply the user defaults through shared owners; preserve their exceptions and
  existing form/table alignment rules through refactors and responsive states.
- Use semantic controls suited to the choice model and existing interaction
  conventions. Keep navigation/back paths, immediate feedback, visible focus,
  keyboard operation, error recovery and user input through failures.
- Cover applicable default, focus, hover, active, disabled, loading, empty,
  error, success and edge states. Not every component needs every state.
  Static CSS simulation never proves keyboard, focus, persistence or recovery.
  Exercise carousel swipes/pause and open dropdowns when present; see
  [carousel behavior](references/components.md#banners-and-carousels).
- Use [accessibility-checks.md](references/accessibility-checks.md) for measured
  text/UI contrast, targets, zoom/reflow and platform limits; a visual review
  alone is not accessibility certification.
- Use [anti-slop-examples.md](references/anti-slop-examples.md) to diagnose
  generic output by task harm, not to ban isolated CSS strings. A clean lint
  result is not a taste score.

## Reference And Product Work

For image/HTML/mixed references read
[reference-led-design.md](references/reference-led-design.md). Use
`$mockup-to-product` for reference-led implementation, adaptation and any explicit
matching constraints; a supplied reference alone does not make every detail exact.
Match complete anatomy, typography at content scale, density, artwork and page
rhythm. Mark inferred mobile/states separately from supplied reference evidence.
User-marked examples are the minimum defect list when whole-surface fidelity is
requested. Do not create alternative art directions for a faithful-copy task.

For CMS editing, publication, live content, or Admin workflows read
[product-redesign-contracts.md](references/product-redesign-contracts.md).
Preserve reachability, data/session ownership, fields/actions and saved meaning.
Visual authoring must show authored typography and composition while editing;
prove real controls can create it and that save/reopen and public output agree.
A richer seeded fixture is not proof of editor capability. Use audience language
and useful sample values for nontechnical operators; keep schema keys and raw
JSON out of their main task. Removing clutter does not authorize deleting data,
supported features, permissions, or production configuration.

## Artwork Completeness

For mockup-led work, artwork is required content, not optional polish. Complete
every in-scope illustration, photo, background, frame and distinctive motif,
including lower-page and responsive/state variants. Many assets are a reason
to organize the work, not to simplify the mockup or finish only the hero.

- Keep a compact slot-to-asset map: reference/role, suitable source or required
  creation/repair, final file and consumer, required variants, and review status.
  A one-image repair needs one entry, not a site-wide inventory. Reuse an
  existing suitable asset or an intentionally repeated motif; do not regenerate
  good artwork needlessly or repeat one image across visibly distinct slots.
- Do not fill gaps with unrelated stock, arbitrary generated images, generic
  icons/shapes/gradients, or placeholders merely because they are easy. Match
  subject, composition, style, material, detail, crop and resolution, not only
  theme or color. CSS and library icons are valid when they actually express the
  reference; they are not substitutes for its distinctive illustrated artwork.
- When suitable source art is missing or inadequate, use the available image
  generation/editing tool to create, reconstruct or repair eligible layers as
  part of implementation. Follow the
  [artwork completion workflow](../mockup-to-product/SKILL.md#artwork-coverage-and-completion).
  Preserve identity, licensing, factual-media and explicit no-generation/exact-source
  constraints. A real tool/source constraint leaves a named blocker, not permission
  to invent an official asset or insert an arbitrary replacement.
- Inspect every required distinct asset and its actual rendered placement with
  `$snapshot`, including affected variants. Generated files or a passing build
  do not prove integration or fidelity. Temporary construction placeholders and
  legitimate loading/error fallbacks do not satisfy the settled mockup. No
  completed/VERIFIED verdict while required artwork is missing, mismatched,
  placeholder-only or unreviewed. Use FAIL, PARTIAL or BLOCKED as applicable;
  only an explicit user-approved scope change can defer required art. Effort,
  time or token savings are not such approval.

## Shared Components

Use `$shared-component-architecture` for reuse scope, public APIs, dependency/state
boundaries and consumer migrations. Use `$design-system-guardian` for focused
token/primitive consistency; `$design-system-architect` for wider token/taxonomy
governance. Load only the specialist needed for the changed contract.
Before page implementation, map the recurring patterns in the requested scope
to existing owners: dropdowns/fields, cards, banners, navigation and actions.
For each, decide what is shared, which content/behavior genuinely varies, and
which responsive/interaction states it must support. A brief implementation note
is enough; a one-control edit only needs its owner and affected consumers.

Reuse the existing primitive, or establish the smallest missing shared unit with
the first consumer. Define its props/events and state/layout ownership. Prove its
representative states before using it across pages; migrate in-scope existing
copies. Prefer composition and deliberate variants to separate page copies or
page-name flags. Shared appearance does not merge auth/business-state ownership.
Repair common defects at the owner and check affected consumers; active old copies
mean consolidation is unfinished. Verify that in-scope pages actually use the
shared component; a similar appearance or an unused new file is not reuse.
For a whole-site request include affected public/Admin and responsive variants.
For a shared field centering change, check its consumers in pages, admin tabs,
dialogs, and UI Kit examples. Include rendered widths on both sides of any
configured cutoff.
Do not build a speculative component library.

For dropdown work, read the [chevron geometry contract](references/components.md#dropdown-chevron-geometry).
The arrow must stay inside the painted trigger with consistent end padding and
vertical centering, including narrow fields and date-picker subcontrols.
For the closed trigger's selected label, use the default beside the icon or the
wide variant above. Choose the axis using the trigger's actual available width
and the [fit test](references/components.md#centering-between-both-borders).
For searchable collections, follow the
[filter and result-list checks](references/components.md#filters-and-result-lists).
For document, archive, image or audio viewers, use the
[file and media preview checks](references/components.md#file-and-media-previews).

## Snapshot And Verdict

Use `$snapshot` automatically for visible work. Capture the smallest sufficient
context; whole-page claims need whole-page evidence. Match route, content, state
and viewport for comparisons. Record source/build, browser, data/auth, scroll
and overlays. Open the captures yourself. Stale, unreviewed or wrong-state images
cannot verify a change; recapture after a relevant late edit. Never present a
reconstructed "before" as an earlier capture. Skill-text maintenance alone does
not require UI captures or benchmarks.

Use these scoped verdicts (details in the QA reference):
- **VERIFIED:** all required checks for the stated scope passed with current,
  inspected evidence.
- **PARTIAL:** some requirements have evidence, others are untested/missing.
- **BLOCKED:** a prerequisite prevents required verification.
- **FAIL:** a required check failed; disclosure does not turn it into a pass.

State the change, source of truth, meaningful tradeoff, evidence/checks and
remaining risk concisely. Observed improvement is not proof of user preference,
usability gains or general skill effectiveness. Practical defects must be fixed
and re-rendered; never manufacture certainty to close the task.

## Focused References

- [components.md](references/components.md): fallback visual patterns and real
  behavior contracts; the [gallery](assets/component-gallery.html) is an optional
  static specimen, never a production widget library.
- [layouts.md](references/layouts.md): category-sensitive structure choices.
- [token-map.md](references/token-map.md), [craft-defaults.md](references/craft-defaults.md):
  role-based values when a local system does not already answer the question.
- [responsive-web-design.md](references/responsive-web-design.md): content pressure,
  viewport, engine, input, keyboard, media and zoom.
- `$responsive-design`: layout composition, content-driven breakpoints and
  reference adaptation across widths; `$mobile-web-qa` for platform verification.
- [contextual-rules.md](references/contextual-rules.md): applicability, exceptions
  and multilingual stress; [brand template](references/brand-override.template.md)
  only for an explicitly needed project handoff.
- `$ui-ux-orchestrator`: broad routing; `$visual-diagnosis`, `$domain-taste`,
  `$interaction-design` and `$design-quality-review` only when their scope applies.
- [evaluation-protocol.md](references/evaluation-protocol.md): skill maintenance,
  executable fixtures, evidence integrity and baseline/candidate comparison.
  Do not run benchmarks for ordinary UI work.
- [claude-design-learning-brief.md](references/claude-design-learning-brief.md):
  remaining learning gaps and an external critique brief.
