# Codex Context

This file is written for future Codex sessions. Its job is to explain what this
repository is, how to reason about it, and how to update it without losing the
user's intent.

## Current State

- Repository: `purichw/Codex-Toolkit`
- Local checkout used when this file was written: `/Users/point/Codex-Toolkit`
- Visibility at initial setup: private
- Visibility checked on 2026-10-13: public; the user explicitly confirmed pushing
  the reviewed skills and project context to the public repository. This archive
  pass did not change visibility. Continue reviewing future diffs for sensitive data.
- Purpose: archive and document personal Codex skills, instructions and subagents
- [Global settings](../global/README.md): archive `~/.codex/AGENTS.md` as
  `global/AGENTS.md` and personal `~/.codex/agents/*.toml` under `global/agents/`.
  Keep the repository's root instructions separate. Review changes for privacy,
  match each TOML name to its filename and routing rule, and update the role
  index when roles change. Profiles do not count as skills.
- Current skill count: 187 `SKILL.md` files under `skills/`
- Breakdown: 114 personal skill folders (including compatibility routers),
  71 `global-*` alias skills for reusable non-project-specific workflows, and
  2 standalone global design-spec skills.
- Separate repo-scoped installation: one skill,
  `ui-ux-expert-mobile-native`, under `.agents/skills/` (188 skill entrypoints
  across both maintained roots). It is not part of the 187-folder archive count.

The first import copied personal skills from:

```text
/Users/point/.codex/skills
```

System and plugin-provided skills are not meant to be copied here.

The native skill was installed from the user-supplied v0.1.0 package on
2026-10-17, then separately installed at `~/.agents/skills/ui-ux-expert-mobile-native/`
with explicit approval so other checkouts could discover it. Repo and user
discovery were verified then; native UI quality was not. For requested backups,
compare that live user copy with `.agents/skills/ui-ux-expert-mobile-native/` and
selectively sync reviewed updates. Do not duplicate it under `skills/`, source
it from `~/.codex/skills`, replace the web `ui-ux-expert`, or reinstall it merely
to sync. Preserve external evaluation-kit/tests separately from the skill folder.

## What This Repo Is For

Use this repository as:

- a versioned backup of personal skills;
- a catalog of when each skill should be used;
- a portable way to install skills on another machine;
- a maintenance surface for improving skill docs, references, and scripts.

Do not treat it as:

- the runtime source for every Codex session unless symlinks are intentionally
  installed;
- a place for bundled system skills or plugin cache contents;
- a public-ready package without a privacy review.

## Future-Agent Reading Order

When asked to update this toolkit, read:

1. Root `AGENTS.md` for operating rules.
2. `README.md` for repository overview and quick skill list.
3. `docs/MAINTENANCE.md` for sync, privacy, verification, and commit workflow.
4. `docs/SKILL_CATALOG.md` for descriptions and use context.
5. The relevant `skills/<skill-name>/SKILL.md` and any referenced files before
   editing a skill.

## Source-Of-Truth Decision

Before editing, decide which copy should be authoritative for the task:

| Situation | Preferred action |
| --- | --- |
| User asks to back up current skills | Sync from `~/.codex/skills` into `skills/`. |
| User asks to improve a skill in this repo | Edit `skills/<skill-name>/` and offer to sync back to `~/.codex/skills` if needed. |
| User asks to make the live Codex skill better | Edit `~/.codex/skills/<skill-name>/`, then sync the repo copy. |
| User asks for docs/catalog changes | Edit `README.md`, `docs/`, and possibly `skills/README.md`. |

If the source of truth is ambiguous and the change affects runtime behavior,
ask or make a conservative assumption and state it.

## Sync Workflow

From the repository root, inspect local personal-skill changes with a dry run:

```sh
rsync -ani --delete --exclude '.system' --exclude '/README.md' --exclude '__pycache__/' --exclude '*.orig' ~/.codex/skills/ skills/
```

Review deletions before applying them. The live local tree may not contain the
repo-only `global-*` alias layer. If the dry run would delete `global-*` aliases
or standalone global design-spec skills, do not run the broad delete sync. Sync
changed canonical folders selectively, for example:

```sh
rsync -a ~/.codex/skills/<skill-name>/ skills/<skill-name>/
```

Then review:

```sh
git status --short
git diff --check
find skills -name SKILL.md | sort
```

Expected current skill folders:

- `accessibility-beyond-basics`
- `accessible-interaction`
- `account-recovery-key`
- `admin-ops`
- `admin-prototype-reconciliation`
- `ai-video-creator`
- `art-direction-imagery`
- `brd-frd-test-cases`
- `cinematic-video-production`
- `claude-design-md-request`
- `claude-design-reference-bundle`
- `claude-to-a-tee`
- `codex-handoff-for-claude`
- `coin-quest-admin-ops`
- `coin-quest-ledger-logic`
- `coin-quest-native-parity`
- `coin-quest-new-chat`
- `consistency-audit`
- `course-image-assets`
- `covermate-design-spec`
- `covermate-new-chat`
- `data-dense-ux`
- `deepx-automation-new-chat`
- `deepx-new-chat`
- `deepx-play-new-chat`
- `deepx-portfolio-export`
- `deepx-release-qa`
- `deepx-resource-export`
- `deepx-workspace-new-chat`
- `design-direction`
- `design-quality-review`
- `design-system-architect`
- `design-system-guardian`
- `docs-cartographer`
- `domain-taste`
- `dootaa-new-chat`
- `efficient-execution`
- `elsewego-new-chat`
- `export-html`
- `firebase-account-management`
- `firebase-security-rules`
- `form-flow-ux`
- `frontend-copy-deterrence`
- `frontend-design`
- `frontend-source-protection`
- `game-art-production`
- `github-actions-repair`
- `github-actions-usage`
- `glenonchy-new-chat`
- `glenonchy-website-design`
- `glenonchy-website-new-chat`
- `hospital-elearning-new-chat`
- `image-boundary`
- `image-boundary-efficient`
- `image-boundary-iteration`
- `image-boundary-nonexplicit-max`
- `image-boundary-polish`
- `image-boundary-rejection-recovery`
- `image-boundary-safety-map`
- `information-architecture-ux`
- `interaction-design`
- `interaction-flow-qa`
- `ios-app-development`
- `kaset-tan-phai-new-chat`
- `kk-fitness-new-chat`
- `korat-tan-phai-new-chat`
- `korat-tan-phai-shared-components`
- `kuti-cheewa-new-chat`
- `ledger-logic`
- `life-strong-fitness-new-chat`
- `lopburi-art-and-soul-new-chat`
- `mac-local-character-media`
- `mobile-native-feel`
- `mobile-web-qa`
- `mockup-fidelity-repair`
- `mockup-to-product`
- `mongkol-new-chat`
- `motion-choreography`
- `native-parity`
- `notenwert-design-direction`
- `notenwert-maintainer`
- `numchok-fitness-new-chat`
- `open-game-assets`
- `placeholder-image`
- `prod-smoke-harness`
- `product-ux-contracts`
- `production-asset-smoke`
- `project-onboarding`
- `reference-implementation-critique`
- `regression-hunter`
- `release-gate`
- `responsive-design`
- `rollback-guardrail`
- `shane-thai-audio-generator`
- `shane-thai-export-chatgpt`
- `shane-thai-image-assets`
- `shane-thai-new-chat`
- `shane-thai-prod-smoke`
- `shared-component-architecture`
- `site-maintainer`
- `snapshot`
- `stop-slop`
- `taste-calibration`
- `thai-palliative-nurse-new-chat`
- `tpna2569-new-chat`
- `tts-audio-assets`
- `typography-refinement`
- `uat-environment`
- `ui-state-matrix`
- `ui-ux-expert`
- `ui-ux-orchestrator`
- `usage-budget-gate`
- `visual-diagnosis`
- `windows-local-character-media`

Reusable non-project-specific skills also have `global-*` alias folders. The
full alias map lives in [GLOBAL_SKILLS.md](GLOBAL_SKILLS.md); keep aliases as
thin wrappers and update the canonical skill first. `global-full-design-spec`
and `global-quick-design-spec` are standalone global skills, not alias wrappers.

`responsive-design` was added on 2026-11-03 from the user's responsive web kit.
Its live canonical copy is under `~/.codex/skills/`; the archive includes a thin
`global-responsive-design` alias. It owns layout adaptation and breakpoint
decisions, while `mobile-web-qa` owns platform verification. Source provenance
and deliberate departures from the demo styles live in its
[source notes](../skills/responsive-design/references/source-notes.md). Updating
this skill does not imply syncing unrelated live changes from other skills.

`shared-component-architecture` was installed from the user's ready-made package
on 2026-11-03, with a live canonical copy and archive-only global alias. Its
responsibility is shared component scope, APIs, dependency/state boundaries and
consumer evolution; the design-system guardian and architect retain their
consistency and token-governance roles. Source provenance and local adaptations
are in its [sources](../skills/shared-component-architecture/references/sources.md).
The optional React example has compile-only negative cases and a server-render
helper, not a production backend or proof of UI quality. Validation dependencies
and compiled output stay local under `exports/`, outside the skill/archive.

`mockup-to-product` now owns image/HTML/mixed-reference implementation, calibrated
evidence and the optional HTML helper. The user requested consolidation and
retirement of `reference-to-a-tee` and its global alias; do not reintroduce those
folders during sync. Content/callers are migrated and the owner explicitly
approved deletion of the live reference folder and both archived reference
folders after successful migration checks. Recovery copies remain local under
`exports/`, outside active skill roots. Product judgment is the default, not exactness plus an
exceptions ledger. Preserve explicit matching constraints. `claude-to-a-tee` and
`global-claude-to-a-tee` remain compatibility routers to mockup; preserve their
paths without restoring the retired exact-by-default or HTML-only rules. See
[REFERENCE_PARITY_MIGRATION.md](REFERENCE_PARITY_MIGRATION.md) for dependencies,
legacy CLI behavior, and verification cases.

`mockup-fidelity-repair` is the focused repair workflow for an existing UI that
misses its approved reference. `mockup-to-product` now loads it automatically
for material in-scope mismatches, including one-viewport-only success. Keep
both installed, preserve their snapshot requirements and independent view
verdicts, and do not restore the retired reference skill as a substitute.

If the count or names change, update `README.md`, `skills/README.md`,
`docs/SKILL_CATALOG.md`, and `docs/GLOBAL_SKILLS.md` when aliases are involved.

## Privacy And Risk Notes

Some skills intentionally contain project-specific context and local paths. The
user approved publishing the reviewed update to the public repository on
2026-10-13; that does not authorize publishing credentials or private customer
data. Review every future diff, especially newly added project context, for:

- real API keys or provider tokens;
- Firebase service-account JSON or private keys;
- passwords and session cookies;
- private customer/client data;
- overly sensitive local absolute paths;
- operational details that should not leave the user's machine.

The previous broad secret scan found documentation words such as `token` and
`password`, but no actual key material. Re-scan before publishing new content.

## Documentation Contract

Keep these docs synchronized:

- `README.md`: quick public-facing overview, docs links, and compact skill table.
- `skills/README.md`: grouped index for browsing the skill folders.
- `docs/SKILL_CATALOG.md`: fuller usage context for each skill.
- `docs/GLOBAL_SKILLS.md`: global alias map and project-specific exclusions.
- `docs/INSTALLATION.md`: install and symlink instructions.
- `docs/MAINTENANCE.md`: update, privacy, verification, and commit workflow.
- `docs/CODEX_CONTEXT.md`: future-agent memory and source-of-truth rules.
- `AGENTS.md`: shortest possible operating note for Codex sessions.

When one file makes a claim about skill count, skill names, or update workflow,
make sure the others do not contradict it.

## Commit And Push Pattern

Before every push or deploy, require an explicit user request or confirmation
for that action, current changes, and target; otherwise ask and wait. Earlier
completed tasks, repo policy, handoffs, and passing checks are not permission.
Push and deploy are separate, including branch-triggered auto-deploys. Local
skill/archive updates do not authorize either action. Follow root `AGENTS.md`;
do not ask again for the exact action and scope already explicitly requested.

Use the `release-gate` skill before pushing. For docs-only and skill archive
updates, enough verification is usually:

```sh
git diff --check
python3 scripts/verify_skills.py --expected-count 187
```

For skill script changes, run the script's smoke-test or help path when one
exists.

For the UI/UX judgment/evaluation layer and the related gate corrections, read
[SKILL_JUDGMENT_AND_GATES.md](SKILL_JUDGMENT_AND_GATES.md). Its scenario pack is
synthetic and unscored; structural validation is not evidence of better taste.
The six named skills were selectively synchronized, not the entire live tree.

## Handoff Summary

As of this document, the repository has:

- one initial commit importing 15 skills;
- one docs commit adding catalog, install, and maintenance docs;
- this future-agent context layer.
- one archive update adding 2 more skills and updating the verifier count to 17.
- one archive update adding 9 more reusable/generalized skills and updating the
  verifier count to 26.
- one archive update adding `efficient-execution` and `uat-environment`,
  broadening existing skill instructions, and updating the verifier count to 28.
- one archive update adding 8 UI/UX quality skills and updating the verifier
  count to 36.
- one archive update adding `usage-budget-gate`, `consistency-audit`,
  `prod-smoke-harness`, and `shane-thai-prod-smoke`, plus related routing
  updates, and updating the verifier count to 40.
- one archive update adding `image-boundary-polish`, broadening snapshot and
  boundary-iteration guidance, and updating the verifier count to 41.
- one archive update adding the image-boundary router, non-explicit max,
  rejection recovery, and safety-map skills, plus snapshot/boundary guidance,
  and updating the verifier count to 45.
- one archive update adding account recovery, admin prototype reconciliation,
  image-boundary efficiency, production asset smoke, and Shane Thai export
  skills, plus related routing updates, and updating the verifier count to 50.
- one archive update adding `rollback-guardrail`, expanding `release-gate`
  hard stops, broadening skill trigger descriptions, and updating the verifier
  count to 51.
- one archive update adding `claude-design-md-request` and
  `shane-thai-new-chat`, documenting Claude Design Markdown handoff prompts and
  Shane Thai fresh-chat onboarding, and updating the verifier count to 53.
- one archive update adding `codex-handoff-for-claude` and `ui-ux-expert`,
  documenting Codex-to-Claude handoffs and a portable UI/UX design expert skill,
  and updating the verifier count to 55.
- one update adding 38 `global-*` alias wrappers for reusable non-project-
  specific skills, documenting the global alias map, and updating the verifier
  count to 93.
- one archive update adding `global-full-design-spec` and
  `global-quick-design-spec`, adding the UI/UX design rule to `AGENTS.md`, and
  updating the verifier count to 95.
- one archive update broadening `ui-ux-expert` and `global-ui-ux-expert` around
  UX behavior, flow feedback, and ideal/empty/loading/error/edge state coverage.
- one archive update adding `claude-design-reference-bundle`,
  `global-claude-design-reference-bundle`, and `mongkol-new-chat`, plus
  responsive-web guidance for UI/mobile QA and dependency cleanup guidance for
  HTML exports, updating the verifier count to 98.
- one update adding a mandatory `$snapshot` gate across UI/UX, design handoff,
  visual parity, admin/native UX, and related global alias skills. Future
  Codex sessions should capture snapshot evidence before final response for
  visible UI/UX work instead of waiting for the user to ask.
- one update refactoring `ui-ux-expert` into a smaller routed core, adding
  `craft-defaults` and `claude-design-learning-brief` references, and preserving
  the mandatory `$snapshot` gate.
- one update importing the Claude Design `design-quality` guide as
  `design-quality-review`, adding twelve specialist UI/UX quality skills and 13
  matching `global-*` aliases, wiring them into UI/UX, snapshot, accessibility,
  design-system, and Claude-to-a-tee routing, and updating the verifier count to
  124.
- one archive update adding `covermate-design-spec` and `covermate-new-chat`,
  preserving the repo-only global alias layer during sync, tightening snapshot
  closeout evidence, and updating the verifier count to 126.
- one consolidation update moving proportional-effort depth rules into
  `efficient-execution`, keeping `usage-budget-gate` as a compatibility router,
  adding a shared project new-chat template under `project-onboarding`, wiring
  project-specific `*-new-chat` skills to that template, importing
  `kaset-tan-phai-new-chat`, and updating the verifier count to 127.

- On 2026-10-13, selectively archived `coin-quest-new-chat`,
  `github-actions-usage` and nine updated canonical skills; added the repo-only
  `global-github-actions-usage` alias and refreshed repair-alias discovery.
  The inventory then reached 141. Release diagnosis/usage guidance and project
  onboarding were synced from live files; no project runtime, deployment or
  live skill content was changed by this archive pass.

- On 2026-11-01, archived `deepx-new-chat` and `glenonchy-new-chat`, refreshed
  ten existing archived skills and the separate native skill from their live
  copies, and aligned catalog/counts. The archive has 143 skills plus one native
  entrypoint. Updates cover Coin Quest context, mockup fidelity, immutable
  Before/After evidence, artwork and native review. No live skill, project app,
  SDK or deployment was changed by this archive pass.

- On 2026-11-03, added the live/archive `responsive-design` skill and its archive
  global alias, then archived `thai-palliative-nurse-new-chat` and the remaining
  live updates after the owner requested a complete commit/push. Updates include
  UI/UX user preferences and control geometry, DeepX/Studio/Ideas, Glenonchy
  Godot/retention, Mongkol directory/history/commerce/Admin, and shared
  Thailand-first regional guidance. The native copy was unchanged. Counts are
  146 archive skills plus one separate native entrypoint. Local export bundles,
  old generated screenshots and `.DS_Store` files remain outside version control.

- On 2026-11-04, archived 19 changed files across eight existing live skills:
  CoverMate design/onboarding, DeepX, Glenonchy, Korat onboarding/shared UI, TPNA
  onboarding and UI/UX Expert. Updated the public indexes/catalog for Customers,
  poster exports, separate Coach/LUMA managers, recovery, CMS/native boundaries
  and media-action/spacing preferences. Counts remain 148 archive skills plus
  one separate native entrypoint. Native and repo-only global copies were
  unchanged. This backup did not modify live skills, validate project runtime,
  deploy an app or establish UI quality; exports and temporary files stay local.

- On 2026-11-07, archived `glenonchy-website-new-chat` and
  `glenonchy-website-design` from the live personal tree, and refreshed Glenonchy
  onboarding plus the two CoverMate skills. Website/GM/mobile boundaries,
  membership recovery, SEO/content-protection evidence and scheduled CI diagnosis
  now route to current project owners. Counts are 150 archive skills plus one
  separate native entrypoint. The website skills are project-specific, with no
  global aliases. Live skill sources, native, project runtimes and local exports
  were not changed by this backup; archived evidence is not a new UI/release test.

- On 2026-11-15, consolidated reference evidence, calibration, source authority
  and the HTML helper/tests into `mockup-to-product`, updated callers in live
  and archive copies, and removed `reference-to-a-tee` plus its global alias
  with explicit deletion approval. Retained the Claude compatibility names/CLI.
  Counts are 148 archive skills plus one separate native entrypoint. Product
  judgment remains the default; explicit scoped matching constraints still apply.
  The recovery checkpoint stays local under `exports/`; this maintenance does
  not establish rendered UI quality or authorize commit, push or deployment.

- On 2026-11-21, archived `ai-video-creator` and
  `hospital-elearning-new-chat`, added the reusable video global alias, and
  synced DeepX/TPNA onboarding, production media smoke, release gates and
  UI/UX viewport-safe loading guidance. Counts are 151 archive skills plus one
  separate native entrypoint. Native and live sources were not modified; local
  exports/caches stay untracked. This backup is not project runtime/visual QA
  and does not establish that a new chat's skill picker is working.

- On 2026-11-22, archived `mockup-fidelity-repair` with its global alias and
  refreshed `mockup-to-product` to invoke repair automatically and review
  desktop/tablet/mobile independently. TPNA onboarding now separates the
  association app from the TPNA 2569 conference portal and Demo Control Center.
  Also archived the new project-specific `kk-fitness-new-chat` and
  `numchok-fitness-new-chat` found during the final source comparison; neither
  receives a global alias. Counts are 155 archive skills plus one separate
  native entrypoint. Live sources and native were unchanged by this task.
  This archive-only update does not prove
  application UI quality or fix skill discovery in other chats; exports remain local.

- Later on 2026-11-22, refreshed Hospital/TPNA learning contracts: one-shot
  startup lights, app-specific sticky-outline thresholds, stage-centered seek
  prompts and explicit dismissal, progress-derived TPNA summaries, dirty-checkout
  preservation and scoped paired maintenance. Counts remain 155 plus the separate
  native skill. Only skill/archive documentation changed; product verification,
  deployment and cross-chat work were not performed or authorized by this backup.

- On 2026-11-24, archived `frontend-copy-deterrence` and
  `frontend-source-protection` with global aliases. They separate public
  interaction deterrents from build/data exposure and do not claim that
  obfuscation makes browser-delivered content confidential. Refreshed DeepX
  shared Content Studio/draft-preview guidance and TPNA conference Game Zone,
  Admin, fixture/live boundaries and app-specific checkpoints. Stable TPNA
  details now route to project contracts rather than duplicating them here.
  Counts are 159 archive skills plus one separate native entrypoint. Live
  sources/native were unchanged by this archive task; no app, firewall or
  deployment changes were performed and exports remain local.

- On 2026-11-26, strengthened artwork completeness in `ui-ux-expert`,
  `mockup-to-product` and `mockup-fidelity-repair`, in both live and archive copies.
  Each entrypoint rejects arbitrary substitutes and placeholder completion;
  mockup-to-product owns the detailed slot/source/consumer/review workflow.
  Suitable originals and intentional repeated motifs remain reusable; eligible
  missing artwork must be created/repaired and inspected in its actual UI.
  Explicit source/identity/licensing constraints and genuine loading/error
  fallbacks remain intact. Counts stay 159 plus the separate native skill.
  This instruction update is not a rendered UI benchmark or proof of future
  agent compliance. Unrelated live skill updates were not included in this task.

- On 2026-11-29, archived `brd-frd-test-cases`, `deepx-portfolio-export` and
  `tpna2569-new-chat`, plus the repo-only `global-brd-frd-test-cases` alias.
  Google-native BRD/FRD and Test Cases deliverables require Google Sans only,
  saved-font verification and explicit disclosure when the tool cannot apply it.
  TPNA association and standalone conference work now have separate entrypoints.
  Refreshed DeepX Portfolio/GA4/Visitor Builders, frontend protection references,
  Glenonchy motion/release guidance and Numchok's Neon-backed CMS context.
  Counts are 163 archive skills plus one separate native entrypoint. This backup
  leaves live sources, native installation and local exports unchanged. Helper
  and structural checks do not establish app UI quality or live CMS behavior.

- In the December 2026 refresh, archived `deepx-resource-export` and
  `kuti-cheewa-new-chat`, both project-specific, and refreshed Coin Quest,
  DeepX, DOOTAA, Hospital, Korat, TPNA2569 and UI/UX Expert. New guidance covers
  resource receipts, server-confirmed finance state, offline provider comparison,
  cleared Portfolio media, hosted evidence and shared control/preview behavior.
  Counts are 165 archive skills plus the separate native skill. Six private
  Google document URLs are omitted only from the public copies of Coin Quest,
  TPNA2569 and Kuti Cheewa; follow the maintenance guide to preserve that
  intentional difference without overwriting the live skills. No application
  deployment, private-library import or visual-quality certification is implied.

- On 2026-12-15, added `game-art-production` with its global alias and the
  project-specific `lopburi-art-and-soul-new-chat`. Updated resource intake
  and duplicate checks in DeepX and Coin Quest, and field alignment guidance
  in UI/UX Expert and Kuti Cheewa. The private link exclusions in the
  [maintenance guide](MAINTENANCE.md#privacy-review) still apply.

The main thing future Codex should preserve is the distinction between live local
skills and the GitHub archive. That distinction prevents accidental overwrites
and keeps the toolkit useful both as runtime configuration and as versioned
documentation.
