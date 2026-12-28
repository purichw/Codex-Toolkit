---
name: life-strong-fitness-new-chat
description: Resume or hand off LIFE STRONG Fitness Admin, the LIFE STRONG storefront, or the original KK Fitness storefront. Use when starting a project chat, checking its state, or asking for a new-chat prompt.
---

# Life Strong Fitness New Chat

Identify the authorized checkout and target: LIFE STRONG Admin, the main storefront or the original KK Fitness storefront. Compare with the verified release revision before production work. Preserve unrelated changes. Use project documentation for repository and deployment targets.

## Start from the current checkout

1. Read the checkout’s `AGENTS.md` and applicable user instructions. Check `git status --short --branch` before editing.
2. For Admin, read `.agents/skills/life-strong-admin/SKILL.md`, `admin/README.md` and the relevant part of `admin/IMPLEMENTATION.md`. For Visitor, read `.agents/skills/kk-fitness-storefront/SKILL.md` and the relevant `README.md` section. Verify the current CMS configuration and checkout behavior from the corresponding route.
3. Continue the requested work in this chat. For onboarding alone, report the verified checkout, branch, affected application and relevant limits. For a prompt request, provide a copy-ready invocation with the checkout and requested change. Cross-chat work requires explicit authorization for the identified chat.

## Verification

- Use the approved mockup at each supplied orientation and apply `snapshot` to the actual route and data state. Scope LIFE STRONG visual changes to its variants. Verify the `/kk-fitness` consumer when changing shared components or routes.
- For Admin alignment and overlays, use the field, table and popup owners listed in the project skill. Verify actual mobile scrolling and initial/return focus with local fixtures. Use the shared Pop-up Kit when bringing Visitor and Admin dialogs into alignment.
- For anchor work, read In-page navigation in the checkout's `README.md`. Verify smooth scrolling within the page, clearance below the sticky navbar and immediate landing with reduced motion enabled.
- Use the project build for production JavaScript checks. Keep obfuscation in the first-party production build and verify the purchase flow against that artifact when the build or shared purchase code changes.
- For dependency work, read the Dependency maintenance section in the checkout's `README.md` for the rationale and retirement checks for the `minimatch` and SVGO overrides. Verify the resolved tree, build and audit from the checkout being changed.
- For an authorized release, use `release-gate` and the project runbook. Confirm the owner, Git revision, readiness and alias separately for each affected target. Use test orders only during review.

## Client review follow-ups

- Consult the authorized client review instructions in the current project. Match the PPTX and PDF to the requested revision and audience. Keep customer files and local paths private.
- Confirm the selected file and destination before a cross-chat handoff. Attach the requested file and brief to the exact chat authorized by the user, then check the sent message for both.

`$life-strong-fitness-new-chat อ่านบริบทล่าสุด แล้วตรวจหน้าตะกร้า LIFE STRONG โดยเก็บเวอร์ชัน KK Fitness เดิมไว้ใต้ /kk-fitness`
