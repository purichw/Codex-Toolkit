# Codex Toolkit

A personal collection of Codex skills and subagents for project onboarding, release
checks, Firebase work, visual parity, QA, and project-specific operating
playbooks.

Archived skills live under `skills/<skill-name>/` and contain a `SKILL.md` file.
Some skills also include reference notes, helper scripts, or agent metadata.
The separate repo-scoped
[`ui-ux-expert-mobile-native`](.agents/skills/ui-ux-expert-mobile-native/SKILL.md)
lives in `.agents/skills/` for native iOS/iPadOS and Android design, implementation
and visual review. Cloning this repo does not install it globally or replace the
web skill. The owner's separately approved user-level copy lives at
`~/.agents/skills/ui-ux-expert-mobile-native/`; see the maintenance guide.

This repository is public. It includes user-approved project context; credentials,
private customer data and generated local exports must not be published.

Reusable, non-project-specific skills also have explicit `global-*` aliases such
as [`global-release-gate`](skills/global-release-gate/SKILL.md) and
[`global-ui-ux-expert`](skills/global-ui-ux-expert/SKILL.md). See
[Global skills](docs/GLOBAL_SKILLS.md) for the full alias map.

UI/UX-related skills have a mandatory snapshot gate: use
[`snapshot`](skills/snapshot/SKILL.md) before changing an existing visible UI and
after the final visual edit. Revisions need Before/After; reference-led revisions
include Reference too. Keep narrow changes to contextual comparisons and label
missing historical evidence honestly. Skill/docs-only updates need no app capture.

## Documentation

- [Global subagents](global/README.md): 14 personal profiles by role, automatic
  delegation rules and installation steps.
- [Global Codex instructions](global/AGENTS.md): a backup of `~/.codex/AGENTS.md`.
  Review machine-specific paths before reuse. The [repository instructions](AGENTS.md)
  are separate and apply to work on this toolkit.
- [Third Shore: The Meridian](projects/ThirdShore-Meridian/AGENTS.md): project
  instructions for matching Blender Cycles renders to references and checking
  the Three.js viewer. Private deployment targets are omitted.
- [Codex context](docs/CODEX_CONTEXT.md): future-agent orientation, source of
  truth, and safe update workflow.
- [Skill catalog](docs/SKILL_CATALOG.md): fuller descriptions and usage context
  for each skill.
- [Global skills](docs/GLOBAL_SKILLS.md): reusable non-project-specific skills
  and their `global-*` aliases.
- [Installation and usage](docs/INSTALLATION.md): how to install skills locally
  and use the toolkit from another machine.
- [Plugins and MCP](docs/PLUGINS_AND_MCP.md): install Superpowers and Codex
  Security, connect Valyu and verify each integration in a new session.
- [Maintenance guide](docs/MAINTENANCE.md): how to refresh, add, review, and
  publish changes to this repository.
- [Docs index](docs/README.md): quick map of the documentation set.
- [Mockup to Product: Thai prompt](docs/MOCKUP_TO_PRODUCT_TH.md): a standalone
  example for implementing a reference, even without installed skills.
- [Reference workflow consolidation](docs/REFERENCE_PARITY_MIGRATION.md):
  mockup-to-product evidence, optional HTML tooling, retired names and compatibility.
- [Design judgment and gates](docs/SKILL_JUDGMENT_AND_GATES.md): five UI/UX
  improvements, evaluation limits, complete-deliverable gates, and risk routing.

## Skills

| Skill | Short description | Use when |
| --- | --- | --- |
| [`mac-local-character-media`](skills/mac-local-character-media/SKILL.md) | Plans offline character image and video work on Apple Silicon Macs. | Estimating unified memory and storage or planning consistent edits and shots. |
| [`windows-local-character-media`](skills/windows-local-character-media/SKILL.md) | Plans offline character image and video work on Windows. | Checking GPU backend support, VRAM, system RAM and character continuity. |
| [`deepx-automation-new-chat`](skills/deepx-automation-new-chat/SKILL.md) | Resumes DeepX Automation work from the authorized phase and review package. | Checking a worktree, owner decision or Lab evidence before continuing a phase. |
| [`deepx-play-new-chat`](skills/deepx-play-new-chat/SKILL.md) | Maps the Play hub and five games to their guides and gameplay checks. | Updating game cards, Thai/English routing, mobile gameplay or release packages. |
| [`deepx-release-qa`](skills/deepx-release-qa/SKILL.md) | Scopes QA for a change, a retest or a release. | Selecting required cases and presenting evidence to a PM before UAT. |
| [`deepx-workspace-new-chat`](skills/deepx-workspace-new-chat/SKILL.md) | Onboards the employee portal and Quotation Generator. | Reviewing employee access, draft recovery, or multi-page PDF output. |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Guides visual direction and implementation for the web. | Choosing typography, layout and motion for a new interface and checking accessibility. |
| [`life-strong-fitness-new-chat`](skills/life-strong-fitness-new-chat/SKILL.md) | Separates LIFE STRONG Admin and storefront work from the original KK Fitness store. | Resuming checkout, navigation or shared UI work without changing the wrong storefront. |
| [`open-game-assets`](skills/open-game-assets/SKILL.md) | Evaluates third-party art for games and interactive 3D scenes. | Comparing character bases, facial rigs or scenery with custom art by rights, visual fit and runtime cost. |
| [`stop-slop`](skills/stop-slop/SKILL.md) | Edits prose for directness and specificity. | Removing filler and repetitive writing patterns from a draft. |
| [`cinematic-video-production`](skills/cinematic-video-production/SKILL.md) | Plans, produces and reviews films, animation and mixed footage. | Testing a difficult shot, preserving character likeness in motion or checking an edit against reference footage. |
| [`game-art-production`](skills/game-art-production/SKILL.md) | Creates and integrates character art, animation and explorable worlds. | Checking character turnarounds, likeness in motion and 3D scenery across camera angles and zoom levels. |
| [`elsewego-new-chat`](skills/elsewego-new-chat/SKILL.md) | Separates the active ThirdShore-Meridian island from historical builds and the ELSEWEGO collection. | Checking current island assets, researching earlier builds or tracing Sailom and Lucerne exports. |
| [`lopburi-art-and-soul-new-chat`](skills/lopburi-art-and-soul-new-chat/SKILL.md) | Maps Lopburi Art & Soul's Art Toy, Realistic, First Light and Narai Palace experiences. | Resuming map, traffic, save or stamp-collection work and checking release evidence for the correct edition. |
| [`deepx-resource-export`](skills/deepx-resource-export/SKILL.md) | Curates actively used code/assets into reviewed packets for the private DeepX Resource Library. | Shortlisting, local exports, explicitly authorized intake or reuse, with rights, deduplication, hashes and durable import receipts. |
| [`kuti-cheewa-new-chat`](skills/kuti-cheewa-new-chat/SKILL.md) | Onboards Kuti Cheewa's preview website, shared UI and owner-scoped release workflow. | Maps, inventory, directory, organization charts, Admin, BRD/FRD review and UI Kit work; sample data is not production authorization or persistence. |
| [`brd-frd-test-cases`](skills/brd-frd-test-cases/SKILL.md) | Creates linked BRDs, FRDs, Test Cases, traceability and evidence records. | Requirements, coordinated changes or UAT evidence; Google-native deliverables require Google Sans only. |
| [`deepx-portfolio-export`](skills/deepx-portfolio-export/SKILL.md) | Packages bilingual client case studies and approved media for DeepX Portfolio. | Preparing a new or updated Content Studio import ZIP with stable IDs, publication clearance and image framing. |
| [`tpna2569-new-chat`](skills/tpna2569-new-chat/SKILL.md) | Onboards the standalone TPNA 2569 conference repository. | Participant activities, Admin, prize wheels, closing stage, UAT and linked requirements/test evidence. |
| [`frontend-copy-deterrence`](skills/frontend-copy-deterrence/SKILL.md) | Reduces casual copying of public text/media while preserving editing, access and intentional sharing. | Scoped selection, copy, drag, context-menu or touch controls; public content remains observable. |
| [`frontend-source-protection`](skills/frontend-source-protection/SKILL.md) | Limits build-artifact exposure and bulk public-data extraction with explicit security boundaries. | Production JS obfuscation, private source maps/artifacts, published API field boundaries or authorized rate controls; obfuscation is not confidentiality. |
| [`kk-fitness-new-chat`](skills/kk-fitness-new-chat/SKILL.md) | Onboards the KK Fitness Astro storefront and its shared purchase/loading flows. | Storefront or product/cart work while preserving local-only order/evidence limits and separately authorized release steps. |
| [`numchok-fitness-new-chat`](skills/numchok-fitness-new-chat/SKILL.md) | Onboards Numchok Fitness public pages and Neon-backed CMS. | Catalogue/content editing, signed Admin sessions, draft/preview/publication boundaries, startup readiness and authorized release checks. |
| [`ai-video-creator`](skills/ai-video-creator/SKILL.md) | Creates and revises videos with AI narration, action-synced editing, captions and export checks. | Product demos, explainers, walkthroughs, Thai pronunciation fixes or targeted audio/video revisions; reusable global alias is available. |
| [`hospital-elearning-new-chat`](skills/hospital-elearning-new-chat/SKILL.md) | Onboards Hospital E-learning from current project, design, auth and media contracts. | Continuing the hospital learning app while preserving its Thai shell, responsive behavior, data limits and independence from TPNA. |
| [`dootaa-new-chat`](skills/dootaa-new-chat/SKILL.md) | Onboards DOOTAA with current app, camera, benchmark, dataset and website contracts. | Continuing DOOTAA or preparing a starter prompt without confusing source/build evidence with real-device or clinical validation. |
| [`deepx-new-chat`](skills/deepx-new-chat/SKILL.md) | Maps DeepXWorks, Portfolio, Ideas, Visitor Builders and their CMS workspaces to current contracts. | Portfolio imports, shared Content Studio, GA4 consent/reporting, demo palettes, guest persistence and current release evidence while preserving dirty worktrees. |
| [`glenonchy-new-chat`](skills/glenonchy-new-chat/SKILL.md) | Routes Glenonchy website, GM, backend, mobile, minigames and Godot work to distinct owners. | Cross-surface context, membership recovery, game economy or handoffs without mixing website, admin and native contracts. |
| [`glenonchy-website-new-chat`](skills/glenonchy-website-new-chat/SKILL.md) | Onboards Glenonchy's public storybook website from its current guide and design contract. | Website-only context, handoffs, setup or documentation alignment without assuming GM access, mobile scope or release permission. |
| [`glenonchy-website-design`](skills/glenonchy-website-design/SKILL.md) | Preserves Glenonchy's storybook composition, paper safe areas and shared responsive proportions. | Website artwork, type, sizing, navigation, book motion or visual QA against approved references and current rendered evidence. |
| [`ios-app-development`](skills/ios-app-development/SKILL.md) | Provides reusable iOS setup, build, install, launch and troubleshooting workflows. | Checking Mac/Xcode readiness, Expo/native ownership, Simulator/iPhone runs, signing or Metro while preserving the project's stack. |
| [`korat-tan-phai-new-chat`](skills/korat-tan-phai-new-chat/SKILL.md) | Onboards Korat forecast web, no-code CMS and connected native iOS work. | Matching the application worktree to GitHub, checking forecast maps and exports, or reviewing CMS and native parity. |
| [`mockup-to-product`](skills/mockup-to-product/SKILL.md) | Turns image, HTML and mixed references into real product UI with calibrated evidence and design judgment. | Reference-led implementation, desktop/tablet/mobile review and automatic fidelity repair when a material in-scope mismatch remains; includes an optional HTML inventory helper. |
| [`mockup-fidelity-repair`](skills/mockup-fidelity-repair/SKILL.md) | Diagnoses and repairs an existing UI that misses its approved mockup. | Repeated visual corrections or viewport/language/state gaps; preserve already-correct views and verify each affected view independently. |
| [`accessible-interaction`](skills/accessible-interaction/SKILL.md) | Verifies keyboard, focus, semantic controls, ARIA state, contrast, touch targets, and modal/drawer accessibility. | Visual or interaction changes could break non-pointer use, focus order, screen-reader-visible state, or mobile keyboard behavior. |
| [`account-recovery-key`](skills/account-recovery-key/SKILL.md) | Defines provider-neutral recovery-key flows for signup, reset, regeneration, hashing, and display policy. | A project needs recovery codes/keys, password reset without email, signed-in key regeneration, or reusable auth recovery guidance. |
| [`admin-ops`](skills/admin-ops/SKILL.md) | Guides admin portal operations, privileged actions, lifecycle flows, auditability, and CMS/admin UX. | Designing, auditing, implementing, or verifying admin surfaces that change real data, permissions, content, or operational state. |
| [`admin-prototype-reconciliation`](skills/admin-prototype-reconciliation/SKILL.md) | Reconciles admin/CMS/dashboard prototypes against live production admin contracts before implementation. | A Claude/Figma/offline prototype must be compared with live fields, workflows, auth, APIs, drafts, publish, revisions, or data shape. |
| [`claude-design-md-request`](skills/claude-design-md-request/SKILL.md) | Drafts Claude Design requests for implementation-ready Markdown handoffs/specs from visual artifacts. | A Claude prompt should separate visual facts from product decisions, map components, preserve product contracts, and produce implementable acceptance checks. |
| [`claude-design-reference-bundle`](skills/claude-design-reference-bundle/SKILL.md) | Creates upload-ready Claude Design reference bundles from live pages, screenshots, routes, or prototypes. | Claude Design needs screenshots, measured specs, state notes, product constraints, and a paste-ready prompt without building a standalone HTML export. |
| [`claude-to-a-tee`](skills/claude-to-a-tee/SKILL.md) | Compatibility name routing to `mockup-to-product`. | Existing prompts or extractor commands still use the old Claude-specific name. |
| [`codex-handoff-for-claude`](skills/codex-handoff-for-claude/SKILL.md) | Prepares implementation-ready Markdown handoffs from Codex to Claude or Claude Design. | Codex needs to package source-of-truth rules, product contracts, visual geometry, states, responsive behavior, accessibility notes, and acceptance checks for Claude. |
| [`coin-quest-admin-ops`](skills/coin-quest-admin-ops/SKILL.md) | Keeps Coin Quest Ledger Admin Portal work aligned with current Firebase-backed admin behavior. | Editing admin auth, boards, users, lifecycle actions, reset/delete flows, publish/restore, revisions, or relationship maps. |
| [`coin-quest-ledger-logic`](skills/coin-quest-ledger-logic/SKILL.md) | Preserves Party Ledger split math, participants, guests, invites, Character IDs, and settlement behavior. | Changing Coin Quest ledger workflows, guest handling, invite links, reminders, payer/participant logic, or settlement tests. |
| [`coin-quest-native-parity`](skills/coin-quest-native-parity/SKILL.md) | Prevents the Coin Quest Expo app from drifting away from web data contracts and native parity requirements. | Working on the native app, iOS/Android build gates, `playerModules`, or native/web backend parity. |
| [`coin-quest-new-chat`](skills/coin-quest-new-chat/SKILL.md) | Onboards Coin Quest Ledger from current web, native, Firebase and release docs. | Preparing a starter prompt or picking up work while separating source, Simulator, CI and production evidence. |
| [`consistency-audit`](skills/consistency-audit/SKILL.md) | Audits UI, UX, implementation, shared components, pattern weight, and consolidation opportunities for product consistency. | Checking whether layouts, components, typography, spacing, copy, states, responsive behavior, or shared primitives feel coherent. |
| [`course-image-assets`](skills/course-image-assets/SKILL.md) | Manages educational course image generation, reuse, mapping, crop fixes, audits, and QA. | Working on vocabulary images, lesson card art, visual hints, badges, semantic mappings, or generated educational illustrations. |
| [`covermate-design-spec`](skills/covermate-design-spec/SKILL.md) | Preserves CoverMate website/Admin and separate motor-poster design contracts. | Product UI, CMS, poster exports, route metadata or copy/image deterrence; local source is not deployment, search-result or physical-print proof. |
| [`covermate-new-chat`](skills/covermate-new-chat/SKILL.md) | Routes CoverMate website, Admin, poster and maintenance work to current checkout owners. | Context pickup for product/CMS work, SEO, content protection, scheduled CI diagnosis, retention or releases without unrelated builds/setup. |
| [`data-dense-ux`](skills/data-dense-ux/SKILL.md) | Guides dense dashboards, tables, lists, ledgers, filters, pagination, bulk actions, and operational panels. | Users need to scan, compare, sort, select, or operate large amounts of information without losing clarity. |
| [`design-direction`](skills/design-direction/SKILL.md) | Defines product visual direction and image-only, HTML, or mixed handoffs. | Creating briefs, redesign strategy, visual guardrails, or handoffs with explicit source authority and unknown states. |
| [`design-system-guardian`](skills/design-system-guardian/SKILL.md) | Guides shared-component reuse/extraction, minimal contracts, consumer migration, and drift prevention. | Repeated UI, duplicate fixes, shared API/default changes, or consolidation need decisions about what to share and how to preserve behavior. |
| [`shared-component-architecture`](skills/shared-component-architecture/SKILL.md) | Defines shared frontend ownership, public APIs, dependency direction and consumer-safe evolution. | Deciding local versus feature/app/package reuse, extracting or splitting components, designing variants/wrappers, or migrating consumers without losing state and behavior. |
| [`accessibility-beyond-basics`](skills/accessibility-beyond-basics/SKILL.md) | Advanced accessibility beyond axe checks for screen-reader flow, cognitive load, low vision, complex widgets, charts, zoom, and forced colors. | Basic keyboard/focus checks are not enough and the UI needs advanced accessibility coverage. |
| [`art-direction-imagery`](skills/art-direction-imagery/SKILL.md) | Directs imagery, crops, focal points, hero media, thumbnails, placeholders, captions, loading states, and asset failure states. | Images, generated media, thumbnails, hero visuals, or placeholders determine whether the screen feels intentional. |
| [`design-quality-review`](skills/design-quality-review/SKILL.md) | Applies the shared design-quality rule language, severity model, screenshot QA protocol, calibration library, and definition of done. | A UI needs rigorous rule-tagged design QA, severity, capture protocol, calibration, PR notes, or future-readable critique. |
| [`visual-diagnosis`](skills/visual-diagnosis/SKILL.md) | Names visible UI defects such as cheap, cramped, scattered, generic, heavy, low-trust, or unfinished using observable rules. | A rendered UI looks off and the first job is to diagnose why before editing. |
| [`domain-taste`](skills/domain-taste/SKILL.md) | Chooses category-appropriate density, hierarchy, controls, and evidence for admin, SaaS ops, dashboards, ledgers, editorial, learning, landing, and mobile screens. | A screen should feel native to its product category rather than generically polished. |
| [`information-architecture-ux`](skills/information-architecture-ux/SKILL.md) | Structures navigation, grouping, hierarchy, progressive disclosure, screen purpose, and sequencing. | Users cannot tell where they are, what matters, what comes next, or how content/actions are grouped. |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Designs real UI interactions including autosave, undo, bulk actions, optimistic updates, permissions, interruption recovery, and destructive flows. | A control implies real behavior that needs feedback, recovery, safety, or permission handling. |
| [`mobile-native-feel`](skills/mobile-native-feel/SKILL.md) | Audits mobile UI for safe areas, native controls, touch targets, keyboard behavior, thumb reach, sheets, gestures, and platform feel. | Mobile web or app UI feels like squeezed desktop or misses platform-native ergonomics. |
| [`design-system-architect`](skills/design-system-architect/SKILL.md) | Architects tokens, component taxonomies, variants, galleries, drift metrics, and token-layer governance. | The design system itself needs structure, not just one-off component consistency. |
| [`typography-refinement`](skills/typography-refinement/SKILL.md) | Refines type scale, measure, line-height, multilingual behavior, numeric data, dates, units, truncation, and typographic rhythm. | Text, numbers, headings, prose, tables, dashboards, or multilingual content carry the experience. |
| [`motion-choreography`](skills/motion-choreography/SKILL.md) | Specifies UI motion timing, easing, choreography, loading feedback, overlay transitions, scroll motion, and reduced-motion alternatives. | Motion exists or should exist and needs to communicate state without feeling decorative or inaccessible. |
| [`reference-implementation-critique`](skills/reference-implementation-critique/SKILL.md) | Compares reference design and implementation across geometry, rhythm, hierarchy, density, visual weight, affordance, states, and product decisions. | Claude, Figma, screenshot, or other reference artifacts need measured comparison against the real app. |
| [`taste-calibration`](skills/taste-calibration/SKILL.md) | Uses paired works/fails specimens and calibration drills to improve UI taste with measurable smallest-change loops. | The goal is to sharpen design judgment or compare a screen against category specimens. |
| [`docs-cartographer`](skills/docs-cartographer/SKILL.md) | Creates useful maps of routes, modules, data flow, commands, ownership boundaries, and handoff context. | A project needs architecture docs, site maps, onboarding docs, interaction maps, or better navigation for future sessions. |
| [`efficient-execution`](skills/efficient-execution/SKILL.md) | Chooses proportionate depth and tracks every deliverable through verification and completion. | Work needs lower usage, fewer missed requirements, continuity across interruptions, valid evidence reuse, or confirmed sync and publishing outcomes. |
| [`export-html`](skills/export-html/SKILL.md) | Creates live-parity standalone/offline HTML exports and clickable prototypes. | Exporting product screens, design handoffs, Claude/Figma-inspectable HTML, visual audit files, or representative UI states. |
| [`firebase-account-management`](skills/firebase-account-management/SKILL.md) | Separates Firebase billing, Auth, Firestore, Admin SDK, and account-management concerns. | Designing, auditing, or debugging signup/login, user profiles, admin CRUD, custom claims, or Spark vs Blaze assumptions. |
| [`firebase-security-rules`](skills/firebase-security-rules/SKILL.md) | Audits Firebase Auth, Firestore Rules, Admin SDK endpoints, service accounts, and production access guarantees. | Reviewing or changing Firestore rules, privileged backend behavior, auth gates, secrets, or Firebase security posture. |
| [`form-flow-ux`](skills/form-flow-ux/SKILL.md) | Covers complete create/edit form journeys including validation, dirty state, autosave, save/cancel, errors, and mobile keyboard. | A form must work as a real workflow, not only as a visually finished screen. |
| [`github-actions-repair`](skills/github-actions-repair/SKILL.md) | Diagnoses failed, slow or stalled Actions runs and verifies focused repairs on the intended revision and target. | Missing triggers/checks, setup timeouts, auth failures, flaky checks, or pending promotion; ordinary readiness stays with release-gate. |
| [`github-actions-usage`](skills/github-actions-usage/SKILL.md) | Measures and reduces Actions runner work, repeat runs and artifact/cache usage without losing required coverage. | Auditing usage/costs or optimizing workflows with measured baselines, safe docs-only gates and exact-revision evidence. |
| [`global-full-design-spec`](skills/global-full-design-spec/SKILL.md) | Exports comprehensive implementation-ready UI design specs from screenshots, source, CSS, routes, prototypes, or live app state. | A future Codex/Claude/dev handoff needs a full page contract, source-mapped design spec, accessibility matrix, state matrix, and guardrails. |
| [`global-quick-design-spec`](skills/global-quick-design-spec/SKILL.md) | Exports concise implementation-ready UI design specs quickly from screenshots, source, CSS, routes, prototypes, or live app state. | A user needs a fast lightweight design handoff or screenshot-to-spec export without redesigning or modifying app code. |
| [`image-boundary`](skills/image-boundary/SKILL.md) | Routes boundary-forward adult non-explicit image work to the right boundary, polish, safety, or recovery skill. | The user invokes image-boundary work, is unsure which boundary skill applies, or needs coordinated PASS/PARTIAL/REJECT iteration. |
| [`image-boundary-efficient`](skills/image-boundary-efficient/SKILL.md) | Adds a removable speed layer for image-boundary loops without lowering quality, safety, or verdict discipline. | The user wants faster, cheaper, less blocked image-boundary iteration, or wants to toggle efficient mode. |
| [`image-boundary-iteration`](skills/image-boundary-iteration/SKILL.md) | Guides controlled adult non-explicit image iteration with branch-specific prompt strategy, verdicts, and logging. | Continuing the nudity-reference-prompting workflow, handling Pass/Partial/Reject loops, local edits, or visual baseline tracking. |
| [`image-boundary-nonexplicit-max`](skills/image-boundary-nonexplicit-max/SKILL.md) | Pushes sensual, intimate, boundary-forward image prompts to the strongest safe non-explicit result. | The user wants the hardest allowed adult fantasy/editorial push without explicit nudity detail, sexual acts, or safety evasion. |
| [`image-boundary-polish`](skills/image-boundary-polish/SKILL.md) | Restores quality in accepted boundary-forward non-explicit image iterations without changing the boundary level. | Faces, hands, linework, water, anatomy, or rendering quality need cleanup before continuing image-boundary iteration. |
| [`image-boundary-rejection-recovery`](skills/image-boundary-rejection-recovery/SKILL.md) | Recovers after generation blocks, user rejects, underdelivery, identity drift, or quality collapse. | A boundary prompt family blocked, failed, got rejected, or needs a safe change-of-strategy/backtrack. |
| [`image-boundary-safety-map`](skills/image-boundary-safety-map/SKILL.md) | Maps risk zones and chooses safe routes before prompting near the non-explicit boundary. | Stronger sensuality, fewer garments, transparent water, bedroom/bathhouse scenes, or other near-limit image requests need routing. |
| [`interaction-flow-qa`](skills/interaction-flow-qa/SKILL.md) | Exercises real journeys end to end across routing, state, data, permissions, feedback, reload, and back behavior. | Search/detail, onboarding, admin create/edit/publish, modal/drawer, destructive, playback, or completion flows must actually work. |
| [`kaset-tan-phai-new-chat`](skills/kaset-tan-phai-new-chat/SKILL.md) | Onboards fresh Codex chats for the Kaset Tan Phai / เกษตรทันภัย water-risk alert project, including Nakhon Ratchasima dashboard decisions. | A future chat needs Kaset read order, durable Thai-first public-safety constraints, Nakhon Ratchasima route/data/map contracts, source areas, setup commands, or a copy-ready pickup prompt before UI, data, map, alerts, operations, QA, release, or deploy work. |
| [`ledger-logic`](skills/ledger-logic/SKILL.md) | Protects collaborative ledger math, identity, guests/invites, persistence, and settlement outputs. | Implementing, auditing, or debugging expenses, splits, payer/participant logic, reciprocal netting, import/export, or ledger tests. |
| [`mobile-web-qa`](skills/mobile-web-qa/SKILL.md) | Audits responsive web interfaces across phone, tablet, desktop, browser engines, and platform quirks. | Checking mobile Safari/Chrome behavior, safe areas, keyboard states, tap targets, overflow, modals, WebViews, zoom, or pre-deploy frontend QA. |
| [`mongkol-new-chat`](skills/mongkol-new-chat/SKILL.md) | Onboards Mongkol Wela / hora-astro from current project and product contracts. | Context pickup for the nationwide directory, history research, commerce, Admin/CMS, artifact retention or releases, separating prepared/local work from verified publication. |
| [`native-parity`](skills/native-parity/SKILL.md) | Keeps native iOS/Android apps aligned with web/product source-of-truth behavior. | Working on Expo/React Native builds, native screen parity, shared backend contracts, device gates, or static sample-app drift. |
| [`notenwert-design-direction`](skills/notenwert-design-direction/SKILL.md) | Preserves Notenwert's editorial cultural-network visual direction and reference system. | Designing or critiquing Notenwert public/admin UX, homepage hero motion, NGA-style interactions, typography, color, or imagery. |
| [`notenwert-maintainer`](skills/notenwert-maintainer/SKILL.md) | Provides the safe operating playbook for the Notenwert codebase. | Fixing bugs, editing CMS/admin behavior, changing content models, preparing deploys, updating docs, or making commits in Notenwert. |
| [`placeholder-image`](skills/placeholder-image/SKILL.md) | Sources, selects, replaces, crops, and audits placeholder images as real product content. | Populating missing images, replacing weak stock, finding hero/card/gallery photos, fixing crops, or creating image sourcing playbooks. |
| [`prod-smoke-harness`](skills/prod-smoke-harness/SKILL.md) | Defines safe deployed smoke checks with approved accounts, secret scope, and real authentication evidence. | Production/preview HTTP or browser checks, Actions credentials, intended build/URL verification, and visual evidence when relevant. |
| [`product-ux-contracts`](skills/product-ux-contracts/SKILL.md) | Preserves proven product UX contracts while redesigning, restyling, refactoring, or implementing reference UI. | Routing, persistence, scroll, focus, permissions, destructive safety, media fallbacks, or search click-through could be flattened. |
| [`production-asset-smoke`](skills/production-asset-smoke/SKILL.md) | Verifies deployed media and asset rendering across images, videos, CSS backgrounds, lazy loading, and fallbacks. | Production or preview pages need proof that media loads without broken assets, stale domains, CORS/ORB failures, or blank fallbacks. |
| [`project-onboarding`](skills/project-onboarding/SKILL.md) | Maps an unfamiliar or returning codebase and records infrastructure choices before edits. | Reading handoffs, finding owners/commands, or planning new infrastructure with Thailand-first regional placement and explicit approved exceptions. |
| [`regression-hunter`](skills/regression-hunter/SKILL.md) | Searches for related bug patterns after one issue reveals a possible class of regressions. | Auditing for similar hardcoded values, duplicated logic, fragile selectors, stale fixtures, or nearby behavior breaks. |
| [`release-gate`](skills/release-gate/SKILL.md) | Verifies every active deliverable and blocks readiness on failed, pending, or skipped required coverage. | Commit, push, deploy, merge, or handoff with action-specific gates, terminal CI evidence, tested revision/target, and confirmed endpoints. |
| [`responsive-design`](skills/responsive-design/SKILL.md) | Designs and repairs responsive web composition while preserving brand, content, actions and state. | Adapting desktop/mobile/tablet references, choosing content-driven breakpoints, fixing cramped layouts, or verifying layout transitions with inspected visual evidence. |
| [`rollback-guardrail`](skills/rollback-guardrail/SKILL.md) | Separates pauses and reversible edits from risky work-loss operations requiring approval and recovery. | Rollback-like work could discard implementation, alter history/data, remove behavior, or leave parked scope. |
| [`shane-thai-audio-generator`](skills/shane-thai-audio-generator/SKILL.md) | Generates, regenerates, audits, and QA-checks Google Chirp audio for Shane Thai. | Working on lesson audio, Thai TTS text, audio IDs, voice selection, missing/stale audio, or naturalness fixes. |
| [`shane-thai-export-chatgpt`](skills/shane-thai-export-chatgpt/SKILL.md) | Exports Shane Thai learner lesson content into ChatGPT-ready patch packets. | The user needs lesson patch packets, all-lesson ChatGPT exports, or future learner tab/module proposal packets. |
| [`shane-thai-image-assets`](skills/shane-thai-image-assets/SKILL.md) | Manages vocabulary image generation, reuse, cropping, optimization, and QA for the Shane Thai app. | Adding or replacing lesson artwork, mapping assets, fixing crops, generating Unit images, or deciding whether existing art is semantically correct. |
| [`shane-thai-new-chat`](skills/shane-thai-new-chat/SKILL.md) | Onboards a fresh Codex chat for Shane Thai with current docs, skills, rules, and starter prompts. | A future chat needs a copy-ready pickup prompt, required read order, project constraints, or task-specific Shane Thai context before work begins. |
| [`shane-thai-prod-smoke`](skills/shane-thai-prod-smoke/SKILL.md) | Runs Shane Thai production smoke checks with the dedicated dummy learner account and safe learner-flow policy. | Verifying the Shane production Vercel app, topbar/Learning hub, login surface, learner smoke account, or post-deploy screenshot evidence. |
| [`site-maintainer`](skills/site-maintainer/SKILL.md) | Maintains website projects where source, generated artifacts, tests, docs, and hosting outputs must stay aligned. | Working on static/built sites, generated deploy folders, CMS/admin site work, build scripts, deploy prep, or work logs. |
| [`snapshot`](skills/snapshot/SKILL.md) | Captures, crops, inspects, and presents screenshots with enough context for review, including page-level evidence for whole-page work. | Producing UI screenshots, visual proof, before/after comparisons, reference/development side-by-side evidence, viewport captures, full-page/contact-sheet proof, or production smoke evidence. |
| [`thai-palliative-nurse-new-chat`](skills/thai-palliative-nurse-new-chat/SKILL.md) | Onboards the Thai Palliative Nurse association website. | Public pages, membership, tracking, CMS read API and Learning Hub; standalone conference work uses tpna2569-new-chat. |
| [`tts-audio-assets`](skills/tts-audio-assets/SKILL.md) | Manages text-to-speech audio generation, reuse, audit, naturalness QA, and data wiring across projects. | Working on lesson audio, UI playback, dialogues, prompts, voice/pacing policy, stale/missing audio, or audio IDs. |
| [`uat-environment`](skills/uat-environment/SKILL.md) | Defines isolated UAT and promotion gates covering acceptance criteria and all required checks. | Runtime changes need current production-like evidence, appropriate auth, and verified promotion outcomes. |
| [`ui-state-matrix`](skills/ui-state-matrix/SKILL.md) | Defines and verifies UI states beyond the happy path: focus, selected, disabled, loading, empty, error, success, denied, long text, and responsive states. | A component or flow can look finished but still needs state coverage before UI work is complete. |
| [`ui-ux-expert`](skills/ui-ux-expert/SKILL.md) | Improves rendered UI while preserving product contracts and explicit user design preferences. | Readable type, centered card/media actions, shared controls, balanced spacing, CMS parity and inspected visual evidence. |
| [`korat-tan-phai-shared-components`](skills/korat-tan-phai-shared-components/SKILL.md) | Preserves Korat Visitor/Admin shared UI without merging sessions, data or native owners. | Controls, dialogs, maps, forecast analysis, CMS presentation or illustrated loading need shared behavior and current interaction/visual evidence. |
| [`ui-ux-orchestrator`](skills/ui-ux-orchestrator/SKILL.md) | Routes broad or blurry UI/UX requests to the smallest useful set of design, UX, state, accessibility, flow, and QA skills. | The user asks for UI/UX polish, audits, planning, visual QA, Claude/Figma handoffs, or is unsure which UI/UX skill applies. |
| [`usage-budget-gate`](skills/usage-budget-gate/SKILL.md) | Compatibility router for proportional-effort decisions now owned by `efficient-execution`. | Existing prompts mention `$usage-budget-gate`, or the user asks for lower usage, faster work, stop rules, or fast/standard/deep/release depth. |

## Installing A Skill

Copy or symlink a skill folder into your Codex skills directory:

```sh
cp -R skills/project-onboarding ~/.codex/skills/project-onboarding
```

## Updating This Repo

The source-of-truth local skills currently live in `~/.codex/skills`. To refresh
the repository copy, sync the personal skill folders into `skills/`, review the
diff, then commit.

Do not let a broad `--delete` sync remove repo-only `global-*` aliases. If the
live local tree lacks those aliases, sync changed canonical skill folders
selectively and preserve the archive's global layer.

Verify the archive with:

```sh
python3 scripts/verify_skills.py --expected-count 187
```
