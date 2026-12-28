# Source checks and asset record

## Follow the exact file

Identify the author, item URL, edition, specific download, included maps or motions, any third-party components and the terms that apply to each. Search results and screenshots are leads. Read the current item page, terms and included license where available. Report unavailable or conflicting evidence. For a repository, check whether its license covers the art, fonts, sample content and submodules. Verify the usable source format separately from permission to edit.

Check intended use against the actual delivery. A rendered background, a downloadable GLB, a GLB embedded in HTML, a public source repository and an asset pack expose different things. Treat bytes delivered to a browser as retrievable. A restriction on standalone resale does not by itself settle every in-game use. Check the exact terms before deciding. Compression, baking, renaming and embedding do not grant permissions. Do not publish source files by default.

- **CC0.** [Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/) permits copying, adaptation and distribution for commercial purposes without mandatory attribution under CC0. Keep provenance. Review trademarks, likenesses and other third-party rights separately.
- **CC BY.** Check the exact version. For [BY 4.0](https://creativecommons.org/licenses/by/4.0/), carry applicable supplied notices and author credits, link the work and license, indicate modifications and retain prior change information. Plan visible credits appropriate to the medium and check restrictions on downstream users. Draft the actual credit when recommending adoption.
- **Other Creative Commons terms.** [Check the applicable license](https://creativecommons.org/cc-licenses/). NC limits commercial use. ND restricts sharing adaptations. SA can require a compatible license for shared adapted material. Resolve how a derivative is distributed before committing. A whole project's status cannot be inferred just from one component.
- **Custom licenses or accounts.** Check paid tier, permitted seats, commercial use, modification, client handoff, attribution, export, raw redistribution and service terms at the relevant date. Hold only the affected use if uncertain. Give the precise question for the rights holder and an alternate source. Avoid promising legal clearance.

## Sources to check first

These examples were checked on 2026-12-28. Refresh the specific terms when making a new decision. Limit the search to candidates that address the diagnosed need.

| Source | Where it helps | Boundary to check |
| --- | --- | --- |
| [Poly Haven](https://polyhaven.com/license) | Scans, HDRIs and PBR inputs | CC0 covers assets. Site artwork such as sample renders and logos has separate terms. Use links for discovery. Avoid scraping. For integration with the [live API](https://github.com/Poly-Haven/Public-API/blob/master/ToS.md), check identification via a unique Referer or user agent and visible source credit. This service condition differs from self-hosting the downloaded asset. |
| [ambientCG](https://docs.ambientcg.com/license/) | Tileable materials and masks | The published CC0 grant also covers the material preview renders specified there. Check the actual files. |
| [Quaternius Nature](https://quaternius.com/packs/ultimatenature.html) | Stylized vegetation and reusable shapes | This pack lists CC0. Verify any different pack, tier and included files independently. |
| [Avianda Nature LITE](https://avianda.itch.io/low-poly-nature-lite) | Example of a free commercial pack with limits | Project use is allowed and standalone redistribution is restricted. Hold a proposed public folder of raw models. Assess an integrated game export separately. |

For rigs or clips, check the model, skeleton, motion and textures individually, including retargeting and embedding terms. A rigged label alone tells little about rest pose, bone mapping or contact quality. For AI or subscription tools, verify the source inputs, account tier, output terms and upload permissions before using the service. Keep community posts and promotional time estimates separate from primary evidence.

## Record just enough to reproduce the choice

Use the project's existing ledger when possible. For research, keep a concise candidate row in the answer. Leave unknown fields explicit. Record hashes only for bytes actually inspected. Avoid copying secrets, signed URLs or private paths into public credits.

| Stage | Record |
| --- | --- |
| Candidate | ID, intended use, exact item link, creator, version/tier, terms URL + date, dependencies, allowed outputs, conditions, unresolved questions and alternative |
| Authorized intake | Local original and SHA-256, license evidence, any components with separate terms, editable source and scale, credit text and placement |
| Adaptation | Portion reused, changes, recipe and tool versions, units, axes, pivot, masks and map conventions, output files + digests, costs and rollback |
| Release review | Actual packaged files and dependencies, public repository contents, credits in the shipped experience, outstanding restrictions and evidence of checks |

A candidate can be suitable for a controlled test while distribution remains unresolved. Use that distinction only when the test itself is allowed. Block unauthorized parts without stopping independent work.

Example credit pattern for BY 4.0, completed with the item's real details before use

> [Work title linked to source] by [creator], [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include [specific edits]. Retain supplied notices and previous changes here.
