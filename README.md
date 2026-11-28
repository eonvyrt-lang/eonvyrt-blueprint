# Eonvyrt Blueprint

**Blueprint 0.2.0 · proposal only · not implemented**

This is the standalone planning repository for Eonvyrt: its research, draft language contracts, schemas, examples, and proposed engineering workflow. Its owner-designated public repository is [eonvyrt-lang/eonvyrt-blueprint](https://github.com/eonvyrt-lang/eonvyrt-blueprint). The formal Eonvyrt implementation project is separate and remains private; it is not included here.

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

## Current license status

Apache-2.0 is the owner-selected target license, but it has **not** been applied. No `LICENSE` or `NOTICE` is included, and this repository does not grant permission to reuse its contents. Rights-holder and contributor authority, inherited v0.1.1 provenance, third-party compatibility and notice obligations, and counsel clearance remain unresolved. See [PROVENANCE.md](PROVENANCE.md); do not infer a license from the repository's public visibility or citations.

## Project status

The package is a research and implementation proposal. Its research includes inherited v0.1.1 records and material reviewed from public search results and indexed excerpts; URLs and claims have not all been independently revisited or reproduced. Proposed gates and measurements remain unverified. See [CHANGELOG.md](CHANGELOG.md), [VALIDATION.md](VALIDATION.md), and the [integrity manifest](SHA256SUMS).

The repository URL identifies this standalone project. Work in this local revision did not push or publish files, alter GitHub settings, or change the private formal Eonvyrt project.
