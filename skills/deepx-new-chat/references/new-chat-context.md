# DeepX project context

Updated 2026-12-21 (Asia/Bangkok) for Explore Ideas and the shared opening.
Use this map to find current source and contracts. The repository's release log records
exact source, deployment, and verification evidence.

## Current checkpoint

Use the latest applicable entry in `docs/RELEASE.md` for the checked source
revision and deployment. Recheck GitHub `main`, the canonical Vercel target
and any relevant CMS publication separately for a live status question.

The Explore Ideas hero shows the category and guide controls. Universal
Website Builder opens at `/studio/website-builder`. The full opening plays
in both directions between Home and Product Studio, with the destination
theme and a moving orbit around the logo. The release record owns the dated
checks for those changes. It also records the November 29 LINEVOLT HOME and
GA4 milestones.

| Work | Start in the selected repository |
| --- | --- |
| Closing-frame X, Studio Footer Dark and LINE OA export | `docs/BRAND_POSITIONING.md#shared-x-symbol`, `docs/ERRORS.md` |
| Home–Studio opening, glass plates, orbit and 5-second MP4s | `docs/LOADING.md#visual-and-motion-rules`, `docs/LOADING.md#fixed-duration-loading-mp4-exports` |
| Universal Builder direct access and Ideas button | `docs/UNIVERSAL_STUDIO_V5.md`, `docs/CATALOGUE.md#universal-website-builder-access` |
| Portfolio case ZIP, approved images, independent framing and saved revision | `docs/STUDIO.md#project-case-studies`, `docs/CMS.md#import-a-portfolio-zip`, `skills/deepx-portfolio-export/` |
| Palette Kit across live demos | `docs/DEMO_NAVIGATION.md#colour-preview-on-explore-ideas-demos` |
| LINEVOLT HOME, Studio navigation and shared footer credit | `docs/CATALOGUE.md`, `docs/CMS.md#home--local-services`, `docs/DEMO_NAVIGATION.md#shared-footer-credit` |
| GA4 cookie choice, Realtime and signed-in reports | `docs/ANALYTICS.md` |
| Current guest editor, shared hosted API and earlier share links | `docs/VISITOR_STUDIO_V3.md`, `docs/RESTAURANT_BUILDER.md`, `docs/HAIR_SALON_BUILDER.md` |

## Recorded combined release — 2026-11-13

The first November 13 release deployed the Ideas category directory, shared
detail pages for 50 Concepts and seven Salon reworks in runtime
`46aa58f15135b97c4055c83af9b4bccc8facca22`. Later v54 hid the three unfinished
categories and their items.
Content Studio revision 52 publishes the guarded catalogue changes. The exact
deployment, canonical smoke, recovery and evidence limits belong in
`docs/RELEASE.md`; shared-file decisions belong in `docs/COMBINED_RELEASE_20261113.md`.
All 216 changed media files matched deployed bytes/hashes; the release recorded
201 tests, 74 route/status checks and merged-source/browser evidence. These are
dated results, not an instruction to repeat every check for a small follow-up.

The release worktree is
`/Users/point/Website Projects/DeepX/artifacts/combined-release-20261113`, branch
`codex/combined-release-20261113`. Its recorded documentation closeout is `8e18bf1`.
Original main at `f4eb24a` and the isolated source worktrees remain dirty and were
deliberately preserved. Check HEAD/status before selecting an edit target; a dirty
old checkout is not evidence that its changes are absent from production. Do not
reset, overwrite or bulk-copy these worktrees. Future source starts from the
integrated revision while preserving any newer edits.

The earlier Japanese/Colour Club pause was superseded by their completed isolated
implementations. Colour Club uses `ColourClubCampaign.tsx`, not the older paused
ColourClubSections preparation. One applied migration,
`20261113090000_combined_ideas_salon_schema.sql`, unions Concept `detailMedia`
and the Salon optional fields. Do not apply the isolated whole-schema snapshots
generated against the older base. Catalogue revision 52 did not modify private
Salon records, publication or intake; original source QA and live RPC proof are
distinct from a newly authenticated browser CMS journey, which was not repeated.

Use the nine artwork manifests linked from `docs/ASSETS.md` and each concept's
contract before regenerating anything. New art remains concept-exclusive, with
exact existing art reused only where it matches the intended concept. Keep the
white Studio switcher, reference composition, native TH/EN type and crops.
Historical local fixtures and screenshots are provenance, not production input.
This completed release grants no standing push/deploy or cross-chat authority.

## Project and services

- Primary checkout: `/Users/point/Website Projects/DeepX`.
- Repository: `https://github.com/DeepXWorks/DeepX.git`; primary branch `main`.
- Public site: `https://deepxworks.com`; Content Studio: `/admin`, Coach:
  `/admin/coach`, LUMA: `/admin/clinic`, F&B: `/admin/fnb`, Salon: `/admin/salon`.
- `deepxsolution.com`, `www.deepxsolution.com` and `deepxtech.vercel.app` are legacy aliases with
  permanent 308 redirects to the canonical domain, preserving path and query.
- Vercel scope/project: `purich-w/deepx`.
- Active Supabase project: `yeyhyyuannxhurltvexm` at
  `https://yeyhyyuannxhurltvexm.supabase.co`, region `ap-southeast-1` (Singapore).
  Vercel functions use `sin1`; use the current release record for the exact
  deployed function inventory and region verification.
- Recorded Auth configuration uses the canonical Site URL and exact
  `https://deepxworks.com/admin` redirect, with the documented localhost callbacks.
  Verify current settings for auth/domain work. Sessions do not migrate between
  origins or Supabase projects; never copy tokens to bypass a fresh sign-in.
- Ireland `mgvgldzqjcsedombmrxr` remains intact for recovery;
  `yazamwbukbtetzqmqcpm` is earlier history, not the current target. Glenonchy is
  separate. Public/build reads use `VITE_SUPABASE_URL` /
  `VITE_SUPABASE_PUBLISHABLE_KEY`; privileged APIs also consume server-only
  `SUPABASE_URL` / `SUPABASE_SERVICE_ROLE_KEY`. The 2026-11-04 release corrected
  stale server configuration to Singapore. Verify both sets for infra work. Read
  `docs/SUPABASE_PROVENANCE.md` before investigating or changing integrations;
  do not remove unrelated resources based on a shared organization name.

The owner first declined a new paid Supabase organization, then supplied a new
Singapore project and explicitly authorized migration/cutover on 2026-11-03.
Content, drafts/history, Auth and media migrated from Ireland; the original
Ireland project is retained for recovery. The Sydney project offered briefly
was superseded, not the destination. See `docs/SUPABASE_SINGAPORE_MIGRATION.md`.
The no-new-recurring-cost decision remains; do not create a paid plan or remove
recovery resources. Static assets still use Vercel's delivery network.

On 2026-11-03 the owner set a cross-project default: select **Thailand first**,
otherwise the closest suitable supported **Asian region to Thailand**, with
backend and database placed near each other. Follow the shared
[region policy](../../project-onboarding/references/region-defaults.md) for new
resources or an authorized migration. It does not authorize new infrastructure
changes, billing, project deletion/pause or a new credential change now.

DeepX turns AI/data research into usable enterprise solutions, with project-based
research collaboration and a path toward reusable products. The Business Model
Canvas is in `docs/PROJECT_BRIEF.md`. “Deep Tech” is the category, not another brand.
Do not invent client claims, partnerships or performance metrics.

## Product routes and content

| Surface | Current route / contract |
| --- | --- |
| DeepXWorks | `/`, dark corporate site, Architect of Digital Experiences |
| Product Studio | `/studio`, white software-house wing |
| Client Portfolio | `/studio/portfolio` and `/studio/portfolio/:id`, published content and per-case visibility |
| สำรวจไอเดีย / Explore Ideas | `/studio/ideas`, shared white Studio shell |
| Category listing | `/studio/ideas/:categorySlug` |
| Shared Concept detail | `/studio/ideas/:categorySlug/:ideaSlug` |
| Interactive website Concept | The valid item's `/demo` suffix, when enabled |
| Universal Website Builder | `/studio/website-builder`, direct entry and browser drafts on the hosted site |
| Visitor Studio V3 | `/studio/ideas/food-and-beverage/builder` and `/studio/ideas/hair-salons/builder`, guest drafts with version-specific storage |
| V3 published preview | `/studio/website-builder/preview?public=…`, read-only temporary snapshot. Earlier links use their existing handlers. |
| Content Studio | `/admin`, one guarded Home/Studio/Ideas draft/publication workspace |
| GA4 Dashboard | First tab under `/admin`, read-only reports through guarded `/api/analytics` |
| Coach CMS | `/admin/coach`, nine pages and separate content/operations |
| LUMA CMS | `/admin/clinic`, fourteen pages and separate role-scoped content/operations |
| Visitor Coach manager | `/studio/ideas/fitness-trainer/cms`, local IndexedDB |
| Visitor LUMA manager | `/studio/ideas/beauty-clinics/cms`, separate local IndexedDB |
| F&B CMS | `/admin/fnb`, twelve pages and separate privileged workspace |
| Visitor F&B managers | `/studio/ideas/food-and-beverage/cms`, `/studio/ideas/bars/cms`, `/studio/ideas/cafes/cms`; isolated browser-local practice |
| Salon CMS | `/admin/salon`, twelve pages and separate privileged workspace |
| Visitor Salon manager | `/studio/ideas/hair-salons/cms`, isolated local IndexedDB |
| Managed Salon publication | `/studio/ideas/hair-salons/published/<design>`, dedicated immutable public snapshot |

The canonical clinic category is plural `beauty-clinics`, defined in
`src/catalogue/routes.ts`. Match manager/preview/site routes before generic Ideas
item routes; preserve their noindex/no-store rules. The old manager CTA in
category heroes is paused. Restaurant and Hair Salon have separate Visitor
Builder entries. F&B/Salon manager routes also resolve before generic Ideas
routes. Salon catalogue `/demo` routes read
their individual Content Studio concepts; dedicated `/published/<design>` routes
read the Salon workspace publication. Keep those ownership boundaries separate.

The owner reserved `/catalogue` and `/studio/catalogue` for possible future use:
**do not add redirects or Ideas aliases there**. Internal `catalogue` code/schema
names remain valid. Preserve search/filter query state and category membership.
Invalid, private, disabled or mismatched public item routes return real HTTP 404.
Parent idea pages are discoverable; demos are `noindex,follow` and excluded from
the sitemap. SEO setup never guarantees immediate Google indexing or ranking.

Portfolio cards use the project's actual status. Use
`skills/deepx-portfolio-export` in the repository and
`docs/CMS.md#import-a-portfolio-zip` for the stable-ID import and preview.
The owner can frame the cover separately in each card and hero location, and
configure thumbnails independently. Review the whole shared draft before
publishing. Enabled Portfolio pages use request-time metadata and sitemap URLs.

The 2026-11-02 publication includes four Fitness demos (Private, Active, Everyday,
Rhythm) and seven Beauty demos (Editorial, International, Personal, Private,
Future, Open, Botanical). The repeated “Beauty 5” requests produced separate
Future and Open concepts; preserve both. These are CMS-editable fictional website
demonstrations, not real client testimonials. The later Coach/LUMA release adds
working managers and isolated visitor booking/enquiry practice. Real intake stays
off until configured. Preserve existing Concept disclosures without adding a new
“Mock” label to the managers. Actual enabled records/counts come from CMS.

Per-demo entries preserve dated private-draft/local QA checkpoints. Use the newest
applicable `docs/RELEASE.md` entry and current source/data to resolve status,
not those historical labels. Release evidence
does not grant authorization for a new release or establish future health.

## Architecture and source owners

React 19 + TypeScript + Vite serve the Home, Studio, Ideas and demo route families
with a shared Supabase CMS. Live pages and explicit draft preview share renderers.
Catalogue HTML/SEO and sitemap use fresh-content Vercel functions; Home/Studio
metadata is generated at build time.

| Area | Source / reference |
| --- | --- |
| Setup and operating constraints | `AGENTS.md`, `README.md`, `docs/README.md`, `package.json` |
| Architecture, routes and interactions | `docs/PROJECT_MAP.md` |
| Public rendering, navigation and dialogs | `src/App.tsx` |
| Route entry and lazy modules | `src/main.tsx` |
| Validated content contract and published fetch | `src/content.ts` |
| Content Studio across Home, Studio and Ideas | `src/cms/ContentStudioFrame.tsx`, `EditorCard.tsx`, `EditorFields.tsx`, `HomeOpeningEditor.tsx`; `docs/CMS.md#content-studio` |
| Private draft preview, revision and review | `src/cms/CmsApp.tsx`, `DraftPreview.tsx`, `PublicationReview.tsx`; `docs/FRONTEND_ARCHITECTURE.md#content-studio-editor` |
| Studio and shared product UI | `src/studio/`, `src/components/ProductHeader.tsx`, `ProductCard.tsx`, `product-theme.css`; `docs/STUDIO.md` |
| Ideas routing, search/filter and CMS schema | `src/catalogue/`, `docs/CATALOGUE.md` |
| Ideas category directory | `src/catalogue/IdeasDirectory.tsx`, `ideas-directory.css`, `CatalogueWebsite.tsx`; `docs/IDEAS_HOME.md`, `docs/IDEAS_DIRECTORY_QA.md` |
| Universal Builder workspace and public entry | `src/universal-studio/`, `src/catalogue/CatalogueWebsite.tsx`, `docs/UNIVERSAL_STUDIO_V5.md` |
| Shared rails | `src/catalogue/IdeasRail.tsx`, `src/components/Rail.tsx`, `rail-model.ts`; reachable endpoint/dot behavior |
| Shared Concept detail | `src/catalogue/ConceptDetail.tsx`, `ConceptSummary.tsx`, `detail-media.ts`, `concept-detail.css`; `docs/CONCEPT_DETAIL.md`, `docs/IDEAS_REFRESH_QA.md` |
| Category-only demo navigation | `src/catalogue/DemoShowcase.tsx`, `demo-navigation.ts`, `demo-showcase.css`; `docs/DEMO_NAVIGATION.md` |
| Eleven website demo renderers | `src/demos/`; relevant `docs/FITNESS_*DEMO.md` / `docs/BEAUTY_*DEMO.md` |
| Initial HTML/React loading handoff | `scripts/boot-html.tsx`, `scripts/boot-script.ts`, `src/components/loading-model.ts`, `loading-screen.css`; `docs/LOADING.md` |
| Shared error UI and real HTTP status | `src/errors/`, `server/error-*.ts`, `api/error.mjs`; `docs/ERRORS.md` |
| Fresh public HTML/SEO and sitemap | `scripts/catalogue-seo.ts`, `server/catalogue-handler.ts`, `server/sitemap-handler.ts`; `docs/SEO.md` |
| Route assets and regression gate | `scripts/route-preloads.mjs`, `scripts/check-route-bundles.mjs`; `docs/PERFORMANCE.md` |
| Brand, breakpoints and layout | `src/styles.css` |
| Video/poster rendering and playback | `src/components/HeroMedia.tsx` |
| Mobile ecosystem ticker / other rails | `src/components/PartnerTicker.tsx`, `src/components/Rail.tsx` |
| Shared CTA and detail actions | `src/components/Action.tsx` |
| Auth, content editor and draft/publication | `src/cms/`, `docs/CMS.md` |
| Trainer manager, booking and isolated playground | `src/coach/`, `server/coach-booking-handler.ts`, `api/coach-booking.mjs`; `docs/COACH_CMS.md` |
| Clinic manager, roles, enquiries and media | `src/clinic/`, `server/clinic-handler.ts`, `api/clinic.mjs`; `docs/CLINIC_CMS.md` |
| F&B manager, menus, reception and isolated practice | `src/fnb/`, `server/fnb-handler.ts`, `api/fnb.mjs`; `docs/FNB_CMS.md` |
| Salon concepts and CMS | `src/hair-salons/`, `src/salon-cms/`, `server/salon-handler.ts`, `api/salon.mjs`; `docs/HAIR_SALON_CMS.md` |
| Seven Salon reworks | `docs/README.md` indexes each design contract; `docs/HAIR_SALON_CMS.md` maps composition/managed consumers; `docs/COMBINED_RELEASE_20261113.md` owns integration |
| Shared form/popup behavior | `src/components/Select.tsx`, `form-controls.css`, `Modal.tsx`, `Action.tsx`; `docs/FORM_CONTROLS.md` |
| Schema, RLS and guarded RPCs | `supabase/migrations/`, `supabase/tests/` |
| Asset provenance and original mockups | `docs/ASSETS.md`, `docs/references/` |
| Deployment workflow and dated evidence | `docs/RELEASE.md` |

`supabase/content/initial-content.json` is a historical bootstrap/local fixture,
not a production fallback. `dist/` is generated output; never hand-edit it.
`artifacts/` holds ignored QA evidence, so it may be absent in another checkout.

## Accepted visual behavior

These details reflect the latest accepted layout in the docs at reconciliation.
Preserve the intent; inspect current selectors before editing measured values.

- Home desktop is approved and protected from unrelated redesign. Keep mobile
  fixes inside their breakpoint; verify desktop if shared CSS can affect it.
  Later explicit Studio/Ideas redesigns supersede their own earlier compositions.
- Thai is the default with an English switch and stored locale preference.
  Keep translations, readable Thai wrapping and shared centered action styling.
  Process steps and application card headings use the accepted centered layout.
- Hero media is a background **inside the banner behind copy and actions**.
  Autoplay is muted and inline, plays once and holds its last frame, without controls. Desktop/tablet
  retain full-banner cover. At up to 600px, the 16:9 video frame is 170% width,
  centered horizontally at 50% of banner height, cropping empty sides while
  retaining the central logo and DeepX wordmark. No separate video panel.
- The mobile banner follows content height: no forced 640px minimum and a 33px
  action-to-expertise gap. Do not restore the large blank band below the buttons.
- Hero playback pauses offscreen/in hidden tabs and resumes only before it ends;
  scrolling back does not replay a completed video. Refresh starts it again.
  Reduced motion uses the poster/static fallback. CMS still owns media URLs.
- Our Ecosystem remains visible. Current approved order: SUT, Chula, KMUTT,
  NSTDA, NRCT, AWS, Microsoft, Google Cloud. The supplied SUT asset leads Chula;
  published CMS records, not a component array, own order, links and assets.
- At every width the shared logo ticker moves **left-to-right at 32px/s**, measuring a
  complete sequence for duration. There is **no Play/Pause button or reserved
  control gap**. Keep hover pause, stable keyboard-accessible original links,
  hidden duplicate links, reduced-motion static layout and visibility pause.
  Desktop retains its prior logo-cell sizing; other carousels are unaffected.
- Four industry images use owner-supplied manufacturing, logistics, smart
  agriculture and government/research visuals. Refer to asset provenance and
  current CMS media; do not replace them with earlier mockup placeholders.

For Studio/Ideas and demo work:

- Reuse `ProductHeader`/brand/language, `ProductCard`/grid and existing actions,
  dialogs and rails. Follow Home's readable scale and alignment rather than
  shrinking navigation/body text to fit. Incomplete grid rows stay centered.
- Preserve the shared white Concept detail and Ideas index compositions in
  their owner docs. English copy often occupies more space: inspect real TH/EN
  banners, headings, cards and CTAs, allowing reflow instead of clipping or tiny
  text. `docs/ENGLISH_LAYOUT_QA.md` is prior evidence, not a substitute for current QA.
- The white Studio demo bar lists enabled demos only in the active CMS category,
  in CMS order, numbered from 01 per category. Previous/next stop at endpoints.
  Its logo goes to `/studio`; “สำรวจไอเดีย / Explore Ideas” goes to the main
  `/studio/ideas`, including draft-preview routing. Sticky headers/anchors use
  the measured bar height. Each demo keeps its own visual identity beneath it.
- All `/studio` and `/admin` descendants use light full-page loading, even navy/black demos.
  Home and future dark routes outside Studio use dark loading; register other
  future light route families centrally. Never infer theme from OS preference.
  Shared boot HTML/critical CSS precede first paint; `BootHandoff` removes it only
  when React commits, preventing a flash of SEO fallback. Preserve no-JS and
  script-failure recovery, reduced motion and actual stages, without fake progress
  percentages or artificial waiting. Studio-family errors use the light wave
  theme and recover to `/studio`; other errors use dark network visuals and
  recover to `/`. Preserve real status and noindex independently of the loader.
- Content Studio keeps white/ice/cyan. Coach CMS has its later approved light
  purple design; LUMA CMS has forest/cream. Reuse behavior, not one palette across
  all managers. TH/EN and standalone media actions center within their own panel.
  Notice-to-toolbar/first-label gaps need their own spacing, independent of notice
  padding. Long copy and editable fields retain sensible reading alignment.
- Native select menus paint an opaque surface independently of transparent
  triggers. Keep a balanced inset for their one chevron. Shared panel dialogs and
  `Action.Button` own booking receipts, close controls and return-to-manager links;
  preserve dirty-form confirmation, nested focus and scroll restoration.

## CMS and data contracts

- Public users read published content only. Signing in never grants admin rights
  by itself: privileged RPCs check confirmed identities against the server-owned
  allowlist. Private admin identities and audit records must stay private.
- Preserve server drafts, expected-revision checks, immutable snapshots,
  authenticated actor attribution and atomic publication. Do not substitute
  direct browser table writes for guarded RPCs.
- Home, Studio, Ideas and website demos share one draft. Publish applies the
  complete saved Content Studio document, not just its selected page. Coach and
  LUMA each have separate workspace/publication boundaries. Managed publications
  can replace demo copy via their adapters; catalogue identity/covers remain in
  Content Studio. A manager with no publication retains legacy public demo copy.
- Clearing an optional field keeps it empty. Removing a draft record affects
  public content only after publication; preserve unpublished records/history.
- Every editable field must have a real consumer. Keep `docs/CMS.md` coverage
  aligned with schema and renderer changes. Shared components should retain
  equivalent behavior in live and draft preview contexts.
- Show the workspace's actual draft and published revisions. Site and language
  selection preserve local edits; comparison reads published content and the
  save and publish RPCs remain distinct. The preview renders the in-memory draft
  in a same-origin frame at 1280, 768 or 390 CSS pixels. The standalone frame
  route offers a return link. Keep public bundles independently lazy.
- Content Studio images use `cms-media` (JPEG/PNG/WebP, 5 MiB); MP4 uses `cms-video`
  (30 MiB). Uploads are publicly accessible immediately. Replacements get new
  paths; do not upload private data there. Coach has public image metadata and
  guarded archival. LUMA separates `clinic-media` from private `clinic-evidence`,
  with role-checked signed URLs and rights/usage metadata. LUMA real uploads cap
  at 3 MiB (8 MiB in playground); private evidence also accepts PDF. Never expose
  evidence via a public URL or copy another module's upload limits blindly.
- Use append-only migrations and inspect target/history before application.
  Never reset the remote database. Do not expose service keys in Vite/browser code.
- Runtime body content reads the CMS. Home/Studio SEO/social metadata is built
  at deployment, so changes there need a rebuild. Ideas SEO/HTML and sitemap
  read current published content at request time. CMS publication does not deploy.
  Do not silently rewrite CMS contact information because the domain changed.

### Manager state and user inputs

The 2026-11-04 release deployed nine Coach and fourteen LUMA pages, verified the
production owner session and LUMA real save/reload/storage boundaries. Earlier
requests for login, Chrome retry, disk space or deployment confirmation were
resolved. Do not ask for them again based only on historical QA notes.

F&B and the original seven Salon concepts/CMS were released on 2026-11-08 with
recorded production authentication/save checks. Their private workspaces remain
unpublished with real intake off at that checkpoint; visitor managers remain
isolated browser-local practice. All seven catalogue art/layout reworks were
subsequently released on November 13 without changing the private workspace.
Read the release record for exact SHA/revision evidence; an
old "not deployed" phrase in an earlier implementation note is superseded by
the dated release, but that release does not prove current rework acceptance.

- Real Coach booking stays off; LUMA real workspace is unpublished/intake off,
  with no operational contacts/enquiries/appointments at that release.
- Public playgrounds use browser-local drafts, publication, uploads and bookings.
  They import only public design content, never private clients or draft data.
  Another browser/device has a separate copy; clearing site data removes local work.
- LUMA public intake creates an enquiry, not a confirmed appointment. Staff
  confirmation/rescheduling enforce provider/branch availability and collisions.
  Real APIs enforce identity/role/scope before exposing or mutating private state.
- Email/SMS/calendar/travel integrations are unconnected. A local receipt or
  saved request is not evidence of an external notification being sent.
- There is no missing owner input blocking this released playground scope.
  Real business details, channels, schedules and optional integration setup are
  future activation inputs documented in `docs/CMS.md`, not pending release gates.

Local PostgreSQL QA is separate from the visitor playground. Its explicit flags
and loopback-only transport must never ship as a production authentication bypass.

## Performance contracts

Preserve aesthetics, image fidelity, functional interactions and data freshness.
The current route shell lazily loads Home, Studio, CMS and Catalogue; Catalogue
lazily loads only the chosen demo renderer, its styles and display fonts. Keep
the whole demo/showcase inside the light Suspense boundary until it is ready.

For Ideas routes, server HTML passes the same fresh validated public response
to React in escaped `#deepx-public-content` JSON. `requestSite` validates its
shape and exact route; invalid/missing/mismatched data uses the live RPC path.
This is a per-request handoff, **not persistent content caching**. Keep drafts,
private records and disabled entries outside the public projection. Do not add
stale localStorage, build-time body seeds or silent stale fallbacks to appear fast.

Only immutable build asset metadata is cached in the function. Route preload
graphs follow static imports and select one demo, never all renderers. Preserve
CSS CORS compatibility/deduplication and lazy/async hidden SEO recovery images,
while prioritizing visible hero media. The bundle graph gate runs in `npm run build`.

`docs/PERFORMANCE.md` records before/after sizes, browser conditions, TTFB outlier
and hosting decision. Its payload reductions are unique decoded initial-viewport
assets, not compressed wire bytes, field Core Web Vitals or guaranteed load times.
Measure the changed bottleneck and stop once the touched risk is covered.

## Commands and verification

Run from the selected checkout; inspect `package.json` for current scripts.
Use `npm ci` only when dependency installation is needed. Node requires at least
22.12; the README recommends Node 24 LTS.

| Task | Command / evidence |
| --- | --- |
| Local development | `npm run dev` (normally `http://127.0.0.1:5173`) |
| Types / production bundle | `npm run typecheck`, `npm run build` |
| Content and CMS helper regression | `npm test` |
| Targeted manager regression | `npm run test:coach`, `npm run test:clinic`; inspect `package.json` for F&B/Salon suites |
| Salon concept / CMS regression | `npm run test:hair`, `npm run test:salon` |
| Guest Builder persistence and cleanup | `npm run test:restaurant-builder`, `npm run test:salon-builder`, `npm run test:builder-retention` |
| Content-only regression | `npm run test:content` |
| Schema alignment | `npm run check:schema` |
| Final local diff | `git diff --check`, `git status --short --branch` |

Choose checks for the changed risk, not every command by default. Visible changes
need a current targeted browser check; mobile changes must respect the approved
desktop. CMS changes require touched-flow save/reopen, publish/read-back, clear/
removal behavior, stale revision rejection and non-admin denial. A transactional
SQL fixture does not prove an authenticated browser journey.

For authorized release work, follow the current runbook and recheck integrations.
At reconciliation, no GitHub Actions or Vercel Git deployment link is configured.
Push the intended source, then create one staged production deployment with
`vercel deploy --prod --skip-domain --scope purich-w --yes --no-wait
--meta gitCommitSha=<source-sha>`. Inspect Ready state, source SHA and function
regions; verify staged routes/assets using authenticated `vercel curl` (the linked
project supplies scope; do not pass `--scope` through to curl). Promote that exact
verified deployment once with `vercel promote <deployment-url> --scope purich-w`.
Confirm the project production target plus real statuses, assets and relevant
browser behavior on `https://deepxworks.com`. Protected immutable URLs can show
a login page and cannot substitute for canonical-host verification.

Track push, CI if configured, build and promotion separately; diagnose failures
or lack of progress before repeating commands. Do not create duplicate deploys
or deploy again solely for documentation closeout. Previous browser evidence
does not establish physical iPhone/Safari or OS reduced-motion testing; state
which environments were actually exercised.

For multi-route production smoke, budget requests against the documented public
limit in `docs/CONTENT_PROTECTION.md` (60 reads/IP/60 seconds at this release).
Browser navigation and public API probes can share that budget; assets are
excluded. On 429/challenge, inspect response headers and target identity, wait
for the evidenced window and resume only unfinished checks at a safe pace.
Do not weaken the firewall, spoof a trusted crawler or redeploy to evade it.
