# Maintenance Guide

Use this guide when refreshing the toolkit, adding a skill, or publishing a
change to GitHub.

## Refresh From Local Skills

From the repository root:

```sh
rsync -ani --delete --exclude '.system' --exclude '/README.md' --exclude '__pycache__/' --exclude '*.orig' ~/.codex/skills/ skills/
git status --short
git diff --check
```

Then inspect the dry-run diff. Do not commit generated cache folders, system
skills, or anything that belongs to a plugin bundle rather than the personal
skill set.

If the dry run would delete repo-only `global-*` aliases, do not apply the broad
delete sync. Sync changed canonical folders selectively instead:

```sh
rsync -a ~/.codex/skills/<skill-name>/ skills/<skill-name>/
```

Before editing, future Codex sessions should read [CODEX_CONTEXT.md](CODEX_CONTEXT.md)
and root [../AGENTS.md](../AGENTS.md). Those files explain the repository's
source-of-truth assumptions and the safest update path.

## Add A New Skill

1. Create a folder under `skills/<skill-name>/`.
2. Add `SKILL.md` with frontmatter `name` and `description`.
3. Add only the supporting files the skill actually needs:
   - `references/` for required reading or domain notes.
   - `scripts/` for reusable helpers.
   - `assets/` for reusable templates or media.
   - `agents/` for agent metadata.
4. Add the skill to:
   - [../README.md](../README.md)
   - [../skills/README.md](../skills/README.md)
   - [SKILL_CATALOG.md](SKILL_CATALOG.md)
5. If the new skill changes how future agents should maintain this repository,
   update [CODEX_CONTEXT.md](CODEX_CONTEXT.md) and [../AGENTS.md](../AGENTS.md).

## Native Skill Copies

Preserve the versioned native skill at
`.agents/skills/ui-ux-expert-mobile-native/`, separate from the archive above.
The owner also approved a live user-level installation at
`~/.agents/skills/ui-ux-expert-mobile-native/` on 2026-10-17. During a requested
backup, compare both copies and sync reviewed live updates into the repo; do not
overwrite live work or reinstall it. Do not copy the external evaluation kit/tests,
duplicate this skill under `skills/`, or replace the web skill. The archive
verifier count is 187; check this additional installation with its own validator:

```sh
python3 .agents/skills/ui-ux-expert-mobile-native/scripts/validate_package.py
python3 .agents/skills/ui-ux-expert-mobile-native/scripts/native_evidence.py preflight
```

These check structure/tool presence, not native UI quality. Discovery is a
separate check through Codex's skill resolver for the intended repository.

## Privacy Review

The public archive deliberately omits private Google document URLs from
`coin-quest-new-chat/references/new-chat-context.md`,
`tpna2569-new-chat/references/task-routing.md` and `kuti-cheewa-new-chat/SKILL.md`.
Keep these archive-only substitutions on future syncs; the live skills retain
the owner-access links. Do not copy public omissions back over live content.
Review any newly added private document IDs or share links before publication.

For `elsewego-new-chat`, keep the private Codex visualization path and thread
ID out of the public helper. Preserve the archive's explicit `--plans PATH`
requirement and matching skill instructions when syncing. An extracted
`Skill-backup` can still use its adjacent plan. Keep the script's source mode
and check it with `python3 -B skills/elsewego-new-chat/scripts/check_context.py --help`.
Keep private release records and local QA details out of the history notes.
Check that `thirdshore` targets Meridian and only `p-series` selects the old coast.

For `deepx-automation-new-chat`, retain the public checkpoint checklist instead
of publishing owner decisions, delivery history, archive identifiers or local
evidence. For `deepx-play-new-chat`, retain public game routes and gameplay
checks but omit private repository and deployment identifiers. Neither copy
should include local checkout paths.

Keep the public versions of `deepx-workspace-new-chat` and
`life-strong-fitness-new-chat` free of local checkout paths, internal access
details, deployment identifiers and client file locations. Preserve the
generic case studies in `deepx-release-qa` and `open-game-assets` rather than
copying private project criteria back into the archive. Check upstream-only
changes (including the public website SEO gate) before replacing any skill.
Keep the original LICENSE files with `frontend-design` and `stop-slop`.
For `korat-tan-phai-new-chat`, keep the public checkout and smoke-test
instructions generic. Resolve private repository identifiers and worktree
names in the authorized project, not in this archive.

This repository is public, with publication of the reviewed skill update
confirmed by the user on 2026-10-13. Do not change visibility implicitly, and do
not treat that confirmation as permission to publish secrets or private customer
data. Before every push, scan for:

- API keys, access tokens, service-account JSON, private keys, or passwords.
- Client names, private URLs, emails, user identifiers, and personal data.
- Local absolute paths that are too sensitive or too brittle.
- Project-specific operational details that should stay local.

A quick first-pass scan:

```sh
rg -n -i "(api[_-]?key|secret|token|password|private[_-]?key|service_account|BEGIN .*PRIVATE KEY|sk-[A-Za-z0-9_-]+)" .
```

False positives are normal. Read the matches before deciding.

## Verification Before Push

For most changes, run the toolkit verifier:

```sh
python3 scripts/verify_skills.py --expected-count 187
```

It checks skill frontmatter, folder/name consistency, local Markdown links,
helper script syntax, accidental bundled/system paths, and high-confidence secret
patterns.

Use relative Markdown links for files shipped in the toolkit. For documents
owned by a separate project, identify the authorized checkout first and use
code-formatted paths relative to its root. Preserve section anchors. If a
required file is missing, ask for the correct checkout or document. The
archive verifier cannot establish the contents of an external checkout.

Python helpers intended for direct execution need a Python 3 shebang
(prefer `#!/usr/bin/env python3`) and executable Git mode (`100755`).
Helpers run only with `python3 path/to/tool.py`
use no shebang and mode `100644`. The verifier compiles both kinds without
running them and warns when the shebang and owner execute bit disagree.

For `cinematic-video-production`, keep the bundled film chapters, character
stills, sample clips, editable sources and manifests together. The owner
approved publication of this set, not unrelated footage or local research
logs. Run this check from the repository root with Python 3 and `ffprobe`
on PATH after copying the package:

```sh
python3 -B skills/cinematic-video-production/scripts/benchmark.py check --decode
```

This checks media hashes, chapter continuity and stream properties. It does
not establish artistic quality, approval of development images or rights to
reuse them in a different production.

Markdown link checks exclude root `exports/`, which contains local evidence and
recovery copies, but still cover maintained docs, both skill roots and nested
skill references. Secret and bundled-path scans still include exports. Verify
this boundary with `python3 -m unittest discover -s scripts/tests -v` after
changing the verifier; never publish local recovery copies.

For docs-only changes, also run:

```sh
git diff --check
find skills -name SKILL.md | sort | wc -l
```

If you add scripts, run their basic help or smoke-test path before committing.

For `deepx-portfolio-export` helper changes, run the CLI and synthetic packer tests:

```sh
python3 skills/deepx-portfolio-export/scripts/make_bundle.py --help
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/tests -v
```

The packer tests cover ZIP contents, overwrite protection, core identity/copy,
media paths/signatures/size and source notes. They do not validate every schema
constraint, render images or import/publish anything in Content Studio. Keep the
source helper's non-executable mode and invoke it through `python3`.

For `deepx-resource-export` helper changes, run:

```sh
python3 skills/deepx-resource-export/scripts/prepare_selection.py --help
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/tests -v
```

These synthetic tests cover preparation/check mode, hashes, duplicate IDs/files,
path/symlink boundaries, size/JSON/text limits and no-overwrite behavior. They do
not prove rights, semantic deduplication or compatibility with the current remote
library; use the authorized DeepX importer dry run for actual intake work.

For `ai-video-creator` helper changes, check its CLI and a disposable local
video fixture using Python 3 plus FFmpeg/FFprobe:

```sh
python3 skills/ai-video-creator/scripts/check_export.py --help
python3 skills/ai-video-creator/scripts/check_export.py /path/to/fixture.mp4 --require-audio --decode
```

Also exercise duration rejection, missing-audio rejection and `--same-video-as`
when those paths change. Keep generated fixtures outside the archive. Technical
export checks do not prove narration naturalness, caption fit or semantic sync.
Preserve the source helper's non-executable mode and invoke it through `python3`.

For the consolidated mockup HTML helper and its legacy wrapper:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/mockup-to-product/tests -v
python3 skills/mockup-to-product/scripts/extract_reference.py --help
```

See [reference consolidation](REFERENCE_PARITY_MIGRATION.md) before syncing an
older installation. Do not resurrect the retired reference-to-a-tee folders.
These tests verify helper behavior, not rendered UI quality.
The owner approved removal of the two archived reference folders and the live
reference folder after migration checks. The archive count at that checkpoint
was 148; use the current count above for today's verification.

For `responsive-design` collector changes, run its browser-backed fixture tests
with an existing compatible Playwright/browser runtime:

```sh
node --check skills/responsive-design/scripts/responsive-audit.mjs
node --test skills/responsive-design/scripts/responsive-audit.test.mjs
```

See its [verification reference](../skills/responsive-design/references/verification.md)
for runtime overrides and evidence limits. Helper tests do not certify UI quality.

The iOS inventory helper is invoked with `python3`, not executed directly.
Keep it non-executable and check its CLI with
`python3 skills/ios-app-development/scripts/check-environment.py --help`.

For `shared-component-architecture` example changes, follow its
[walkthrough](../skills/shared-component-architecture/references/example-walkthrough.md):
strictly compile the positive/negative type cases in an existing React test
workspace, then run `scripts/verify-example.cjs` against the compiled example.
Keep dependency installs and compiled output outside the skill archive. These
checks cover types/server markup, not browser layout, focus or accessibility.

For `ui-ux-expert` evaluation-pack changes, also run:

```sh
python3 skills/ui-ux-expert/evals/validate.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/ui-ux-expert/evals/tests -v
```

These validate the input pack and brief/rubric separation, not design quality.
The suite also tests stale/missing/wrong-state evidence rejection and solver
workspace packaging. Gallery/fixture browser commands and the distinction
between authored demonstrations and agent A/B runs are in the protocol below.
Use its [evaluation protocol](../skills/ui-ux-expert/references/evaluation-protocol.md)
for matched rendered runs and human review; never report those runs as completed
just because the Python checks pass.

## Commit Style

Use concise messages that describe the toolkit change:

```sh
git commit -m "Add custom Codex skills catalog"
git commit -m "Document skill installation workflow"
git commit -m "Update Notenwert maintainer skill"
```

Push only after the diff matches the intended scope and the user explicitly
requests or confirms pushing these changes to the target branch. Otherwise ask
and wait. Sync, edit, test, and commit requests do not authorize push or deploy;
prior completed tasks and repo policy are not substitutes for approval. Deploy
requires separate authorization, including auto-deploy triggered by a push or
workflow rerun. Follow the authorization rules in [../AGENTS.md](../AGENTS.md).
