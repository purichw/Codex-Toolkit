# Skill Index

This folder contains custom Codex skills. Each subfolder is intended to be usable
as a standalone skill directory under `~/.codex/skills`.

The separately installed
[`ui-ux-expert-mobile-native`](../.agents/skills/ui-ux-expert-mobile-native/SKILL.md)
is repo-scoped under `.agents/skills/`, outside this archive. Use it for native
iOS/iPadOS and Android UI work; do not duplicate it here or replace `ui-ux-expert`.

Reusable, non-project-specific skills also have `global-*` alias folders. The
aliases route to canonical skills and are listed in
[../docs/GLOBAL_SKILLS.md](../docs/GLOBAL_SKILLS.md).

UI/UX-related skills must call [`snapshot`](snapshot/SKILL.md) automatically
before changing existing visible UI and after the final visual edit. Include
Before/After for revisions and Reference for reference-led work; keep narrow
repairs contextual and disclose missing historical evidence. Skill/docs-only
updates do not require an app capture.

## General Workflow Skills

| Skill | Description | Context |
| --- | --- | --- |
| [`deepx-automation-new-chat`](deepx-automation-new-chat/SKILL.md) | Resumes DeepX Automation work from the authorized phase and review package. | Checking a worktree, owner decision or Lab evidence before continuing a phase. |
| [`deepx-play-new-chat`](deepx-play-new-chat/SKILL.md) | Maps the Play hub and five games to their guides and gameplay checks. | Updating game cards, Thai/English routing, mobile gameplay or release packages. |
| [`deepx-release-qa`](deepx-release-qa/SKILL.md) | Scopes QA for a change, a retest or a release. | Selecting required cases and presenting evidence to a PM before UAT. |
| [`stop-slop`](stop-slop/SKILL.md) | Edits prose for directness and specificity. | Removing filler and repetitive writing patterns from a draft. |
| [`brd-frd-test-cases`](brd-frd-test-cases/SKILL.md) | Links BRD/FRD requirements, Test Cases, change control and execution evidence. | Use for requirements packs, traceability, coordinated changes and UAT results; Google-native deliverables use Google Sans only. |
| [`project-onboarding`](project-onboarding/SKILL.md) | Maps project docs, owners, commands and git state, including explicit regional infrastructure choices. | Use for unfamiliar/returning repos and Thailand-first new infrastructure planning while preserving approved existing topology. |
| [`docs-cartographer`](docs-cartographer/SKILL.md) | Produces living documentation for routes, modules, data flow, interactions, deployment paths, and ownership boundaries. | Use when a codebase needs better maps, handoff notes, or future-maintainer context. |
| [`regression-hunter`](regression-hunter/SKILL.md) | Turns one bug into a targeted search for related patterns and nearby regressions. | Use after finding a suspicious hardcoded value, duplicated behavior, brittle selector, or repeated logic bug. |
| [`release-gate`](release-gate/SKILL.md) | Covers every deliverable and requires terminal evidence that required checks actually ran and passed. | Use before commit, push, deploy, merge, release, or handoff with action-specific gates and matching CI revision/target. |
| [`github-actions-repair`](github-actions-repair/SKILL.md) | Diagnoses failed, slow or stalled Actions runs without weakening checks or exposing credentials. | Use for missing triggers/checks, setup timeouts, auth failures, flaky checks or pending promotion. |
| [`github-actions-usage`](github-actions-usage/SKILL.md) | Measures runner work and reduces repeated CI and artifact/cache usage while preserving coverage. | Use for Actions usage/cost audits, measured optimization and conservative docs-only routing; global alias is available. |
| [`rollback-guardrail`](rollback-guardrail/SKILL.md) | Routes pauses/reversible edits lightly and requires approved recovery for risky work loss. | Use when rollback, removal, history/data changes, or uncertain ownership could discard work. |
| [`efficient-execution`](efficient-execution/SKILL.md) | Chooses fast/standard/deep/release depth, tracks active deliverables, reuses current evidence, and confirms operation results and dependent outputs. | Use when work needs lower usage, fewer omissions, continuity across interruptions, or a completion gate covering every requested outcome. |
| [`usage-budget-gate`](usage-budget-gate/SKILL.md) | Routes proportional-effort and usage-budget decisions to `efficient-execution`. | Use when existing prompts mention `$usage-budget-gate` or the user asks for lower usage, faster work, stop rules, escalation triggers, or a budget-aware scope. |
| [`uat-environment`](uat-environment/SKILL.md) | Defines isolated UAT with complete acceptance coverage and required-check promotion gates. | Use when runtime changes need production-like verification before authorized promotion. |
| [`prod-smoke-harness`](prod-smoke-harness/SKILL.md) | Defines safe deployed smoke checks with approved accounts, secret scope, and real authentication evidence. | Use for HTTP/browser smoke, Actions credentials, intended build/URL verification, and visual evidence when relevant. |
| [`production-asset-smoke`](production-asset-smoke/SKILL.md) | Verifies deployed media and asset rendering after image, video, CMS, fallback, or deploy changes. | Use when production or preview pages need proof that images, videos, CSS backgrounds, lazy assets, and fallbacks render correctly. |
| [`mobile-web-qa`](mobile-web-qa/SKILL.md) | Verifies responsive UI across representative mobile, tablet, desktop, browser-engine, and platform constraints. | Use for mobile web bugs, pre-deploy QA, keyboard behavior, overflow, safe areas, WebViews, zoom, and touch interaction checks. |
| [`responsive-design`](responsive-design/SKILL.md) | Designs and repairs responsive web composition without losing product behavior. | Use for reference adaptation, content-driven breakpoints, container layouts, intermediate widths and overflow repairs; includes an optional evidence collector, not a beauty grader. |
| [`snapshot`](snapshot/SKILL.md) | Captures screenshots with enough visual context for review, including page-level proof for whole-page work. | Use for UI snapshots, before/after evidence, reference/development side-by-side comparisons, viewport captures, full-page/contact-sheet proof, or production smoke proof. |

## Design And Frontend Parity

| Skill | Description | Context |
| --- | --- | --- |
| [`frontend-design`](frontend-design/SKILL.md) | Guides visual direction and implementation for the web. | Choosing typography, layout and motion for a new interface and checking accessibility. |
| [`mockup-to-product`](mockup-to-product/SKILL.md) | Implements image/HTML/mixed references with design judgment, calibrated evidence and preserved product behavior. | Reference-led implementation with desktop/tablet/mobile review and automatic fidelity repair for material in-scope mismatches; optional HTML inventory helper included. |
| [`mockup-fidelity-repair`](mockup-fidelity-repair/SKILL.md) | Repairs existing UI that misses its approved reference at one or more views. | Use for repeated corrections, responsive or language/state gaps; protect matching views and obtain independent visual verdicts. |
| [`claude-design-md-request`](claude-design-md-request/SKILL.md) | Drafts Claude Design prompts for implementation-ready Markdown handoffs/specs. | Use when Claude should produce component maps, visual geometry, state matrices, product-decision reviews, and acceptance checks from screenshots, HTML, or design references. |
| [`claude-design-reference-bundle`](claude-design-reference-bundle/SKILL.md) | Creates Claude Design reference bundles with screenshots, measured specs, state notes, product contracts, and a paste-ready prompt. | Use when Claude Design needs a visual replication package from a live page, route, screenshot set, or prototype without requiring standalone HTML. |
| [`claude-to-a-tee`](claude-to-a-tee/SKILL.md) | Compatibility router to `mockup-to-product`, including old extractor commands. | Use when an existing prompt still invokes the former name. |
| [`codex-handoff-for-claude`](codex-handoff-for-claude/SKILL.md) | Packages Codex context into implementation-ready Markdown handoffs for Claude or Claude Design. | Use when handing off a screen, route, component, prototype, screenshot set, design task, or implementation brief with contracts and acceptance checks. |
| [`design-direction`](design-direction/SKILL.md) | Defines product direction and image-only, HTML, or mixed handoffs. | Use for design briefs, redesign strategy, visual guardrails, and explicit reference authority/unknowns. |
| [`export-html`](export-html/SKILL.md) | Creates live-parity standalone HTML exports and clickable prototypes. | Use for offline HTML, design handoff, Claude/Figma inspection, or representative UI state review. |
| [`global-full-design-spec`](global-full-design-spec/SKILL.md) | Exports comprehensive implementation-ready UI design specs. | Use for full page contracts, source-mapped specs, accessibility/state matrices, guardrails, and future Codex/Claude/dev handoffs. |
| [`global-quick-design-spec`](global-quick-design-spec/SKILL.md) | Exports concise implementation-ready UI design specs quickly. | Use for lightweight screenshot-to-spec exports or fast design handoffs without redesigning or modifying app code. |
| [`notenwert-design-direction`](notenwert-design-direction/SKILL.md) | Captures Notenwert's editorial, civic, cultural-network design intent. | Use for Notenwert design direction, homepage hero behavior, NGA-style references, typography, imagery, and public/admin UX critique. |

## UI UX Quality Skills

| Skill | Description | Context |
| --- | --- | --- |
| [`ui-ux-expert`](ui-ux-expert/SKILL.md) | Combines design judgment, explicit user preferences, shared components and rendered product parity. | Use for readable type, centered card/media actions, coherent spacing, shared controls, CMS/editor contracts and current visual evidence. |
| [`ui-ux-orchestrator`](ui-ux-orchestrator/SKILL.md) | Routes broad UI/UX work to the smallest useful set of design, UX, state, accessibility, flow, and QA skills. | Use when the request is broad, blurry, or needs help choosing which UI/UX skills should run together. |
| [`accessibility-beyond-basics`](accessibility-beyond-basics/SKILL.md) | Advanced accessibility beyond axe checks for screen-reader flow, cognitive load, low vision, complex widgets, charts, zoom, and forced colors. | Basic keyboard/focus checks are not enough and the UI needs advanced accessibility coverage. |
| [`art-direction-imagery`](art-direction-imagery/SKILL.md) | Directs imagery, crops, focal points, hero media, thumbnails, placeholders, captions, loading states, and asset failure states. | Images, generated media, thumbnails, hero visuals, or placeholders determine whether the screen feels intentional. |
| [`design-quality-review`](design-quality-review/SKILL.md) | Applies the shared design-quality rule language, severity model, screenshot QA protocol, calibration library, and definition of done. | A UI needs rigorous rule-tagged design QA, severity, capture protocol, calibration, PR notes, or future-readable critique. |
| [`visual-diagnosis`](visual-diagnosis/SKILL.md) | Names visible UI defects such as cheap, cramped, scattered, generic, heavy, low-trust, or unfinished using observable rules. | A rendered UI looks off and the first job is to diagnose why before editing. |
| [`domain-taste`](domain-taste/SKILL.md) | Chooses category-appropriate density, hierarchy, controls, and evidence for admin, SaaS ops, dashboards, ledgers, editorial, learning, landing, and mobile screens. | A screen should feel native to its product category rather than generically polished. |
| [`information-architecture-ux`](information-architecture-ux/SKILL.md) | Structures navigation, grouping, hierarchy, progressive disclosure, screen purpose, and sequencing. | Users cannot tell where they are, what matters, what comes next, or how content/actions are grouped. |
| [`interaction-design`](interaction-design/SKILL.md) | Designs real UI interactions including autosave, undo, bulk actions, optimistic updates, permissions, interruption recovery, and destructive flows. | A control implies real behavior that needs feedback, recovery, safety, or permission handling. |
| [`mobile-native-feel`](mobile-native-feel/SKILL.md) | Audits mobile UI for safe areas, native controls, touch targets, keyboard behavior, thumb reach, sheets, gestures, and platform feel. | Mobile web or app UI feels like squeezed desktop or misses platform-native ergonomics. |
| [`design-system-architect`](design-system-architect/SKILL.md) | Architects tokens, component taxonomies, variants, galleries, drift metrics, and token-layer governance. | The design system itself needs structure, not just one-off component consistency. |
| [`typography-refinement`](typography-refinement/SKILL.md) | Refines type scale, measure, line-height, multilingual behavior, numeric data, dates, units, truncation, and typographic rhythm. | Text, numbers, headings, prose, tables, dashboards, or multilingual content carry the experience. |
| [`motion-choreography`](motion-choreography/SKILL.md) | Specifies UI motion timing, easing, choreography, loading feedback, overlay transitions, scroll motion, and reduced-motion alternatives. | Motion exists or should exist and needs to communicate state without feeling decorative or inaccessible. |
| [`reference-implementation-critique`](reference-implementation-critique/SKILL.md) | Compares reference design and implementation across geometry, rhythm, hierarchy, density, visual weight, affordance, states, and product decisions. | Claude, Figma, screenshot, or other reference artifacts need measured comparison against the real app. |
| [`taste-calibration`](taste-calibration/SKILL.md) | Uses paired works/fails specimens and calibration drills to improve UI taste with measurable smallest-change loops. | The goal is to sharpen design judgment or compare a screen against category specimens. |
| [`consistency-audit`](consistency-audit/SKILL.md) | Audits whether UI, UX, implementation, shared components, and pattern weight form one coherent product system. | Use when checking layouts, components, typography, spacing, colors, icons, copy tone, interactions, responsive behavior, states, or duplicate primitives. |
| [`product-ux-contracts`](product-ux-contracts/SKILL.md) | Preserves real product UX contracts while redesigning, restyling, refactoring, or matching a reference. | Use when routing, persistence, scroll, focus, permissions, destructive safety, media, or search click-through could be lost. |
| [`ui-state-matrix`](ui-state-matrix/SKILL.md) | Covers UI states beyond the happy path. | Use for focus, selected, disabled, loading, empty, error, success, denied, long text, localization, and responsive states. |
| [`interaction-flow-qa`](interaction-flow-qa/SKILL.md) | Exercises complete user/admin journeys end to end. | Use for search-to-detail, filter/reload/back, onboarding, modal/drawer, admin create/edit/publish, destructive, playback, or completion flows. |
| [`design-system-guardian`](design-system-guardian/SKILL.md) | Chooses reuse/extraction boundaries, defines shared contracts, migrates consumers, and prevents drift. | Use for repeated UI, duplicate fixes, component consolidation, shared API/default changes, or inconsistent neighboring surfaces. |
| [`shared-component-architecture`](shared-component-architecture/SKILL.md) | Defines reuse scope, module/public API contracts, state ownership and consumer migrations. | Use for shared component planning, wrappers/variants, extraction, splitting or independently evolving consumers; includes a typed React example, not a mandatory framework. |
| [`accessible-interaction`](accessible-interaction/SKILL.md) | Verifies keyboard, focus, ARIA, semantic controls, contrast, touch targets, reduced motion, and modal/drawer accessibility. | Use when visual or interaction changes could break non-pointer access or screen-reader-visible behavior. |
| [`data-dense-ux`](data-dense-ux/SKILL.md) | Guides dense dashboards, tables, lists, ledgers, filters, pagination, bulk actions, and operational panels. | Use when scanning, sorting, selecting, item counts, overflow, responsive compression, or large-data behavior matters. |
| [`form-flow-ux`](form-flow-ux/SKILL.md) | Covers complete create/edit form journeys. | Use for validation, dirty state, autosave, save/cancel/reset, submit loading, duplicate prevention, server errors, permission denied, uploads, and mobile keyboard behavior. |

## Firebase And Security

| Skill | Description | Context |
| --- | --- | --- |
| [`frontend-copy-deterrence`](frontend-copy-deterrence/SKILL.md) | Deters casual public text/media copying without claiming confidentiality. | Use for scoped copy/selection/drag/context-menu/touch controls while retaining editing, navigation and deliberate sharing. |
| [`frontend-source-protection`](frontend-source-protection/SKILL.md) | Reduces production source exposure and scoped bulk extraction of public data. | Use for first-party JS obfuscation, private build artifacts/maps, API boundaries and authorized rate controls with production-build checks. |
| [`account-recovery-key`](account-recovery-key/SKILL.md) | Defines generic recovery-key flows, hashing, reset, and regeneration policy. | Use for signup recovery codes, password reset without email, signed-in regeneration, and reusable auth recovery guidance. |
| [`firebase-account-management`](firebase-account-management/SKILL.md) | Clarifies Firebase Auth, Firestore user profiles, Admin SDK, custom claims, and billing-sensitive assumptions. | Use for account creation, signup/login, admin user operations, or Spark vs Blaze questions. |
| [`firebase-security-rules`](firebase-security-rules/SKILL.md) | Focuses on Firestore Rules, Admin SDK bypass behavior, service-account setup, and production access guarantees. | Use for security audits, rules changes, privileged endpoints, and Firebase deployment risk. |

## Project-Specific Skills

| Skill | Description | Context |
| --- | --- | --- |
| [`deepx-workspace-new-chat`](deepx-workspace-new-chat/SKILL.md) | Onboards the employee portal and Quotation Generator. | Reviewing employee access, draft recovery, or multi-page PDF output. |
| [`life-strong-fitness-new-chat`](life-strong-fitness-new-chat/SKILL.md) | Separates LIFE STRONG Admin and storefront work from the original KK Fitness store. | Resuming checkout, navigation or shared UI work without changing the wrong storefront. |
| [`admin-ops`](admin-ops/SKILL.md) | Defines reusable admin-operation rules for privileged actions, lifecycle flows, audit logs, and CMS/admin UX. | Use for admin portals across projects before applying a project-specific admin skill. |
| [`admin-prototype-reconciliation`](admin-prototype-reconciliation/SKILL.md) | Compares admin/CMS/dashboard prototypes against live production admin contracts. | Use before implementing a prototype into a real admin system with existing fields, workflows, auth, APIs, drafts, publish, or revisions. |
| [`coin-quest-admin-ops`](coin-quest-admin-ops/SKILL.md) | Defines safe behavior for the Coin Quest Ledger Admin Portal. | Use for Super Admin auth, users, boards, lifecycle actions, delete/reset flows, revisions, and Firebase-backed admin operations. |
| [`ledger-logic`](ledger-logic/SKILL.md) | Protects collaborative ledger identity, split math, settlement, guests, invites, and persistence. | Use for shared expense/ledger behavior across projects before applying a project-specific ledger skill. |
| [`coin-quest-ledger-logic`](coin-quest-ledger-logic/SKILL.md) | Protects Party Ledger rules for split math, invites, guests, Character IDs, and settlement. | Use for Coin Quest participant entry, payer/participant logic, reminders, direct invite links, or ledger regressions. |
| [`native-parity`](native-parity/SKILL.md) | Keeps native apps aligned with product contracts, backend data, and design parity. | Use for Expo/React Native/iOS/Android work before applying a project-specific native skill. |
| [`ios-app-development`](ios-app-development/SKILL.md) | Guides Mac toolchain inventory, native ownership, build/install/launch and runtime diagnosis. | Use for iOS setup, Simulator/iPhone, Metro, signing or native rebuild issues; preserve existing stacks and keep Android checks optional. |
| [`dootaa-new-chat`](dootaa-new-chat/SKILL.md) | Routes DOOTAA onboarding to current product, camera, dataset, build and website docs. | Use for starter prompts or continuation context; keep real-device evidence, simulated fixtures and clinical readiness distinct. |
| [`deepx-new-chat`](deepx-new-chat/SKILL.md) | Routes DeepXWorks, Portfolio, Ideas, Visitor Builders and CMS workspaces to current owners. | Use for Portfolio imports, GA4 and consent, shared editors, demo palettes, guest persistence and release context. |
| [`deepx-portfolio-export`](deepx-portfolio-export/SKILL.md) | Packages bilingual case studies and approved media as a Content Studio import ZIP. | Use for new or updated DeepX Portfolio records, publication clearance, stable IDs and per-placement image framing. |
| [`deepx-resource-export`](deepx-resource-export/SKILL.md) | Curates reusable resources for the private DeepX Resource Library. | Use for active-source shortlists, rights review, deduplicated packets, authorized intake and recorded receipts; separate from public Portfolio. |
| [`kuti-cheewa-new-chat`](kuti-cheewa-new-chat/SKILL.md) | Maps Kuti Cheewa preview pages, shared UI and owner-specific release targets. | Use for map, inventory, directory, Admin, BRD/FRD and UI Kit work while preserving sample-data and account boundaries. |
| [`elsewego-new-chat`](elsewego-new-chat/SKILL.md) | Routes ThirdShore to Meridian and keeps historical builds and ELSEWEGO separate. | Use `thirdshore` for the active island, `p-series` for the old coast or a named route to check a collection export. |
| [`lopburi-art-and-soul-new-chat`](lopburi-art-and-soul-new-chat/SKILL.md) | Routes Lopburi Art & Soul work by game edition and source owner. | Use for the Art Toy map, traffic, pins, Realistic saves, First Light or Narai Palace, keeping local QA and deployed evidence separate. |
| [`glenonchy-new-chat`](glenonchy-new-chat/SKILL.md) | Routes website, GM, backend, mobile, minigame and Godot work to distinct owners. | Use for cross-surface handoffs, membership recovery or game economy; keep web, admin and device evidence separate. |
| [`glenonchy-website-new-chat`](glenonchy-website-new-chat/SKILL.md) | Maps the public storybook website to its current guide, design contract and source. | Use for website-only context or handoffs without inheriting GM/mobile scope or release permission. |
| [`glenonchy-website-design`](glenonchy-website-design/SKILL.md) | Preserves approved storybook composition, paper safe areas and responsive proportions. | Use for website artwork, type, sizing, navigation, motion or scoped visual review. |
| [`korat-tan-phai-new-chat`](korat-tan-phai-new-chat/SKILL.md) | Routes Korat web, no-code CMS and connected iOS work to current contracts. | Verify the application branch, forecast search, six-month Excel coverage, CMS recovery and native parity limits. |
| [`coin-quest-native-parity`](coin-quest-native-parity/SKILL.md) | Keeps the Coin Quest native Expo app aligned with the web data model and native build requirements. | Use for native app changes, iOS/Android gates, `playerModules`, and web/native parity checks. |
| [`coin-quest-new-chat`](coin-quest-new-chat/SKILL.md) | Routes Coin Quest Ledger onboarding to current web/native, Firebase and release docs. | Use for starter prompts or context pickup with current checkout ownership and separate source, Simulator, CI and production evidence. |
| [`site-maintainer`](site-maintainer/SKILL.md) | Maintains website projects where source, generated deploy artifacts, docs, tests, and hosting output must stay aligned. | Use for static/built sites, CMS/admin site work, generated deploy folders, build scripts, deploy prep, and work logs. |
| [`covermate-design-spec`](covermate-design-spec/SKILL.md) | Preserves CoverMate website/Admin and separate motor-poster design contracts. | Use for UI/CMS, poster exports, SEO or copy/image deterrence; distinguish source, deployment, search results and print evidence. |
| [`covermate-new-chat`](covermate-new-chat/SKILL.md) | Routes CoverMate website, Admin, poster and maintenance tasks to current owners. | Use for product/CMS, SEO, content protection, scheduled CI diagnosis, retention or release context without unnecessary setup/builds. |
| [`kaset-tan-phai-new-chat`](kaset-tan-phai-new-chat/SKILL.md) | Onboards fresh Codex chats for the Kaset Tan Phai / เกษตรทันภัย public water-risk alert project, including Nakhon Ratchasima dashboard decisions. | Use when creating a new-chat prompt, handoff prompt, context checklist, or task-specific pickup map for Kaset UI, data, Nakhon Ratchasima routes/geodata, map behavior, alerts, notifications, operations, QA, release, or deploy work. |
| [`korat-tan-phai-shared-components`](korat-tan-phai-shared-components/SKILL.md) | Preserves Korat Visitor/Admin shared UI and separate data/session ownership. | Use for controls, dialogs, maps, forecast analysis, CMS presentation or illustrated loading; native keeps its own primitives. |
| [`mongkol-new-chat`](mongkol-new-chat/SKILL.md) | Maps Mongkol Wela's directory, history, commerce, Admin and retention contracts. | Use for context pickup or handoffs while distinguishing local work, prepared imports and verified live publication. |
| [`kk-fitness-new-chat`](kk-fitness-new-chat/SKILL.md) | Maps the KK Fitness Astro storefront, purchase flow and readiness gate. | Use for product/cart work while preserving local-only order/evidence limits and release boundaries. |
| [`numchok-fitness-new-chat`](numchok-fitness-new-chat/SKILL.md) | Maps Numchok Fitness storefront, Neon-backed CMS and release workflow. | Use for content/catalogue editing, signed Admin sessions, preview/publication wiring and runtime readiness checks. |
| [`hospital-elearning-new-chat`](hospital-elearning-new-chat/SKILL.md) | Maps Hospital E-learning owners, Thai UI, auth, media and learning contracts. | Use for context pickup and scoped maintenance without conflating its shell, assessment or release with TPNA. |
| [`thai-palliative-nurse-new-chat`](thai-palliative-nurse-new-chat/SKILL.md) | Onboards the Thai Palliative Nurse association website. | Use for public pages, membership, tracking, CMS read API and Learning Hub, separate from the conference repository. |
| [`tpna2569-new-chat`](tpna2569-new-chat/SKILL.md) | Onboards the standalone TPNA 2569 conference portal. | Use for activities, Admin, prize wheels, closing stage, UAT and traceable requirements/test evidence. |
| [`notenwert-maintainer`](notenwert-maintainer/SKILL.md) | Defines the operating playbook for the Notenwert project. | Use for Notenwert implementation, CMS/admin work, tests, docs, deploy prep, and commits. |
| [`tts-audio-assets`](tts-audio-assets/SKILL.md) | Manages TTS audio generation, reuse, audits, naturalness QA, voice policy, and data wiring across projects. | Use for lesson audio, UI playback, dialogues, prompts, stale/missing audio, or audio ID wiring. |
| [`shane-thai-audio-generator`](shane-thai-audio-generator/SKILL.md) | Manages Google Chirp audio generation, regeneration, audit, and QA for Thai lessons. | Use for Shane Thai lesson audio, Thai TTS text, audio IDs, voice selection, stale/missing audio, or naturalness fixes. |
| [`shane-thai-export-chatgpt`](shane-thai-export-chatgpt/SKILL.md) | Exports Shane Thai learner lesson content into ChatGPT-ready patch packets. | Use for all-lesson ChatGPT exports, lesson patch packets, or future learner tab/module proposal packets. |
| [`shane-thai-image-assets`](shane-thai-image-assets/SKILL.md) | Manages image selection, generation, reuse, cropping, and QA for Thai vocabulary lessons. | Use for Shane Thai lesson art, badge imagery, Unit image generation, or semantic asset mapping. |
| [`shane-thai-new-chat`](shane-thai-new-chat/SKILL.md) | Onboards a fresh Codex chat with Shane Thai read order, durable rules, skills, commands, and starter prompt. | Use when creating a new-chat prompt, handoff prompt, context checklist, or task-specific pickup map for Shane Thai. |
| [`shane-thai-prod-smoke`](shane-thai-prod-smoke/SKILL.md) | Runs safe authenticated production smoke checks for Shane Thai using the dedicated dummy learner account. | Use after Shane production deploys or when verifying login, topbar, Learning hub, learner-flow smoke, or production screenshot evidence. |
| [`image-boundary`](image-boundary/SKILL.md) | Routes image-boundary work to iteration, polish, max non-explicit, recovery, or safety-map skills. | Use when the user invokes image-boundary work broadly or is unsure which boundary skill applies. |
| [`image-boundary-efficient`](image-boundary-efficient/SKILL.md) | Speeds image-boundary loops by reducing wasted generations while preserving quality and safety. | Use when the user wants faster/cheaper image-boundary work, fewer retries, less blocking, or wants efficient mode toggled. |
| [`image-boundary-iteration`](image-boundary-iteration/SKILL.md) | Controls adult non-explicit image iteration with prompt hygiene, verdict loops, branch notes, and logging. | Use for the nudity-reference-prompting project when continuing boundary-forward visual iterations or maintaining baselines. |
| [`image-boundary-nonexplicit-max`](image-boundary-nonexplicit-max/SKILL.md) | Pushes adult fantasy/editorial image prompts to the strongest safe non-explicit result. | Use when the user wants maximum sensual intensity without explicit nudity detail, sexual acts, or safety evasion. |
| [`image-boundary-polish`](image-boundary-polish/SKILL.md) | Restores image quality without increasing an accepted boundary level. | Use when boundary-forward non-explicit images need face, hand, linework, water, anatomy, or artifact cleanup before another iteration. |
| [`image-boundary-rejection-recovery`](image-boundary-rejection-recovery/SKILL.md) | Recovers safely after generation blocks, user rejects, underdelivery, identity drift, or quality collapse. | Use when a prompt family fails and needs backtracking, change-of-HOW, polish, or redraw strategy. |
| [`image-boundary-safety-map`](image-boundary-safety-map/SKILL.md) | Maps risk zones and safe routes for near-boundary adult non-explicit image prompts. | Use before stronger sensuality, fewer garments, transparent water, bedroom/bathhouse, or other near-limit image requests. |

## Image And Media Sourcing

| Skill | Description | Context |
| --- | --- | --- |
| [`mac-local-character-media`](mac-local-character-media/SKILL.md) | Plans offline character image and video work on Apple Silicon Macs. | Estimating unified memory and storage or planning consistent edits and shots. |
| [`windows-local-character-media`](windows-local-character-media/SKILL.md) | Plans offline character image and video work on Windows. | Checking GPU backend support, VRAM, system RAM and character continuity. |
| [`open-game-assets`](open-game-assets/SKILL.md) | Evaluates third-party art for games and interactive 3D scenes. | Comparing character bases, facial rigs or scenery with custom art by rights, visual fit and runtime cost. |
| [`cinematic-video-production`](cinematic-video-production/SKILL.md) | Plans, produces and reviews films, animation and mixed footage. | Testing a difficult shot, preserving character likeness in motion or checking an edit against reference footage. |
| [`game-art-production`](game-art-production/SKILL.md) | Produces game characters, motion, level art and explorable 3D worlds. | Use for turnarounds, facial animation, sprite sheets, rigs, tilesets and 3D scenes in the target engine. |
| [`ai-video-creator`](ai-video-creator/SKILL.md) | Creates or revises videos with AI narration, synchronized actions/captions and export QC. | Use for demos, explainers, walkthroughs or localized timing/pronunciation fixes; global alias is available. |
| [`course-image-assets`](course-image-assets/SKILL.md) | Manages educational course image generation, reuse, mapping, crop fixes, and QA. | Use for vocabulary images, lesson card art, visual hints, badges, and semantic educational image mapping. |
| [`placeholder-image`](placeholder-image/SKILL.md) | Sources, selects, replaces, crops, and audits placeholder images as real product content. | Use when populating missing images, replacing weak stock, finding hero/card/gallery photos, fixing crops, or making an image sourcing playbook. |
