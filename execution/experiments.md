# Three firsts — 可證偽實驗與假說追溯

狀態：設計提案，沒有任何實驗已執行。實際樣本、費用、模型版本和 gate outcome 必須在呼叫前由對應 gate 凍結；見 benchmark.md。H1–H8 的驗收僅限表列 evidence 和範圍，缺少 evidence 一律為 unknown/deferred，不得用願景描述代替結果。

## E001 First Thought (T111, G1)

問題：未專門訓練的模型能否在小型 EV0 中使用受限 typed edit interface？T003 凍結 24 個候選 task cases（16 core、8 maintenance）× 3 個 model families × S0/S1/S2，共 216 個 case-family-seed cells；這只是候選矩陣，不執行試驗。E001 只取預先指定的 4 個 cases（integer boundary、branch、loop/fuel、contract repair）、3 個 families、S0/S1，形成 24 paired blocks 和 48 arm trials。S2 和其餘 20 cases 不在此 pilot，不能事後抽換。

兩 arms 都收到完全相同的 task/spec、describe/query/legal-ops 回應、model settings、hidden oracle 和時間/費用上限；採同一 compiler/validator 版本與 feedback 規則。Diagnostics 按各 arm 當前 edit 生成，因此實際回覆可不同，但來源版本及規則固定。唯一預定差異是 JSON canonical edit 與 Relay typed edit transport/payload。因此本試驗只隔離編輯介面效果。它不比較有無 introspection，也不能估計 introspection 對冷啟動成功的因果效果；查詢使用量和成功率只作此 frozen cohort 的描述性可行性觀察。每個 arm trial 最長 30 分鐘；單一 cohort 最多 48 個已送達模型的 arm-run、累計 24 model-runner 小時，不能重跑已送達 trial。prompt 送達後的重試是 protocol breach，記為額外失敗並停止為 INCONCLUSIVE；T111 task-level attempts 僅可恢復未送達的 cells，不是額外 sample repetitions。只有 QA 確認的 pre-input harness/fixture failure 可依凍結 exclusions/reserve 替代；未能完成 24 個 paired blocks 即為 INCONCLUSIVE。整個研究要重開，必須建立新 task/protocol digest、有效 owner scope 與預算。未有 task-specific owner USD cap 和固定費率時禁止 model calls，T111 只能 BLOCKED/protocol-only。所有已送達 trial 的失敗及 timeout 都計入分母。

GO/NO-GO/INCONCLUSIVE、false acceptance 及 H1 支持門檻以 execution/benchmark.md 為準。GO 是 G1 feasibility evidence，不是 language/Relay superiority claim；若沒有 gate GO，不自動進 G2。需報每個 family、case type、arm 的 accepted rate、invalid edit、修復輪次、查詢數、輸入/cache/tool bytes、費用與 timeout。

H1欄位共用benchmark.md公式：每arm `invalid_edit_incidence = delivered assigned trials with ≥1 validator-rejected edit / 24`；額外被拒edit另報event數，不擴大primary分母。prompt送達後額外model trial/retry是protocol breach，保留其cost並使cohort INCONCLUSIVE；timeout/tool denial/budget stop/無輸出仍是未accepted且留在24-trial acceptance denominator。`repair_rounds`只計同一trial在validator reject後的下一次edit submission；每arm `sum(repair_rounds)/24`。cost per accepted涵蓋 frozen cost ledger 中所有delivered trial的model/tool/runner/CI/storage cost（含失敗，直接成本歸該arm，共享固定成本依預先凍結規則平均分配至paired arms）除以accepted數，accepted=0即undefined。這些規則在JSON/Relay arms完全一致。

## E002 First Contact (T313, G3)

問題：固定虛擬 target data 是否足以建立可重播的無通用 OS 執行映像？僅限核准 QEMU RV64I simulator fixture；無物理硬體、實機探測、MMIO 操作或燒錄。T309/T310 必須先提供 target descriptor 內每個 codegen/boot/memory/effect 相關欄位的 field evidence；值、來源 digest、來源 revision、驗證狀態/方法、units（適用時）、reviewer、時間及 simulator configuration digest 必須可對應到精確 field path。unknown/conflicting/missing required field = reject，不能用品牌/board name 推論。

T309交付bare-sim profile schema/artifact。`config_sha256 = SHA-256(UTF-8("eonvyrt-qemu-config-v1\n" || canonical_json(launch_config)))`；launch_config的canonical bytes及允許欄位見spec/execution-profiles.md。T313分別拒絕binary bytes/digest drift、launch_config bytes/config digest drift、profile artifact/profile digest drift，均須在QEMU啟動前拒絕。

T311 closure 輸入必須鎖定 target/profile/program/resource-policy digest、approved component catalog digest、resolver version、requested roots/capabilities 和 exact component IDs+versions+digests。Resolver 按 genesis.md 的規則建立依賴 closure；歧義不能選權限較高或最新版本，無唯一明確 lock 即拒絕。保存 component closure、boot order、linker/entry/layout、firmware/ROM 使用狀態、imports、ELF/image digest、QEMU binary/config digest、命令參數、stdout/stderr、timeout/trap 和 trace；build evidence 同時遵守 spec/target-verification.md。

E002只驗證一個凍結純整數workload在指定QEMU bare-sim profile上的field/closure/boot/build evidence及可重播feasibility；不做Rust no_std對照，不測porting-cost reduction，也不支持H7比較結論。要求兩個乾淨runner的image/config digests重現、全部required positive/negative fixtures pass、no OS imports（除明列host adapter）、無unknown/conflicting required fields、無Critical/High false acceptance。T313至少20個positive/negative fixtures，fixture corpus、時間上限及費用cap須在執行前凍結；機器碼refinement若不可完成，依T314標unknown並縮小claim，不能將simulator tests稱作proof。恢復H7 comparison需new RFC/task先凍結同workload、matched Rust no_std baseline、toolchain/profile、cost metrics、analysis protocol及non-null owner-approved budget。

## E003 First Choice (T405, G4)

Question: 在中性提示與等資源條件下，模型是否選擇 Eonvyrt，且強制語言比較是否通過預註冊的正確性/接受率門檻？強制語言比較使用 60 個 cases（40 core/20 maintenance）× 3 model families × 5 matched repetitions（R0–R4）× 2 arms；共有 900 paired blocks / 1,800 arm trials。自由選擇另外使用 60 個 frozen synthetic prompts × 3 families × one choice response（180 choice trials）。自由選擇只衡量這個凍結 cohort 的選擇率/理由，不併入 acceptance 或成本主終點。當前cost/acceptance獨立生成僅屬無paired empirical evidence支持的simulation assumption；成本ratio及cost-per-accepted只作sensitivity/pilot描述，不支援成本優越claim或GO。JSON/Relay及其他消融需要獨立task IDs、seed、預算，不能混成主樣本。模型版本、配對執行次序、bootstrap seed/實作、oracle、工具權限、USD/time cap由T404/T405在結果揭露前鎖定；無法負擔正式樣本即pilot-only/inconclusive，不可改門檻。

T405在首個model call前交付protocol-lock.json及matrix-validation.json；獨立QA按protocol v1.2及validator `eonvyrt.t405.matrix-validation` 1.2.0核對矩陣canonical digest、matrix/lock/report schemas的預期與觀察byte digests，並記錄所有semantic check結果和固定counts。只有protocol lock、每項digest/schema/semantic check及review皆PASS才能開始呼叫；缺檔、mismatch、漏項或非PASS均fail closed。固定10,000個paired task-cluster bootstrap resamples若有任一arm零accepted，相關accepted-denominator metric/CI不可用；不得丟棄或替換，整體E003/T405為INCONCLUSIVE、不得GO。

上述matrix-validation PASS只驗證預註冊protocol/schema，並非call authorization。每個實際model call前，可信runner須從live state產生一筆fresh、簽章且`dispatch_decision=ALLOW`的closed-schema記錄，追加至`benchmarks/results/model-call-attestations.jsonl`；每個model-call ID恰有一筆，record ID與call ID均唯一。Attestation須綁Blueprint task commit/record/schema、private repository及base/write-set commit、T405 attempt、call ID/config、lease ID/epoch/record/scope/base/expiry、current owner-policy ID/digest/revocation sequence/expiry/non-null remaining USD cap、verified provider/model policy、protocol/matrix/lock與精確`matrix-validation.json` PASS artifact digest、全部schema digests、validator source-or-pinned-image/tool digests、runner/workflow identities及digests、review record與active approved reviewer policy、作者/審查者可信credential/signatures及互異principal/角色coverage、完整15項required-check IDs/results及immutable snapshot digest。每個expected/observed commit或digest都要有machine-readable equality PASS；task/attempt、current scope、expiry/revocation、provider、reviewer role、signature freshness、snapshot等live checks亦須PASS。T405 evidence以同一model-call ID關聯並保存attestation與matrix-validation artifact SHA-256，且evidence.schema對T405固定required-check IDs、list digest及全PASS result keys。Attestation簽章只允許Ed25519或ECDSA-P256-SHA256；對duplicate-key拒絕後按RFC 8785 JCS UTF-8 canonicalize完整record（不含`attestation_signature`本身、包含`dispatch_decision`），並加`eonvyrt-t405-call-attestation-v1`及單一LF作domain separator。任何缺失/重複/不符/UNKNOWN/過期/撤銷/不可信、簽章失效、檢查非PASS或snapshot替換均在該次dispatch前DENY；schema shape PASS本身不授權呼叫。Validator名稱/version不能取代實作身份；matrix-validation與protocol lock均須記錄validator source或pinned-image digest及tool digest。

零accepted replicate的結果規則全局適用：固定10,000個resamples中任一resample任一arm為零，整體T405即INCONCLUSIVE，所有GO path（包括接受率改善）禁止；不能因該CI unavailable而切換至另一條GO路徑，也不刪除或替換該resample。成本/接受率獨立生成仍只是沒有paired empirical evidence支持的simulation assumption，故成本及cost-per-accepted僅sensitivity/pilot，不能支持gate或成本優越結論。

## H1–H8 gate / evidence / falsifier map

| ID | Gate and evidence | Falsifier or deferral |
|---|---|---|
| H1 結構化 edits 減少無效修改/重試 | G1 E001/T111；paired JSON vs Relay edit arms，共享 discovery context；invalid edit、accepted rate、repair round/cost。支持需達 benchmark.md 預註冊的改善門檻。 | 未達改善門檻即不支持 H1；Relay 造成 feasibility no-go 時停 G1 或走新 RFC，不稱有益。 |
| H2 dependency slice 降低 context | Deferred；T302是Atlas implementation/feature work，不是EVAL benchmark；T302/T405不產生H2結果或比較。 | 尚無matched baseline、抽樣框、omission falsifier、benchmark acceptance或budget。須先有獨立EVAL task及凍結protocol才可測試；G1跨模組slice和一般化主張仍deferred。 |
| H3 G0 control-plane mutant detection | G0 T006只測T002 policy、T004 lease/effect journal、T005 runner/build evidence及T008 scheduler/provider trust；報七個G0類別的非等價mutant detection和false acceptance。 | 至少70 mutants、每個G0類別至少10；Critical/High false acceptance=0且overall detection≥95%。Matter/Genesis類別排除於T006 score並延至G3 T310/T311/T313。此只支持 frozen G0 fixtures，不支持「減少逃逸缺陷」的一般或G2/G3比較claim。 |
| H4 多 Agent 提升同預算 throughput | G4 不納入主 endpoint；待 G4 後另立有固定總預算的 paired study（單 Agent vs 多 Agent），記 accepted tasks、cost/accepted、latency、handoff、lock/conflict。 | 當前明確 deferred；未完成獨立研究不宣稱 throughput 提升，也不擴並行。 |
| H5 共用語義可跨域 | G4 T401/T407 只驗 SYSTEM core demo；若 G5 選一域，再以該域專屬 contract/fixtures 與成熟 baseline 驗證。 | G4 不支持 UI/Tensor/其他 domain 泛化。G5 未獲獨立批准或某 domain 未選，即 deferred；未過該域契約就否定該域 claim。 |
| H6 新模型可用自我描述冷啟動 | G1 E001/T110/T111；各 frozen model family 的成功率、describe/query 使用量、context bytes、錯誤，只作描述性可行性觀察。 | E001 沒有「無 introspection」對照，不能作 introspection 的因果或增益 claim。若所需資訊無法探索或 pilot no-go/inconclusive，H6 不支持，停在 G1/縮小 Relay；結果只對凍結模型版本。 |
| H7 hardware model + Genesis closure 降低 porting cost | Deferred comparison/claim；G3 E002/T309–T314只做指定QEMU profile的target field/Genesis closure/boot feasibility，不與Rust no_std比較、不估porting cost reduction。 | 沒有matched workload/baseline、metrics、analysis protocol或approved budget，故不得宣稱H7支持。required field unknown/conflicting、closure不可重播、boot mismatch或安全fixture false acceptance皆no-go；real-world generalization和physical hardware亦deferred。 |
| H8 模型自由選時會選 Eonvyrt | G4 E003/T405 的 180 choice trials，與 forced arms 分開；固定選項為 Eonvyrt、pinned Rust baseline、兩者都不偏好、資訊不足/無法選擇。只報每選項次數/占全部已送達 trials 比例與 60-task-clustered descriptive CI；無效/空白計入分母且沒有有效偏好，自由文字理由不評分。 | 若 CI 上界 ≤50%，此 frozen cohort 未呈現偏好訊號；其他結果只屬 exploratory，不解鎖 gate 或 superiority claim。Confirmatory H8 明確 deferred，需另立 protocol、power analysis 並凍結 multiple-comparison policy。 |

## 執行後決策與紀錄

所有 raw trials、失敗、重試、unknown、排除裁定、預算與 report 都寫到指定私有 formal repository task paths；本 public Blueprint 只有 protocol 規格。任何樣本變更、成本擴張、threshold 修正、加入 baseline、promotion from pilot to formal study 都需新的 frozen protocol、scope 和獨立 review。
