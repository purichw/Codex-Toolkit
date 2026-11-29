---
name: tpna2569-new-chat
description: Start a new chat or handoff for the standalone TPNA 2569 conference portal in purichw/TPNA2569. Use for participant activities, Admin, prize wheels, the closing stage, UAT, and project documentation.
---

# TPNA2569 New Chat

1. Use the selected checkout if its Git remote identifies `purichw/TPNA2569`.
   Otherwise start at `/Users/point/Website Projects/TPNA2569` and verify
   the remote and the presence of `apps/tpna2569/package.json`.
2. Run `git status --short --branch` before editing. Read the root
   `AGENTS.md`, `docs/HANDOFF.md` and the relevant section of
   `docs/TPNA2569.md`. Run app commands from `apps/tpna2569/` with Node.js 24.
3. Use the [task routing guide](references/task-routing.md) for targeted
   checks and evidence. Use the current source and the latest explicit owner
   decision for the task. Verify deployed revisions independently of local Git.

Use the linked BRD/FRD and Test Cases for requirements work. Carry the same
change ID across both documents and trace the acceptance criteria to test
steps. Put visual evidence beside its test case and record the environment,
revision, role, browser, viewport and unverified portions of the case.

For an authorized release, verify GitHub, the Vercel project, the app root and
the intended SHA. The new repo's `main` runs CI on push. UAT publishing uses
the manual workflow in `docs/TPNA2569-UAT.md`. Confirm canonical UAT on the
intended build before an authorized Prod promotion.
