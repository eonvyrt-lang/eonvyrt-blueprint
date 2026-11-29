# RFC-2026-11-29 — Review reconciliation for the v0.2 Blueprint

Status: Proposed follow-up, pending focused independent re-review; not accepted and not implementation-ready
Owner: Blueprint maintainers
Affected requirements: R01, R02, R06, R07, R09, R10, R12, R16, R18–R24
Old baseline: public main commit fe0c557fbaf0ca52da189c964dc2156fffb97f12
Reviewed prior proposal: 94533418e469a1d77cc38365dec5b647105e809d
Proposed digest: recorded by the reviewable pull request commit; this RFC remains unaccepted until independent review.

## Problem and falsifiable hypothesis

Three independent reviews found ambiguity across benchmark counts, interface attribution, hypothesis-to-gate evidence, false-acceptance policy, digest boundaries, G1 scope, hardware evidence, Genesis resolution, owner authority, build attestations, lease fallback and side-effect recovery. Those gaps could allow post-hoc sample changes, unsupported claims, stale authorization, or evidence detached from the artifact being reviewed.

Hypothesis: freezing sample units/decision rules and binding evidence to exact inputs, scope, build and output will make the initial plan independently auditable while preserving a small G1 pilot. Falsifiers include any unresolvable cross-document count conflict, any required G1 feature that needs deferred G2/G3 capabilities, or an independent reviewer finding that a required field/decision remains unauditable.

Three independent review streams agree with the proposal's direction. Their readiness findings remain blockers until addressed and verified by focused re-review: architecture requested a bounded G1 module/import contract and explicit Genesis input/output schemas; evaluation requested exact sample/difficulty/power/runtime limits and bounded H2/H8 claims; execution/security requested verifiable owner scope, effect-journal crash semantics, scheduler-only shared integration, and a risk-tiered review path. This records direction assent only; it does not claim final consensus, acceptance, or readiness.

## Old and proposed contract

The proposed plan keeps T003 as a 24-case/3-model-family/3-seed candidate matrix (216 case-family-seed cells), not an instruction to execute all cells. E001/T111 uses a fixed 4-case/3-family/2-seed subset, both arms receive identical describe/query/legal-ops context, and only edit representation/transport differs; diagnostics follow the same tool version/rules but may differ as each arm edits. This isolates Relay edits from introspection and gives no causal introspection estimate. The pilot contains 24 paired blocks and at most 48 delivered arm trials capped at 30 minutes each and 24 cumulative model-runner hours. A delivered cell cannot be retried or substituted; permitted pre-input failures, task-level recovery attempts and reserve handling are bounded by the frozen rules, and an incomplete cohort is inconclusive. Re-running the cohort requires a new task, protocol digest, owner scope and budget. The 1,000 T106 seeds are bounded deterministic pure-core software fixtures, not E001 benchmark cases or model trials. The USD budget remains unset, so T111 is blocked until an explicit non-null owner-approved cap and current price estimate exist. G1 permits one module with local calls only; imports and cross-module calls are rejected until a later RFC/task supplies positive and negative fixtures. Pilot and G4 thresholds, exclusions, severity classes, false-acceptance limits and runtime limits are frozen before any run.

The digest contract distinguishes canonical object keys from semantic array ordering, and separates exact bytes, interface, implementation, EV0 semantics, target/profile, build and evidence. Evidence schema 0.4 requires `build_sha256`; T005 binds the canonical build-input digest to repository+commit, task/lease, policy/spec/tests, builder/workflow and expected/actual artifact. G1 remains one module per exchange unit, one local Relay session, explicit public/module-private visibility, local calls only and no host/network/device effects. Imports, multi-module Atlas slicing, registry/dynamic loading, shared commit, persistent transactions and semantic merge remain deferred. G4 uses exactly 60 cases (40 core/20 maintenance), three families, five paired repetitions R0–R4 and a 10,000-replicate case-cluster bootstrap. A pre-run generator/difficulty procedure and power/sensitivity report are mandatory. Three named runtime/RSS fixtures use pinned measurement tools and hard boundaries; missing pins block outcome. H2 conclusions are sampled-case only. H8 has a fixed four-choice set and categorical denominator, but confirmatory inference remains deferred.

Hardware claims require per-field value/source/evidence digests and a reviewer; duplicate-active, stale, unknown, conflicting or digest-mismatched required-field evidence rejects at T310/T313. Genesis uses exact provider locks, rejects provider ambiguity/cycles/conflicts, orders topologically with a stable lexical output tie-break, and records catalog/resolver/closure digests. T311 must deliver separate catalog, provider-lock and boot-recipe schemas in the private formal project; the public Genesis schema describes closure output only.

Owner scopes follow `schemas/owner-scope.schema.json`; T002 validates issuer identity/signature, canonical digest, expiry/revocation, exact repositories/write sets/destinations/capabilities and quotas with deny-by-default behavior. Manual leases use an audited append-only external tracker and one active lease per repository, and can produce isolated local patches only; every shared push/commit/integration/merge requires a scheduler lease. Each effect is reauthorized at the action point and journaled durably with stable idempotency keys, explicit transition/crash/replay cases and reconciliation evidence; effect schema 0.4 requires null `result_sha256` for unknown outcomes. Protected normative authorization/effect changes require two independent reviewers including SEC/FORMAL-equivalent; additional requested reviewers are advisory, not a unanimity rule. Documentation-only proposals without CI use the reproducible static path in CONTRIBUTING.md, which is not implementation readiness.

## Alternatives, compatibility and impact

Alternative 1: retain ambiguous design and resolve at implementation time. Rejected because task authors could choose samples, tools or permissions after seeing outcomes.

Alternative 2: expand G1 into multi-module Atlas, remote transactions, capability brokering, persistent effects and general Genesis optimization. Rejected as unnecessary scope; the required behavior is deferred to named later gates.

Stable task IDs, BACKLOG task statuses and the Blueprint package version remain unchanged. Evidence and effect-journal schema drafts are versioned 0.4; other schemas keep their existing versions. Older illustrative artifacts are inspect-only until an explicit migration. No compiler or formal Eonvyrt source is added. The public Blueprint/private formal-repository boundary remains intact.

## Proof obligations, assumptions, tests and benchmarks

This PR changes plans, specifications and illustrative schemas only; it runs no project tests or scripts and claims no implementation result. G0 must independently freeze the benchmark and mutation corpus, validate the owner scope and budget, establish the external manual-lease fallback, and verify builder evidence fields before dispatch. The first behavior experiments are E001/T111, then E002/T313 and E003/T405 under their own gates and budgets. Unknown remains non-pass.

## Security and permission changes

The plan grants no active execution, release, external-service, secret or physical-device permission. Any future action requires an authenticated current owner policy and lease, exact destination/capability intersection, budget/quota check at the action point, durable idempotency journal and independent evidence. This RFC does not change Apache-2.0, the recorded owner license statement, or third-party source status.

## Migration and rollback

All task statuses remain BACKLOG. T003/T111 counts, gates, task catalog and schemas must be reviewed as one contract set before G0 adoption. If review rejects a proposal, revert the associated contract change and retain the prior baseline with an explicit dissent/deferred decision; do not silently restore ambiguous text or mark any gate complete.

## Independent reviewers / applicable scope authorization / release evidence gate

### Review dispositions and outstanding review

| Independent review stream | Direction | Readiness finding and disposition in this follow-up | State |
|---|---|---|---|
| Architecture | Assent | Build digest is explicit; G1 import/cross-module support is deferred behind fixtures; T311 names private catalog/provider-lock/boot-recipe schemas and the public Genesis closure-output boundary. | Await focused re-review |
| Evaluation | Assent | T405 is exactly 60 cases with fixed strata, pre-run generation/difficulty and power/sensitivity reporting, named runtime/RSS fixtures/tools/bounds, and categorical exploratory H8; H2 is limited to sampled tasks and broad inference is deferred. | Await focused re-review |
| Execution/security | Assent | Owner scope schema/T002 criteria, stateful effect journal with unknown digest null, scheduler-only shared integration, seven-category mutant minimum, and risk-tiered review/static documentation path are specified. | Await focused re-review |

No stream's direction assent means the revised contracts are accepted or implementation-ready. The same independent reviewers must re-review this frozen follow-up; their identities are not available in this repository. Protected authorization/effect contracts require two independent reviewers including SEC/FORMAL-equivalent; unanimity from every requested reviewer is not required. Owner scope and USD cap: none recorded for project execution. The pull request is a documentation proposal only; it is not a project release, compiler implementation, experiment result or execution authorization.
