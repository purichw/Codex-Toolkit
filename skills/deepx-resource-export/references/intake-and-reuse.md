# Import and reuse through the DeepXWorks library

## Import a reviewed packet

Use the authorized DeepXWorks website checkout. Read its `docs/CMS.md` section for คลังทรัพยากร and inspect `scripts/import-resource-library.ts` and `src/cms/resource-library-model.ts` for the current format. Before writing, verify the active account authorized by the owner and the destination Supabase project separately. If credentials come from Vercel, verify the Vercel account, team and project separately as well. If the authorized session is unavailable, ask the user to sign in to the owning account.

1. Check the supplied manifest, file contents, rights, provenance and the source project's latest import receipt. Read the current library through authorized inventory access or the normal authenticated session at [DeepXWorks Resource Library](https://deepxworks.com/admin/resources). Compare IDs, versions, SHA-256 and use cases. Open promising matches and compare the behavior and adoption needs before deciding whether they can substitute. Reuse equivalent records and skip unchanged completed imports. For a deliberately different revision, use a reviewed version ID in the existing family and record the preferred version.
2. Use the approved manifest when every item is missing. If some are already covered, prepare a separate manifest for the missing approved entries with the same IDs, hashes and relative file paths. Preserve the reviewed packet. Run the official importer as a dry run from the DeepXWorks repo to verify the selected files and schema.

   ```sh
   node --experimental-strip-types scripts/import-resource-library.ts --manifest "/path/to/packet/selection.json"
   ```

3. Run the same command with `--apply` only for the authorized selection, with the verified environment's existing server-side `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY`. Keep credentials in the destination's secret environment.
4. Search for the project in the live library and verify the expected title, version, type, category and collection. For Chrome verification, attach to the user's regular window and profile. Open each preview the user asked to verify and wait for the file content to render. For formats without a preview, open or download the exact original. Compare the SHA-256 of files read back from private storage with the manifest and record the browser and read-back results.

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
