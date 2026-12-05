# Component Patterns And Behavior Contracts

Use existing project components first. The
[static gallery](../assets/component-gallery.html) is an optional visual specimen
using [fallback tokens](../tokens.css) plus a separate
[gallery base](../assets/gallery-base.css). It simulates some states; it is not
a production component library, complete accessibility example, or proof that
dialogs, tabs, menus and notifications work. Do not copy its inert markup verbatim.

Apply states that exist in the real contract, not every possible state to every
component. Type roles, card identity, field names, selects/date values and tables follow
[user-preferences.md](user-preferences.md). Accessibility thresholds live in
[accessibility-checks.md](accessibility-checks.md).

## Buttons And Action Links

Match hierarchy to decision scope; several independent objects can each have an
action without requiring deletion to reach "exactly one primary per view."
Use buttons for actions, anchors for navigation/downloads. Preserve accessible
names during loading and prevent duplicate operations, not all interaction.

Valid fallback typography (the font shorthand cannot end in `inherit`):
```css
.btn {
  font-family: inherit;
  font-size: var(--t-base);
  font-weight: 600;
  line-height: 1.3;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--s2);
  min-height: 44px;
  max-width: 100%;
  padding: var(--s3) var(--s5);
}
```
The 44px height is a comfort default, not the definition of WCAG AA.
Use the project's icon library for familiar tools, with tooltips where useful.
Center the label and icon vertically as a group inside the painted button. Check
actual loaded Thai/Latin text, line height and glyph bounds; `align-items: center`
alone is not proof of visual balance. Fix shared metrics/padding before adding
page-specific offsets. Keep the icon gap compact and consistent; do not stretch
a short label and arrow to opposite edges merely because the button is wide.
An intentional row-navigation pattern may use edge-aligned indicators.

Use a separate gap between neighboring buttons; let the action group wrap or
stack before controls collide. Verify the label/icon group, painted hit box, peer
row and whole group, including loading and icon-only variants when affected.
For compact card actions, check the full label and arrow within the button's own
painted edges with badges or metadata filling the same row. Keep both side insets
and enough space for the label and icon. Let neighboring content reflow or grow
the action when its supported label needs another line. Inspect default, hover
and keyboard focus with real copy after fonts load.

## Text Fields And Validation

Associate labels, hints and errors programmatically; placeholders are not labels.
Keep entered values through failure. Use appropriate type/inputmode/autocomplete.
A readonly value is not a disabled field, and an async request need not lock
the whole form. Test late responses without overwriting dirty inputs or focus.

Avoid fixed heights around labels/errors. Test actual long multilingual labels,
empty/populated native controls and text enlargement.
Match single-line input, select and date-trigger heights through the shared size
variant; different label/helper heights must not distort the controls themselves.
Check native date/select bounds in the relevant engine, not only a desktop resize.
Bound short reference/code fields to their expected format instead of stretching
them across the page. Let that bounded group stay centered when the composition
calls for it, while allowing full available width on narrow screens. Preserve
the project's value alignment and enough room for editing, icons and validation.
Long prose fields may need wider/taller geometry; uniformity is not one size for
every kind of input. Use concise format hints, not sample sentences as labels.
Validation timing must serve correction, not interrupt every keystroke.
GOV.UK's [validation guidance](https://design-system.service.gov.uk/patterns/validation/)
distinguishes invalid input from service problems; do not tell users to fix a
field when the server is unavailable. Its [error summary](https://design-system.service.gov.uk/components/error-summary/)
pairs navigable summary errors with field messages. Adapt that pattern to the
product rather than importing GOV.UK's exact wording or blanket summary rule.

## Selects, Choices And Switches

Prefer native elements or the project's tested primitive. A custom combobox,
listbox and action menu have different keyboard/selection contracts; a generic
div menu plus arrow keys is not interchangeable with all three.
Preserve value/label association, selection, escape/dismissal and focus behavior.
Test open and closed states; centered native text does not prove popup alignment.
Keep checkbox/radio/switch captions leading-aligned. Use a switch when the on/off
meaning and commit behavior are clear; do not replace a mutually exclusive radio
group just because switches look cleaner.

Keep the full selected value available at narrow widths through a wider trigger,
wrapping, or a readable value beside the field. Align the search field and its
peer triggers through the same control size and visual treatment. When a long
option set becomes hard to scan, use grouping or search with a tested primitive.
Keep the panel within the visible viewport, make its last option reachable, and
exercise selection, dismissal and focus return.

### Dropdown Chevron Geometry

- The painted trigger owns the arrow, its slot and padding. Position it against
  that trigger's border box, not the outer label/helper wrapper. Center it
  vertically and keep a consistent inset from the trailing inner edge, using
  the shared control spacing token. No part of the glyph may escape the field
  or appear pushed against its border.
- By default, center the selected value in the space from the opposite inner
  border to the chevron's text-facing edge. Give the text equal clearance at
  both ends of that space. Use the fit test below when the value should align
  with the center of a wide control. Keep the arrow in its slot as values
  change, and keep narrow controls within their layout.
- Render one indicator: use the native arrow, or suppress its visual appearance
  when supplying a custom chevron. Preserve native semantics and keyboard/touch
  behavior. Reuse the shared select/trigger rather than drawing a new arrow per
  page or per day/month/year field.
- An overlaid control's hit area must match the visible field. Inspect border-box
  bounds, icon bounds and computed insets before changing offsets. Fix the sizing
  or positioning owner; do not hide the defect with clipping or page-specific
  nudges. Centering an icon inside the wrong wrapper is still a failure.
- Verify the chosen label axis and the affected closed/open, populated/long-value
  and disabled states at desktop and narrow mobile widths, including the narrowest
  date-picker/filter variant in scope. Check the relevant engine for native
  controls. Arrows must remain inside the field, vertically centered, consistently
  inset across peer controls and clear of the text.

#### Centering Between Both Borders

Use this check for a closed dropdown or horizontal button with one edge icon
when the design calls for the label to share the control's center. Measure the
actual control at the width it receives in its layout.

- `W` is the distance between the inner borders. `L` is the unwrapped width
  of the widest supported label after fonts load. Check the supported languages
  and text sizes, including placeholders or alternate button labels where applicable.
- `P` is the minimum text inset, using the larger inset if the two sides
  differ. `R` is the distance from the icon-side inner border to the
  text-facing edge of the icon, its slot, or its hit area, whichever is
  closest to the text. `G` is the component's usual gap on the text side of
  that edge.
- Centering between both borders is available when
  `W >= L + 2 * max(P, R + G)`. This reserves the same space on each side of the
  label. Anchor the icon to its own inset. At smaller widths, center in the
  space beside the icon and preserve access to the full label.

For a 120 CSS px label with a 16 px chevron, a 12 px end inset, and an 8 px
gap, the inner width needs to reach 192 px if the normal text inset is at most
36 px. At 184 px, a fully centered label would leave 4 px next to the chevron.

Choose this variant for the available control width and keep the same center as
values change. Check the longest label, narrow containers and enlarged text.
Use equal inline reservations when implementing full centering and check
leading/trailing placement in RTL. This fit test is the user's alignment
preference. Carbon sizes dropdowns to their context, and WCAG covers text
resizing through 200%. [Carbon dropdown guidance](https://www.carbondesignsystem.com/building-blocks/core/components/dropdown/guidelines#width) ·
[WCAG Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## Cards

Use for distinct repeated objects or genuinely framed tools, not every section.
Let text determine height; stabilize media aspect ratio and shared peer tracks.
Equal peer geometry does not justify clipping meaningful content.
A link card must not produce nested interactive controls or obscure its action.
Loading placeholders should approximate content geometry without impersonating
real content. Center icons and short headings on one shared axis; a two-line
short title still belongs in this treatment. Long titles may use a coherent
leading-aligned variant. Keep long prose, lists and data readable rather than
centering the entire card. KPI cards retain full group centering. See
[card preferences](user-preferences.md#card-icon-and-heading) for exceptions;
implement them at the shared owner.

Give a card one primary title. Make useful alternate names secondary and put
format, version or variant in concise metadata. Distinguish passive badges from
interactive filters. Consolidate repeated visible labels while preserving useful
search terms and source metadata.

## Filters And Result Lists

- Check the category group at an intermediate width and the narrowest supported
  width with real labels. If choices move out of view, provide a clear way to
  reach them, such as a visible “Show all” control or a discoverable scrolling
  rail. Keep the current selection identifiable when the group collapses.
- Place reset near the filters or result heading. When active filters return
  no matches, put a reset action with the empty-state message and check that a
  user can resume from the search or filter controls.
- Delay a representative filter or paging request. Keep the populated area
  stable with a comparable placeholder or the last valid results marked as
  updating. Retain data only within the same authorized context and keep actions
  that depend on fresh results unavailable until the response arrives.
  Distinguish first load, refresh, no matches, and failure.

## Banners And Carousels

Share banner anatomy, spacing and media treatment; keep static and carousel
behavior as deliberate variants. Use the existing carousel owner for gestures,
active slide and controls rather than separate page implementations.

- Exercise horizontal touch swipes without trapping vertical page scrolling or
  turning a drag into a CTA click. Verify buttons, keyboard/focus and active-slide
  indicators agree after manual navigation; a screenshot cannot prove this.
- When autoplay exists, provide usable pause/resume and respect reduced motion.
  Check that manual interaction and rerenders do not silently restart a paused
  carousel or create competing timers. Timing and indicator style are product
  settings, not universal values copied from one project.
- Controls must fit an existing safe area or deliberate overlay without adding
  height to the banner solely for the controls. Do not cover copy, CTAs or key
  imagery, clip focus rings, or shrink touch targets to force a fit. Verify the
  mobile composition separately and preserve the content-driven media/layout
  rules in [responsive guidance](responsive-web-design.md#content-banners-and-sticky-regions).

## Modal Dialogs

Use the established dialog primitive and verify actual focus containment,
background inertness, Escape, accessible title, reachable long content, close
action and appropriate focus return. Backdrop dismissal is a product decision,
not a universal requirement, especially with unsaved work.
Do not mark a static specimen `aria-modal="true"` without modal behavior.
The [WAI-ARIA dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
describes these contracts and context-sensitive initial/return focus.
The gallery frame grows with content only to display the specimen; a production
dialog needs bounded viewport height and a usable scrolling region.

When a dialog contains a dismissible picker such as a slide selector, exercise
Escape from the focused picker. Close that layer first, keep the dialog and its
current selection, and return focus to the picker trigger. Check the dialog's
own dismissal separately.

## File And Media Previews

- Choose thumbnail crop by content role. Fit reference sheets and diagrams so
  required labels and rows remain visible. Keep intentional photo crops. If a
  fitted preview is too small to read, provide a larger view with local
  scrolling and a way back to fit. Check that zoom leaves the page width stable.
- Render supported documents for reading. Preserve headings, lists and tables
  in Markdown through a safe renderer, and surface useful labels and totals for
  structured reports. Leave raw detail available where the task requires it.
  Treat file contents as untrusted and preserve access to the original file.
- For archives and other file collections, keep list access and download
  reachable when a member opens. Keep list and preview together when space
  permits. In a narrow view, give the detail a clear return to the list and
  restore the prior item and focus. Verify this with a long list.
- Give a standalone audio player a width suited to its controls and playback
  task. Bound it in a wide panel when a full-width player overwhelms nearby
  content. Verify that it loads and its essential controls remain visible and
  operable beside any file actions.

## Navigation

Primary navigation needs readable type proportional to the page, following
[type roles](user-preferences.md#readable-type-by-role). A header that fits only
after shrinking its labels needs a spacing, grouping or breakpoint repair.
Keep label scale coherent in dropdowns/drawers, with room for icons and focus.

## Tabs

Use links for navigation, tabs for switching related panels. Real tabs need
selection state, panel association and the correct keyboard model. Test focus
and activation rather than adding tab roles to inert text.
Wrap, scroll or change the navigation pattern deliberately when labels no
longer fit; do not hide destinations behind page-level overflow clipping.

## Tables

Preserve table semantics: styling a `td` as grid/flex can break column geometry.
Style an inner wrapper when needed. Center headers including balanced sort
indicators; align body numbers for comparison and text for reading.
Keep units, freshness, selection scope and actions visible where needed.
Row density, vertical rules, zebra stripes and sticky headers are contextual.
Verify empty/loading/error states, sorting, selection and keyboard access when
those capabilities exist. Use a local scroll container for genuinely wide data,
with discoverability and focus visibility; never hide page overflow as a fix.

## Status, Toasts And Progress

Status text must remain readable on its actual composited fill. Use words/icons
as well as hue. If a chip is removable, its remove control needs a usable target
and an accessible name.

Notifications must reflow at narrow widths and longer translations. Use live
regions appropriate to urgency without announcing every static gallery item.
Do not auto-dismiss an important error or sole recovery action. Timing, stacking,
pause and dismissal depend on content and task, not a universal four-second rule.

Use determinate progress only when the amount is known; announce meaningful
progress without excessive updates. Skeletons/spinners are options, not required
for every load. Reduced motion must preserve a clear loading status when motion
stops. A simulated skeleton proves neither request handling nor loading recovery.

## Verification Boundary

Use the real app's rendered states and behavior for delivery. Build a gallery
only when requested or a shared-component change makes it useful. Copy visual
patterns selectively, preserve the framework's APIs, and test affected consumers.
