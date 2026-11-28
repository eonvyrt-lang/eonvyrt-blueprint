# Genesis — 目標專用執行環境組合
Genesis 不發明任意新 OS；以受控組件 manifest 產生必要 runtime closure，再由 Forge/既有 linker 生成 target image。借鑑 Unikraft/Library OS、Rust no_std [S60,S69,S82]。G3 只需 startup、stack/sections、minimal trap、virtual UART adapter 與純運算；不用通用排程器、檔案系統、heap、網路或圖形。Genesis 選擇組件不授予宿主能力；每個實際 effect 仍須由 runtime 在動作點檢查 policy/lease/capability。

## Deterministic G3 closure contract

Inputs are approved target/profile/program/resource-policy digests, requested root components and capabilities, a frozen approved component-catalog digest, resolver algorithm version and an exact component lock (ID/version/content digest). Catalog entries state provides/requires/conflicts, target predicate, effects/capabilities, memory bounds, boot constraints, provenance/evidence and approval status. Only entries whose digest and target predicate match and whose effects/resources fit both request and active policy are candidates.

Resolution is deterministic and bounded:

1. Begin only from explicit root component locks; there is no implicit default runtime or provider. Each requested capability must be supplied by exactly one component in the exact lock closure; a missing provider gives E_ENV_MISSING and multiple providers give E_ENV_AMBIGUOUS unless a future version explicitly defines multi-provider composition.
2. Expand each locked component's transitive requirements. Each requirement must resolve to exactly one locked provider with the required version/digest. Missing provider gives E_ENV_MISSING. Multiple eligible providers without an exact lock give E_ENV_AMBIGUOUS; do not choose latest, highest privilege or first catalog entry. A caller must add an explicit provider lock and freeze a new input manifest.
3. Verify every selected component is approved, digest-matched, target-compatible, within memory/resource bounds, free of disallowed effects, and compatible with the exact target/profile/policy. Any unknown required predicate, unapproved effect, conflict, memory overlap or unsupported target fails closed.
4. Reject every dependency cycle; G3 does not support SCCs or cycle-breaking initialization.
5. Produce dependency-before-dependent boot order. If several components are ready at the same topological step, order by ASCII bytewise ID, then ASCII bytewise version string, then lowercase digest. This lexical order is only an output-order tie-break, never a provider-selection rule.
6. Canonically sort the selected component lock set by ASCII bytewise ID/version/digest. The output manifest records catalog digest, resolver version, target/profile-name/profile-digest/program/resource-policy digests, requested roots/capabilities, exact selected component locks, topological boot order, memory/effect set, assumptions and closure digest. The profile name is descriptive; `profile_sha256` binds the exact approved profile bytes and is a required closure input.

The closure digest is domain-separated over the canonical inputs and selected output manifest, excluding the closure digest field itself. Same inputs must produce byte-identical manifests. G3 does not solve global minimum-size/minimum-cost closure, choose among optional features, perform semantic package solving, or optimize away components. Missing/ambiguous/conflicting inputs block; future optimization needs a separate task/RFC and cannot silently alter this resolver version.

Generated linker recipe/startup plan states memory initialization, stack alignment, entry, trap policy, firmware/ROM assumptions and UART I/O. No runtime requirement means no component. Requested capability does not become a runtime grant; host authorization remains an independent per-action check.

Output: closure IDs/digests、catalog/resolver/target/profile/program/resource-policy digests、boot recipe、artifact digest（build 後由 evidence 外置）、map/layout、assumptions、effect/capability list、verification obligations。Build evidence亦綁repository+commit、task/lease、policy/spec/tests、builder/workflow和expected artifact。不要在 image 中嵌入自己的 hash 造成循環。兩次獨立乾淨 build 比較；不一致須解釋或fail。Fail: E_ENV_MISSING / E_ENV_AMBIGUOUS / E_ENV_CYCLE / E_ENV_CONFLICT / E_TARGET_UNKNOWN / E_CAP_DENIED / E_LAYOUT / E_BOOT_UNSUPPORTED。驗收T311/T313；schema/example只是格式示意，不是實際boot image。

遠期可選 memory allocator、network stack、scheduler、driver、RTOS/LibOS；每個 component 附獨立契約及安全證據。不要把自動 runtime composition 當作自動安全性或全域最小解證明。物理部署不在本基線授權。
