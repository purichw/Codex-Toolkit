---
name: elsewego-new-chat
description: "Resume ThirdShore (ฝั่งที่สาม), ThirdShore-Refinement and DeepXWorks ELSEWEGO from local evidence. Identify R1/R2 Repair review builds, distinguish the main P-series project and archived V2 plans, and route Sailom, Lucerne or collection work. ใช้รับช่วง ตรวจรุ่นและข้อค้าง ยกเว้นคำถาม Three.js ทั่วไป"
---

# ELSEWEGO

Start from the latest user request. Identify the intended surface and the requested action before inspecting files. Answer in the user's language. For a new handoff, report what is verified, what is still open, and the next in-scope action. Continue authorised work. A status question by itself needs only a read-only answer.

## Choose one surface

Run `python3 -B <skill-dir>/scripts/check_context.py <scope>` when the local mapping matters. Choose one scope from this table. The [helper](scripts/check_context.py) reads local files only. Projects default to `~/Projects`; use `--projects PATH` for a relocated root. For `plan`, pass `--plans PATH` to the Third-Shore-Planning folder unless the skill is inside an extracted `Skill-backup` with its adjacent plan. Never guess by reading other chats. If a file moved, inspect the indicated local directory or a current owner-provided location. Do not create a replacement to make the check pass.

| Scope | Request | First files to inspect |
|---|---|---|
| `refinement` | ThirdShore-Refinement, R-series work, R2 Repair, west-recess, ซุ้มตะวันตก, or an R3 continuation | `ThirdShore-Refinement/AGENTS.md`, `HANDOFF.md`, `README.md`, then the requested step’s plan and results |
| `thirdshore` | ThirdShore main project, ฝั่งที่สาม, P-series status, main-site review or release | `ThirdShore/AGENTS.md`, `HANDOFF.md`, `planning/review-builds.json`, then the latest phase ledger and report |
| `plan` | Original Third Shore blueprint, V2 reasoning, source import or historical scope | The planning `AGENTS.md`, V2 index, addendum and just the relevant engineering note |
| `collection` | ELSEWEGO landing, cards, navigation, paths or delivery | `ELSEWEGO/public/index.html`, `public/assets/`, `vercel.json` |
| `sailom` | `/sailom/` | `SailomIsland/AGENTS.md`, `build.mjs`, relevant source → `Sailom.html` |
| `bridge` | `/lucerne/`, Chapel Bridge or Kapellbrücke 360° | `LucerneArtToy/Luzern/Reuss/README.md`, `make.mjs`, source modules → `bridge.html` |
| `city` | `/lucerne/city/`, illustrated city | `LucerneArtToy/Luzern/README.md`, `build.mjs`, `source/` → `index.html` |

For an ambiguous Lucerne request, distinguish the bridge, illustrated city, and separate `atelier.html` study before edits. The similarly named `Kapellbruecke` directory and the top-level Lucerne build once produced different bytes. A request for a bridge card on the landing belongs to `collection`. Do not assume that a reference to Sailom means editing it.

## ThirdShore-Refinement handoff

Use `python3 -B <skill-dir>/scripts/check_context.py refinement`. Keep this local project separate from ThirdShore and ThirdShore-Blender-POC. A reference to Blender or P4.9.3 can identify an input. Read the intended workspace before choosing an edit target.

- The reader verifies the registered R2 Repair checkpoint and selected files only. Check `unregistered_plans` and the latest owner request before calling it current. On divergence or missing evidence name the affected file and preserve it. Look at the local handoff for the appropriate depth of verification.
- Use the entire family and build name. R2-fix/build-03 is the local west-recess candidate, R2.7/build-04 its control, R1.8/fix-build-07 the earlier integration check. Start with `index.html#stack` or `#reach`. Keep the chosen mesh, lighting, placements and entry together when branching. The root README and AGENTS have separate original R1.1 copies. `tools/verify_handoff.py --full` checks the historic registers against those copies and checks the live documents separately.
- The local repair preserves 32/55. Check evidence for owner feedback, external delivery, phones, GPU time, matched Blender views and world coverage separately. Distinguish the single blind reviewer’s 17 pairs from 76 matched frames. Keep slope, west-high and the original turn as regressions. Select fresh unseen angles for the next visual experiment.
- R2 Repair stops at the cove. On a commissioned R step, write a scoped Thai plan before implementation. Read the R1.8 review roadmap and R2 repair findings for R3’s existing rock anchors. Never infer authorisation for a new step, the P-series project or deployment from this checkpoint.

## ThirdShore handoff

Use `thirdshore` for the independent project under `~/Projects/ThirdShore`. Read the latest owner request, project AGENTS.md and HANDOFF.md first. The imported planning flag and `plan` scope are historical. Check Git status before changes. Share the approach in Thai and write a scoped Thai plan in planning/ before substantive work.

1. Match the highest numeric sequence in the latest planning/P*-handoffs.csv to `current.latest`, `revision`, `report` and `open_issues`. Read its plan and report. Distinguish the navigation link `next_card` from `gate` and `nextWithinScope`. At work.P4.8 (32/55), TECHNICAL_EXIT / STOP leaves P5.1 for a separate commission. If a newer ledger exists or the helper trails it, name the gap and follow the latest written evidence and owner request.
2. Join each phase's A/B/C observations by workId, revision and localRow. Follow evidencePath and existingRunRef to the report section and named runs. Compare `p4.observations` and `open_rows` with the phase index. Keep P4.7/B partial while T37 mute remains untested. Check pilot, hardware T28/T33, visual comparisons and owner decisions separately. D/M are reference buffers. Preserve reverse flight and turning to face home as distinct checks. Read planning/Future-Game-Compatibility.th.md when world data changes. T30/T49 belong to P7.3.
3. At P4.8, `current.builds` separates baseline (P3.10), first (P4.7 bytes on entry), previous (original P4.8 handoff and films) and current (roll lighting recheck). Use planning/review-builds.json for full site, cell manifest and cell HTML hashes. Directory prefixes can identify a control. See qa/Flight.md for replay and deployment checks. A source snapshot comparison belongs to its capture time.
4. For historical P2 use `p2.latest`, `p2.report`, `p2.open_rows`, parent and owner records. Join observations to runs by workId, manifest prefix and existingRunRef. Preserve the nine parent criteria, PARTIAL rows and four owner axes. At P2.8 only the owner can select the weakest view and acceptable extent. A suggested southeast view remains a proposal. In `p2.archives` use `entry` for the gold opening and `circuit` for clear circuits. Keep `fan_trial` separate. Allow unprompted first flight. Pin replay by full manifest SHA. Preview builds from current source.
5. For P1 use `p1.latest`, `p1.report`, `p1.observations`, `p1.evidence_subrows` and `p1.exceptions` with planning/P1-evidence.csv. P1 cell prefixes identify HTML. One T ID can have several conditions. For P0 use `p0_steps`, `p0_owner_axes`, top-level `evidence_subrows`, `reader` and `pinned_site`. T27 is separate from P2 owner review. Consult qa/Creative.md for P0.6.

## Work from evidence

- Read `current.comparison` and the individual phase results. The top-level comparison covers P0.6. MATCH covers the local records and files inspected. At P4.8 the reader checks the handoff chain, archived cells, the two P4.8 site files, current dist/site and the 24-row phase index. A Git checkout can lack private QA evidence. Report that gap separately from the state of the live site, replay, device tests and owner acceptance.
- Exit 0 means the selected checks matched. Exit 1 means DIVERGED and takes precedence over missing evidence. Exit 2 means INCOMPLETE or unreadable. Identify the affected phase and file, retain the available context and never rebuild missing evidence in place.
- For a route the helper compares the current source export and the local published copy by SHA-256. A match does not prove the source still builds those bytes or that they are live. When they differ, inspect producer, revision, uncommitted changes and authorised destination before changing either. Preserve both copies.
- For `plan` the helper checks five archived files against the accompanying local manifest and reports snapshot states. Use later authorised working sources and run logs if they exist. The archived counts do not track development. Follow the latest owner decision over historical recommendations. Do not re-ask settled creative questions.
- The Third Shore starts as a private, freely explorable 3D web world with one continuous coast. Keep the CPU world, camera, render adapter and later game client separate. The current reference direction is original cinematic fantasy. Use Sailom for matched comparisons, including the weakest reverse angle. Three.js is a starting proposal. Check review evidence before treating any renderer, tool or performance target as proven.
- A planning request covers planning. Apply the actual authorised stage and path. No implicit permission for a new chat, paid service, DeepSeek, publishing, or edits to sibling projects.
- For an authorised release, use planning/P4.8-release.th.md and qa/Flight.md. Verify the Git author, signed-in GitHub user, repository, Vercel user, team and linked project separately. A push to ThirdShore main triggers production. Match the commit, cloud build log, alias and live response. Compare the local hash separately and investigate any differing bytes. Keep private review links, captures and the installed skill out of the release. Use the user's regular session if Chrome is needed.
