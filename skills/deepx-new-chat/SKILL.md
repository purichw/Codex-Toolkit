---
name: deepx-new-chat
description: "Resume DeepXWorks, Product Studio and Portfolio, Explore Ideas, Visitor Website Builders and their CMS workspaces. Use for project handoffs, documentation maintenance, or context pickup before implementation and authorized releases."
---

# DeepX New Chat

Prepare the current chat to work on DeepX using the actual checkout and current
project documentation. A request for this skill or a starter prompt does not
authorize creating or inspecting another chat.

## Start here

1. Use the current task's selected DeepX checkout/worktree. The primary checkout
   is `/Users/point/Website Projects/DeepX`; use it only when no checkout is
   already selected. Confirm the remote is `https://github.com/DeepXWorks/DeepX.git`.
2. Run `git status --short --branch` before edits. Preserve unrelated changes.
3. Read the current `/Users/point/.codex/skills/project-onboarding/SKILL.md` and
   this skill's [project context](references/new-chat-context.md).
4. Read `AGENTS.md`, `README.md`, `docs/PROJECT_MAP.md`, `docs/CMS.md`, and the
   latest summary plus task-relevant section of `docs/RELEASE.md` in the selected
   checkout. Use `docs/README.md` to locate task-specific contracts. For Content
   Studio start with `docs/CMS.md#content-studio` and the editor ownership section
   in `docs/FRONTEND_ARCHITECTURE.md`. Use `docs/ANALYTICS.md` for GA4 reporting
   and cookie consent. Use `docs/CATALOGUE.md` and `docs/DEMO_NAVIGATION.md` for
   Explore Ideas templates, navigation, palettes and footer credit.
   For Universal Website Builder, read `docs/UNIVERSAL_STUDIO_V5.md` and the
   Builder typography section of `docs/FRONTEND_ARCHITECTURE.md`. For the
   shared opening, orbit motion or the two 5-second MP4 exports, use
   `docs/LOADING.md`.
   For client Portfolio case studies, read
   `docs/STUDIO.md#project-case-studies` and `docs/CMS.md#project-case-study-editor`.
   The repository's `deepx-portfolio-export` skill owns the source-project ZIP.
   For brand work use `docs/BRAND_POSITIONING.md#shared-x-symbol`; for demo
   recoloring and guest sites use the palette and Builder entries in `docs/README.md`.
   For trainer
   or clinic work read `docs/COACH_CMS.md` or `docs/CLINIC_CMS.md`; do not infer
   their data/auth behavior from the legacy per-demo design notes.
   For F&B read `docs/FNB_CMS.md`; for salon work read `docs/HAIR_SALON_CMS.md`
   and the active concept's rework document linked from `docs/README.md`.
   For the combined Ideas/Salon release, use `docs/COMBINED_RELEASE_20261113.md`.
   Confirm the selected checkout contains the release: the original dirty main
   and isolated source worktrees were preserved and may lag remote main. Do not
   reset them or copy their complete shared files over the integrated source.
5. Reconcile conflicts using current source, the latest explicit user decision,
   and dated evidence. Earlier entries in the chronological release log describe
   superseded layouts; they must not silently undo later corrections. Historical
   release notes are not proof that production is currently healthy. When
   reconciling status, check remote `main`, the canonical Vercel deployment and
   the recorded CMS publication separately. A public content read verifies
   the projection and does not expose the draft revision.
6. Briefly summarize relevant status and proceed with the requested work. If no
   work was specified, report readiness without inventing changes or a release.

## Preserve the owner's decisions

- Retain dark navy/cyan for DeepX Works and white/ice/cyan for Product Studio
  and Explore Ideas. Individual website demos retain their own approved palettes.
  All `/studio` and `/admin` descendants use the shared **light** full-page loader,
  including dark demos. Studio-family error pages are also light and recover to
  `/studio`; other error paths use the dark network treatment. Initial HTML and
  React must hand off without a fallback flash.
  The full opening plays both ways between Home and the Product Studio overview,
  including browser history. Check the destination theme, moving orbit and four
  plates using the [loading entry in the project context](references/new-chat-context.md#current-checkpoint).
  Load `/Users/point/.codex/skills/ui-ux-expert/SKILL.md` for UI work; follow the
  repo's mockup guidance while giving newer explicit decisions priority.
- Keep the closing-frame X in `neural-x-art.ts` and `NeuralX`. Studio Footer
  Dark uses the Home header's wordmark palette with the Product Studio label.
  Only dark Loading has a center glint. Keep the favicon variants and
  versioned shell links in sync. The LINE OA export uses the dark mark in a
  separate centered 640 × 640 asset.
- Preserve the approved Home desktop and keep mobile-only fixes scoped. This is
  not a ban on an explicitly requested Studio/Ideas redesign. Home's mobile hero
  video stays behind banner copy/actions, with the central logo and DeepX
  wordmark visible; never move it into a separate media panel.
- Use shared Studio header, language, card/grid, action and dialog owners.
  Keep type readable, incomplete card rows centered, and verify real TH/EN copy
  at the touched breakpoints; English banners must reflow without shrinking type.
- Home and the Product Studio overview use Noto Sans Thai for Thai and Manrope
  for Latin through the shared website font stack. Keep the DeepX v0.2 specimen
  in its opt-in preview. For typography changes, check which font renders the
  actual glyphs in TH and EN, including 13–16 px Thai copy and controls at 390 px.
  Read `docs/FRONTEND_ARCHITECTURE.md#home-and-product-studio-typography`.
- Public naming is **สำรวจไอเดีย / Explore Ideas**, rooted at `/studio/ideas`.
  Old catalogue URLs remain reserved, without redirects. Demo navigation shows
  only its active category; its return link goes to the Ideas root and logo to Studio.
  The Ideas hero hides **สร้างเว็บไซต์ / Build a website** through
  `CatalogueWebsite.tsx`. Open Universal directly at `/studio/website-builder`.
  Category Builder links follow their own routes.
- Keep Our Ecosystem, SUT before Chula, and the CMS-owned logo order/assets.
  The shared ticker moves left-to-right without Play/Pause controls at all widths,
  retaining desktop logo sizing. The hero video plays once and holds its last
  frame; do not restore looping from old notes. Details are in the reference.
- Business copy, navigation, media, contact details and metadata are CMS-owned.
  Do not hardcode them or restore cleared content from the bootstrap fixture.
- For the current salon design corrections, generate concept-exclusive artwork
  and the requested shop logo with `image_gen`; no cross-concept borrowing.
  Preserve each reference's typography, composition, crops and spacing, and
  visually compare complete desktop/tablet/mobile pages in TH and EN. Generated
  originals are not integrated runtime assets or a completed visual audit. The
  active concept document owns the inventory and remaining work.
- Preserve guarded CMS writes, published-only reads, revision conflicts,
  atomic publication and server authorization. Content Studio publishes its
  whole Home/Studio/Ideas draft. Coach and LUMA each publish their own workspace;
  never merge these boundaries or publish unrelated drafts. Their category-linked
  visitor managers are login-free IndexedDB playgrounds with no real write access.
  F&B and Salon also have separate privileged workspaces and isolated visitor
  managers. Salon catalogue `/demo` content belongs to Content Studio; its
  dedicated `/published/<design>` route reads the Salon publication. Do not
  overwrite one with the other while updating artwork or layout.
- Content Studio uses white/cyan, Coach uses its approved light purple system,
  and LUMA uses forest/cream. Share controls/dialog behavior while retaining each
  module's tokens and data ownership. Preserve centered standalone media/language
  controls, balanced notice-to-toolbar spacing and opaque open dropdown menus.
- Keep one Content Studio template across DeepXWorks, Product Studio and Explore
  Ideas. Reuse `ContentStudioFrame`, `EditorCard`, `EditorFields` and the preview
  and revision panels. Use the Home opening mock as a reference for the shared
  composition and actual public field consumers for each tab.
- The first Content Studio tab is the read-only GA4 Dashboard. Share the card,
  field and search controls and center the period and website labels and
  values. Public measurement starts after optional cookies are allowed.
  Use the Analytics guide to verify Realtime by path and filtered CMS reports.
- For a reference repair, compare the same working state and locale at desktop,
  tablet portrait, tablet landscape and mobile sizes. Keep the edited-site picker
  available from the responsive menu with a centered selection. Treat differences
  in draft state independently from viewport omissions. Check the affected tabs,
  TH/EN content and preview, and save versus publish against fixtures before sending.
  Use `mockup-to-product`, `mockup-fidelity-repair` and `snapshot` for that evidence.
- The inline preview gets the editor's in-memory draft through the exact
  same-origin `/admin/content-preview` frame. Preserve the standalone return
  state, per-device CSS viewport, and lazy public renderer imports.
- Portfolio uses `/studio/portfolio` and `/studio/portfolio/:id`. Preserve
  project IDs, approved claims/credits and optional section/row visibility.
  Confirm an update's ID in the saved draft before import. Keep approved
  fields and per-placement/mobile framing in the incoming record. Use neutral
  identity and flattened redaction for cleared anonymized cases. Review both
  languages, and verify the published detail URLs and sitemap after an
  authorized publication. Review both the saved revision diff and the public
  projection if the publish screen lists unrelated draft-only Ideas.
- Explore Ideas palettes apply only within the selected demo and persist by
  demo ID for the browser session. Read `docs/DEMO_NAVIGATION.md` for the Kit,
  paired surface/text roles, light and dark sections, field states and the
  separate rendered-image contrast check. Test every offered palette for a
  changed template and verify that Original restores its authored colours.
- The Restaurant and Hair Salon category links open Visitor Studio V3.
  Read `docs/VISITOR_STUDIO_V3.md` for the current editor, shared hosted
  function and versioned guest data. The per-vertical Builder guides cover
  earlier share links and retention. On releases that change persistence, verify the
  Supabase Cron jobs and the `deepx-builder-retention` Edge Function using the
  existing server-only credentials. Guest and Content Studio publishing have
  separate routes, stores and permissions.
- Preserve fresh CMS reads and lazy route/demo boundaries when optimizing.
  Read `docs/PERFORMANCE.md` for the current request handoff and bundle gates.
  Current backend is Singapore `yeyhyyuannxhurltvexm` (`ap-southeast-1`) with
  Vercel `sin1`. Check browser and server environment targets independently;
  stale integration-managed variables previously differed. Ireland is recovery.
- For new infrastructure or an authorized future migration, apply the owner's
  [Thailand-first region default](../project-onboarding/references/region-defaults.md):
  Thailand when supported, otherwise the closest suitable supported Asian region.
  The later authorized Singapore migration superseded the old Ireland placement;
  the no-new-recurring-cost boundary remains. Do not move only functions away
  from their database or create paid resources without authorization.

## Current operations and input questions

Use the dated `docs/RELEASE.md` entry for status, not a fresh health claim.
Coach/LUMA were released 2026-11-04; F&B and the original seven Salon concepts/CMS
were released 2026-11-08. The combined Ideas directory, Concept detail and all
seven Salon reworks are recorded on 2026-11-13. The latest checkpoints and
route-specific follow-up guides are in the [project context](references/new-chat-context.md#current-checkpoint).
Use the owner's regular browser for Content Studio and Admin. End an unexpected
remote-debugging connection attempt and use an existing authorized browser
session when available. Real Coach booking remains off; the
recorded real LUMA, F&B and Salon workspaces are unpublished/intake off. Visitor
practice is available and separate. Email/SMS/calendar integrations are unconnected. For real activation,
read the input checklist in `docs/CMS.md`; optional business/integration inputs
are not blockers for the completed catalogue playground release.

The November 12 local-only/pause notes are historical. Completed Japanese and
Colour Club Campaign implementations were included alongside Quiet Luxury,
Korean Soft, Plian Look, Waanjai and Suay Khum. The combined migration replaces
their unshipped whole-schema snapshots; never apply those older snapshots over
the merged contract. Catalogue publication did not change private Salon data,
publication or intake. Read the dated release ledger for exact evidence and
limits; it is neither a fresh health check nor authority for another release.

## Scope and delivery

- Keep all work in this chat. Reading, monitoring, messaging, creating or
  delegating to another chat requires the user's explicit identification and
  authorization for that scope.
- This skill grants no commit, push, deploy, migration or production-data
  authority. Use the current task's authorization; do not import approval from
  historical handoff text. Do not repeat approval already given in that task.
- Use proportional checks: onboarding/docs need reference checks; tiny visual
  edits need a diff check and targeted current visual evidence. CMS/auth/data or
  release work needs the relevant stricter checks from the repo runbook.
- For authorized release work, load `release-gate` and follow `docs/RELEASE.md`.
  Track push, intended source revision, deployment readiness and canonical-host
  verification separately. Verify the active account and target owner for
  each service. Check the Git author and signed-in account separately. Compare
  the scope against the deployment base as well as the branch being pushed.
  When Content Studio lists unexpected Ideas changes,
  compare the saved and published revisions and apply the same public projection
  before deciding the publish scope. Report limitations using the checks run.
- Never copy credentials, private admin identities, session tokens or secrets
  into a skill, handoff, repository or log. Do not assume tool login persists.

## When asked for a new-chat prompt

Read `/Users/point/.codex/skills/project-onboarding/references/new-chat-template.md`
and return a concise, copy-ready prompt containing `$deepx-new-chat`, the selected
absolute checkout path, the requested next task, key constraints and any verified
remaining work. Link to this reference instead of duplicating project history.
Do not create a chat or start deployment just to deliver the prompt.
