# Source, provenance, and rights status

This ledger records what can be established from the supplied local Blueprint package and the owner's statement below. It is not an independent legal opinion or title audit.

## What is known

- The supplied package identifies itself as Eonvyrt Blueprint 0.2.0 and says it is a full replacement of v0.1.1. `CHANGELOG.md` says v0.2.0 used the contents of a v0.1.1 ZIP as its baseline, retained some research/specification/templates, and added or revised other content.
- The supplied `research/sources.csv` contains 83 cited records. Its existing review-status field marks S01–S54 as inherited from v0.1.1 and not individually rechecked for v0.2.0; S55–S83 are described as public search-result or indexed-excerpt reviews, not independently reproduced. This history is recorded from the supplied package and has not been independently verified here.
- No file-level source commit, complete authorship record, contributor list, or original v0.1.1 archive is included in this repository. Exact authorship and file lineage remain `unknown` where they are not documented. The owner statement below supplies the basis for licensing the Blueprint contents. `research/provenance.csv` inventories every repository file and records known origins, explicit source IDs, and license/notice status.
- The research documents contain citations and short analytical summaries. A citation, URL, title, or checksum does not establish permission to reproduce source material or prove authorship/title.

## License and notice status

On 2026-11-29, the owner confirmed they have rights to license these Blueprint contents under Apache-2.0 and said the plan was produced by agents. On that basis, this standalone Blueprint repository is licensed under Apache-2.0; the canonical full text is in the root [`LICENSE`](LICENSE). This records the owner's statement as the basis for applying the license, not an independent title audit. No copyright-holder name has been invented.

The license applies only to the Blueprint repository. The separate formal Eonvyrt implementation remains private and is not included. Linked or quoted external sources remain subject to their own terms; a citation or URL does not transfer rights. `research/sources.csv` continues to record source-specific status where reuse has not been established.

The 2026-11-29 audit of the tracked Blueprint contents found research citations and summaries, but no included third-party code, data, or retained attribution notices requiring a separate `NOTICE`. No `NOTICE` file is included. Reassess source-specific terms and notice duties before adding any third-party material.

## Integrity versus authorship

`SHA256SUMS` lets a reader compare bytes with the recorded digest. A matching digest establishes only that the bytes match that manifest. It does not establish who created a file, who owns copyright, whether a source is complete, whether a cited source permits reuse, or whether a license is compatible.

`.gitattributes` disables newline conversion so Git checkouts preserve the bytes covered by the manifest. Regenerate the manifest after edits and verify it against the worktree.

## 2026-11-29 exact-head planning update

This bounded revision follows owner-confirmed product-positioning direction and the coordinator-relayed exact-head review findings. Changed planning/schema text is derived from the existing Blueprint contracts and those review dispositions; no new third-party source material was copied, no implementation was added, and no license or rights conclusion was changed. Per-file provenance remains recorded in `research/provenance.csv`.

## Updating the ledgers

- `research/sources.csv` is the research bibliography. Its rights-related columns explicitly distinguish a citation from copied material and leave license/notice clearance unknown unless documented.
- `research/provenance.csv` has one row per repository file, including added documentation, manifests, and the ledgers themselves. It lists explicit citation IDs where present; `none found` means no explicit source ID was found by a text scan, not that authorship or third-party content has been cleared.
- Record newly discovered origins, permissions, contributors, and notices with evidence and dates. Do not guess. Keep unresolved entries marked `unknown` or `pending`.
- Regenerate `SHA256SUMS` after edits. Do not describe hashes as proof of authorship, title, permission, or license compliance.
