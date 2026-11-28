# RFC-2026-11-29 — Review reconciliation for the v0.2 Blueprint

Status: Proposed, pending independent review and owner scope confirmation
Owner: Blueprint maintainers
Affected requirements: R01, R02, R06, R07, R09, R10, R12, R16, R18–R24
Old baseline: public main commit fe0c557fbaf0ca52da189c964dc2156fffb97f12
Proposed digest: recorded by the reviewable pull request commit; this RFC remains unaccepted until independent review.

## Problem and falsifiable hypothesis

Three independent reviews found ambiguity across benchmark counts, interface attribution, hypothesis-to-gate evidence, false-acceptance policy, digest boundaries, G1 scope, hardware evidence, Genesis resolution, owner authority, build attestations, lease fallback and side-effect recovery. Those gaps could allow post-hoc sample changes, unsupported claims, stale authorization, or evidence detached from the artifact being reviewed.

Hypothesis: freezing sample units/decision rules and binding evidence to exact inputs, scope, build and output will make the initial plan independently auditable while preserving a small G1 pilot. Falsifiers include any unresolvable cross-document count conflict, any required G1 feature that needs deferred G2/G3 capabilities, or an independent reviewer finding that a required field/decision remains unauditable.

## Old and proposed contract

The proposed plan keeps T003 as a 24-case/3-model-family/3-seed candidate matrix (216 case-family-seed cells), not an instruction to execute all cells. E001/T111 uses a fixed 4-case/3-family/2-seed subset, both arms receive identical describe/query/legal-ops context, and only edit representation/transport differs; diagnostics follow the same tool version/rules but may differ as each arm edits. This isolates Relay edits from introspection and gives no causal introspection estimate. The pilot contains 24 paired blocks and at most 48 delivered arm trials capped at 30 minutes each and 24 cumulative model-runner hours. A delivered cell cannot be retried or substituted; permitted pre-input failures, task-level recovery attempts and reserve handling are bounded by the frozen rules, and an incomplete cohort is inconclusive. Re-running the cohort requires a new task, protocol digest, owner scope and budget. The 1,000 T106 seeds are bounded deterministic pure-core software fixtures, not E001 benchmark cases or model trials. The USD budget remains unset, so T111 is blocked until an explicit non-null owner-approved cap and current price estimate exist. Pilot and G4 thresholds, exclusions, severity classes, false-acceptance limits and runtime limits are frozen before any run.

The digest contract separates exact bytes, interface, implementation, EV0 semantics, target/profile, build and evidence. G1 remains one module per exchange unit, one local Relay session, explicit public/module-private visibility, static exact-version imports, acyclic dependencies and no host/network/device effects. Multi-module Atlas slicing, registry/dynamic loading, shared commit, persistent transactions and semantic merge remain deferred. G4 labels its five paired repetitions R0–R4, uses a stratified 10,000-replicate case-cluster bootstrap, and controls its two alternate improvement paths at family-wise alpha 0.05; H8 free-choice remains exploratory and cannot unlock G4.

Hardware claims require per-field value/source/evidence digests and a reviewer; unknown/conflicting required values reject. Genesis uses exact component locks, rejects provider ambiguity/cycles/conflicts, orders topologically with a stable lexical output tie-break, and records catalog/resolver/closure digests. Build evidence binds repository+commit, task/lease, policy/spec/tests, builder/workflow and expected/actual artifact.

Owner scopes become immutable versioned records with bounded expiry, revocation sequence, exact destinations/capabilities/limits and deny-by-default behavior. Manual leases are allowed only through an audited append-only external tracker, one active lease per repository, and isolated local patches only; they cannot push, merge or perform effects. Each effect is reauthorized at the action point and journaled durably with stable idempotency keys, finite quota dimensions and reconciliation evidence; unknown outcomes stop the task and are never retried automatically. Protected changes require a separate task, frozen digests and independent reviewers.

## Alternatives, compatibility and impact

Alternative 1: retain ambiguous design and resolve at implementation time. Rejected because task authors could choose samples, tools or permissions after seeing outcomes.

Alternative 2: expand G1 into multi-module Atlas, remote transactions, capability brokering, persistent effects and general Genesis optimization. Rejected as unnecessary scope; the required behavior is deferred to named later gates.

Stable task IDs and the Blueprint package version remain unchanged. The event, evidence, target, Genesis and effect-journal draft schemas use 0.3-draft; event records explicitly identify scheduler or manual lease mode. Older illustrative artifacts are inspect-only until an explicit migration. No compiler or formal Eonvyrt source is added. The public Blueprint/private formal-repository boundary remains intact.

## Proof obligations, assumptions, tests and benchmarks

This PR changes plans, specifications and illustrative schemas only; it runs no project tests or scripts and claims no implementation result. G0 must independently freeze the benchmark and mutation corpus, validate the owner scope and budget, establish the external manual-lease fallback, and verify builder evidence fields before dispatch. The first behavior experiments are E001/T111, then E002/T313 and E003/T405 under their own gates and budgets. Unknown remains non-pass.

## Security and permission changes

The plan grants no active execution, release, external-service, secret or physical-device permission. Any future action requires an authenticated current owner policy and lease, exact destination/capability intersection, budget/quota check at the action point, durable idempotency journal and independent evidence. This RFC does not change Apache-2.0, the recorded owner license statement, or third-party source status.

## Migration and rollback

All task statuses remain BACKLOG. T003/T111 counts, gates, task catalog and schemas must be reviewed as one contract set before G0 adoption. If review rejects a proposal, revert the associated contract change and retain the prior baseline with an explicit dissent/deferred decision; do not silently restore ambiguous text or mark any gate complete.

## Independent reviewers / applicable scope authorization / release evidence gate

Independent reviewers: pending; at least one QA/EVAL reviewer and one SEC/FORMAL-equivalent reviewer must be distinct from the author. Owner scope and USD cap: none recorded for project execution. The pull request is a documentation proposal only; it is not a project release, compiler implementation, experiment result or execution authorization.
