# Contributing to the Blueprint

This repository contains the Eonvyrt planning proposal. The formal Eonvyrt implementation project is separate and private. Contributions here do not authorize work in or publication of that project.

## Current status and license

The Blueprint is not an implemented compiler or supported product. All planned execution tasks remain `BACKLOG`; a task listing is not permission to execute it.

This repository's Blueprint contents are licensed under Apache-2.0; see the root `LICENSE`. On 2026-11-29, the owner confirmed they have rights to license these contents and that the plan was produced by agents. No separate CLA/DCO policy is published; contributions intentionally submitted for inclusion are governed by Apache-2.0 Section 5 unless explicitly designated otherwise. Only submit material you are authorized to share and license. Linked or quoted third-party material remains under its own terms, and citations do not grant reuse rights. Do not include employer-confidential material, private information, secrets, or incompatible third-party content.

## Propose a change

1. Open an issue for a proposal, ambiguity, or defect. Identify the affected requirement, spec, task, gate, or source ID when known.
2. Use an RFC for changes to semantics, identity, security assumptions, evidence gates, release policy, or compatibility. Describe alternatives, consequences, migration, and a falsifiable acceptance condition.
3. Keep changes scoped to the Blueprint. Do not add formal-project implementation files or imply that a draft has been implemented or verified.
4. For new research claims, cite primary sources where available and record the URL, access date, limitations, and review status in `research/sources.csv`. Citations are not permission to copy the source.
5. For every added or materially changed file, update `research/provenance.csv` with origin, cited sources, and license/notice status. Update `SHA256SUMS` for changed and new files.
6. Describe validation actually performed. Distinguish proposal review, structural plan checks, tests, proofs, and runtime evidence; never claim evidence that was not produced.

## Review

Changes to acceptance criteria, gates, threat assumptions, schemas, or source attribution require independent review. The author does not approve their own work. Preserve stable IDs and explicit `unknown` states. A passing evidence gate does not itself authorize publication outside the project's established scope.
