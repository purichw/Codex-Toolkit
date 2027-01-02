---
name: deepx-automation-new-chat
description: "Open or resume a Codex session for the DeepX Automation Platform. Use for new-chat handoffs, phase status, or picking up approved work. Resolve the correct worktree, owner decisions, and Local Lab review evidence. The DeepX website and employee portal have their own skills."
---

# DeepX Automation New Chat

Resume work in the current chat. Use the [checkpoint checklist](references/project-checkpoint.md) to locate the authorized worktree, owner record, and Review ZIP. Reconcile the evidence with current files and the user's latest decisions.

## Pick up context

1. Prefer the user's selected worktree after verifying its origin against the authorized project records. Otherwise run `git worktree list` from the confirmed Automation checkout and locate the requested phase. The public marketing site belongs to a separate repository. If the checkout is missing, ask for its location.
2. Read applicable `AGENTS.md`, the worktree `README.md`, and the task-relevant phase guide or contract. Run `git status --short --branch`, `git rev-parse HEAD`, and `git remote get-url origin` in the selected worktree. Preserve staged and untracked files. A base SHA alone cannot identify a delivery that includes uncommitted files or a separate Review ZIP.
3. For acceptance or a phase handoff, inspect the local owner record and the relevant ZIP manifest, result CSVs, and run receipts. Verify the exact archive and source digest when restaging from an accepted package. Distinguish owner acceptance, Local Lab results, Product verification, Git state, and deployment. Verify remote state only when the request calls for it.
4. If the user only asks to pick up context, report the selected worktree, last evidenced checkpoint, outstanding decision, and the relevant evidence link in Thai. If the user also authorized a concrete task, continue within that scope using the current project guidance.

## Continue the approved phase

- Keep planning and execution in separate turns for phase transitions. An owner acceptance closes the specified scope. A planning request ends with the plan for review. Execute the named phase when the user authorizes it. Consult or message another chat only when the user expressly identifies the chat and authorizes the action.
- Use synthetic data in an isolated PostgreSQL Local Lab. Keep real client access, costs and operational limits pending until explicitly decided. Report Product as `NOT_RUN` when the evidence is Lab-only. ERP writes, deploys and Git publication each require current authorization.
- Reuse the accepted phase source and the existing test runner. Follow the requested test scope. For a Review ZIP, preserve the first and retry results where relevant, the evidence paths, and the manifest. For a replay, use a fresh extraction and the phase README commands unless a complete existing verified extraction serves the task.
- Resolve conflicts with older next-step notes against current owner decisions. Do not restart a discontinued track without authorization.
