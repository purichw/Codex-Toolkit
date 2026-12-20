---
name: elsewego-new-chat
description: "Resume ThirdShore (The Third Shore, ฝั่งที่สาม) and DeepXWorks ELSEWEGO from local handoffs. Check P2 geography, review builds and owner decisions separately from P1 flight and P0 history. Route Sailom, Lucerne bridge or city, collection and V2 plan requests. ใช้รับช่วงงานและตรวจสถานะโครงการ ยกเว้นคำถาม Three.js ทั่วไป"
---

# ELSEWEGO

Start from the latest user request. Identify the intended surface and the requested action before inspecting files. Answer in the user's language. For a new handoff, report what is verified, what is still open, and the next in-scope action. Continue authorised work. A status question by itself needs only a read-only answer.

## Choose one surface

Run `python3 -B <skill-dir>/scripts/check_context.py <scope>` when the local mapping matters. Choose one scope from this table. The [helper](scripts/check_context.py) reads local files only. Projects default to `~/Projects`; use `--projects PATH` for a relocated root. For `plan`, pass `--plans PATH` to the Third-Shore-Planning folder unless the skill is inside an extracted `Skill-backup` with its adjacent plan. Never guess by reading other chats. If a file moved, inspect the indicated local directory or a current owner-provided location. Do not create a replacement to make the check pass.

| Scope | Request | First files to inspect |
|---|---|---|
| `thirdshore` | ThirdShore, The Third Shore, ฝั่งที่สาม, P2.8, owner review or earlier work | `ThirdShore/AGENTS.md`, `HANDOFF.md`, `planning/P2-handoffs.csv`, then the matching report |
| `plan` | Original Third Shore blueprint, V2 reasoning, source import or historical scope | The planning `AGENTS.md`, V2 index, addendum and just the relevant engineering note |
| `collection` | ELSEWEGO landing, cards, navigation, paths or delivery | `ELSEWEGO/public/index.html`, `public/assets/`, `vercel.json` |
| `sailom` | `/sailom/` | `SailomIsland/AGENTS.md`, `build.mjs`, relevant source → `Sailom.html` |
| `bridge` | `/lucerne/`, Chapel Bridge or Kapellbrücke 360° | `LucerneArtToy/Luzern/Reuss/README.md`, `make.mjs`, source modules → `bridge.html` |
| `city` | `/lucerne/city/`, illustrated city | `LucerneArtToy/Luzern/README.md`, `build.mjs`, `source/` → `index.html` |

For an ambiguous Lucerne request, distinguish the bridge, illustrated city, and separate `atelier.html` study before edits. The similarly named `Kapellbruecke` directory and the top-level Lucerne build once produced different bytes. A request for a bridge card on the landing belongs to `collection`. Do not assume that a reference to Sailom means editing it.

## ThirdShore handoff

For ThirdShore, The Third Shore or ฝั่งที่สาม, use `thirdshore`. The helper reads `~/Projects/ThirdShore` by default. Read the latest owner instruction, project AGENTS.md and HANDOFF.md. Prefer the current handoff to the imported planning-only flag. Use `plan` for the historical brief. Keep this independent project separate from the collection.

1. Start with `p2.latest`, `p2.report`, `p2.gate`, `p2.nextWithinScope`, `p2.open_rows` and the owner and parent records in the output. At work.P2.8 the owner chooses the weakest view and extent. The proposed southeast view is one developer suggestion. A saved pose or a successful check does not approve a phase. Respect STOP until a new request covers the next work. Write a Thai plan in planning/ before substantive changes.
2. Use `p2.archives.entry` for the gold opening and `p2.archives.circuit` for the clear circuits. Keep `fan_trial` (study C) separate from both. Read the project handoff for commands. A first visit should allow unprompted flight. The review board needs private files. A pinned replay uses the full manifest SHA. A source preview rebuilds current files. Neither verifies a public deployment.
3. For P2 evidence follow workId and workRevision through planning/P2-observations.csv and the step's runs. P2 uses a manifest prefix. In P1 cell records the prefix identifies the HTML. Multiple observations may reference one run. PARTIAL is a real gap. Use the current parent table for the nine checks and qa/Flight.md for replay. Treat device, human pilot and simulated input results separately. Read choices only for relevant owner feedback and never infer an unanswered verdict.
4. For P1 use `p1.latest`, `p1.report`, `p1.observations`, `p1.evidence_subrows` and `p1.exceptions` with planning/P1-evidence.csv. One T ID can have several conditions. For P0 use `p0_steps`, `p0_owner_axes`, the top-level `evidence_subrows`, `reader` and `pinned_site`. T27 is separate from P2 owner review. Consult qa/Creative.md for P0.6.

## Work from evidence

- For `thirdshore` read `p2.comparison`, `p1.comparison` and the top-level `comparison` (P0.6) independently. A P2 MATCH covers ledger consistency, presence of referenced evidence and the archived HTML and three payload digests for each listed manifest. It does not replay tests or verify every media byte. Exit 0 means checks completed, 1 indicates DIVERGED, 2 means INCOMPLETE or unreadable. Report the affected scope and keep the available written evidence. A discrepancy takes precedence over missing data. Never rebuild missing evidence in its place.
- For a route the helper compares the current source export and the local published copy by SHA-256. A match does not prove the source still builds those bytes or that they are live. When they differ, inspect producer, revision, uncommitted changes and authorised destination before changing either. Preserve both copies.
- For `plan` the helper checks five archived files against the accompanying local manifest and reports snapshot states. Use later authorised working sources and run logs if they exist. The archived counts do not track development. Follow the latest owner decision over historical recommendations. Do not re-ask settled creative questions.
- The Third Shore starts as a private, freely explorable 3D web world with one continuous coast. Keep the CPU world, camera, render adapter and later game client separate. The current reference direction is original cinematic fantasy. Use Sailom for matched comparisons, including the weakest reverse angle. Three.js is a starting proposal. Check review evidence before treating any renderer, tool or performance target as proven.
- A planning request covers planning. Apply the actual authorised stage and path. No implicit permission for a new chat, paid service, DeepSeek, publishing, or edits to sibling projects.
- For an authorised change, read applicable instructions, check the relevant Git status before and after where applicable, and verify the smallest affected output. Use the user's regular Chrome session if Chrome is needed. Distinguish device evidence, browser simulation and visual judgment. For release work separately verify the authorised GitHub identity, author, DeepXWorks target, Vercel owner, exact deployment and alias. A historical remote is only a clue.
