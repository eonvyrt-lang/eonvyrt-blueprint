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

每 claim 登錄 spec/program/target/profile/compiler/linker/firmware/config/evidence digests、tool version、input domain、assumptions、TCB、verdict（proven/tested/assumed/unknown/failed）、independent signer/reviewer。required obligation=unknown/failed 或 missing 不得 PASS；研究性 proof 若不可行則縮小聲稱，不能把 tested 標 proven。G3 required: 目標功能、boot、拒絕非法硬體/環境、reproducibility、沙盒；optional research: machine-code theorem。G6 自舉保留舊信任根、雙路徑建置與獨立 checker。證據為 hash-linked artifacts，不可用作者自填 JSON 冒充 runner attestation。
