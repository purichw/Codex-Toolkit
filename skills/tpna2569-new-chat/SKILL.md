---
name: tpna2569-new-chat
description: Work on the TPNA 2569 conference portal, its participant activities, Admin, prize wheels, stage draw, UAT, release evidence, and project documents.
---

# TPNA2569 New Chat

For stage presentation, Admin table layout or report timestamps, read `docs/qa/TPNA2569-CHG-025.md`. Use the shared components and acceptance cases in the task routing guide. Keep stage styling separate from draw eligibility, receipts and historic results.

For account entry, staff activity records and likes, read `docs/qa/TPNA2569-CHG-024.md` and the latest handoff. CHG-024 revises the earlier rules for temporary numbers, self-likes and exports. Keep local evidence separate from hosted verification.

For a DeepX export or intake, follow [DeepX handoffs](references/task-routing.md#deepx-handoffs) and check the register in `docs/HANDOFF.md`.

1. Verify the checkout's Git remote identifies the standalone TPNA2569 repository and that `apps/tpna2569/package.json` exists. The owner's checkout is `/Users/point/Website Projects/TPNA2569`.
2. Run `git status --short --branch`. Read the root `AGENTS.md`, the current entry in `docs/HANDOFF.md`, and the relevant section of `docs/TPNA2569.md`. Run app commands from `apps/tpna2569/` with Node.js 24.
3. Follow the [task routing guide](references/task-routing.md) for the affected flow. Reconcile the latest explicit owner decision with the server, participant view, Admin, and an observable acceptance case.

Use the project's linked BRD/FRD, Test Cases workbook and QA evidence document. Record a shared change ID, unique case IDs, environment, app revision, results and evidence. Distinguish a historical failure, a later passing run, and a case awaiting verification. Attach to the owner's existing regular Chrome window and profile for browser checks. Record which browsers and viewports were exercised.

For a documentation update, use the latest timestamped observation for each claim. Link the case to its execution and evidence, then read back the links, case IDs and calculated results. Keep the installed and repository copies of this skill in sync. See [proof of a hosted result](references/task-routing.md#proof-of-a-hosted-result) for checks before signing off.

For a release, follow `docs/TPNA2569-UAT.md` and the current entry in `docs/HANDOFF.md`. Verify the intended Git revision, GitHub check, Vercel project and deployment ID, then read revision headers on the actual participant, Admin, stage and API routes on both canonical domains. Compare operational state separately from the app and its rules. A later documentation commit may have the same app tree. Cite the actual served SHA. Verify prize ordinals with real saved receipts in isolated UAT data. Demo covers presentation.
