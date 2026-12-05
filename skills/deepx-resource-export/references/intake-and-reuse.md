# Import and reuse through the DeepXWorks library

## Import a reviewed packet

Use the authorized DeepXWorks website checkout. Read its `docs/CMS.md` section for คลังทรัพยากร and inspect the current `scripts/import-resource-library.ts` and `src/cms/resource-library-model.ts`. These own the supported import format. Confirm the target environment and the requested scope before applying the selection.

1. Check the supplied manifest, file contents, rights and handoff, then the source project's latest import receipt. Look for the source path, revision and actual product use for each resource. Check the current destination before writing, even if an older packet says duplicate checks are pending. Use an authorized library inventory or the normal authenticated browser session at [DeepXWorks Resource Library](https://deepxworks.com/admin/resources). Look for the resource family, similar use cases, existing IDs, versions and hashes. Skip unchanged completed imports; use the same canonical resource when suitable. When a newer distinct file or metadata is intentionally added, use a reviewed new version ID in the same family and note the preferred version in the handoff.
2. From the DeepXWorks repo, run the official importer with the manifest path. This checks the exact file bytes and schema locally.

   ```sh
   node --experimental-strip-types scripts/import-resource-library.ts --manifest "/path/to/packet/selection.json"
   ```

3. When the current request authorizes the private-library import and the selection matches that scope, use the same command with `--apply` and the verified environment's existing server-side `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`. Keep credentials in the destination's secret environment. A request to export is complete with the local packet.
4. Check the importer result and verify the visible records with the expected project, type, category, collection, title and version. Open a representative preview or download the exact original when the type calls for it. Record the resulting IDs and the verification actually done.

The importer processes records in order and can stop after earlier files have already been imported. An exact record can be imported again as a no-op. After an ambiguous failure, inspect the destination and the exact selection before retrying. Keep the reviewed IDs and hashes if recovering the same partial import. A differing existing record needs a deliberate version decision. Treat authoring, import and deployment as distinct actions with their existing authorization boundaries.

## Record completed imports

After verifying the destination, record the receipt in the source project's
maintained documentation, within the authorized scope. Reuse an existing import
ledger or create a focused one and link it from the project map/handoff.

- Record the import date/timezone, target library, approved project alias,
  canonical IDs, versions, category/collection, file names, sizes and SHA-256,
  source revision, verification level and duplicate decision.
- State which checks actually ran and link or locate the importer/readback
  evidence. Distinguish imported-and-verified, partial, failed and export-only
  states per item. Do not claim a dry run proves remote import or increase a
  resource's functional verification level merely because import succeeded.
- Preserve reviewed files, manifest and ZIP bytes. Add a separate dated receipt
  that supersedes the original handoff's pending status. Keep essential IDs and
  hashes in maintained docs so untracked local exports are not the only record.
- When authorized to maintain skills, update the source project's onboarding
  skill with the ledger pointer and completed state. Keep per-project inventory
  out of generic skills. A local skill edit is not published by a repo push.
- Next time, consult the receipt before selecting resources and verify the
  current destination before writing. Missing local artifacts or unavailable
  remote access do not justify creating another copy of a completed import.

## Adapt a resource in another project

1. Start from the exact resource ID and version, usage notes, evidence and reuse terms. Check the current project's conventions and scope before copying or adapting it.
2. Use the smallest piece that solves the target problem. Map its dependencies and states onto the target. Use the target's design system, auth and storage contracts. For code, inspect the source and run applicable checks in an isolated environment. For design, verify the states and screen constraints that matter to the target. For AI, rerun the evaluation on representative approved or synthetic inputs before relying on the result.
3. Record the origin/version and what changed. If the adaptation provides broadly useful evidence, propose feedback or a new reviewed version for the canonical resource.
