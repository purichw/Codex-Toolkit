---
name: deepx-workspace-new-chat
description: "Pick up context for the private DeepXWorks employee portal, its employee sign-in, and the Quotation Generator. Use when starting or resuming DeepX Workspace work in the current chat."
---

# DeepX Workspace New Chat

Use this skill for the employee portal, its authentication and private routes, and the Quotation Generator. Use $deepx-new-chat for the broader DeepXWorks site, Product Studio, Explore Ideas, and the CMS.

## Pick up context

1. Use the authorized DeepX checkout for the task. Verify the working tree, branch and remote against the project documentation. Preserve existing edits.
2. Read the checkout's `AGENTS.md` and the relevant parts of `README.md`, `docs/PROJECT_MAP.md`, `docs/CMS.md`, and `docs/RELEASE.md`. Use the project's private source map for Workspace behavior. If owner files are missing or the checkout is behind, compare the selected revision with `origin/main` using `git ls-tree` or `git show`. When current remote status matters, verify the remote ref separately. Preserve the selected checkout when doing a context pickup.
3. Resolve the current scope from the user's request and the implementation. Report the checkout, relevant owner files, and any concrete gap if the user asks only to pick up context. Continue with the requested work if the user supplied a task. Keep the work in the current chat.

## Product and access boundaries

- Verify employee access on the server independently of CMS Admin authorization. Use the private project documentation for identity configuration and session handling. Keep credentials, session tokens, and customer data out of onboarding, fixtures, and logs.
- Preserve sign-in return behavior, validate draft parameters and check all editor entry points. Keep private content out of caches, crawlers and public sitemaps.
- Show enabled systems and real browser-local activity in the portal. Keep placeholder systems hidden and use synthetic drafts in local tests. Preserve the DeepXWorks lockup, Thai and English behavior, and responsive layouts. Use `ui-ux-expert` and `snapshot` for UI work and use the user's regular Chrome profile when browser checks are needed.
- The Quotation Generator draft store belongs to the browser profile and origin. Keep new drafts separate, preserve saved-draft compatibility, and coordinate changes to keys, schema, and resume links across the editor and portal. For save changes, check reopen after reload and the unsaved-exit flow. For PDF changes, inspect an actual A4 portrait export with multiple pages, repeated table headings, continuing sections, and the signature block flowing together when space runs out.

## Verification and release

Run the checks that cover the change. For auth or routing, exercise anonymous editor denial, employee access, CMS-only denial, and private response headers using local fixtures. Check both editor URLs if the gate changes. For a production question, verify the canonical deployment and the affected routes separately from Git. Use the repo release runbook and current authorization for commit, push, deployment, account changes, or production data writes.

A copy-ready starter prompt can be as short as `ใช้ $deepx-workspace-new-chat เพื่ออ่านบริบท DeepX Workspace แล้วทำงานต่อเรื่อง [งานที่ต้องการ] ในแชตนี้`.
