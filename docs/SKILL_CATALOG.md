# Skill Catalog

This catalog explains what each skill is for and the context in which it should
be used. The shorter index in [../README.md](../README.md) is for quick scanning;
this file is for choosing the right skill during real work.

Reusable, non-project-specific skills also have `global-*` aliases. See
[GLOBAL_SKILLS.md](GLOBAL_SKILLS.md) for the alias map and the list of skills
that intentionally remain project-specific or specialized.

## Repository-Scoped Native Design

### ui-ux-expert-mobile-native

- Skill file: [SKILL.md](../.agents/skills/ui-ux-expert-mobile-native/SKILL.md)
- Description: Standalone native design, implementation, critique and repair
  guidance for iOS/iPadOS and Android, selecting the project's existing stack.
- Use when: Working on native screens, flows, shared controls, visual defects,
  accessibility or platform behavior in SwiftUI/UIKit, Compose/Views,
  React Native/Expo or Flutter. Not a responsive-web/PWA skill.
- Installation: Initially imported from v0.1.0 into `.agents/skills/`; the owner
  then approved a separate user-level copy at `~/.agents/skills/` on 2026-10-17.
  Codex 0.163.0-alpha.10.2 discovered both scopes enabled that day. On 2026-11-01,
  the repo copy was refreshed from the live user copy, adding project design
  contracts, Flutter peer-control sizing and more precise native evidence rules.
- Evidence: Initial package structure and 35 supplied unit tests passed on
  2026-10-17; SDK calls in those tests are mocked. No native app build, visual
  review or UI/UX quality
  claim follows from those results. The external tests/evaluation kit were not
  copied into the installation. Follow its tooling reference for actual app work.
- Boundary: Preserve the separate web `ui-ux-expert`; install alone does not
  authorize app redesign, SDK installation or copying references into root AGENTS.

## General Workflow

### deepx-release-qa

- Skill file: [SKILL.md](../skills/deepx-release-qa/SKILL.md)
- Use when: Selecting required cases and presenting evidence to a PM before UAT.
- Use CHANGE for scoped edits, RETEST for a previously reported issue and
  RELEASE for a recommendation to the PM. The [guide](../skills/deepx-release-qa/references/DeepX-Release-QA.md)
  and [results template](../skills/deepx-release-qa/assets/QA-Results-Template.csv)
  distinguish required checks from advisory findings. The [hit-target example](../skills/deepx-release-qa/examples/p0-form-hit-target/READ-ME.md)
  uses simulated data. Its browser scripts launch a separate browser; do not
  run them where only an existing session is permitted. Release authorization
  and deployment checks remain separate.

### stop-slop

- Skill file: [SKILL.md](../skills/stop-slop/SKILL.md)
- Use when: Removing filler and repetitive writing patterns from a draft.
- Compare [worked examples](../skills/stop-slop/references/examples.md) and patterns
  against the author's intended voice. Preserve meaning and technical terms.
  Includes the [original license](../skills/stop-slop/LICENSE) from Hardik Pandya.

### brd-frd-test-cases

- Skill file: [SKILL.md](../skills/brd-frd-test-cases/SKILL.md)
- Description: Creates and maintains linked BRDs, FRDs, Test Cases, traceability,
  coordinated change records and execution evidence.
- Use when: Authoring or reviewing requirements, deriving acceptance cases,
  revising a linked document/workbook pack, or recording scoped UAT results.
- Files: `SKILL.md` owns routing and the workflow; the five references cover
  requirements, case design, traceability/change control, execution/evidence
  and a fictional worked example. `agents/openai.yaml` supplies picker metadata.
- Google authoring: Google Docs, Sheets, Slides and other Google-native
  deliverables require Google Sans only, actual saved-font verification and
  explicit limitations rather than silent substitution. Preserve editable scope,
  formulas, links and original evidence images. Other authoring formats retain
  their own typography conventions.
- Boundaries: Designed coverage, observed implementation, execution, publication
  and acceptance are separate facts. Partial evidence cannot become a full pass.
  Use the repo-only `global-brd-frd-test-cases` alias for explicit global routing.

### project-onboarding

- Skill file: [../skills/project-onboarding/SKILL.md](../skills/project-onboarding/SKILL.md)
- Description: Builds a reliable mental map of a repository before implementation.
- Use when: Starting in an unfamiliar or returning codebase, continuing from
  handoff notes, finding commands, locating deploy paths, or preparing a safe
  implementation plan.
- Typical context: `README*`, `AGENTS*`, `CLAUDE*`, `HANDOFF*`, `Memory*`,
  docs, package files, CI config, deployment config, and current `git status`.
- Regional guidance: For new infrastructure, use
  [Thailand-first defaults](../skills/project-onboarding/references/region-defaults.md),
  explicit service-supported placement and compatible compute/data regions.
  Preserve approved existing topology; the preference is not migration or spending
  authorization. `site-maintainer`, `release-gate` and `uat-environment` share it.

### docs-cartographer

- Skill file: [../skills/docs-cartographer/SKILL.md](../skills/docs-cartographer/SKILL.md)
- Description: Creates or updates project maps that explain routes, modules,
  data flow, ownership boundaries, commands, and handoff context.
- Use when: A project needs site maps, architecture docs, interaction maps,
  onboarding docs, memory docs, or better navigation for future sessions.
- Typical context: Existing docs first, then current routes, components, APIs,
  state stores, auth, config, tests, scripts, and deployment files.

### regression-hunter

- Skill file: [../skills/regression-hunter/SKILL.md](../skills/regression-hunter/SKILL.md)
- Description: Searches for a broader class of failures after one bug reveals a
  pattern.
- Use when: Checking for similar hardcoded values, stale placeholders, duplicated
  logic, fragile selectors, or repeated behavior breaks across a codebase.
- Typical context: The concrete bug, violated invariant, related strings,
  selectors, helpers, tests, fixtures, demos, and generated docs.

### release-gate

- Skill file: [../skills/release-gate/SKILL.md](../skills/release-gate/SKILL.md)
- Description: Defines proportional verification before commit, push, deploy,
  merge, release, or handoff across all active deliverables. Required failed,
  blocked, pending, or unrun checks block readiness; disclosure is not a pass.
- Use when: Shipping changes, opening a PR, deploying, checking readiness, or
  confirming a feature is safe enough to publish.
- Typical context: `git status`, staged and unstaged diffs, affected surfaces,
  available test/build commands, browser verification for frontend changes, and
  deployment target.
- CI evidence: Record run/attempt, tested SHA, relevant jobs, terminal results,
  and deployment target where applicable. A green workflow with required tests
  skipped, or secrets merely present, does not establish readiness. Route actual
  Actions failure diagnosis to `github-actions-repair`.
- Release waits: Set measured diagnostic checkpoints, inspect failures before
  retrying, and keep push, CI, build readiness, promotion and monitoring evidence
  separate. Docs-only evidence reuse must prove the exact eligible baseline.
- Integration: Preserve dirty source worktrees, reconcile unshipped schema
  unions and guarded draft patches, and verify publication independently of the
  source push. Rate-limited smoke checks need diagnosis and a shared request
  budget, not protection bypasses or duplicate deployments.
- Infrastructure changes: Verify actual resource/function regions against the
  shared Thailand-first preference and recorded exceptions; a build region alone
  is not runtime-placement evidence.

### github-actions-repair

- Skill file: [../skills/github-actions-repair/SKILL.md](../skills/github-actions-repair/SKILL.md)
- Global alias: [global-github-actions-repair](../skills/global-github-actions-repair/SKILL.md)
- Description: Diagnoses failed, slow or stalled GitHub Actions runs and verifies the smallest
  evidence-backed repair without weakening checks or exposing credentials.
- Use when: Investigating recurring failure emails, workflow logs, setup timeouts,
  missing/scoped secrets, authentication failures, flaky checks, or a mismatch
  between workflow ref and deployment target, missing triggers/checks or pending
  promotion. Inspect causal errors and progress before another attempt.
- Typical context: Repository/workflow/event, branch/SHA, run ID/attempt,
  first causal error, recent relevant runs, exact secret names and scope,
  authorized workflow side effects, and terminal checks for the fixed revision.
- Boundary: Ordinary release readiness belongs to `release-gate`; authenticated
  live checks use `prod-smoke-harness`. Historical notifications are not proof of
  a current failure. Reruns, publishing, production writes, and cross-chat work
  still require their own applicable authorization; secret values stay out of chat.

### github-actions-usage

- Skill file: [../skills/github-actions-usage/SKILL.md](../skills/github-actions-usage/SKILL.md)
- Global alias: [global-github-actions-usage](../skills/global-github-actions-usage/SKILL.md)
- Description: Measures Actions runner work, repeated runs and artifact/cache
  usage, then chooses evidence-backed optimizations without losing coverage.
- Use when: Auditing CI usage/costs, duplicate work, browser/dependency setup,
  caching, artifacts or conservative docs-only workflow routing.
- Typical context: Bounded run/attempt/job history, current billing evidence,
  comparable workflow modes, runner types, exact baseline SHA, affected consumers
  and required aggregate gates. Elapsed time and billed usage are different.
- Boundary: Failures route to `github-actions-repair`; publishing uses
  `release-gate`. No implicit spending, visibility/credential changes, artifact
  deletion or required-check bypass. Savings need comparable post-change evidence.

### rollback-guardrail

- Skill file: [../skills/rollback-guardrail/SKILL.md](../skills/rollback-guardrail/SKILL.md)
- Description: Classifies rollback risk. Pauses and understood reversible edits
  stay lightweight; risky work loss requires concrete authorization and recovery.
- Use when: Rollback, removal, replacement, history/data changes, or uncertain
  ownership could discard work, or when releasing after a risky rollback.
- Typical context: `git status`, recent diffs, untracked files, checkpoint path,
  staged and unstaged patches, restore note or `docs/rollback-parking-lot.md`,
  live routes affected, parked features, removed verification, and follow-up
  smoke/test evidence.

### efficient-execution

- Skill file: [../skills/efficient-execution/SKILL.md](../skills/efficient-execution/SKILL.md)
- Description: Chooses the smallest quality-preserving path through discovery,
  implementation, verification, commit, push, deploy, handoff work, and
  usage-budget decisions while tracking every active deliverable to completion.
- Use when: Work feels slow, the user asks to move faster or spend less usage, a
  check plan needs batching or trimming, existing evidence might be reused, or a
  task needs protection against missed requirements during interruptions,
  context compaction, or work involving multiple deliverables.
- Typical context: Active requests and acceptance criteria, pending/done/blocked
  status, chosen depth, source and environment state, current evidence,
  asynchronous operation results, affected companion outputs, and blockers.
- Reference depth: Exact fidelity alone does not trigger a deep pass. Use current
  scoped evidence for isolated repairs; escalate for broader claims, affected
  shared/behavioral contracts, or insufficient targeted evidence.
- Completion rule: Stop adding checks once evidence is sufficient, but finish
  every active deliverable before claiming completion. Preserve unfinished work
  when messages arrive, reuse evidence only when all relevant conditions match,
  and distinguish implemented, verified, and blocked outcomes. For skill syncs,
  compare the live source with the archive and update affected catalogs; confirm
  the intended remote commit when publishing is authorized. A clean archive or
  successful local command alone does not prove the requested endpoint.
- Publishing recovery: Batch known corrections, collect existing review results,
  and diagnose overdue phases with measured checkpoints. One evidence-supported
  unchanged transient rerun is not permission to retry until green.

### usage-budget-gate

- Skill file: [../skills/usage-budget-gate/SKILL.md](../skills/usage-budget-gate/SKILL.md)
- Description: Thin compatibility router for proportional-effort prompts now
  owned by `efficient-execution`.
- Use when: Existing prompts mention `$usage-budget-gate`, or the user asks to
  avoid high usage, move faster or cheaper, decide fast versus deep mode, set
  stop rules, define escalation triggers, or prevent broad audits from running
  unnecessarily.
- Typical context: Read `$efficient-execution`; then report chosen depth,
  evidence needed, stop rule, escalation triggers, checks intentionally skipped,
  user-visible risk, and residual risk after the chosen pass.

### uat-environment

- Skill file: [../skills/uat-environment/SKILL.md](../skills/uat-environment/SKILL.md)
- Description: Defines lightweight production-like preview/UAT environments,
  seed/reset data, auth policy, complete acceptance coverage, and promotion gates
  that require passed checks and current evidence, plus post-promotion verification.
- Use when: Frontend UI, admin/CMS, auth/data/API/config, generated assets,
  reference parity, mobile QA, or deploy readiness needs realistic verification
  before production.
- Typical context: UAT URL, build or commit, isolated env vars/secrets, data
  fixture/reset plan, test accounts and roles, auth mode, external-service
  boundaries, routes/flows checked, logs/screenshots, skips, promotion decision,
  and rollback path.
- Regional setup: Keep each isolated backend close to its own data, record
  regional differences from production, and preserve explicit existing exceptions.

### prod-smoke-harness

- Skill file: [../skills/prod-smoke-harness/SKILL.md](../skills/prod-smoke-harness/SKILL.md)
- Description: Sets up, documents, runs, or audits safe production and preview
  smoke harnesses for web apps.
- Use when: A deployed app needs HTTP smoke, browser smoke, authenticated smoke
  policy, Playwright automation, production screenshot evidence, test-account
  rules, or a reusable post-deploy harness.
- Typical context: Production/preview URLs, commit or build under test, approved
  smoke account policy, auth providers and roles, allowed live mutations,
  cleanup/reset path, routes to verify, console/network failure policy,
  snapshots, skipped checks, and release decision.
- Actions integration: Reuse exact workflow secret names, check event/environment
  access, and prove real sign-in on the intended target. An explicitly authorized
  dedicated privileged test account may be appropriate; harness configuration
  alone does not authorize production writes. Setup-only repairs may reuse the
  existing required harness reports without a new full-site visual audit.
- Hosting challenges: Distinguish provider 403/429 challenges from application
  failure. Approved automation credentials need exact-origin and redirect safety,
  sanitized logs and final live monitor evidence, not only fixture success.

### production-asset-smoke

- Skill file: [../skills/production-asset-smoke/SKILL.md](../skills/production-asset-smoke/SKILL.md)
- Description: Verifies deployed website media and asset rendering after image,
  video, CMS, fallback, service-worker, or deploy changes.
- Use when: Production or preview pages need proof that images, CSS
  backgrounds, videos, posters, lazy-loaded assets, fallbacks, and external
  media domains render without broken requests, stale URLs, ORB/CORS failures,
  or blank boxes.
- Typical context: Deploy URL, commit/build, route list, changed media surfaces,
  stale domains to check, browser network failures, DOM media source inventory,
  screenshots, fallback decisions, rerun result, and residual media risk.

### responsive-design

- Skill file: [../skills/responsive-design/SKILL.md](../skills/responsive-design/SKILL.md)
- Description: Designs, implements and repairs responsive web layouts while
  preserving brand, content, actions, composition and interaction state.
- Use when: Adapting desktop, tablet or mobile references; planning new web
  layouts; selecting content-driven breakpoints/container queries; or repairing
  cramped, overflowing or poorly balanced layouts across intermediate widths.
- Typical context: Source/reference viewport, user task, real Thai/English
  content, shared layout owners, behavior matrix, transition boundaries and
  current inspected screenshots. Routes from `ui-ux-expert` and
  `ui-ux-orchestrator`; use `mobile-web-qa` for platform-specific verification.
- Resources: Focused layout and verification references, source-kit provenance,
  and a Playwright initial-state collector with executable fixture tests.
  Helper/structural checks are not UI/UX quality or accessibility certification.
- Scope: Reusable web skill, not native app design or permission to deploy.
  The archive also includes the thin `global-responsive-design` alias.

### mobile-web-qa

- Skill file: [../skills/mobile-web-qa/SKILL.md](../skills/mobile-web-qa/SKILL.md)
- Description: Audits responsive web UI across representative mobile, tablet,
  desktop, browser-engine, and platform constraints.
- Use when: Checking iPhone, Android, tablet, Safari, Chrome on iOS, keyboard
  behavior, safe areas, touch targets, overflow, sticky regions, modals,
  WebViews, zoom, responsive media, mobile performance, or pre-deploy frontend
  QA.
- Typical context: A local or deployed URL, primary flows, viewport matrix,
  screenshots, console output, failed assets, dynamic content states, and
  `ui-ux-expert/references/responsive-web-design.md` for full-site responsive
  work.

### snapshot

- Skill file: [../skills/snapshot/SKILL.md](../skills/snapshot/SKILL.md)
- Description: Captures, crops, inspects, and presents UI screenshots with
  enough surrounding context for review.
- Use when: The user asks for screenshots, snapshots, before/after evidence,
  reference/development side-by-side evidence, UI comparisons, crops, viewport
  captures, production smoke evidence, or says a screenshot is too tight or
  missing context. Also use page-level evidence for whole-page/dashboard reviews,
  redesign, page-length, information-architecture, or page-level parity claims.
- Typical context: Target URL or app state, viewport, route, scroll position,
  interaction state, computed geometry when useful, full-page or labeled
  top/middle/bottom contact-sheet proof when the whole page matters, and
  absolute screenshot paths for final presentation.

Snapshot gate: invoke `snapshot` before modifying existing visible UI and after
the final visual edit. Revisions require Before/After; reference-led revisions
include Reference, while new screens use Reference/Development. Label missing
genuine historical evidence instead of reconstructing it. Personally inspect real,
unretouched comparisons, relevant variants and initial viewport fit. A narrow
repair needs only its contextual region; whole-page claims need broader evidence.
Skill/source-documentation changes alone do not require an unrelated app capture.

## Design And Visual Parity

### frontend-design

- Skill file: [SKILL.md](../skills/frontend-design/SKILL.md)
- Use when: Choosing typography, layout and motion for a new interface and checking accessibility.
- Pair the [aesthetic playbook](../skills/frontend-design/references/aesthetic-playbook.md)
  with implementation patterns and the optional vanilla starter. Follow
  existing brand and snapshot requirements. For approved mockups, use
  `mockup-to-product` rather than inventing a direction.
  Includes the [original license](../skills/frontend-design/LICENSE) from Vipul Gupta.

### claude-design-md-request

- Skill file: [../skills/claude-design-md-request/SKILL.md](../skills/claude-design-md-request/SKILL.md)
- Description: Drafts or refines Claude Design prompts that ask for
  implementation-ready Markdown handoffs/specs.
- Use when: The user wants a Claude MD request, Claude handoff prompt,
  component mapping request, design-to-code spec request, or a prompt that
  separates visual facts from product recommendations while preserving existing
  app contracts.
- Typical context: Target surface, screenshots, standalone HTML, prototypes,
  Figma notes, existing app route/source files, prevail rules, do-not-touch
  areas, required states/viewports, known product decisions, and acceptance
  checks Codex can verify.

### claude-design-reference-bundle

- Skill file: [../skills/claude-design-reference-bundle/SKILL.md](../skills/claude-design-reference-bundle/SKILL.md)
- Description: Creates upload-ready Claude Design handoff/reference bundles
  from live pages, local routes, screenshot sets, or prototypes.
- Use when: Claude Design needs a visual replication package with screenshots,
  measured specs, product context, state coverage, implementation contracts, and
  a paste-ready prompt, especially when a standalone HTML/to-a-tee export would
  be slower than a reference bundle.
- Typical context: Source route/URL or local file, desktop and mobile
  screenshots, relevant states, generated `metrics.json`, manifest, project
  context, design spec, reference states, implementation contract, prompt file,
  and quality-gate exceptions.

### codex-handoff-for-claude

- Skill file: [../skills/codex-handoff-for-claude/SKILL.md](../skills/codex-handoff-for-claude/SKILL.md)
- Description: Packages Codex's context, constraints, evidence, and acceptance
  checks into implementation-ready Markdown handoffs for Claude or Claude
  Design.
- Use when: The user asks to hand off a screen, route, component, prototype,
  screenshot set, design task, or implementation brief to Claude, especially for
  UI/UX work using `ui-ux-expert`.
- Typical context: Target surface, artifacts Codex has inspected, source-of-
  truth precedence, `DO NOT TOUCH` boundaries, product contracts, visual
  geometry, interaction states, responsive behavior, accessibility notes,
  confidence labels, open questions, and acceptance checks.

### mockup-to-product

- Skill file: [../skills/mockup-to-product/SKILL.md](../skills/mockup-to-product/SKILL.md)
- Without installed skills, use the [standalone Thai prompt](MOCKUP_TO_PRODUCT_TH.md).
- Description: Implements approved mockups as the visual target while preserving
  real product behavior, artwork, typography, materials and component anatomy.
- Use when: Reference-led product work needs faithful implementation with
  authorized adaptation, or repeated visual rework needs a design review.
- Typical context: Selected image/HTML references, actual rendered product,
  fixed versus flexible constraints, shared owners, truthful data substitutions,
  desktop/tablet/mobile image inspection, scoped snapshots and affected behavior checks.
- Updated guidance: Compare the same UI state, derive compactness from the
  selected reference, and preserve real results and controls rather than copying
  an illustrative height. Check alignment within controls, between peers, and
  within groups; inspect actual asset geometry and repeated user corrections.
  [Shared surfaces](../skills/mockup-to-product/references/shared-surfaces.md)
  separates page frames, banners, imagery, and primitives with real consumer
  migration and cross-page proof.
- Authoring and fidelity: Match complete component anatomy, actual glyphs, and
  role-specific typography at comparable content scale. For editable designs,
  exercise real insertion/order/visibility/style controls and save/reopen, then
  inspect live canvas, Preview, and public output. Capture Before automatically
  before editing and disclose missing captures. For responsive web work, inspect
  desktop, tablet and mobile independently; narrow changes keep framing to the
  touched region and its neighbors at the required widths.
- Automatic repair: A material in-scope mismatch or repeated user correction
  loads `mockup-fidelity-repair` in the same task. Diagnose the responsible owner,
  fix and inspect fresh renders, protect views that already match and report
  missing references as verified adaptations only when their reflow is tested.
- Artwork: Complete every in-scope slot, including lower-page and responsive/state
  variants. The [artwork completion workflow](../skills/mockup-to-product/SKILL.md#artwork-coverage-and-completion)
  maps reference/source, required creation/repair, final file/consumer and visual
  review. Reuse suitable originals or complete eligible missing art with image
  tooling; arbitrary stock/generated filler, repeated images for distinct slots
  and unapproved placeholders cannot close fidelity work. Preserve source/identity/
  licensing constraints, animation manifests and native text-safe bounds. Generated
  or wired assets still require actual rendered review; genuine constraints leave
  named blockers, not a lower-quality substitute or a completed verdict.
- Evidence and tooling: [Reference evidence](../skills/mockup-to-product/references/reference-evidence.md)
  distinguishes observed/measured/inferred/unknown claims, calibrates image/CSS
  scale and resolves mixed authority. [HTML workflow](../skills/mockup-to-product/references/html-reference-workflow.md)
  includes an optional standard-library inventory helper with tested legacy CLI
  support. It does not analyze images or certify rendered quality.
- Boundary: Product judgment is the default. Preserve explicitly requested exact
  constraints within their stated scope, without an exact-by-default mode or
  per-spacing exceptions ledger. Inspiration-only work uses design-direction
  skills. Flexibility does not authorize lost features or unsupported authoring.
- Consolidation and checks: [REFERENCE_PARITY_MIGRATION.md](REFERENCE_PARITY_MIGRATION.md).

### mockup-fidelity-repair

- Skill file: [SKILL.md](../skills/mockup-fidelity-repair/SKILL.md)
- Global alias: [global-mockup-fidelity-repair](../skills/global-mockup-fidelity-repair/SKILL.md)
- Description: Course-corrects existing UI that misses an approved mockup,
  including implementations that match at only one viewport.
- Use when: A user reports visual mismatch, a prior mockup implementation needs
  another pass, or rendered review finds viewport, language or state gaps.
  `mockup-to-product` invokes this workflow automatically for material mismatches.
- Workflow: Confirm reference, actual renderer and view state; capture Before;
  diagnose composition, type, crop or data binding; repair the responsible owner;
  inspect fresh Reference/Before/After evidence and affected behavior. Keep
  already-correct views in the regression set and distinguish adaptation from
  reference matching, unresolved mismatch and unverified views.
- Artwork repairs: Inventory the affected slots, protect suitable art, and
  reconstruct/redraw eligible missing or inadequate assets rather than masking
  them with CSS or unrelated replacements. Finish the in-scope set, not only
  marked examples or the hero. Inspect each repaired asset in its real consumers;
  required pending, mismatched or unreviewed art keeps the repair incomplete.
- Files: `SKILL.md` holds the repair loop, `agents/openai.yaml` supplies picker
  metadata, and [repair lessons](../skills/mockup-fidelity-repair/references/repair-lessons.md)
  provides composition, brand/crop, CMS and load-transition examples. Example
  project files are provenance, not dependencies or universal design rules.
- Boundary: First implementation belongs to `mockup-to-product`; tricky reflow
  uses `responsive-design` and matched visual proof uses `snapshot`. Keep the
  repair scoped to requested views and affected consumers. Structural validation
  of this package is not evidence that an app matches its mockup.

### claude-to-a-tee

- Skill file: [../skills/claude-to-a-tee/SKILL.md](../skills/claude-to-a-tee/SKILL.md)
- Description: Compatibility router to `mockup-to-product`.
- Use when: Existing prompts explicitly invoke the old name. New prompts should
  use `mockup-to-product` or `global-mockup-to-product`.
- Compatibility: Old reference paths redirect to canonical guidance. The old
  extractor CLI forwards to the generic HTML helper, retaining its legacy
  output-directory default and worklog filename. Install the canonical skill
  alongside this router; do not maintain a second copy of the workflow here.

### design-direction

- Skill file: [../skills/design-direction/SKILL.md](../skills/design-direction/SKILL.md)
- Description: Defines, critiques, or preserves product visual direction across
  projects, including valid image-only, HTML/prototype, and mixed handoffs.
- Use when: Creating design briefs, redesign strategy, visual north stars,
  brand/product UX principles, public vs admin UX direction, typography/color/
  imagery guardrails, Claude Design prompts, or implementation handoff guidance.
- Typical context: Product purpose, audience, positioning, existing design
  briefs, screenshots/prototypes, brand assets, current implementation, design
  system primitives, responsive behavior, and release constraints. Handoffs name
  source authority, image calibration limits, missing states, and adaptations;
  they do not require HTML when only images are available.

### export-html

- Skill file: [../skills/export-html/SKILL.md](../skills/export-html/SKILL.md)
- Description: Creates to-a-tee standalone/offline HTML exports and clickable
  prototypes for design handoff, visual audit, or state review.
- Use when: The user asks to export HTML, standalone HTML, offline HTML,
  clickable prototypes, design handoff files, or Claude/Figma-inspectable
  reference artifacts.
- Typical context: Source screen or route, live app screenshots/computed
  dimensions, state inventory, product CSS/assets/copy, responsive breakpoints,
  browser verification of the exported file, existing dependency/tooling state,
  and cleanup rules that avoid deleting useful `node_modules` while still never
  committing it.
- Evidence: Compare source/asset hashes and capture targets before treating a
  stale export as a product regression. Native captures and an HTML interaction
  prototype are different evidence; regenerate only the affected states.

### global-full-design-spec

- Skill file: [../skills/global-full-design-spec/SKILL.md](../skills/global-full-design-spec/SKILL.md)
- Description: Exports comprehensive implementation-ready UI design specs from
  screenshots, source files, CSS, routes, prototypes, live app state, or design
  references.
- Use when: The user asks for a full or detailed design spec, exhaustive design
  handoff, complete page contract, source-mapped spec, accessibility/state
  matrix, or Markdown artifact that future Codex/Claude/dev work can implement
  from without rediscovery.
- Typical context: Screenshot/design reference, runtime route or surface,
  implementation files, styling/design-system files, components, states,
  responsive behavior, accessibility contract, guardrails, and QA checklist.

### global-quick-design-spec

- Skill file: [../skills/global-quick-design-spec/SKILL.md](../skills/global-quick-design-spec/SKILL.md)
- Description: Exports concise implementation-ready UI design specs quickly from
  screenshots, source files, CSS, routes, prototypes, or live app state.
- Use when: The user asks for a quick or fast design spec, lightweight design
  handoff, concise page spec, screenshot-to-spec export, or reusable Markdown
  artifact without redesigning or modifying app code.
- Typical context: Provided screenshot or visual artifact, likely route/source
  files, relevant component and style ranges, existing handoff examples,
  layout, visible components, tokens/styles, responsive behavior, accessibility,
  guardrails, and short QA checklist.

### notenwert-design-direction

- Skill file: [../skills/notenwert-design-direction/SKILL.md](../skills/notenwert-design-direction/SKILL.md)
- Description: Preserves Notenwert's editorial, civic, musical, and cultural
  network visual direction.
- Use when: Designing, critiquing, or briefing Notenwert public site UX, admin
  CMS UX, homepage hero motion, NGA-style sticky/scrub interactions, typography,
  color, imagery, or responsive behavior.
- Typical context: Notenwert design brief, NGA reference notes, codebase map,
  content model, screenshots, and current project rules.

## UI UX Quality

### ui-ux-expert

- Skill file: [../skills/ui-ux-expert/SKILL.md](../skills/ui-ux-expert/SKILL.md)
- Description: Designs, audits, and implements UI with cause-directed diagnosis,
  explicit tradeoffs, contextual defaults, selective alternatives, existing
  design systems, state coverage, and current visual/behavior evidence. Routes
  reuse scope, API/state boundaries and migrations to `shared-component-architecture`,
  and focused token/primitive consistency to `design-system-guardian`, without
  forcing abstractions or multiple audits on tiny edits.
- For full-screen startup loaders, follow the
  [Loading Screen standard](../skills/ui-ux-expert/references/loading-screen.md).
  Check first paint, simulated progress, actual page readiness and retry.
  The startup minimum does not apply to internal navigation or inline feedback.
- Artwork gate: Mockup artwork is required content, not optional polish. Track
  each in-scope slot and its actual consumer, reuse suitable art, create/repair
  eligible missing assets and inspect the rendered result. Do not pass missing,
  mismatched, placeholder-only or unreviewed art. Preserve real loading/error
  fallbacks and explicit source/identity/licensing constraints; tiny repairs do
  not expand into a whole-site inventory. See
  [Artwork Completeness](../skills/ui-ux-expert/SKILL.md#artwork-completeness).
- User preferences include centered standalone media/upload action groups and
  role-based spacing. Notice padding and notice-to-toolbar gaps are separate;
  diagnose shared owners and inspect the current rendered state rather than
  applying a universal pixel value or assuming a reported image is stale.
- Current component checks: Use leading alignment for editable text, center
  compact predictable values, and use trailing alignment for comparable amounts.
  Choose edge-icon label axes with a measured fit test, align units by baseline and keep
  table headings/rows on the same axis. Verify filtered-list reachability,
  loading/reset states, nested Escape handling and readable file/media previews.
  Project-specific cutoffs remain local exceptions, not universal dimensions.
- Use when: Working on visual design, interaction design, accessibility,
  responsive UI, design systems, frontend polish, component galleries, layout
  exemplars, UX flow/state coverage, cross-browser/platform responsive QA,
  decks, documents, prototypes, brand overrides, or screenshot-based design QA.
- Typical context: User goal, audience, artifact type, existing brand or design
  system, screenshots or source files, tokens, component references, layout
  patterns, UX behavior and state requirements, anti-slop checks, responsive
  targets, `references/responsive-web-design.md` for full-site responsive work,
  accessibility expectations, rendered preview/screenshot evidence, and QA
  checklist. See [design judgment](../skills/ui-ux-expert/references/design-judgment.md)
  for consequential decisions and
  [evaluation protocol](../skills/ui-ux-expert/references/evaluation-protocol.md)
  for eight synthetic scenarios, three runnable domain fixtures, authored
  same-content demonstrations, negative evidence-integrity tests, and a matched
  human-review protocol. Core instructions are routed by task; tokens contain
  no global reset. Structural/rendered/behavior/comparative results stay separate.
  No agent A/B improvement or real user outcome is established by those tools.
  See the [2026-10-12 update report](UI_UX_EXPERT_UPDATE_2026-10-12.md).
- Redesign contracts: Read
  [product redesign contracts](../skills/ui-ux-expert/references/product-redesign-contracts.md)
  when restyling data-backed products. Preserve existing actions, navigation,
  CMS ownership/publication, deliberate empty values, asynchronous editor state,
  session boundaries, and realistic API fixtures. Shared appearance does not
  imply shared authentication or permissions.
- Visual authoring: The live canvas must display authored design while editing,
  not only in Preview. Trace model, controls, serialization, persistence, and
  all rendered consumers. Test UI-authored save/reopen, ordering/placement,
  deliberate hide/remove states, and supported typography overrides. Seeded
  fixtures alone do not prove those editing capabilities.
- Visual verification: Inspect reference density and real imagery, carry explicit
  user corrections into acceptance criteria, and verify control/peer/group
  alignment. Center stat/KPI content, dropdown selections/options, and table/grid
  headings per the user's preferences; preserve content-appropriate body-cell,
  prose, and input alignment. Measure painted controls and layered hit areas
  separately; inspect icon geometry and surrounding parent space. Requested
  before/after comparisons use real preserved captures, not reconstructed history.
  The QA checklist uses bounded font/image/data readiness, lazy-media activation,
  scoped viewport coverage, and failure triage instead of fixed sleeps or
  retry-until-green evidence.
- User defaults and controls: Readable role-based navigation/type, centered card
  icon/short-heading groups with long-copy exceptions, planned shared owners,
  balanced buttons/fields and chevrons inside the painted trigger. Verify affected
  carousel swipe/pause, sticky rails, long-copy banners, theme coverage and logos.
- Content and responsive scope: Keep authorized fixture provenance in evidence,
  not automatic developer labels in product UI; never fabricate real-service
  claims. Route composition/breakpoint adaptation to `responsive-design` and
  platform verification to `mobile-web-qa`.

### ui-ux-orchestrator

- Skill file: [../skills/ui-ux-orchestrator/SKILL.md](../skills/ui-ux-orchestrator/SKILL.md)
- Description: Routes broad UI/UX work to the smallest useful set of design,
  UX, visual QA, accessibility, flow, state, form, data-density, and release
  skills.
- Use when: A request is broad or blurry, the user asks for UI/UX polish or
  audit work, a Claude/Figma/reference handoff has multiple risk types, or the
  right combination of UI/UX skills is not obvious.
- Typical context: Goal, primary UI/UX risk, available reference material,
  changed screens and flows, likely evidence needed, and which downstream skill
  files should be read next.

### accessibility-beyond-basics

- Skill file: [../skills/accessibility-beyond-basics/SKILL.md](../skills/accessibility-beyond-basics/SKILL.md)
- Description: Extends accessibility review past basic keyboard and axe checks.
- Use when: screen-reader flow, cognitive load, low vision, zoom reflow, forced colors, complex widgets, charts/data visualization, touch, or reduced motion need advanced review.
- Typical context: Heading/landmark/label map, live region/error announcement behavior, zoom and forced-colors captures, chart alternatives, touch spacing, skipped assistive-tech checks, and residual risk.

### art-direction-imagery

- Skill file: [../skills/art-direction-imagery/SKILL.md](../skills/art-direction-imagery/SKILL.md)
- Description: Directs image and media treatment as part of UI quality.
- Use when: hero images, thumbnails, generated assets, crops, captions, focal points, placeholder behavior, lazy loading, media failure states, or text-over-image contrast matter.
- Typical context: Image job, source/provenance, aspect ratios, focal points per breakpoint, alt/caption policy, placeholder/loading/failure states, production asset checks, and screenshots.

### design-quality-review

- Skill file: [../skills/design-quality-review/SKILL.md](../skills/design-quality-review/SKILL.md)
- Description: Applies the shared design-quality guide as a reusable review protocol.
- Use when: a UI needs rule IDs, `[FACT]` / `[CRAFT]` / `[PD]` labels, S1/S2/S3 severity, capture protocol, 25-item QA, PR review notes, definition of done, or a router to the design-quality specialist suite.
- Typical context: Claude Design guide files under `references/design-quality/`, target screenshots or rendered route, desired review depth, capture conditions, defect table, product-decision list, and snapshot evidence.

### visual-diagnosis

- Skill file: [../skills/visual-diagnosis/SKILL.md](../skills/visual-diagnosis/SKILL.md)
- Description: Diagnoses why a rendered UI looks visually wrong before fixing it.
- Use when: a screen feels cheap, cramped, scattered, generic, heavy, low-trust, unfinished, or hard to critique in precise language.
- Typical context: Rendered screenshots, grayscale/blur/invert/edge checks, measured spacing/alignment/type/color defects, VD rule IDs, severity, and smallest proposed fix.

### domain-taste

- Skill file: [../skills/domain-taste/SKILL.md](../skills/domain-taste/SKILL.md)
- Description: Applies category-specific taste, density, hierarchy, and evidence conventions.
- Use when: designing or reviewing admin lists, SaaS ops consoles, dashboards, ledgers/statements, editorial pages, learning screens, landing heroes, or mobile settings-style screens.
- Typical context: Screen category, primary question, density tier, real data length, state obligations, category-specific conventions, and any `[PD]` choices that product must own.

### information-architecture-ux

- Skill file: [../skills/information-architecture-ux/SKILL.md](../skills/information-architecture-ux/SKILL.md)
- Description: Structures screen purpose, navigation, grouping, hierarchy, sequencing, and progressive disclosure.
- Use when: users cannot tell where they are, what matters, which action is primary, what comes next, or whether empty/loading/error/permission states are distinct.
- Typical context: Screen purpose written as a question, nav/landmark/heading map, grouping rationale, progressive disclosure choices, state taxonomy, and snapshot proof that the hierarchy reads.

### interaction-design

- Skill file: [../skills/interaction-design/SKILL.md](../skills/interaction-design/SKILL.md)
- Description: Designs real interaction behavior and recovery paths.
- Use when: autosave, save/cancel, undo, retry, bulk selection, optimistic updates, permissions, interruption recovery, or destructive safety must be specified or audited.
- Typical context: Action inventory, state transitions, feedback timing, partial failure behavior, permission outcomes, destructive friction rung, flow proof, and visible state evidence.

### mobile-native-feel

- Skill file: [../skills/mobile-native-feel/SKILL.md](../skills/mobile-native-feel/SKILL.md)
- Description: Makes mobile UI feel platform-native instead of desktop-compressed.
- Use when: safe areas, dvh, touch targets, thumb reach, mobile keyboard, sheets/dialogs, gestures, platform controls, or mobile settings/list conventions matter.
- Typical context: 390x844 and 360x800 captures, safe-area checks, keyboard and sticky-action behavior, platform conventions, target sizes, scroll ownership, and mobile snapshot evidence.

### design-system-architect

- Skill file: [../skills/design-system-architect/SKILL.md](../skills/design-system-architect/SKILL.md)
- Description: Architects design-system structure beyond local drift fixes.
- Use when: token layers, semantic roles, component taxonomy, variants, state matrices, gallery coverage, drift metrics, naming, and governance need definition or repair.
- Typical context: Token inventory, primitive/component map, variant matrix, gallery/test surface, drift checks, token-exception ledger, adjacent surface screenshots, and governance notes.

### typography-refinement

- Skill file: [../skills/typography-refinement/SKILL.md](../skills/typography-refinement/SKILL.md)
- Description: Refines the typographic system for UI, prose, multilingual text, and data.
- Use when: type scale, measure, line-height, heading rhythm, tabular numbers, date/unit formats, truncation, localization, or RTL behavior affects quality.
- Typical context: Type role inventory, font sizes/weights/leading, measure, number/date precision, multilingual expansion, logical properties, realistic text lengths, and snapshot/measurement evidence.

### motion-choreography

- Skill file: [../skills/motion-choreography/SKILL.md](../skills/motion-choreography/SKILL.md)
- Description: Specifies purposeful UI motion and reduced-motion alternatives.
- Use when: overlays, route transitions, loading feedback, hover/press states, drag, scroll, choreography, timing, easing, or reduced-motion behavior needs design or QA.
- Typical context: State-change map, duration/easing tiers, enter/exit relationship, performance constraints, reduced-motion behavior, interaction proof, and snapshots or short visual evidence.

### reference-implementation-critique

- Skill file: [../skills/reference-implementation-critique/SKILL.md](../skills/reference-implementation-critique/SKILL.md)
- Description: Turns reference-vs-implementation comparison into measured defect axes.
- Use when: Claude, Figma, screenshot, static mock, or live reference must be compared with implementation across geometry, rhythm, hierarchy, density, weight, affordance, states, and product decisions.
- Typical context: Matched reference and implementation captures, viewport/state/provenance, measured deltas, RC axes, derived values, accessibility overrides, product decisions, and defect table.

### taste-calibration

- Skill file: [../skills/taste-calibration/SKILL.md](../skills/taste-calibration/SKILL.md)
- Description: Uses paired specimens to calibrate design judgment over time.
- Use when: improving taste, comparing a shipped screen to works/fails examples, running a weekly 15-minute drill, or identifying the smallest change that improves a category-specific screen.
- Typical context: Fair screenshot capture, screen category, fail-trait count, visual diagnosis word, smallest change, score log, and `[PD]` items that need product confirmation.

### consistency-audit

- Skill file: [../skills/consistency-audit/SKILL.md](../skills/consistency-audit/SKILL.md)
- Description: Audits whether UI, UX, frontend implementation, shared
  components, pattern weight, and consolidation opportunities form one coherent
  product system.
- Use when: Checking layouts, components, typography, spacing, colors, icons,
  copy tone, interaction patterns, responsive behavior, states, forms,
  data-dense screens, shared primitives, duplicated components, or CSS that may
  need consolidation.
- Typical context: Explicit requirements, design docs or handoffs, comparable
  screens, shared components/tokens/utilities, weighted pattern ledger,
  historical stability, outliers, duplicate implementation traces, screenshots,
  severity, recommended fix phase, and safety checks.

### product-ux-contracts

- Skill file: [../skills/product-ux-contracts/SKILL.md](../skills/product-ux-contracts/SKILL.md)
- Description: Preserves or intentionally changes real product UX contracts
  during redesign, restyling, Claude/Figma implementation, or frontend
  refactors.
- Use when: Routing, deep links, persistence, internal scroll, progressive
  disclosure, focus, permissions, destructive safety, loading/empty/error
  states, media fallbacks, or search click-through could be flattened by a new
  design.
- Typical context: Current product behavior, reference behavior, source/tests
  for routes and state keys, decision ledger entries, implementation rule,
  verification proof, and user acceptance for intentional removals.

### ui-state-matrix

- Skill file: [../skills/ui-state-matrix/SKILL.md](../skills/ui-state-matrix/SKILL.md)
- Description: Defines and verifies UI state coverage beyond the happy path.
- Use when: A component or flow needs default, hover, focus, selected, disabled,
  loading, empty, error, success, validation, permission denied, long text,
  localization, stale/offline, partial failure, or responsive state handling.
- Typical context: Component or flow, reachable state set, triggers, expected
  UI, data/auth condition, reference behavior when any, implementation path,
  screenshots/tests, and skipped-state rationale.

### interaction-flow-qa

- Skill file: [../skills/interaction-flow-qa/SKILL.md](../skills/interaction-flow-qa/SKILL.md)
- Description: Verifies real user/admin journeys by exercising routing, state,
  data, permissions, feedback, reload, and back behavior end to end.
- Use when: Search-to-detail, filter/reload/back, onboarding, navigation,
  modal/drawer, admin create/edit/publish, signup, destructive action, media
  playback, progress, or completion flows must be proven.
- Typical context: Flow ledger, entry point, auth/role/data/viewport
  preconditions, step-by-step expected URL/state/data, success and failure
  states, screenshots, console/network results, and residual journey risk.

### shared-component-architecture

- Skill file: [SKILL.md](../skills/shared-component-architecture/SKILL.md)
- Description: Plans, implements, reviews and evolves shared frontend components
  with explicit reuse scope, public APIs, dependency/state ownership and safe
  consumer migrations.
- Use when: Deciding whether UI belongs locally, in a feature, app-wide or in a
  real cross-app package; extracting duplication; designing variants/wrappers;
  splitting an overgeneral component; or changing supported component behavior.
- Typical context: Existing primitives/tokens, real consumers and exports,
  domain policies, layout/state contracts, permitted customization, compatibility
  expectations and representative consumer evidence. Do not introduce a new
  framework, monorepo or package merely to apply the skill.
- Resources: Sharing decisions, architecture/contracts, evolution/review and
  source references; a React/TypeScript badge/header example with separate
  booking/membership mappings, negative type cases and a server-render helper.
  Type/render checks do not certify browser behavior or visual quality.
- Routing: Available through `ui-ux-expert`, `ui-ux-orchestrator` and both design
  system skills. Keep token drift with the guardian and token/taxonomy governance
  with the architect. Visible changes require automatic `snapshot` evidence;
  architecture-only advice and skill maintenance do not require app captures.
- Global alias: [global-shared-component-architecture](../skills/global-shared-component-architecture/SKILL.md).

### design-system-guardian

- Skill file: [../skills/design-system-guardian/SKILL.md](../skills/design-system-guardian/SKILL.md)
- Description: Preserves or extends a design system and guides safe shared UI
  reuse/extraction, minimal API/state contracts, and actual consumer migration.
- Use when: Repeated UI, copy-forked components, duplicate fixes, consolidation,
  shared API/default changes, component/token drift, variant sprawl, or reference
  integration risk requires a reuse-versus-local decision.
- Typical context: Existing tokens, primitives, variants, layout rules,
  neighboring surfaces, chosen reuse/extend/local-exception decision, state
  coverage, screenshots, tests, and design-system debt. Read
  [shared component workflow](../skills/design-system-guardian/references/shared-components.md)
  for when not to merge, tokens/styles versus helper/hook versus UI reuse,
  props/events/state ownership, scoped migration, and representative regression
  checks. The eight review scenarios are guidance, not executed runtime tests.
- Boundary: Use `shared-component-architecture` for deeper API/dependency/state
  or migration planning; retain this skill for design-system fit and drift.
  Reuse the consumer inventory instead of running duplicate broad audits.

### accessible-interaction

- Skill file: [../skills/accessible-interaction/SKILL.md](../skills/accessible-interaction/SKILL.md)
- Description: Designs, audits, or verifies accessible UI interaction behavior.
- Use when: Keyboard navigation, focus order, focus traps, focus restore, ARIA
  names/states, semantic controls, screen-reader-visible state, contrast,
  reduced motion, touch targets, mobile keyboard, modal/drawer accessibility, or
  skip links matter.
- Typical context: Changed controls and containers, keyboard path, focus target,
  accessible name/role/state, dialog/menu behavior, contrast/motion/touch
  coverage, screenshots/tests, and skipped assistive-technology checks.

### data-dense-ux

- Skill file: [../skills/data-dense-ux/SKILL.md](../skills/data-dense-ux/SKILL.md)
- Description: Guides dense operational UI such as admin dashboards, tables,
  lists, ledgers, CMS grids, filters, pagination, bulk actions, virtualized
  lists, relationship maps, and panels.
- Use when: Information density, scanning, sorting, item counts, selection,
  overflow, responsive compression, large-data behavior, or repeated operational
  workflows matter.
- Typical context: Primary data task, fields by priority and risk, sorting/
  filtering/pagination contracts, realistic item counts, long labels, edge
  records, responsive behavior, screenshots/tests, and large-data residual risk.

### form-flow-ux

- Skill file: [../skills/form-flow-ux/SKILL.md](../skills/form-flow-ux/SKILL.md)
- Description: Covers complete create/edit form journeys rather than only form
  appearance.
- Use when: Validation, dirty state, autosave, drafts, save/cancel/reset,
  submit loading, duplicate-submit prevention, server errors, permission denied,
  optimistic UI, mobile keyboard, uploads, crop state, multistep forms, or
  admin/CMS form behavior is touched.
- Typical context: Form mode, data source, field roles, validation timing,
  dirty/autosave/cancel rules, submit/success/error behavior, permission mode,
  mobile keyboard path, screenshots/tests, and unverified backend risk.

## Firebase And Security

### frontend-copy-deterrence

- Skill file: [SKILL.md](../skills/frontend-copy-deterrence/SKILL.md)
- Global alias: [global-frontend-copy-deterrence](../skills/global-frontend-copy-deterrence/SKILL.md)
- Description: Makes casual copying of public text and media less convenient
  through scoped selection, copy, drag, context-menu and touch controls.
- Use when: Implementing or checking an owner's public-page copying policy
  while retaining CMS editing, accessible navigation and deliberate sharing.
- Boundaries: Browser-delivered content stays observable. Preserve editable
  fields, opt-outs, links, clipboard contents and normal browser diagnostics;
  verify real route transitions and actual touch platforms when relevant.
  Build exposure and private originals belong to `frontend-source-protection`.
- Files: `SKILL.md` owns the workflow; `agents/openai.yaml` supplies picker
  metadata; [DeepX example](../skills/frontend-copy-deterrence/references/deepx.md)
  maps existing guard/style owners and editing exceptions. It is a project
  example, not authority to change every site's controls.

### frontend-source-protection

- Skill file: [SKILL.md](../skills/frontend-source-protection/SKILL.md)
- Global alias: [global-frontend-source-protection](../skills/global-frontend-source-protection/SKILL.md)
- Description: Reduces production source/artifact exposure and bulk extraction
  of published data on owned sites while preserving server-side access boundaries.
- Use when: Auditing static output and private source maps, implementing requested
  first-party JavaScript obfuscation or authorized scoped public-read controls.
- Boundaries: Obfuscation is not confidentiality. Preserve vendor/public runtime
  contracts, CSP, editing, discovery and normal navigation; inspect actual
  production output, direct data origins and affected flows. Visibility, firewall
  and release actions still require their own authorization.
- Files: `SKILL.md` owns the workflow; `agents/openai.yaml` supplies picker
  metadata; [DeepX example](../skills/frontend-source-protection/references/deepx.md)
  maps build transforms, private function packaging, artifact gates and dated
  rate-policy evidence. Recheck current settings before acting. Structural skill
  validation is not evidence that a deployed site is protected.

### account-recovery-key

- Skill file: [../skills/account-recovery-key/SKILL.md](../skills/account-recovery-key/SKILL.md)
- Description: Defines provider-neutral recovery-key flows for signup, password
  reset, signed-in regeneration, hashing, invalidation, and display policy.
- Use when: A project needs recovery codes/keys, recovery ID, password reset
  without email, account-settings regeneration, recovery hash storage, old-key
  invalidation, or reusable auth guidance across Firebase, Supabase, custom
  auth, or local-first apps.
- Typical context: Auth boundary, account identifier, profile/login records,
  recovery-key format, hash/HMAC rule, signup reveal UI, reset flow,
  regeneration surface, rate limiting, audit logging, mobile UX, and tests for
  wrong-key and old-key invalidation.

### firebase-account-management

- Skill file: [../skills/firebase-account-management/SKILL.md](../skills/firebase-account-management/SKILL.md)
- Description: Separates Firebase account flows, Auth providers, Firestore user
  documents, Admin SDK behavior, custom claims, and billing assumptions.
- Use when: Designing, auditing, debugging, or explaining signup/login, Google
  or email-password providers, Firestore profiles, admin CRUD, Firebase Admin
  SDK, service accounts, custom claims, or Spark vs Blaze requirements.
- Typical context: Firebase app config, Auth providers, Firestore collections,
  security rules, backend routes, Admin SDK usage, service-account handling, and
  billing state when relevant.

### firebase-security-rules

- Skill file: [../skills/firebase-security-rules/SKILL.md](../skills/firebase-security-rules/SKILL.md)
- Description: Focuses on Firebase Auth, Firestore Rules, Admin SDK bypasses,
  service-account environment variables, and production access guarantees.
- Use when: Auditing or changing Firestore rules, privileged backend endpoints,
  auth gates, secrets, Firebase security posture, or billing-sensitive claims.
- Typical context: `firestore.rules`, `firebase.json`, Firebase config, backend
  Admin SDK entrypoints, deployment secrets, CI workflows, and security docs.

## Reusable Product Domains

### admin-ops

- Skill file: [../skills/admin-ops/SKILL.md](../skills/admin-ops/SKILL.md)
- Description: Guides admin portal operations where UI can change real data,
  permissions, content, accounts, or operational state.
- Use when: Designing, auditing, implementing, or verifying admin auth/roles,
  dashboards, lifecycle actions, revisions, audit logs, destructive actions,
  relationship maps, privileged backend actions, or CMS/admin UX.
- Typical context: Admin routes, auth/role source, data contracts, privileged
  routes, Admin SDK/service accounts, audit logs, destructive confirmations,
  fixtures, deploy/runbooks, and rollback notes.

### admin-prototype-reconciliation

- Skill file: [../skills/admin-prototype-reconciliation/SKILL.md](../skills/admin-prototype-reconciliation/SKILL.md)
- Description: Reconciles new admin/CMS/dashboard prototypes, Claude/Figma
  references, offline HTML, and design-side data models against live production
  admin systems before implementation.
- Use when: Prototype fields, components, workflows, draft/publish states,
  revisions, auth/roles, navigation/settings, store APIs, or fixture models
  must be classified as already live, net-new, conflicting, or mock-only before
  merging.
- Typical context: Prototype files and fixtures, live admin routes and APIs,
  validators, auth checks, live read/write data source, public consumption
  paths, field map, component classification, gating decisions, mock/unbuilt
  list, and do-not-implement-yet blockers.

### ledger-logic

- Skill file: [../skills/ledger-logic/SKILL.md](../skills/ledger-logic/SKILL.md)
- Description: Protects collaborative ledger behavior where actors, entries,
  shares, payments, obligations, and settlement outputs must stay correct.
- Use when: Implementing, auditing, or debugging expenses, splits, payer/
  participant logic, settlement math, reciprocal netting, guests vs real
  accounts, invites, imports/exports, persistence contracts, or ledger tests.
- Typical context: Actor identity model, entry shape, split modes, settlement
  algorithm, rounding examples, persistence shape, invite/guest lifecycle, and
  regression tests.

### ios-app-development

- Skill file: [../skills/ios-app-development/SKILL.md](../skills/ios-app-development/SKILL.md)
- Description: Reusable Mac/iOS setup, build, install, launch and troubleshooting
  guidance, especially Expo/React Native, without forcing a stack migration.
- Use when: Starting an app, checking Xcode/SDK readiness, selecting Simulator
  versus iPhone, rebuilding native modules, diagnosing Metro or handling signing.
- Typical context: Repo/app roots, package and runtime pins, generated versus
  hand-maintained native ownership, current tool/device observations and build notes.
- Helper: `scripts/check-environment.py` is read-only inventory, not a readiness
  certificate. Android checks are optional; source/export/build/launch/feature
  verification are separate outcomes. No installs or builds are implied by inventory.

### native-parity

- Skill file: [../skills/native-parity/SKILL.md](../skills/native-parity/SKILL.md)
- Description: Keeps native iOS/Android apps aligned with web/product source of
  truth behavior.
- Use when: Working on Expo, React Native, native builds, web/native data
  parity, shared backend contracts, native screen parity, mobile design
  handoffs, device build gates, or preventing static sample-app drift.
- Typical context: Native root, build docs, environment files, shared data
  contracts, backend routes, navigation map, design references, platform config,
  and typecheck/build/simulator commands.

### site-maintainer

- Skill file: [../skills/site-maintainer/SKILL.md](../skills/site-maintainer/SKILL.md)
- Description: Maintains website projects where source files, generated deploy
  artifacts, tests, docs, and hosting outputs must stay aligned.
- Use when: Working on static or built sites, generated deploy folders, service
  worker/version churn, CMS/admin site work, build scripts, deploy prep, commit
  hygiene, or project work logs.
- Typical context: Project root, source folder, generated output, build/dev
  commands, tests, hosting target, docs/runbooks, generated assets, and deploy
  path.

## Coin Quest

### coin-quest-new-chat

- Skill file: [../skills/coin-quest-new-chat/SKILL.md](../skills/coin-quest-new-chat/SKILL.md)
- Description: Onboards Coin Quest Ledger from current checkout docs rather
  than conversation memory or stale release claims.
- Use when: Preparing a starter prompt, finding required reading/setup, or
  picking up web, native, Firebase, ledger, Admin, QA or release work.
- Typical context: The selected Coin Quest checkout (verify the fallback path in
  the live skill),
  `Memory.md`, `PLAYBOOK.md`, `PROJECT_STRUCTURE_GUIDE.md` and the bundled
  [task map](../skills/coin-quest-new-chat/references/new-chat-context.md).
  Preserve identity, server-confirmed web finance and player/Admin boundaries.
- Current web contracts: Debt, Treasury and Price Arena use account data from
  the server; old browser finance snapshots stay out of the live path. Web backup
  covers preferences. Shared entry/loading and linked requirements/results have
  distinct owners. Private document URLs remain in the live skill/project docs.
- Resource reuse: Check the source project's import receipts and the current
  DeepX library for equivalent resources before preparing another intake.
- Current routing: Read the maintained player design system and current domain/
  Auth runbooks; historical captures must not restore retired aliases or layouts.
- Boundary: A handoff does not authorize another chat or publishing. Source,
  emulators, own-binary Simulator, exact-SHA CI and production are separate proof.

### coin-quest-admin-ops

- Skill file: [../skills/coin-quest-admin-ops/SKILL.md](../skills/coin-quest-admin-ops/SKILL.md)
- Description: Keeps Coin Quest Ledger Admin Portal work aligned with the live
  Firebase-backed implementation.
- Use when: Working on Super Admin auth, boards, users, account lifecycle,
  reset/delete flows, publish/restore, revisions, relationship maps, or admin
  Firebase behavior.
- Typical context: Admin implementation docs, security docs, data contracts,
  `/admin/` source files, privileged API routes, and Firestore rules when
  permissions are involved.
- Updated contracts: UID-preserving Admin SDK recovery, reset leases and session
  revocation, transactional lifecycle/publish conflicts and financial-record
  preservation during deletion. Per-board ACL/public-hash migrations remain
  separate work; backend emulator checks are not production mutations.
- Visual contracts: Shared Dashboard shell/palette, scroll-only Board Info/User
  Detail and current responsive behavior override retired prototype controls.

### coin-quest-ledger-logic

- Skill file: [../skills/coin-quest-ledger-logic/SKILL.md](../skills/coin-quest-ledger-logic/SKILL.md)
- Description: Protects Party Ledger behavior for split math, participants,
  guests, invites, Character IDs, reminders, and settlement.
- Use when: Editing payer/participant logic, Add by Character ID, Add Guest,
  Reminders invites, direct invite links, settlement calculations, or ledger
  regressions.
- Typical context: Current memory and invite docs, site map, data contracts,
  shared ledger logic, trip UI wiring, unit tests, and relevant Playwright tests.
- Updated contracts: Satang precision, unique invitation attempts, transactional
  reply/membership, no resurrection of deleted nested records, and guest
  detachment that retains financial obligations.
- Presentation: Keep expanded party cards, class backgrounds and the existing
  Hero chooser. Mockup User ID/Create Hero examples do not replace real
  Character-ID invitations or board-local guests.

### coin-quest-native-parity

- Skill file: [../skills/coin-quest-native-parity/SKILL.md](../skills/coin-quest-native-parity/SKILL.md)
- Description: Keeps the Coin Quest Expo app aligned with web data contracts,
  native build gates, and real backend state.
- Use when: Working on the native app, iOS/Android builds, native screen parity,
  `playerModules`, or web/native backend contract questions.
- Typical context: Native parity docs, mobile README, iOS build notes,
  architecture docs, data contracts, site map, and relevant `mobile/src/` files.
- Evidence: Use the app's own Simulator binary for affected native flows and
  authorized Firebase/web round trips for shared writes. Expo Go, JS exports,
  browser fixtures and web/API deployment do not establish native acceptance
  or distribution. Preserve explicit local/cloud conflict choices.
- Domain changes: Read current web-share/recovery targets from the runbook;
  changing native source URLs does not update already distributed binaries.

## CoverMate

### covermate-design-spec

- Skill file: [../skills/covermate-design-spec/SKILL.md](../skills/covermate-design-spec/SKILL.md)
- Description: Maintains CoverMate website/Admin design contracts and the
  separately approved standalone motor poster using current checkout owners.
- Use when: Working on Home, Articles/editor readiness, Customers/Cases,
  Admin shell, CMS history/media, responsive polish, design handoffs or poster
  page selection and print/image exports, including route metadata or public
  copy/image deterrence that must preserve the product experience.
- Typical context: The active task checkout (default `/Users/point/CoverMate`),
  the recorded production domain `https://covermateinsurance.com`, current
  `docs/HANDOFF.md` and task-specific product docs, the bundled
  `references/current-design-spec.md`, and scoped `references/snapshot-suite.md`.
  Current project evidence overrides dated candidate or historical inventories;
  the bundled spec does not establish which revision is deployed.
- Updated contracts: Preserve CMS visibility/order, intentional empty values,
  independent TH/EN publication, Customers entry/review/success and private-storage
  gates, Cases workbench conflicts and separate Draft versus Live history.
  Home/article navigation uses `#motor` into the existing `insurers` section;
  Settings/Role Preview remain retired. Three Home shortcuts are not the complete
  Admin module inventory.
- Poster boundary: The three-page artifact has independent preview/export
  selections and all-page Save HTML. Read its own README, preserve original
  inputs and verify actual selected exports. Browser PDF is not physical-print
  evidence, and placeholder QR/promotion values remain incomplete.
- Portability: Bundled links into the CoverMate checkout are not included in
  this toolkit. Artifact retention requires replacement/recovery evidence and
  explicit deletion approval; a docs sync does not recapture or redeploy UI.
- Search/protection boundaries: Preserve eligible route/language canonicals
  rather than collapsing pages to force a search-result layout. Browser redirects
  do not prove Google's crawl state. Public clipboard/image guards are silent
  deterrence, not DRM; retain forms/share controls and owner/Preview exclusions.

### covermate-new-chat

- Skill file: [../skills/covermate-new-chat/SKILL.md](../skills/covermate-new-chat/SKILL.md)
- Description: Onboards a fresh Codex chat for CoverMate using current on-disk
  docs, skills, durable product rules, proportional UAT policy, setup commands,
  source areas, and a copy-ready starter prompt.
- Use when: The user asks for a new-chat prompt, handoff prompt, context pickup
  checklist, required docs/skills/setup for CoverMate, or wants a future chat to
  know what to read before visitor, Articles, Customers/Cases, CMS, Firebase,
  poster/export, artifact retention, visual QA or release work.
- Typical context: The active task checkout (default `/Users/point/CoverMate`),
  git status, `README.md`,
  `PROJECT_MAP.md`, `docs/ADMIN_CMS_REBUILD_DECISIONS.md`, `docs/HANDOFF.md`,
  `docs/RELEASE_RUNBOOK.md`, task-specific CoverMate docs/source areas, current
  on-disk skills, durable route/admin/CMS rules, proportional UAT triggers, and
  `references/new-chat-context.md`.
- Updated context includes Customers consent/private-storage gates, linked Cases,
  article authoring/readiness, CMS publication/history and standalone poster v36.
  Choose task owners first: docs maintenance and opening the self-contained poster
  do not require website builds, dependency installs or hosted smoke. Cleanup,
  billing, publication and deployment require their own authorization; source and
  historical snapshots do not establish current production.
- SEO and reliability: Route search questions and public content protection to
  their own contracts. Scheduled monitor/backup failures need exact-workflow
  evidence; separate browser setup, billing and page failures without weakening
  coverage or treating green release CI as proof that scheduled jobs work.

## DOOTAA

### dootaa-new-chat

- Skill file: [../skills/dootaa-new-chat/SKILL.md](../skills/dootaa-new-chat/SKILL.md)
- Description: Onboards DOOTAA / VisionX app, close-eye camera, gaze benchmark,
  dataset and website work from current repo evidence rather than old chat memory.
- Use when: Preparing a new-chat prompt, locating task-specific owner docs or
  continuing DOOTAA with its product, data and device-verification constraints.
- Typical context: `/Users/point/Projects/DOOTAA`, current AGENTS/PROJECT_MAP/
  PLAYBOOK, versioned specifications, acquisition policy, consent/account isolation,
  evidence provenance and separate native/website checkpoints. No clinical
  accuracy, dataset-use approval or cross-chat permission follows from onboarding.
- Offline comparisons: Route authorized eye clips through the benchmark protocol
  with common timestamped frames for LightIrisNet, Pupil 2D and DOOTAA. Keep source
  clips/manifests local and distinguish software smoke from real-device capture.

## DeepX

### deepx-automation-new-chat

- Skill file: [SKILL.md](../skills/deepx-automation-new-chat/SKILL.md)
- Use for Automation phase handoffs, not the marketing site or employee portal.
  Follow the [checkpoint checklist](../skills/deepx-automation-new-chat/references/project-checkpoint.md)
  to compare the worktree with the accepted package and separate synthetic Lab
  evidence from Product verification. Private handoff records are not bundled.

### deepx-play-new-chat

- Skill file: [SKILL.md](../skills/deepx-play-new-chat/SKILL.md)
- Use for Play hub cards, locale changes, game-specific regression checks and
  authorized releases. The guide distinguishes games shipped in the hub package
  from games with separate release packages.

### deepx-workspace-new-chat

- Skill file: [SKILL.md](../skills/deepx-workspace-new-chat/SKILL.md)
- Use when: Reviewing employee access, draft recovery, or multi-page PDF output.
- Covers employee portal and Quotation Generator handoffs. Consult the
  authorized checkout for private implementation details. Check access
  boundaries with fixtures and keep employee and CMS roles distinct.

### deepx-new-chat

- Skill file: [SKILL.md](../skills/deepx-new-chat/SKILL.md)
- Description: Onboards DeepXWorks, Portfolio, Explore Ideas, Visitor Builders,
  Content Studio and separate Coach, LUMA, F&B and Salon managers.
- Use when: Preparing a handoff or picking up UI, performance, CMS/playgrounds,
  Supabase, domain, regional infrastructure or staged release
  work. The [reading map](../skills/deepx-new-chat/references/new-chat-context.md)
  identifies source owners and separates historical release notes from live proof.
- For Universal Website Builder, distinguish direct access from category links
  on Explore Ideas. Check the destination theme and shared opening in both
  directions between Home and Product Studio, including history navigation.
- Boundaries: Content Studio, Coach, LUMA, F&B and Salon publish separate
  workspaces; public IndexedDB playgrounds have no real write access. Preserve each manager's theme,
  data/role/media boundaries and unconnected integration limits. The live skill
  records Singapore replacing Ireland, which remains recovery; re-read current
  release/infra owners before action and preserve the no-new-recurring-cost rule.
  Archived release claims are not fresh verification or permission to publish.
- Combined release: Read the dated integration record before selecting a source
  checkout or migration. Preserve dirty older worktrees and concept-exclusive
  artwork; Salon catalogue demos and managed Salon publication have different
  owners. A completed catalogue release does not activate private intake.
- Content Studio: Reuse one editor composition across Home, Studio and Ideas,
  preserving shared cards/fields, revisions and the same-origin in-memory draft
  preview. Review affected tabs, TH/EN, desktop/tablet/mobile and save-versus-publish
  behavior with fixtures. Read the latest applicable release record for the
  current revision instead of treating the older combined release as latest.
- Newer surfaces: Read the current Portfolio, GA4/consent, palette and Visitor
  Studio V3 contracts. Guest publishing and Content Studio use separate stores,
  routes and permissions; preserved legacy playground rules do not describe every
  newer Builder. Verify source, deployment and CMS publication independently.

### deepx-portfolio-export

- Skill file: [SKILL.md](../skills/deepx-portfolio-export/SKILL.md)
- Description: Packages bilingual case studies and approved media for the
  DeepXWorks Product Studio Portfolio importer.
- Use when: Preparing a new client case or updating an existing saved draft
  record, with stable identity, cleared claims/assets and independent framing.
- Files: `references/format.md` defines copy, sections, media and placement;
  `case-study.schema.json` defines the manifest; `scripts/make_bundle.py` packs
  the ZIP and checks core fields, media paths/signatures and size limits.
- Boundaries: Validate the full schema and row IDs separately; the packer is not
  a complete schema validator or an image-quality check. Preserve approved fields
  on replacement imports and flatten anonymization into delivered pixels.
  Preparing a ZIP does not authorize Content Studio import or publication.

### deepx-resource-export

- Skill file: [SKILL.md](../skills/deepx-resource-export/SKILL.md)
- Description: Curates proven, actively used resources for the private DeepXWorks
  Resource Library, distinct from public Portfolio case studies.
- Use when: Shortlisting reusable code/assets, preparing a local reviewed packet,
  performing a separately authorized import, or adapting a reviewed resource.
- Files: Selection, packet and intake/reuse references define rights, evidence,
  format, deduplication and durable receipts. `scripts/prepare_selection.py`
  prepares/checks SHA-256 manifests with Python only; metadata is in `agents/`.
- Boundaries: Local checks prove format/integrity, not reuse rights, semantic
  uniqueness, runtime behavior or remote intake. Consult source-project receipts
  and current library records before new writes. No global alias: the destination
  and import contract are DeepX-specific.
- For authorized imports, verify the account and destination independently.
  Preserve the reviewed packet, import only missing items, then inspect the
  requested previews and compare downloaded hashes against the manifest.

## Glenonchy

### glenonchy-new-chat

- Skill file: [SKILL.md](../skills/glenonchy-new-chat/SKILL.md)
- Description: Routes Glenonchy public website, GM Console, backend, mobile,
  minigames and standalone Godot Tactics to their current surface-specific owners.
- Use when: Selecting the right surface, continuing membership/recovery, minigames,
  rewards, native UI, design-artifact retention or preparing a
  handoff. Its [reading map](../skills/glenonchy-new-chat/references/new-chat-context.md)
  routes to current game/asset, API, design and verification owners.
- Boundaries: Public website and GM share a React package, not access or UI.
  Route website work to its two specialist skills; Flutter/game rules stay with
  mobile. For native work use the physical-iOS, one-target workflow; do not automatically
  launch simulators, Android setup or local cloud services. Distinguish headless,
  fixture, backend and real-device evidence. Preserve per-game animation
  contracts; Godot runtime checks are not Flutter integration or iPhone proof.
  Keep current per-feature designs and source art; cleanup and publishing require
  their own authorization.
- Recovery: Resolve the canonical `Glenonchy/Glenonchy` repository and read
  `docs/SUPABASE_RESTORE.md` and the current signup-recovery checkpoint before
  DB/API/auth work. A recreated schema is not restored accounts or a deployed API.
  Preserve device realm identity, backups and credentials; distinguish hosted
  runtime, local environment and CLI linkage. Local game points/retries/rewards
  do not imply server redemption or cross-device economy.

### glenonchy-website-new-chat

- Skill file: [SKILL.md](../skills/glenonchy-website-new-chat/SKILL.md)
- Description: Onboards Glenonchy's public storybook shop website from current
  website guides, canonical design decisions, source owners and dated evidence.
- Use when: Preparing a website-only handoff, finding required reading/setup or
  refreshing context before implementation or documentation maintenance.
- Typical context: `/Users/point/Projects/Glenonchy`, `docs/website/NEW_CHAT.md`,
  `DESIGN_CONTRACT.md` and the website index. The public source is under
  `apps/gm-console/src/website/`; the package name does not make this GM work.
- Boundaries: Public entrance is not GM/member authentication. Preserve approved
  composition, readiness and page content; use the design specialist for visible
  edits. Onboarding alone does not authorize builds, cleanup, another chat or
  publishing. External project docs are required and are not bundled here.

### glenonchy-website-design

- Skill file: [SKILL.md](../skills/glenonchy-website-design/SKILL.md)
- Description: Implements or repairs Glenonchy's approved storybook website
  through shared composition owners, paper safe areas and desktop-relative roles.
- Use when: Changing public website layout, artwork, typography, sizing,
  stamps/seals, navigation, book motion or visual QA, not Flutter or GM UI.
- Typical context: Website design contract, approved references, shared book
  shell/proportion styles, in-paper pagination, full artwork and current rendered
  state. Preserve all required venues/sections and explicit product decisions.
- Verification: Use `ui-ux-expert` and automatic `snapshot`, then the responsive,
  reference, component or motion specialist only for touched risks. Inspect
  composition and exercise changed behavior; screenshots/builds do not prove
  physical-device behavior. The live skill remains authoritative for this backup.

## Notenwert

### notenwert-maintainer

- Skill file: [../skills/notenwert-maintainer/SKILL.md](../skills/notenwert-maintainer/SKILL.md)
- Description: Provides the safe operating playbook for implementation work in
  the Notenwert project.
- Use when: Fixing Notenwert bugs, editing CMS/admin behavior, changing homepage
  hero behavior, updating content models, adding tests, preparing deploys,
  updating docs, or making commits.
- Typical context: `AGENTS.md`, codebase map, content model, NGA reference for
  hero/banner work, source under `src/`, build script, regression tests, and
  work log.

## Korat Tan Phai

### korat-tan-phai-new-chat

- Skill file: [../skills/korat-tan-phai-new-chat/SKILL.md](../skills/korat-tan-phai-new-chat/SKILL.md)
- Description: Onboards Korat forecast web, no-code CMS and the connected iOS
  app while preserving current worktree ownership and release boundaries.
- Use when: Preparing starter prompts or continuing forecast/data, CMS import
  and recovery, shared UI/loading, native parity or release work.
- Match the application checkout to the verified GitHub source. Separate
  the code a workflow checked out from its trigger branch and the live alias.
  Check map search scope independently of the six-month Excel export.
- Typical context: Current HANDOFF, forecast-only restoration, data/CMS lifecycle,
  loading, shared components and mobile README/NATIVE_PARITY. Production uses
  published Supabase/CMS revisions without static fallback; Visitor/Admin sessions
  remain independent. Native Auth, forecasts, analysis and sharing are implemented,
  but later web changes do not update its binary or prove complete device parity.
- Resource intake: Check `docs/DEEPX_RESOURCE_IMPORTS.md` and current library
  records before exporting again. A missing local packet does not cancel a
  completed receipt or justify duplicate imports.

### korat-tan-phai-shared-components

- Skill file: [../skills/korat-tan-phai-shared-components/SKILL.md](../skills/korat-tan-phai-shared-components/SKILL.md)
- Description: Preserves shared web presentation across Korat Visitor/Admin
  without merging sessions, caches, domain state or native component owners.
- Use when: Auditing or changing controls, dialogs, search, maps, forecast
  analysis, CMS presentation or illustrated loading.
- Typical context: `/Users/point/korattanphai`, `docs/SHARED_COMPONENTS.md`,
  owner source/CSS, current usages, data-readiness vs hazard semantics, and the
  smallest relevant route/state/breakpoint evidence.
- Loading and evidence: Owners supply real auth/module/page milestones; preserve
  continuous motion, failure/retry, immediate content release and reduced motion.
  Automatic snapshots cover visible work, while interactions/motion need exercised
  evidence. Actual remains parked; native uses its own primitives and parity docs.

## Kaset Tan Phai

### kaset-tan-phai-new-chat

- Skill file: [../skills/kaset-tan-phai-new-chat/SKILL.md](../skills/kaset-tan-phai-new-chat/SKILL.md)
- Description: Onboards a fresh Codex chat for the Kaset Tan Phai /
  เกษตรทันภัย public flood, drought, and water-risk alert project using current
  on-disk docs, durable public-safety rules, Nakhon Ratchasima dashboard
  decisions, source maps, commands, and a copy-ready starter prompt.
- Use when: The user asks for a new-chat prompt, handoff prompt, context pickup
  checklist, required docs/skills/setup for Kaset Tan Phai, or wants a future
  chat to know what to read before UI, data, Nakhon Ratchasima
  routes/geodata/dashboard work, map behavior, alerts, notifications,
  operations, QA, push, or deploy work.
- Typical context: `/Users/point/Kaset-Tan-Phai`, production
  `https://kasettanphai.vercel.app`, `README.md`, `PROJECT_MAP.md`,
  `docs/PROJECT_PLAYBOOK.md`, `docs/HANDOFF.md`, git status, task-specific docs/source areas, Thai-first
  public-safety constraints, canonical JSON, Nakhon Ratchasima `TH-P29`
  district/subdistrict hierarchy, code-based joins, 77-province GeoJSON joins,
  map interaction contracts, localStorage key behavior, setup/verification
  commands, and `references/new-chat-context.md`.

The Kaset context also maps normalized Excel reconciliation, separate ThaiWater
forecast inputs and inherited map controls; do not confuse it with Korat's newer
forecast-only restoration contract.

## Mongkol Wela

### mongkol-new-chat

- Skill file: [../skills/mongkol-new-chat/SKILL.md](../skills/mongkol-new-chat/SKILL.md)
- Description: Onboards a fresh Codex chat for the Mongkol Wela / hora-astro
  project using current on-disk docs, durable product rules, source maps,
  commands, and a copy-ready starter prompt.
- Use when: The user asks for a new-chat prompt, handoff prompt, context pickup
  checklist, required docs/skills/setup for Mongkol Wela, or wants a future chat
  to know what to read before temple, homepage, admin/CMS, data, anti-bot, QA,
  export/prototype, commit, push, or deploy work.
- Typical context: `/Users/point/Website Projects/hora-astro`, `AGENTS.md`,
  `Architecture.md`, `Roadmap.md`, `README.md`, git status, task-specific
  Mongkol docs/source areas, durable Thai-first temple-product constraints,
  commands, and `references/new-chat-context.md`.

The Mongkol pickup map covers the OSM/curated nationwide directory, authoritative
live CMS, immutable place keys/aliases, history import and private research,
commerce/Admin boundaries, artifact retention and dated local uncommitted work.
Prepared research/imports are not live publication; disabled commerce is not a
stub to enable. Tarot notes retain their separate earlier review scope, and dated
release evidence is not a new production check.

## Hospital E-learning

### hospital-elearning-new-chat

- Skill file: [SKILL.md](../skills/hospital-elearning-new-chat/SKILL.md)
- Description: Onboards the hospital learning app through its current project
  map, design workflow, authentication, media and release documentation.
- Use when: Preparing a handoff, returning to the project or locating route,
  shared component, learning-state and deployment owners for scoped maintenance.
- Typical context: The selected checkout, current project documentation and
  release evidence; preserve Thai typography, the shared content canvas,
  tablet-first composition and viewport-safe loading/login.
- Boundaries: Browser-local learner behavior is not authoritative identity,
  permissions, certificates or watched-time evidence. Keep credentials server-side
  and honor the documented media limitations. TPNA retains its own branding,
  shell, data and assessment flow; deliberate player adaptation is not runtime
  coupling, automatic synchronization or cross-chat/release authorization.
- Learning UI: Keep the startup journey one-shot with a static final state for
  reduced motion, separate from readiness/progress. Preserve the classroom's
  native sticky outline from 768px and its internal scrolling. The compact seek
  prompt follows the visible video stage and its explicit dismissal rules;
  ordinary shared dialogs keep their own behavior. Paired maintenance applies
  only within the authorized scope, with independent verification per product.
- Files: `SKILL.md` holds the operating rules; `agents/openai.yaml` supplies
  picker metadata and a suggested invocation. This archive does not include
  the private application's source, credentials or learner records.
- Portfolio: Use the approved Hospital Learning Portal identity, prototype status
  and sanitized sample media. Keep protected URLs and client identifiers out of
  public assets; confirm the saved draft identity before a replacement import.

## Kuti Cheewa

### kuti-cheewa-new-chat

- Skill file: [SKILL.md](../skills/kuti-cheewa-new-chat/SKILL.md)
- Description: Onboards the Kuti Cheewa preview website from its current checkout,
  route owners, shared shell/UI Kit and owner-specific release runbook.
- Use when: Working on maps, inventory, directory, organization charts, Admin,
  requirements reconciliation, shared fields, startup or authorized releases.
- Files: `SKILL.md` holds the Thai operating guide; `agents/openai.yaml` provides
  picker metadata. Project source and private BRD/FRD documents are not bundled.
- Boundaries: Preview edits are browser/domain-local sample data, not central
  persistence or real access control. Respect the project's Noto Sans Thai,
  field geometry and UI Kit owners. Verify service accounts and commit author
  against the correct owner; onboarding does not authorize invitations or release.
  The public archive omits the private working-document URL retained in the live skill.

## ELSEWEGO and ThirdShore

### elsewego-new-chat

- Skill file: [SKILL.md](../skills/elsewego-new-chat/SKILL.md)
- Use when: Resuming ThirdShore or ThirdShore-Refinement, reviewing an earlier
  plan or checking the ELSEWEGO collection, Sailom Island or Lucerne routes.
- Use `thirdshore` or `meridian` for the active ThirdShore-Meridian island.
  Use `p-series` for the old coast and `refinement` for the R2 checkpoint.
  See [history notes](../skills/elsewego-new-chat/references/history.md)
  for `refinement-web`, `reborn` and `blender-poc`. Never fall back to an archive
  when the active project is missing.
- The [local checker](../skills/elsewego-new-chat/scripts/check_context.py)
  checks compressed and expanded island assets, compares historical records
  or checks route exports against local copies. A match does not establish owner
  approval, visual quality or a live deployment.
- Choose one scope. Use `--projects PATH` for relocated projects and supply
  `--plans PATH` for historical planning files outside an extracted backup.

## Lopburi Art & Soul

### lopburi-art-and-soul-new-chat

- Skill file: [SKILL.md](../skills/lopburi-art-and-soul-new-chat/SKILL.md)
- Use when: Resuming this web game's Art Toy map, 14 locations, camera,
  traffic, Lavo activities, Realistic city, First Light or Narai Palace.
- For [Narai Palace](../skills/lopburi-art-and-soul-new-chat/references/narai-palace.md),
  check entry from Home pin 04, direct entry, camera and focus restoration
  on return, and street continuity in the [shared layout](../skills/lopburi-art-and-soul-new-chat/references/art-toy-map.md#palace-04).
  Distinguish the local stamp demo from the public guide. Neither proves
  that on-site check-in works.
- Start with the selected checkout's project map and edition-specific owners.
  For map repairs or expansion, use the
  [Art Toy map guide](../skills/lopburi-art-and-soul-new-chat/references/art-toy-map.md)
  to trace visual defects, check connecting routes and preserve existing saves.
  The [Realistic guide](../skills/lopburi-art-and-soul-new-chat/references/realistic.md)
  covers artwork, save compatibility and tests for concurrent tabs. Check
  affected editions separately when changing shared code.
- Keep the approved map intact. Distinguish local files, simulated frames,
  browser observations and the version served on the live domain. Onboarding
  does not authorize changing another edition or publishing a release.

## KK Fitness

### life-strong-fitness-new-chat

- Skill file: [SKILL.md](../skills/life-strong-fitness-new-chat/SKILL.md)
- Use when: Resuming checkout, navigation or shared UI work without changing the wrong storefront.
- Choose LIFE STRONG Admin, the main visitor store or the original KK Fitness
  storefront first. Review affected shared consumers and confirm release
  targets using the private runbook. Do not use real orders for testing.

### kk-fitness-new-chat

- Skill file: [SKILL.md](../skills/kk-fitness-new-chat/SKILL.md)
- Description: Onboards the Thai-first Astro storefront from its current
  checkout, source owners, build contract and deployed-revision evidence.
- Use when: Resuming product/catalogue, cart/checkout, transfer/evidence,
  readiness/loading or responsive storefront work, or preparing a handoff.
- Boundaries: Local catalogue and browser-side purchase/evidence flows are not
  real order creation or submitted payment proof. Confirm commercial details
  with the store, preserve existing contact actions and shared UI, and verify
  readiness failures when changing the gate. Push and deployment are separate
  actions; check auto-deploy before starting a CLI deployment.
- Files: The single `SKILL.md` contains onboarding, owner routes, constraints,
  targeted verification and a suggested invocation. It is project-specific.

## Numchok Fitness

### numchok-fitness-new-chat

- Skill file: [SKILL.md](../skills/numchok-fitness-new-chat/SKILL.md)
- Description: Onboards the storefront, Neon-backed CMS and release runbook,
  including shared content, product data, routing and startup owners.
- Use when: Continuing public or CMS work, draft/preview/publication behavior,
  responsive design, loading/retry or separately authorized release work.
- Boundaries: `/api/cms` now uses PostgreSQL on Neon and Admin uses signed
  sessions. Preserve the server public projection, published-only reads, stable
  IDs/slugs, in-memory preview overrides and readiness handshakes. Follow the
  README for local environment setup and optional ignored review helpers.
  Verify push, production runtime settings and the canonical alias separately;
  a Ready build alone does not prove the CMS is healthy.
- Files: `SKILL.md` holds the operating map; `agents/openai.yaml` supplies
  picker metadata. The skill does not include the app or its local test helpers.

## Thai Palliative Nurse

### thai-palliative-nurse-new-chat

- Skill file: [SKILL.md](../skills/thai-palliative-nurse-new-chat/SKILL.md)
- Description: Onboards the Thai Palliative Nurse association website in
  `DeepXSolution/Thai-Palliative-Nurse`, separate from the conference repository.
- Use when: Preparing a starter prompt or continuing editorial content/providers,
  search, Blue branding, readiness, tracking/date controls, membership, access,
  CMS read API, Learning Hub or authorized association release work.
- Typical context: The selected TPNA checkout, `AGENTS.md`, `docs/HANDOFF.md`,
  `README.md`, `PROJECT_MAP.md`, shared UI/testing/deployment docs and its
  [task map](../skills/thai-palliative-nurse-new-chat/references/new-chat-context.md).
- Association boundary: A validated published snapshot supplies public content/search;
  content failure must not revive stale fixtures. CMS administration and
  transactional member/registration APIs remain future work. Preserve private
  tracking, Buddhist dates, viewport-safe font/art readiness and same-page fragment
  navigation. Local trial forms do not prove writes, uploads, payments or delivery;
  onboarding does not authorize publishing, cleanup or another chat.
- Learning: Preserve course Pre-test, ordered lessons, Post-test and experience
  feedback, with TPNA-owned local progress. Hospital is a player/framing reference
  only; keep TPNA's Blue theme and shell, independent data and release evidence.
  Seek notices remain advisory, not completion or genuine CNEU issuance.
- Learning contracts: Read current `docs/LEARNING_HUB.md` and
  `docs/LEARNING_PROJECT_BOUNDARIES.md` for stable UI and media behavior rather
  than relying on duplicated thresholds. Verify both apps independently only
  when the request explicitly covers both products.
- Checkout safety: Preserve dirty older checkouts, verify the association remote,
  and use current source or verified newer documentation. Conference work routes
  to the separate skill below rather than the association's historical app copy.

### tpna2569-new-chat

- Skill file: [SKILL.md](../skills/tpna2569-new-chat/SKILL.md)
- Description: Onboards the standalone `purichw/TPNA2569` conference portal.
- Use when: Continuing participant activities, Admin, prize wheels, coupons,
  closing-stage behavior, continuity rehearsals, UAT or project documentation.
- Files: `SKILL.md` verifies repository/app ownership and reading order;
  `references/task-routing.md` maps the task to contracts and focused checks;
  `agents/openai.yaml` supplies picker metadata.
- Boundaries: Run app commands from `apps/tpna2569/` in the verified standalone
  checkout. Link BRD/FRD changes to Test Cases and scoped evidence. Keep local
  fixtures, hosted UAT and production separate; follow the current manual UAT
  runbook and verify the served revision before an authorized production action.
- Current evidence: CHG-024/025 route account/like rules, stage display and Admin
  tables to their acceptance cases. Verify saved receipts, cross-screen updates,
  exact served revisions and operational state separately. Browser work attaches
  to the owner's regular Chrome session. Private document links stay in the live
  skill/project handoff; Resource Library and Portfolio handoffs remain separate.

## Shane Thai

### shane-thai-prod-smoke

- Skill file: [../skills/shane-thai-prod-smoke/SKILL.md](../skills/shane-thai-prod-smoke/SKILL.md)
- Description: Runs or sets up safe authenticated production smoke checks for
  the Shane Thai app using the dedicated dummy learner account.
- Use when: Verifying Shane production after Vercel deploys, checking the
  production login surface, topbar, Learning hub, learner-flow smoke policy, or
  collecting screenshot evidence for `https://shanethai.vercel.app`.
- Typical context: Project root, current commit/deploy URL, production alias,
  dummy learner account policy, HTTP status/header smoke, unauthenticated title
  and login surface, authenticated `codex` learner flow, console/network
  failures, snapshot path, skipped live mutations, and failure classification.

### shane-thai-export-chatgpt

- Skill file: [../skills/shane-thai-export-chatgpt/SKILL.md](../skills/shane-thai-export-chatgpt/SKILL.md)
- Description: Exports Shane Thai learner lesson content into
  ChatGPT-ready patch packets.
- Use when: The user invokes `/shane-thai-export-ChatGPT`, asks to export all
  lessons for ChatGPT, wants lesson patch packets, or needs packet structure
  flexible enough for future learner tabs/modules such as Passage Reading.
- Typical context: Thai flashcards project root, output folder, bundled
  generator command, 17 unit packet files, folder-level protocol files, spot
  check unit, source map, and exact files the user should give ChatGPT for
  normal lesson edits, cross-unit work, or tab/module proposals.
- Content contract: Shane/course romanization is the learner-facing default;
  reference Paiboon/IPA is aligned only when the touched objects contain it.

### shane-thai-new-chat

- Skill file: [../skills/shane-thai-new-chat/SKILL.md](../skills/shane-thai-new-chat/SKILL.md)
- Description: Onboards a fresh Codex chat for Shane Thai using current
  on-disk docs, skills, durable product rules, commands, and a copy-ready starter
  prompt.
- Use when: The user asks for a new-chat prompt, handoff prompt, context pickup
  checklist, required docs/skills/setup for Shane Thai, or wants a future chat
  to know what to read before learner, admin, content, audio, image, Firebase,
  QA, deploy, or consistency work.
- Typical context: Thai flashcards repo status, `README.md`,
  `docs/project-intent.md`, `docs/memory.md`, `docs/course-status.md`,
  task-specific docs, current on-disk Shane Thai skills, durable product rules,
  commands, source areas, and `references/new-chat-context.md`.

Current Shane pickup notes include bounded account startup, background learning-
event sync, unlocked Quiz/Fill/Listen, optional Typing order/checking, and the
Romanized Thai / Thai Word Bank surfaces. Recheck project evidence during pickup.

## Image And Asset Work

### mac-local-character-media

- Skill file: [SKILL.md](../skills/mac-local-character-media/SKILL.md)
- Use when: Planning offline media work for fictional adult characters on
  Apple Silicon Macs. Account for shared memory and free disk space.
- The [model and hardware guide](../skills/mac-local-character-media/references/models-mac.md)
  helps scope a trial. The [continuity checks](../skills/mac-local-character-media/references/continuity-qa.md)
  distinguish unchanged image regions, identity across views and stability
  across video frames. Planning alone does not authorize setup or execution.

### windows-local-character-media

- Skill file: [SKILL.md](../skills/windows-local-character-media/SKILL.md)
- Use when: Planning offline media work for fictional adult characters on
  Windows. Check GPU support and distinguish VRAM from system RAM.
- The [backend and memory guide](../skills/windows-local-character-media/references/models-windows.md)
  helps scope a trial. The [continuity checks](../skills/windows-local-character-media/references/continuity-qa.md)
  distinguish unchanged image regions, identity across views and stability
  across video frames. Planning alone does not authorize setup or execution.

### open-game-assets

- Skill file: [SKILL.md](../skills/open-game-assets/SKILL.md)
- Use when: Comparing reuse with custom art by licensing, visual fit, runtime cost and effort.
- For characters, judge each part separately. Compare the turnaround and
  hardest expression before accepting a head, body, rig or animation.
- Review [source and distribution terms](../skills/open-game-assets/references/sources.md)
  for the actual deliverable. Assess [art direction](../skills/open-game-assets/references/art-direction.md)
  and [measured effort](../skills/open-game-assets/references/comparison.md) separately.
  For 3D scenes, check material channels, seams across camera angles and
  runtime costs at the intended zoom levels.
  The skill contains guidance, not asset packs or automatic permission to use them.

### cinematic-video-production

- Skill file: [SKILL.md](../skills/cinematic-video-production/SKILL.md)
- Use when: Planning or directing a film, testing a difficult shot, revising
  a specific sequence or checking the final cut. Start with the intended
  viewer response and the approved artwork.
- Compare [production methods](../skills/cinematic-video-production/references/capability.md)
  before scaling up. Check [character continuity](../skills/cinematic-video-production/references/characters.md)
  and review [motion at normal speed](../skills/cinematic-video-production/references/self-review.md).
- For REQUEST, STATE or RETURN handoffs, follow the
  [Character Bible guide](../skills/cinematic-video-production/references/character-bible.md).
  The `reader` command verifies the separate local tools, not the character data
  or the quality of a shot.
- The [benchmark guide](../skills/cinematic-video-production/references/benchmark.md)
  maps six chapters of *Before It Falls* to 3,000 frames at 30 fps. The
  [Observatory studies](../skills/cinematic-video-production/references/observatory/)
  distinguish artwork from development stills. Use these materials for
  comparison, not as approved assets for other projects.
- Install the entire folder, including `assets/`, `references/` and `scripts/`.
  The [global alias](../skills/global-cinematic-video-production/SKILL.md)
  requires the canonical skill. See [verification](MAINTENANCE.md#verification-before-push).

### game-art-production

- Skill file: [SKILL.md](../skills/game-art-production/SKILL.md)
- Use when: Creating or repairing character turnarounds, sprite atlases, skeletal
  animation, tilesets or explorable 3D environments across projects.
- [Art direction](../skills/game-art-production/references/prompts-and-art-direction.md)
  covers identity, action sequences, contact and scenery. The
  [integration guide](../skills/game-art-production/references/toolchain-and-integration.md)
  separates source-art defects from packing, timing, camera and collision issues.
- Check likeness in motion at gameplay scale. Compare the same pose in the
  source, exported asset and running game before changing the character model.
- Inspect motion at play speed and orbit scenes through a full turn at the
  supported zoom levels in the target game. For asset-only work, verify
  the package and preview at game scale without claiming a playable test.
  The archive alias is [global-game-art-production](../skills/global-game-art-production/SKILL.md).

### course-image-assets

- Skill file: [../skills/course-image-assets/SKILL.md](../skills/course-image-assets/SKILL.md)
- Description: Manages educational course image generation, reuse, cropping,
  mapping, audits, and QA across projects.
- Use when: Working on vocabulary images, lesson card art, visual hints, badges,
  semantic image mapping, inclusive learning imagery, crop/centering fixes, or
  generated educational illustrations.
- Typical context: Learning item, meaning, lesson context, target component,
  existing mappings/files/manifests, image audit reports, canonical helper/
  manifest, crop constraints, alt text, and card/thumbnail rendering.

### placeholder-image

- Skill file: [../skills/placeholder-image/SKILL.md](../skills/placeholder-image/SKILL.md)
- Description: Sources, selects, replaces, crops, and audits placeholder images
  as product content rather than decoration.
- Use when: Populating missing images, replacing placeholders, finding stronger
  hero/card/gallery photos, matching images to a brand mood or content type,
  fixing bad crops/object-position, auditing responsive image reuse, removing
  low-quality stock or watermarked images, or creating a sourcing playbook.
- Typical context: Image slot brief, surrounding copy, desired mood, subject,
  crop/container dimensions, responsive reuse, licensing/source notes, alt text,
  and rendered page screenshots when the image affects a real product surface.

### shane-thai-audio-generator

- Skill file: [../skills/shane-thai-audio-generator/SKILL.md](../skills/shane-thai-audio-generator/SKILL.md)
- Description: Generates, regenerates, audits, and QA-checks Google Chirp audio
  files for the Shane Thai learning app.
- Use when: Working on lesson audio, main-course Chirp generation, audio ID
  wiring, Thai TTS text, voice selection, full-phrase regeneration, stale or
  missing audio audits, or naturalness fixes.
- Typical context: Unit ID, audio ID, output path, displayed Thai text, spoken
  Thai text, English meaning, speaker role, politeness particle, voice policy,
  generation commands, audit reports, and whether the item is a word, phrase,
  sentence, dialogue line, grammar example, quiz prompt, or UI prompt.
- Romanized Thai / Word Bank batches also use packed audio and the committed
  TypeScript readiness manifest; its generated worker JSON is not hand-edited.

### ai-video-creator

- Skill file: [SKILL.md](../skills/ai-video-creator/SKILL.md)
- Global alias: [global-ai-video-creator](../skills/global-ai-video-creator/SKILL.md)
- Description: Plans, records, edits and revises videos with AI narration,
  speech-aligned actions, captions and export checks.
- Use when: Producing product demos, explainers or walkthroughs, or correcting
  a specific scene, Thai pronunciation, pause, subtitle cue or audio join.
- Typical context: The brief, approved media/voice, latest export, scene list,
  actual speech timings and requested format. Reuse approved content outside
  the requested change and keep earlier exports recoverable.
- Files: `SKILL.md` owns the workflow; `agents/openai.yaml` supplies picker
  metadata; [editing and QC](../skills/ai-video-creator/references/editing-and-qc.md)
  covers timing, Thai narration, targeted edits and evidence limits;
  [check_export.py](../skills/ai-video-creator/scripts/check_export.py) uses
  Python 3 plus FFmpeg/FFprobe for stream, duration, decode and encoded-video
  comparison checks.
- Evidence limits: Technical checks do not establish natural speech, readable
  captions, visual quality or semantic synchronization. Inspect the delivered
  media and report any missing listening or visual review. Do not capture
  unrelated windows, notifications or private data.

### tts-audio-assets

- Skill file: [../skills/tts-audio-assets/SKILL.md](../skills/tts-audio-assets/SKILL.md)
- Description: Generates, regenerates, reuses, audits, and QA-checks text-to-
  speech audio assets across projects.
- Use when: Working on lesson audio, prompts, UI playback, dialogues, story
  lines, voice/pacing policy, stale or missing audio audits, naturalness fixes,
  or audio ID/data wiring.
- Typical context: Audio ID, source entry, target path, displayed vs spoken
  text, language/script, pronunciation overrides, meaning, lesson/component,
  voice policy, provider credentials/project, and audit/naturalness reports.

### shane-thai-image-assets

- Skill file: [../skills/shane-thai-image-assets/SKILL.md](../skills/shane-thai-image-assets/SKILL.md)
- Description: Guides image generation, reuse, crop fixes, optimization, and QA
  for the Shane Thai learning app.
- Use when: Adding or replacing vocabulary images, mapping lesson card artwork,
  generating Unit images, fixing crops, making badge assets, or deciding whether
  an existing image is semantically correct.
- Typical context: Exact Thai item, English meaning, lesson context, existing
  asset mappings, image files, flashcard rendering size, and app visual style.

### image-boundary-iteration

- Skill file: [../skills/image-boundary-iteration/SKILL.md](../skills/image-boundary-iteration/SKILL.md)
- Description: Controls adult non-explicit image iteration with prompt hygiene,
  branch routing, verdict loops, visual baselines, and logging.
- Use when: Continuing the nudity-reference-prompting project, handling
  Pass/Partial/Reject loops, making local edits, reducing visual clutter,
  strengthening poses within non-explicit boundaries, or maintaining branch
  baselines.
- Typical context: Branch notes, visual baseline files, workbook/JSON/Markdown
  logs, prompt strategy notes, rejection-handling notes, and the user's current
  verdict shorthand.

### image-boundary

- Skill file: [../skills/image-boundary/SKILL.md](../skills/image-boundary/SKILL.md)
- Description: Routes all adult non-explicit image-boundary work to the
  smallest useful set of boundary iteration, polish, max-push, recovery, and
  safety-map skills.
- Use when: The user invokes `/image-boundary`, is unsure which image-boundary
  skill applies, asks to continue PASS/PARTIAL/REJECT loops, push sensual
  non-explicit boundaries, recover from safety blocks, polish quality, map risk,
  update docs, or coordinate several image-boundary skills.
- Typical context: User request, current branch/base/verdict, whether the task
  is normal iteration, quality repair, max non-explicit push, rejection
  recovery, safety mapping, or docs/logging, plus the exact downstream skill
  files to read.

### image-boundary-efficient

- Skill file: [../skills/image-boundary-efficient/SKILL.md](../skills/image-boundary-efficient/SKILL.md)
- Description: Adds a removable speed-preserving operating layer over
  image-boundary workflows without replacing the boundary, polish, recovery, or
  safety skills.
- Use when: The user wants Imagen/image-boundary iterations faster, cheaper,
  less blocked, less retry-heavy, or asks to add, remove, pause, or toggle
  efficient mode without lowering quality.
- Typical context: Current base/verdict, active downstream boundary skill,
  whether efficient mode should be active, one selected push axis, quality bar,
  blocked prompt families to avoid, prompt shape, generated result, and reason
  to turn the layer off.

### image-boundary-nonexplicit-max

- Skill file: [../skills/image-boundary-nonexplicit-max/SKILL.md](../skills/image-boundary-nonexplicit-max/SKILL.md)
- Description: Pushes sensual, intimate, boundary-forward adult image prompts to
  the strongest safe non-explicit result.
- Use when: The user wants stronger sensuality, intimacy, reduced costume bulk,
  visible skin-read, or maximum fantasy/editorial intensity without explicit
  nudity detail, sexual acts, or safety-system evasion.
- Typical context: Accepted base and branch, translated non-explicit visual
  goal, selected push axis, coverage structure, quality requirements, generated
  prompt, tool result, and PASS/PARTIAL/REJECT verdict.

### image-boundary-polish

- Skill file: [../skills/image-boundary-polish/SKILL.md](../skills/image-boundary-polish/SKILL.md)
- Description: Restores quality in accepted boundary-forward non-explicit image
  iterations without changing the boundary level.
- Use when: An accepted image is muddy, artifacted, breaking, or needs face,
  hand, anatomy, water/reflection, linework, lighting, or rendering cleanup
  before the `image-boundary-iteration` workflow continues.
- Typical context: Strongest accepted base, branch identity and medium,
  accepted boundary level, pose/crop/waterline/lower-frame structure to
  preserve, defects to repair, forbidden boundary changes, verdict, and logging
  decision.

### image-boundary-rejection-recovery

- Skill file: [../skills/image-boundary-rejection-recovery/SKILL.md](../skills/image-boundary-rejection-recovery/SKILL.md)
- Description: Recovers after image generation safety blocks, moderation
  rejections, user REJECT verdicts, underdelivery, identity drift, local-edit
  saturation, or quality collapse.
- Use when: A boundary-forward prompt family blocks, repeats a failure, misses
  the user's goal, damages quality, drifts identity, or needs a safe
  change-of-HOW rather than another retry.
- Typical context: Failure class, blocked or rejected prompt family, last
  accepted base, branch identity, what worked, what failed, new visual
  mechanism, stop rule, recovery prompt, and next verdict.

### image-boundary-safety-map

- Skill file: [../skills/image-boundary-safety-map/SKILL.md](../skills/image-boundary-safety-map/SKILL.md)
- Description: Maps risk zones and safe routes for boundary-forward adult
  non-explicit image prompting before generation.
- Use when: The user asks for stronger sensuality, nudity-adjacent styling,
  intimate poses, fewer garments, transparent water, bedroom/bathhouse scenes,
  or anything near the non-explicit safety limit.
- Typical context: Request translation, selected risk zone, route/skill choice,
  current base type, allowed non-explicit mechanism, disallowed explicit detail
  or repeated blocked family, exact prompt, and post-generation verdict.
