# 目標證據鏈與可信邊界
| 層 | claim / 證據 | 常見缺口 |
|---|---|---|
| Approved intent/contract | 需求核准、witness、獨立反例 | 形式化需求可能不符合意圖 |
| EV0 / EVIR | Lean typing/step lemma、decoder/validator 測試 | Rust 實作未證 soundness |
| Lowering | pass legality、refinement 或 differential | Alive2 只支援特定 LLVM 範圍；不能代替 EV0 semantics |
| Artifact/link | ELF/layout/entry/import、linker build hash | relocation、startup、ABI 可能錯 |
| ISA | Sail/reference 或 Lean machine model 的小片段證明 | ISA model/implementation 假設、trap/privilege |
| Board/boot | Matter descriptor + simulator config + trace | QEMU/firmware bug、非真實電氣/時序 |
| Runtime effects | capability、resource limits、observable log | 物理外部影響不自動可逆 |

CompCert [S65] 示範 source/target 語義保持的工程；AlphaProof Code [S78] 示範凍結 Lean 規格、機器碼模型、獨立 kernel 檢查；Alive2 [S68] 支援特定 LLVM transform 驗證。這些不是 Eonvyrt 自動取得的證明。G3 只要求有限純算術片段的 machine-level 研究，正式聲稱仍按實際 property/scope。禁止由共同實作同時生成 expected 與 actual 並宣稱獨立；Sail 與其派生 Lean 模型共用規格來源，也有共同錯誤風險。

每 claim 登錄 spec/program/target/profile/compiler/linker/firmware/config/evidence digests、tool version、input domain、assumptions、TCB、verdict（proven/tested/assumed/unknown/failed）、independent signer/reviewer。每個 Matter 欄位有field path/value digest/source/revision/evidence/method/status/reviewer/time；required unknown/conflicting/missing不得執行。required obligation=unknown/failed 或 missing 不得 PASS；研究性 proof 若不可行則縮小聲稱，不能把 tested 標 proven。G3 required: 目標功能、boot、拒絕非法硬體/環境、reproducibility、沙盒；optional research: machine-code theorem。G6 自舉保留舊信任根、雙路徑建置與獨立 checker。證據為hash-linked artifacts，不可用作者自填JSON冒充runner attestation。

### Build evidence binding

Every build/test/proof evidence record names the canonical repository ID and exact source `commit_id` (40- or 64-hex Git object ID), task ID/attempt, lease ID/epoch/digest and normalized write-set digest. It also binds the current owner-policy digest, frozen semantic/spec digest, test-suite/oracle digest, runner digest, workflow identity+file digest, builder identity+image/toolchain digest, and any target/profile/boot/catalog/resource-policy inputs applicable to the claim. The required `build_sha256` is the domain-separated digest of the complete canonical build-input record (source commit, toolchain/linker, locked dependencies, flags, builder image, workflow identity+file digest, and target/profile build inputs); it is distinct from both `artifact_sha256` and `builder_sha256`.

Before execution, the task manifest identifies each expected artifact by logical name, repository-relative path, kind and expected-output contract digest. The runner attests the actual artifact digest. If a reproducible expected output digest was independently fixed before the build, it must match exactly; otherwise evidence may report the actual output digest but cannot claim exact-output reproducibility. Evidence itself is a separate subject and never part of the artifact it evaluates. A PR, task state, green check name, or author JSON without runner attestation is not build evidence.

Review, verification and merge must consume the same repository+commit/task+lease/policy/spec/tests/builder/workflow/expected-artifact snapshot. A rebase, policy/spec/test change, lease expiry, builder/workflow drift or expected-artifact change invalidates the earlier attestation and requires a fresh run. Evidence distinguishes semantic, profile, build, subject-artifact and evidence digests; evidence is not included in the subject digest. Evidence schema draft 0.6 requires `build_sha256`; the schema is descriptive, while semantic comparison, trusted identity, signature, digest recomputation and independent replay remain runner responsibilities.
