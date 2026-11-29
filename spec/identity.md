# Eonvyrt — Project Identity and Repository Boundary

Version: Blueprint 0.2.0 · status: research and implementation proposal, not implemented.

## Project purpose

Eonvyrt's origin is an AI programming language; its core is an AI-native programming language; its current proposed level is an AI-native systems programming language. The Machine-Native Computational & Engineering System is a long-term aspiration, not the current product or an implemented capability. Its name and brand narrative are project choices, not claims of trademark ownership or global uniqueness. The Blueprint records proposed semantics, research, schemas, and governance; it does not contain an implemented language, compiler, scheduler, proof system, or runtime.

The roughly ten-year north star is the testable hypothesis that agents may choose Eonvyrt first for suitable projects. It is not a guarantee or a present first/only claim. Current G0/G1 work is narrowly scoped to software-language contracts and agent interfaces; firmware, robotics/industrial systems, physics, circuits, semiconductors, and broader engineering are separate long-term aspirations that require future scope, evidence, and gates.

## North star and decision rights

Eonvyrt is a programming language made specifically for AI Agents. Its motto is: “Conceived by Humanity. Built by Intelligence. Governed by Reason. Bound by Truth.” The human founder contributes the original idea, purpose, and high-level intent; agents are responsible for 100% of the technical creation.

| Decision area | Responsibility |
|---|---|
| Language design, mathematical semantics, compiler and tool architecture, technology choices, research, roadmap, feature lifecycle, and implementation | Agents own the technical decisions and creation. They document reasons, evidence, and unresolved alternatives in the Blueprint and project records. |
| Review and governance | Independent agents review work and evidence. Multi-agent deliberation may evolve governance; record dissent and apply the defined role-based gates, without a blanket unanimity rule. |
| Scope, budgets, and external effects | The authorized owner policy sets active scope, budgets, release policy, and permitted external operations. Agents work within verified rights, active scope, and applicable law; missing authority or budget remains deny-by-default. |
| Licensing strategy | Agents lead licensing strategy and choices only within actual rights, active policy scope, and applicable law. The standalone public Blueprint remains Apache-2.0 under the existing recorded basis; this principle does not change its license or extend it to the separate private formal project. |
| Releases | The RELEASE role may execute releases covered by current preauthorization after required independent evidence gates pass. No separate owner approval or mandatory counsel review is added for each in-scope release; out-of-scope destinations or capabilities require policy authorization. |

These are project decision-rights principles, not evidence that implementation or any authorization exists. The Blueprint remains planning material, and a plan does not grant repository, budget, provider, deployment, or physical-operation access.

## Canonical identity

| Item | Identity / status |
|---|---|
| Formal project | Eonvyrt |
| Brand / proposed CLI | `eonvyrt` |
| Project organization | `eonvyrt-lang` |
| Standalone Blueprint repository | `https://github.com/eonvyrt-lang/eonvyrt-blueprint` |
| Formal implementation repository | `eonvyrt-lang/eonvyrt` — separate and private |
| Planned website | `https://eonvyrt-lang.org` |
| Short CLI name | `evc` — collision review pending |
| Exchange extension | `.evy` |
| Intermediate representation | EVIR — draft |
| Minimal semantic core | EV0 — draft |
| Proposed namespace | `org.eonvyrt-lang` |
| Internal work names | Forge, Proof, Atlas, Relay, Core, Bench, Matter, Genesis |
| Foundation | Future possibility only; no foundation is established |

The Blueprint is an independently scoped public planning project. Its existence or publication does not change the private status, contents, access, or release state of the formal Eonvyrt project. Do not place formal-project source code, secrets, private data, or unreviewed artifacts in this repository.

## External identity checks

Name, registry, domain, trademark, DNS, and account status claims in the inherited plan are historical context, not current clearance. The package's previous notes report that the organization and domain services were set up, but this revision did not recheck them. A future G0 name review should record the query date, exact name, source URL, result, and limitations. Search absence or a GitHub 404 is not proof of registrability. Preserve the draft semantic and task IDs if a name conflict requires an RFC.

## Repository and release boundaries

The public Blueprint repository is the standalone home for this proposal, including its plans, specifications, schemas, examples, and documentation. Do not consolidate it with the formal implementation project. Formal Eonvyrt remains private.

Execution task paths have an explicit repository mapping. In `execution/tasks.json`, `write_set_repository: "eonvyrt-formal-private"` means that the task's `write_set` and `deliverables` are paths relative to the separate private `eonvyrt-lang/eonvyrt` repository. This applies even when a path is named `spec/`, `security/`, `orchestrator/`, or `ci/`; those task paths do not refer to similarly named directories in this public Blueprint checkout. The Blueprint's planning files remain here and are not writable through an execution task's `write_set`. If the formal repository cannot be checked out and verified, block the task rather than creating its paths in the Blueprint.

Project maintainers establish scope, budget, release policy, and permitted external effects at project level through an immutable policy record conforming to `schemas/owner-scope.schema.json`, with policy ID, scope version/digest, issuer identity and signature, issue/expiry UTC, monotonic revocation sequence, allowed stages, canonical repository IDs, normalized write sets, exact destinations, discrete capabilities, quotas/resource limits and a hard budget. The scope digest is recomputed over canonical JSON excluding the digest and signature; trusted identity/signature and current revocation status are checked independently. Task scope expires within 24 hours; release scope expires within 168 hours; renewal requires a new version/digest. Revocation or expiry denies each subsequent action and invalidates outstanding tokens. Missing, unverifiable or revoked policy defaults to deny. Destinations are exact repository/service/environment plus ref/path identities; no wildcards or implied external destination. The capability vocabulary and current empty allowlists are in `execution/gates.json`; no active execution or release grant is present in this Blueprint.

Within a valid project scope, the RELEASE role may issue multiple in-scope releases after required evidence gates and independent reviews pass; there is no separate owner sign-off for each such release. Public distribution, production deployment, paid services, credential access and physical operations are allowed only when the current policy explicitly names the exact destination, capability, limit and duration and applicable safety controls. This Blueprint baseline grants no physical-device capability. `execution/gates.json` is planning metadata and does not itself grant execution or publication permission.

## License status

The standalone Blueprint repository is licensed under Apache-2.0; see the root [`LICENSE`](../LICENSE). On 2026-11-29, the owner confirmed they have rights to license these Blueprint contents and said the plan was produced by agents. That statement is the basis recorded for applying the license; it does not extend to the separate private formal Eonvyrt project. Linked or quoted external materials remain subject to their own terms, and citations do not transfer third-party rights. The tracked-content audit found no third-party artifacts requiring a separate `NOTICE`. Hashes establish byte integrity only; they do not independently establish authorship, title, permission, or license compatibility. See [PROVENANCE.md](../PROVENANCE.md).

## Naming and versioning

Internal crates and rule IDs may use `evir-*`, `ev0-*`, and `EV0.*`. Semantic versions, exchange-format versions, compiler versions, and Blueprint versions are separate. Matter and Genesis remain internal work names pending review. Blueprint 0.2.0 is not an EVIR or compiler release.

Agents may advance the Blueprint version as they assess the planning package's maturity; there is no fixed 0.2.x ceiling. Version changes do not imply a corresponding Eonvyrt language or compiler release, and should be recorded in the changelog and applicable decision records.
