# Source, provenance, and rights status

This ledger records what can be established from the supplied local Blueprint package. It is not a legal opinion, ownership determination, or license grant.

## What is known

- The supplied package identifies itself as Eonvyrt Blueprint 0.2.0 and says it is a full replacement of v0.1.1. `CHANGELOG.md` says v0.2.0 used the contents of a v0.1.1 ZIP as its baseline, retained some research/specification/templates, and added or revised other content.
- The supplied `research/sources.csv` contains 83 cited records. Its existing review-status field marks S01–S54 as inherited from v0.1.1 and not individually rechecked for v0.2.0; S55–S83 are described as public search-result or indexed-excerpt reviews, not independently reproduced. This history is recorded from the supplied package and has not been independently verified here.
- No file-level source commit, authorship record, contributor list, rights assignment, or original v0.1.1 archive is included in this repository. For pre-existing files, exact authorship, file lineage, and title are therefore `unknown` unless an included record says otherwise. `research/provenance.csv` inventories every repository file and records those limits, explicit source IDs found, and rights/notice status.
- The research documents contain citations and short analytical summaries. A citation, URL, title, or checksum does not establish permission to reproduce source material or prove authorship/title.

## License and notice status

Apache-2.0 is the owner-selected target license, but it remains unapplied. There is no `LICENSE` or `NOTICE`; no public license grant is made by this repository. Do not rely on this repository's public visibility as permission to reuse its files.

Independent clearance remains unresolved for: (1) the identity and authority of all rights holders; (2) contributor ownership and contribution terms; (3) file-level lineage and rights for material inherited from the v0.1.1 package; (4) whether third-party text, code, data, names, or other material is included and, if so, license compatibility and required notices; and (5) counsel review. Do not add a license grant or NOTICE until these questions are resolved and recorded.

## Integrity versus authorship

`SHA256SUMS` lets a reader compare bytes with the recorded digest. A matching digest establishes only that the bytes match that manifest. It does not establish who created a file, who owns copyright, whether a source is complete, whether a cited source permits reuse, or whether a license is compatible.

`.gitattributes` disables newline conversion so Git checkouts preserve the bytes covered by the manifest. Regenerate the manifest after edits and verify it against the worktree.

## Updating the ledgers

- `research/sources.csv` is the research bibliography. Its rights-related columns explicitly distinguish a citation from copied material and leave license/notice clearance unknown unless documented.
- `research/provenance.csv` has one row per repository file, including added documentation, manifests, and the ledgers themselves. It lists explicit citation IDs where present; `none found` means no explicit source ID was found by a text scan, not that authorship or third-party content has been cleared.
- Record newly discovered origins, permissions, contributors, and notices with evidence and dates. Do not guess. Keep unresolved entries marked `unknown` or `pending`.
- Regenerate `SHA256SUMS` after edits. Do not describe hashes as proof of authorship, title, permission, or license compliance.
