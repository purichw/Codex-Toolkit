# DeepX Automation checkpoint checklist

Use the current authorized project records. This public checklist does not
include internal delivery history or establish that a phase was accepted.

1. Identify the requested phase and its worktree. Compare origin, branch,
   HEAD and uncommitted changes with the phase README and contract. Do not
   assume the latest folder or branch contains the accepted baseline.
2. Locate the owner's decision and the corresponding Review ZIP. Compare
   the archive digest with the independent delivery record, then check
   `MANIFEST.sha256` and the source digest before using an extraction.
3. Match the result CSVs and run index to the evidence for each scenario.
   Keep failures, retries and missing coverage distinct. Do not treat a
   replay or a synthetic Lab result as Product verification.
4. For a handoff, record the verified baseline, scope accepted, unresolved
   decisions, next authorized step and evidence locations privately. Report
   missing evidence instead of guessing the current phase.
5. Before reusing a local replay, verify its extraction and linked dependencies.
   A missing scratch folder does not invalidate the retained archive.
