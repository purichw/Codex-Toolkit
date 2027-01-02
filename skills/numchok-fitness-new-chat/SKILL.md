---
name: numchok-fitness-new-chat
description: Onboard or refresh context for the Numchok Fitness storefront, Neon-backed CMS, and release workflow. Use for a new chat or handoff involving Numchok Fitness, numchokfitness.com, or numchokfitness.vercel.app.
---

# Numchok Fitness New Chat

## Start here

- Use the selected Numchok Fitness worktree or current checkout. Run `git rev-parse --show-toplevel` and verify the repository against the identity under Release. Resolve project paths from that root. Ask for the correct checkout or required document if missing.
- Run `git status --short --branch`, read project instructions if present, and preserve existing changes.
- Read the project's `README.md` for the route map, module owners and dated verification checkpoint. Inspect the active branch and relevant source before relying on the checkpoint.
- Keep onboarding in the current chat. Continue the requested work if one is included. For onboarding alone, summarize the verified project state and any open work.

## Preserve these contracts

- The storefront and Admin share `/api/cms` backed by PostgreSQL on Neon. Follow the public projection in `server/cms-public.js` and use CMS values for editable copy and media. Keep unsupported sections hidden and preserve the saved data.
- Keep draft, preview and published state separate. The same-origin preview in `admin/site-preview.js` and `app.js` applies drafts in memory. Direct product links resolve published products by ID or slug. Admin login checks the username case-sensitively on the server and sets a signed session.
- Keep the storefront hidden until CMS data, route styles and Thai and Latin Prompt fonts are ready. Preserve the delayed skeleton, retry state, public hash links and preview handshake when changing startup.
- Reuse Prompt, the red and charcoal palette, shared navigation and dialog components. Use `ui-ux-expert` and `snapshot` for visible changes and `mockup-to-product` when implementing supplied designs. For the delivery popup, verify a short desktop viewport and mobile in both orientations.

## Run and verify

- Use Node.js 22 or later, `npm ci` and `npm run dev` for the local app at `http://127.0.0.1:49362/`. See the README for environment names and seeding a new development database. `npm run build` generates `dist/`.
- Use read-only production checks or local fixtures for tests. `review/` contains optional, machine-local evidence and scripts. For a Portfolio handoff, use `deepx-portfolio-export` and consult the README for the current package and evidence.

## Release

- Use `numchokfitness.com` and `www.numchokfitness.com` as the main site addresses and `numchokfitness.vercel.app` as the Vercel alias. The GitHub source is `purichw/Numchok-Fitness` on `main`.
- For an authorized release, use `release-gate`, the Vercel deploy skill and the production runbook `docs/release.md`. Confirm the current Git integration and Production environment. A Ready build can still serve a CMS error if runtime settings are missing. Check the exact build and exercise `/api/cms` and the changed route after promotion.
- Keep credentials and domain transfer codes out of the repository, skill and handoff. Treat custom-domain changes and production data writes as separate actions.
