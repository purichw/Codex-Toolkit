# User Preferences: Typography, Cards, Alignment And Spacing

Read the relevant section for navigation, type, cards, forms or tables. These are
this user's defaults, not universal design laws. Explicit task-specific direction
takes precedence. Resolve material reference conflicts; do not silently ignore a
default merely because the old implementation differs.

## Readable Type By Role

- Keep type consistent by role across components and pages, not identical in size
  everywhere. Primary navigation must look readable and proportional to the body,
  logo and surrounding controls, rather than like secondary metadata.
- For web UI without an adequate project scale, use these starting sizes at
  default zoom (CSS px equivalents; prefer scalable units such as `rem`):

  | Role | Starting size | Use |
  | --- | --- | --- |
  | Primary navigation | 16–18px | Comparable to body text; 18–20px can suit spacious headers or fonts with small visible glyphs. |
  | Body, field values, primary actions | 16–18px | Essential reading and interaction. |
  | Secondary labels and metadata | 14–16px | Supporting information with clear hierarchy. |
  | Minor annotations | 12–13px, only when justified | Never the default for primary navigation, instructions or essential controls. |

  These are comfort defaults, not accessibility minimums or print/native rules.
  Judge the actual loaded font, Thai/Latin glyphs, weight, contrast and line height
  at normal viewing size. Large padding or a heavier weight cannot rescue tiny text.
- If navigation does not fit, repair spacing, grouping or the menu breakpoint.
  Do not squeeze it with smaller type, scaling transforms or overflow clipping.
  Check intermediate widths and mobile drawers; preserve zoom and touch access.

## Card Icon And Heading

- Center each card's icon and short heading on a common horizontal axis on desktop
  and mobile, including shortcut, feature, service and category cards. Prefer a
  vertical stack; a centered icon/title row is also valid if the whole group is
  centered. If there is no icon, center the heading without inventing an icon.
- A short heading wrapping to two lines still stays centered. A genuinely long
  title may use leading alignment when that improves reading; keep its icon/title
  group coherent. Calling a card "editorial" or "compact" is not itself an exception.
- Short descriptions may also center. Keep long prose, lists, forms and structured
  data leading-aligned as appropriate; a long body alone need not uncenter its short
  heading. Independent actions retain their useful position in the card.
- Stat/KPI cards always center their content horizontally and vertically:
  center the icon, value, label, and supporting text as a balanced group, with
  centered text on desktop and mobile. Prefer a centered vertical stack; keep
  wrapping and equal peer sizing stable. This is the user's explicit design
  preference, not a rule for tables, forms or every card's prose. Only depart
  from it when the user explicitly requests a different stat-card alignment.
- Apply alignment at the shared card owner, with a deliberate long-copy variant
  where needed. Check actual group bounds, balanced insets and narrow wrapping;
  `text-align: center` alone does not center a flex/grid icon. Do not blanket-center
  all descendants or force every general card's body to the vertical midpoint.

## Forms And Tables

- Center the field name above the painted dropdown and center option labels in
  the menu. For the closed value, use the space beside the chevron by default.
  A wide variant may center the value on the whole field when it passes the
  [fit test for insets and icon clearance](components.md#centering-between-both-borders).
  Apply this preference on desktop and mobile unless explicitly overridden.
  Reserve space for chevrons and checkmarks, and verify both closed and open
  states in editors, dialogs and filter bars. Preserve readable wrapping,
  keyboard behavior and native platform behavior. Text inputs follow the same
  above-field label alignment. Left-align placeholders and entered values in
  freeform fields such as names, titles, search and notes. Keep helper prose
  left-aligned.
- Center above-field names consistently across a form, including text inputs,
  textareas, selects and date/time fields. Center on the actual field width,
  not its adjacent action buttons. Keep required markers with the name; counters
  and auxiliary actions must not push it off-center. Section headings, helper
  and validation prose, and captions beside checkboxes/radios/switches retain
  readable leading alignment. This is not blanket centering of form contents.
- Native date, time, datetime-local, month and week fields follow the same
  centered-label and centered-displayed-value preference, including empty and
  populated states on desktop and mobile. Preserve native editing, validation,
  keyboard and calendar behavior; do not replace a native picker just to center
  it. Verify rendering in the relevant browser engine: Chromium at a mobile
  viewport does not establish Safari/iOS picker behavior. State untested limits.
- Table/grid column headings are centered by default as the user's stated
  preference, including headings with sorting or filtering controls. Balance
  indicator space so the label remains visually centered. Center compact row
  values, badges and secondary lines on the same column axis as the heading.
  For long prose or comparable amounts, give the heading and every value the
  same leading or trailing edge and inset. Verify a populated row after fonts
  load. Compare the rendered text or control to its heading, including wrapped
  details and horizontally scrolled columns on narrow screens.
  When the user requests this across the site, update the relevant shared
  owners and in-scope consumers, including Admin and public variants, rather
  than applying an Articles-only override or a blanket centering selector.

## Alignment And Action Affordance

- Center standalone upload/media action groups horizontally within their owning
  image, card or panel by default, including “choose from media”, upload, replace
  and remove buttons beneath a preview. Center the group itself as well as each
  button's label/icon. Keep peer buttons together with a consistent gap; when
  they wrap on mobile, center each row and retain readable labels and touch
  targets. Repair the shared media/upload component and check its affected
  consumers. This user preference does not automatically recenter page-level
  toolbars, table row actions or unrelated form submission bars.
- `text-align: center` alone is not alignment proof: flex/grid content and native
  picker internals can remain off-center. Inspect actual layout and a rendered
  screenshot. Center a field label over the painted field itself, excluding any
  adjacent clear/reset/action button; balance calendar/chevron insets. Fix the
  shared component or layout owner rather than adding arbitrary offsets.
- For icon-only controls, center the glyph in both axes of the actual painted
  button and hit area, then check the button within its toolbar or surrounding
  frame. Inspect computed border-box sizes, padding, grid tracks and minimum
  sizes: a centered SVG can still sit off-center in a mismatched parent. Keep
  intrinsic SVG proportions and balanced insets; do not compensate for a broken
  layout with an arbitrary glyph translation. Verify disabled/loading variants
  and narrow viewports as relevant.
- For layered controls such as enhanced native selects, measure the painted
  field and overlaid hit area separately: their bounds must agree before
  centering labels or chevrons. A taller transparent button can look centered
  internally while its icon sinks below the visible field. Follow the
  [dropdown chevron geometry contract](components.md#dropdown-chevron-geometry)
  for inset, text clearance, shared ownership and responsive checks.
- When alignment is requested across a product, inspect the shared owners and
  representative public/Admin consumers, including open menus and dialogs.
  Fix proven shared causes at their owner rather than adding page-by-page
  offsets. Preserve intentional leading/trailing icons and left-aligned prose;
  report which surfaces were actually rendered instead of claiming exhaustive
  coverage from a source search alone.
- Size noninteractive legends and captions around their content, not inherited
  button hit-target heights. Remove excess reserved space without shrinking the
  primary visualization. Recheck wrapping, filters and alternate layers so a
  compact default does not cause clipping or unexpected layout shifts.
- Check three distinct relationships: content inside a control, peer controls
  beside one another, and the whole group inside its parent. When the user says
  "center" on a pictured action group, check the group's position in the card
  or section as well as its labels/icons. Centered text does not center a group.
  Use balanced surrounding space and a suitable group width; preserve readable
  alignment of nearby prose, labels and tables.
- Align the actual interactive boxes in a row. A select's label/helper wrapper
  is taller than the select itself; centering a neighboring upload button against
  that wrapper can visibly lift it. Use compatible control heights and align
  their edges within the existing design system. Check wrapping and responsive
  stacking; equal peer widths are appropriate when the design calls for them,
  not for every action. Do not generalize one screen's pixel dimensions.
- Make task actions such as upload, download and save visibly recognizable as
  controls, with the intended surface/border, padding, shape and focus treatment.
  A button class on an anchor does not prove it renders as a button: tag-specific
  CSS may supply only part of the appearance. Keep correct semantics, including
  real links for downloads/navigation and buttons for in-page actions; ordinary
  prose links need not become buttons. Inspect the rendered result and verify
  the relevant action still works after changing its element or styling.

## Spacing And Grouping

- Use the product's spacing scale by role: page gutters, panel padding, gaps
  between sections/groups, and gaps within a field/control group. Equivalent
  roles share an owner or token; different roles need not have identical gaps.
  Do not turn one screenshot's dimensions into a universal pixel requirement.
- Related labels, controls and helper text should read as one unit. Give separate
  groups more separation than their internal elements. Inspect transitions such
  as heading → notice → toolbar → editor: a roomy header does not excuse a notice
  touching the next label. Preserve the centered field-label preference above;
  spacing repairs must not silently change alignment conventions.
- Align peer panels and toolbars to their intended parent gutter. Measure the
  visible gaps and insets, accounting for combined margins, parent gap, line
  height, nested padding and empty/hidden elements before adding another offset.
  Repair the shared layout/component, not one page with arbitrary compensation.
- Size controls for the content: a short headline need not occupy a paragraph
  textarea, while long copy, validation text and translations need room to grow.
  Reduce wasted space without shrinking type or touch targets. Do not force equal
  card heights or padding when the content roles intentionally differ.
- At the affected desktop, tablet and mobile widths, inspect actual screenshots
  at readable size for both crowded and overly sparse regions. Check wrapped
  labels, action rows, banners and open/dirty form states. Re-render after the
  final edit; computed spacing values alone do not prove visual balance.

### Context: Admin/CMS Notice Before An Editing Toolbar

Applies when an editor stacks a page title/description, a status or environment
notice, then a design/page selector and save/preview/publish actions. It also
applies when that notice appears or disappears after a save or validation error.

- The notice's internal padding and the space after its painted boundary solve
  different problems. A comfortable notice can still touch the next field label.
  Inspect description → notice, notice → first label/toolbar, label → control,
  and toolbar → editor separately. Keep the label attached to its own control.
- Use the shared section-gap role for separate groups and the smaller field-gap
  role within a group. In the Coach CMS correction, 24 CSS px before/after the
  notice resolved the cramped join; this is evidence for that composition, not
  a mandatory value for other products or dense inline status messages.
- Account for parent `gap`, sibling margins, margin collapse, global resets and
  hidden/conditional elements before adding offsets. Repair the common shell
  or notice/toolbar owner; do not accumulate per-page padding overrides.
- If a new screenshot still shows a reportedly fixed join, first compare the
  current rendered route, build/source, viewport and notice state with the
  earlier capture. Measure and inspect a contextual current screenshot. Do not
  blame browser cache or declare the image stale without identifying evidence;
  say when the source of the older-looking image remains unknown.
- Verify the affected width and the wrapped toolbar state when that layout is
  touched. A notice-free state must not retain an empty notice-sized gap.
