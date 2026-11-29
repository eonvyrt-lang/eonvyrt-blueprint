# Eonvyrt Blueprint

**Blueprint 0.2.0 · proposal only · not implemented**

This is the standalone planning repository for Eonvyrt: its research, draft language contracts, schemas, examples, and proposed engineering workflow. Its owner-designated public repository is [eonvyrt-lang/eonvyrt-blueprint](https://github.com/eonvyrt-lang/eonvyrt-blueprint). The formal Eonvyrt implementation project is separate and remains private; it is not included here.

Eonvyrt's origin is an AI programming language; its core is an AI-native programming language; its current proposed level is an AI-native systems programming language. The long-term aspiration is a Machine-Native Computational & Engineering System. The roughly ten-year north star that agents choose Eonvyrt first for suitable projects is a hypothesis to test, not a guarantee, present capability, or first/only claim. Current G0/G1 planning is limited to a narrow software-language and agent-interface study; firmware, robotics and industrial systems, physics, circuits, semiconductors, and broader engineering remain long-term aspirations that require their own evidence and gates.

Every task in [`execution/tasks.json`](execution/tasks.json) maps its `write_set` and `deliverables` to `eonvyrt-formal-private`, the separate private `eonvyrt-lang/eonvyrt` repository. Paths such as `orchestrator/` and `ci/` are planned there; they are never created in this public Blueprint checkout by following a task entry. See [the repository boundary](spec/identity.md) and [bootstrap instructions](execution/BOOTSTRAP.md).

No compiler, scheduler, formal proof system, runtime, or hardware support is implemented by this Blueprint. All execution tasks remain `BACKLOG`; schemas and examples are proposals, and examples marked illustrative must not be treated as build inputs or deployment artifacts. The plan is not an authorization to execute work, spend money, access hardware, or publish releases.

## Start here

- [Project identity, scope, and repository boundary](spec/identity.md)
- [Agent instructions](AGENTS.md)
- [Master plan](MASTER_PLAN.md)
- [Contribution process](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)
- [Support and project questions](SUPPORT.md)
- [Source, provenance, and rights ledger](PROVENANCE.md)
- [Cited research sources and per-source rights status](research/sources.csv)
- [Per-file provenance ledger](research/provenance.csv)
- [Execution gates](execution/gates.json) and [workflow](execution/WORKFLOW.md)
- [Historical validation record and current revision limits](VALIDATION.md)

## License

The standalone Blueprint contents are licensed under Apache-2.0; see the full text in [`LICENSE`](LICENSE). On 2026-11-29, the owner confirmed they have rights to license these Blueprint contents and that the plan was produced by agents. This applies to the Blueprint repository only; the formal Eonvyrt implementation remains separate and private. Linked or quoted external materials remain subject to their own terms, and citations do not transfer third-party rights. The 2026-11-29 contents audit found no included third-party artifacts requiring a separate `NOTICE`, so no `NOTICE` file is included. See [PROVENANCE.md](PROVENANCE.md) for the basis and limits.

## Project status

The package is a research and implementation proposal. Its research includes inherited v0.1.1 records and material reviewed from public search results and indexed excerpts; URLs and claims have not all been independently revisited or reproduced. Proposed gates and measurements remain unverified. See [CHANGELOG.md](CHANGELOG.md), [VALIDATION.md](VALIDATION.md), and the [integrity manifest](SHA256SUMS).

The repository URL identifies this standalone project. The earlier 2026-11-29 repository-readiness and license updates were performed locally and did not push or publish files, alter GitHub settings, or change the private formal Eonvyrt project. The current review-reconciliation changes remain proposals until independently reviewed.
