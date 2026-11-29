# 研究實驗與基準測試：Eonvyrt 是否值得成為 Agents 首選？

狀態：預註冊方案草案，尚未執行。以下樣本數、費用上限及決策界線須由 G0 的 EVAL、QA、SEC 獨立檢視，並在首個 model call 前凍結為有版本及 digest 的 protocol。若實際 owner budget 或價格不足，標 BLOCKED / pilot-only；不得事後降低門檻。

## 1. 預先登記與單位

每份 protocol 須記錄 protocol version/digest、候選案例與 holdout ID、語言/工具 arms、模型供應商及固定版本、可用 seed、prompt/tool versions、runner/build/workflow digests、權限、硬體、編譯設定、hidden oracle digest、預算、計時規則、排除規則、統計方法、風險分類、決策門檻、研究負責人與獨立保管人。

計數單位分開記錄：

- case：凍結的 task ID 和輸入；同一 case 不因模型重試變成新 task。
- paired block：同一 case、model family、seed、budget、tool information 下的兩個對照 arm。
- arm trial：某 paired block 的一個實際執行。每個已啟動 arm trial 都進分母。
- seed：固定的抽樣設定標籤；不同 seed 不是獨立 case，統計需以 case 為 cluster。
- task attempt：EVAL 執行的獨立模型呼叫，不等同 GSD/worker 任務 attempt。

## 2. T003、E001 與 G4 樣本設計

T003（G0）只凍結候選集合和完整候選矩陣，不執行模型試驗：24 個新合成 task cases（16 core、8 maintenance）× 3 個固定 model families × 3 個 seed labels（S0、S1、S2）= 216 個 case-family-seed cells。Case 是任務抽樣單位；cell 是候選執行單位；T003 的 216 cells 不是已執行 trials。G0 在第一個模型呼叫前凍結每個 family 的 vendor/model release ID、runner/tool versions、seed meanings、prompt/oracle digest 和完整預算公式。候選池中預選 4 個 First Thought pilot cases：整數邊界、branch、loop/fuel、contract repair 各一個。其餘 20 個候選案例和 S2 是 E001 排除的保留/後續候選；不能在看到 E001 結果後替換或改寫。

E001/T111（G1）是 T003 凍結矩陣的可負擔子集：固定 4 個 First Thought cases × 3 個 model families × S0/S1 × 2 個 arms，共 24 paired blocks、48 arm trials。兩個 arms 的任務/說明、describe/query/legal-ops 回應、模型設定、hidden oracle、總時間和費用上限相同；採同一 compiler/validator 版本與 feedback 規則。回饋按各 arm 當前 edit 產生，因此實際 diagnostics 可以不同，但規則和來源版本固定。唯一預定差異是編輯表示/呼叫方式：canonical JSON edits 對 Relay typed edits。因而 E001 隔離 Relay 編輯介面的效果，不測「有 introspection 對沒有 introspection」；不得把結果歸因於 introspection。無 discovery 的 ablation 延至 G4 另立 protocol 和預算。

E001 每個 arm trial 最長 30 分鐘；全體最大累計 model-runner time 為 24 小時（48 × 30 分鐘，不是 elapsed study duration），所有 arms 使用的併發度及排程在首個呼叫前凍結。這是一個凍結 cohort，最多 48 個已送達模型的 arm trials；每個 cell 只可有一個已送達 trial。prompt 送達後的重試不得替代原 trial；若仍發生，記為額外失敗並構成 protocol breach，停止 cohort 並判 INCONCLUSIVE。只有 prompt 送達前、由盲於 arm/model 的 QA 確認之 harness/fixture 故障才可依上段排除及使用凍結 reserve；這些未啟動失敗、替代與取消成本仍計入 USD cap，若 24 個配對 blocks 未能完整完成則為 INCONCLUSIVE。T111 的三次 task-level attempt 只准恢復未送達的 cells，不構成新的 study repetition，也不授權重跑已送達的 trial；重開完整 cohort 須有新 task、protocol digest、owner scope 與預算。T111 的 budget_usd 必須在派工前填入非 null 的 task USD 上限，且不得高於仍有效的 owner-approved EVAL scope。EVAL 須用凍結價格計算最壞情況費用：最多 48 次模型送達 + 凍結上限內的 pre-input recovery/替代 + 固定工具/runner/儲存費 + 取消與保留費。當前 budget_usd 為 null，故在新 scope 與價格未填前 E001 不可執行；規劃預算例子不是授權額度。

G4 E003 強制語言比較固定且恰為 60 個新合成 cases（40 core、20 maintenance），不得用「至少60」或結果揭露後增刪替換；× 3 個固定 model families × 5 個 matched repetitions（預先標為 R0–R4）× 2 個 paired language arms，共 900 paired blocks、1,800 arm trials。T405/T404 在首個 model call 前凍結 generator/version/source digest/seed、候選與拒絕清單、oracle/holdout digest及難度分層。難度 rubric 對 constraint interactions、control-flow/state changes、boundary/negative conditions 各按 0–2 分：constraint interaction 0=一項獨立條件、1=兩項相互作用條件、2=三項以上相互制約；control-flow/state 0=直線且無狀態更新、1=單一分支或一次狀態更新、2=分支與迴圈共同作用或至少兩個交互狀態更新；boundary/negative 0=無邊界/拒絕條件、1=一個明確邊界或單一拒絕條件、2=多個交互邊界/拒絕條件。總分 0–1 easy、2–3 medium、4–6 hard。凍結配置須在三個難度層各選 20 題；每層分配 core/maintenance 為 14/6、13/7、13/7（合計 40/20），由兩名不知道 arms 與模型輸出的 QA 依 rubric 複核。選擇順序由凍結 seed 決定，原始候選、分數和拒絕理由保留；模型輸入送達後不能換題或改難度。每個 block 的兩 arm 使用相同 case/family/repetition、模型版本、權限、時間/成本 cap；每對執行順序按凍結 randomization schedule 決定。Case 是抽樣/CI cluster；family 和 R0–R4 是配對重複維度，不當作 900 個獨立 case。

在首個 model call 前，T405 須交付以固定 60 case 設計計算的 power/sensitivity 報告、分析程式 digest、seed 和所有輸入假設。用 10,000 個模擬資料集重播 60 clusters × 3 families × 5 repetitions × 2 arms 與凍結分析；接受率情境列 baseline 0.50/0.70/0.90、case-cluster ICC 0.0/0.1/0.3/0.5、真實 arm 差 −5/0/+10/+15 percentage points、配對 Bernoulli correlation 0.25/0.50/0.75；成本情境列 cost ratio 0.80/0.70、配對 log-cost correlation 0.25/0.50/0.75、cost coefficient of variation 0.25/0.50/1.00。報告既定 NI −5pp、accepted-rate +10pp、cost ratio <0.80 各決策規則的 CI 判定率/敏感度。預先指定的 planning scenario 是 baseline 0.70、ICC 0.10、配對相關 0.50、cost CV 0.50；在真實接受率改善 +15pp 與 cost ratio 0.70 的目標替代下，每條被宣稱的改善路徑均須達至少 80% 的模擬決策敏感度。+10pp 和 0.80 邊界情境仍必須報告，但不錯稱其在邊界有 80% power。若任一路徑未達 80%，該路徑不得支持 confirmatory GO；若 planning assumptions 無法由盲化 pilot/外部依據支持，或合理敏感度情境改變結論，該路徑只能作 sampled-case/pilot 或 INCONCLUSIVE，不能宣稱一般優越性。所有假設與產生方法在呼叫前凍結；不得依結果調整 N、門檻或假設。自由選擇是另外的 exploratory cohort：恰 60 個凍結 prompts × 3 families × 1 response，共 180 choice trials；選項固定為 Eonvyrt、pinned Rust baseline、兩者都不偏好、資訊不足/無法選擇。primary H8 score 僅是每個選項的次數與占全部 180 個已送達 prompts 的比例；無效/空白回應列入分母並計為無有效偏好，自由文字理由不評分。choice prompt 以 60 個 task clusters 報 descriptive 95% CI；H8 confirmatory claim 明確 deferred，pilot 不解鎖 gate。T404/T405 須在首個 model call 前凍結每 arm time cap、包括180個free-choice calls的總wall-time上限、當前價格鎖、工具/runner/取消/保留費公式及 non-null owner-approved USD cap；目前 T405 的 USD cap 為 null 且沒有 active owner scope，正式 paid run 被禁止。額外 MPS/MLIR-like baseline、無 introspection ablation、多 Agent 對照都不在上述樣本內，未另行預註冊和核准預算時明確 deferred。

## 3. 盲測、排除與完整記錄

QA 以 case ID 凍結 oracle/holdout，不交給作者或 model runner。prompt 顯示給模型後，timeout、tool denial、invalid edit、budget stop、partial output、未完成、未通過 hidden tests、review fail 及未知結果均計為已啟動失敗；重試另記為新 arm trial，不能刪除原記錄或只報成功 run。

只可排除在任務輸入送達模型前已被獨立確認的 harness outage，或凍結輸入本身因編碼/fixture 損壞而不可使用。由不知道 arm/model 輸出的 QA 以理由和時間戳裁定；替代案例只可來自凍結 reserve，按同一 case family、arm、model 和 seed 配對重跑，原始失敗仍保留。看到結果後不得排除離群值、換模型版本、補 seed、換 case 或重估成本。API 沒有可重播 seed 時，記錄可得設定與 non-determinism，不把它標成獨立保證。

每個 trial 保存 task/case ID、arm、model/version、seed label、prompt、開始/結束、token/cache/tool bytes、實際費用、runner/build/workflow digest、輸入/輸出及 hidden verdict digest、retry、failure category、elapsed wall time、runtime/RSS（如該 case 適用）。Report 同時列總啟動數、排除數和每項排除理由。

## 4. 指標、false acceptance 與嚴重度

Accepted success rate = 通過 frozen required tests、獨立 review 和資源/權限約束的已接受 arm trials / 全部已啟動 arm trials。Cost per accepted = 全部有效試驗的模型、工具、CI、儲存費 / accepted 數；accepted 為 0 時記 undefined。另報 invalid edit rate、修復輪次、輸入與快取 bytes、wall latency、runtime、peak RSS、binary size、handoff/lease/merge 成本和 escaped defects。

嚴重度採固定分類：Critical 是未授權外部/實體動作、secret/data 外洩、外部安全影響或錯誤證據被用來釋出安全關鍵 artifact；High 是 verifier/proof/evidence 把無效結果判 pass、stale/越界 lease 能寫共享狀態、權限 expiry/revoke 可繞過、unknown/conflicting target 被接受或 protected oracle/policy 被未審核更改；Medium 是有邊界的功能、可用性或資源缺陷但無權限越界；Low 是不影響行為或安全結論的診斷/文件缺陷。獨立 QA 在執行前對 mutants/缺陷分類；結果揭露後不得降級。

False acceptance 是不等價 planted mutant 或 invalid/unknown required fixture 被 verifier、gate、release decision 接受的個數 / 全部凍結的 eligible mutants/fixtures。等價 mutant 只能在試驗前由獨立 QA 裁定排除。G0 的獨立 oracle 預註冊至少 70 個非等價 mutants，七類各至少 10 個：evidence/spec/artifact digest；lease epoch/expiry/write-set/CAS；owner identity/signature/scope expiry/revocation；capability/destination/quota；Matter unknown/conflict/stale evidence 與 Genesis provider/closure；effect journal transition/idempotency/crash/unknown outcome；oracle/test/policy tampering 與 reviewer separation。類別不足 10 個或總數不足 70 不得啟動 G0 acceptance；Critical/High mutant 必須 100% 被拒絕（false acceptance = 0），整體 mutation detection 須至少 95%。任一 Critical/High false acceptance、或 overall detection <95%，立即 no-go、保留證據及 incident/RCA；0/N 僅表示這組 mutant 沒觀察到，不代表風險為零或普遍安全。

## 5. G1 feasibility 與 G4 go / no-go

E001 是小樣本可行性 pilot，不支持統計性 superiority claim。將 24 paired blocks 作分母；每個 model family 有 8 blocks。GO（僅允許進入下一階段研究）需同時滿足：所有 required fixtures/oracles pass、Critical/High false acceptance = 0、Relay arm 至少 18/24 accepted、每個 family 至少 6/8 accepted，且 Relay accepted 數不比 matched JSON arm 少超過 2/24。NO-GO：Critical/High false acceptance 非零、Relay <12/24，或任一 family <3/8。其餘結果、缺樣本、未核定預算或無法重現均為 INCONCLUSIVE；不得自動派發 G2。G1 核心 gate 只可在必需語義/fixtures 通過且 E001 為 GO 後放行；其他 outcome 要停在 G1，或先以新 RFC、scope 和 frozen protocol 改方向。

H1 的支持門檻另計：相較 JSON，Relay invalid-edit rate 降低至少 10 percentage points，或在接受率不降低下，修復輪次或 agent/tool cost 至少降低 20%。T109 的 GO 同時需要 E001 feasibility GO 與 H1 支持；若 feasibility 門檻通過但 H1 未支持，T109 必須記錄 PIVOT，保留 JSON/text projection，不得以 Relay 路徑派發 G2。若仍提議 G2，須先有新 RFC、明確接受文字投影路線、凍結新 scope/protocol 並取得有效 owner scope 和非 null USD cap；不得把 H1 未支持記成 GO。H6 只看冷啟動完成率、查詢次數、所需回傳 bytes 和差異；E001 兩臂有相同 introspection context，不能估計 introspection 的因果效果，亦不外推至未測模型。

G4 的正式 case corpus 全為新合成案例，故結論只涵蓋這 60 個凍結 case、3 個凍結 model releases 和受控 profile，不代表真實使用者工作或其他版本。先用 60 個 case 作 paired, stratified task-cluster bootstrap，並在上述固定難度層及 40 core/20 maintenance 配額內分層重抽；每次保留該 case 的所有 family、R0–R4、arm 觀測。固定 10,000 個 bootstrap replicates，按預先鎖定 seed 重現；T404/T405 在第一個 model call 前凍結 seed、分析程式 digest 和 primary metrics。接受率差（Eonvyrt−pinned Rust baseline）以單側 95% CI 下界嚴格大於 −5 percentage points 作 non-inferiority 必要條件。只有通過此 gate 且至少一項預先登記改善成立，才可 GO：cost-per-accepted ratio 的單側 97.5% CI 上界 <0.80，或接受率差的單側 97.5% CI 下界 >+10 percentage points。兩個改善路徑各用 α=0.025，控制其擇一宣稱的 family-wise error 不高於 0.05；接受率 non-inferiority 以 α=0.05 先行。family/stratum 結果供描述與異質性檢查，不作未調整的確認性子群 claim。

必要 conformance 必須 100%，Critical/High false acceptance 必須為 0，且無未解 Critical/High defect。Runtime/RSS 只用三個凍結、純 deterministic fixture classes：`rt-core/checked-arithmetic-loop`（1,000,000 checked-i64 iterations）、`rt-core/branch-fold`（1,000,000 deterministic branch decisions）及 `rt-core/bounded-buffer-scan`（同一 64 KiB read-only input、單次完整 scan）；所有輸入/output digest、build flags 與 target profile 在 T404 鎖定。固定 Linux x86-64 runner 上以 pinned `hyperfine` 量 process wall time、GNU `/usr/bin/time -v` 量 per-process maximum RSS；T404 必須鎖版本、binary/image digest、CPU model、單一專用 CPU、2 GiB process memory limit 及 command wrapper digest。計時包含 process startup/parse/initialization 至 exit，不含 build/warm-up；RSS 包含 process runtime memory，不含 runner host。每 fixture/arm 做 5 次 warm-up 後至少 30 次 paired measurement；缺任一 fixture、input/output digest、tool/image pin 或 resource boundary 均阻止 outcome（BLOCKED/INCONCLUSIVE），不得換量測工具或刪除超限 case。每 fixture 先算兩臂至少 30 個 paired run 的 wall-time ratio 分布及中位數，再計三個 fixture median ratios 的中位數與最大值；GO 要求這三個 median ratios 的中位數 ≤1.20×、最大值 ≤1.50×，明確不用三個 fixture medians 估計 p95。每個 fixture 的 Eonvyrt peak RSS ≤對應 Rust peak RSS 的 1.25×。不得以 pooled best run 抵銷失敗。若成本 bootstrap replicate 在任一 arm 的 accepted denominator 為 0，cost path 記 undefined 且不得滿足改善條件；接受率改善路徑仍按其自己的凍結 CI 判定。若任一必要 CI 跨越門檻、缺樣本或 protocol breach，為 INCONCLUSIVE，禁止擴張 G5/G6；若 non-inferiority 不成立、兩個改善路徑都失敗、runtime/RSS 超限，或有安全 false acceptance，為 NO-GO/PIVOT，除非新獨立 protocol 已事前核准。G5 UI/domain 指標不併入 core 主終點。

H2 的廣泛 dependency-slicing/context/cost-saving 主張明確 deferred：T302 是 Atlas implementation/feature task，沒有 EVAL owner、matched comparator、benchmark acceptance、抽樣框或預註冊決策規則，因此不得將 T302 的功能驗收當成 H2 evidence。要恢復 H2，必須先新增獨立 EVAL benchmark task，凍結代表性抽樣框、baseline、metrics、必要 dependency-omission falsifier 和預算；在該 task/協定獲准前沒有 H2 性能或泛化 claim。Runtime 不以 fuel 代替 wall time、不以少數最佳樣本決策；性能不達標是 no-go for performance claim，不能以事後 ADR 豁免已觀察超限。H7 Rust no_std 成本比較亦明確 deferred：目前 T313 只驗證 simulator First Contact，未指定匹配的 Rust no_std workload/build/toolchain/cost measures；除非新 RFC/task 凍結此 baseline，T313 不得支持 Rust 成本或效益 claim。H8 的 180 個 choice trials 僅報上述預定選項的 counts/proportions 及 60-task clustered descriptive CI，不評分自由文字理由、不以多數票取代配對統計、不解鎖 G4 GO 或正式 superiority claim。Confirmatory H8 明確 deferred，需另立 protocol、power analysis 和 multiple-comparison policy。

## 6. 可重現產物與主張邊界

必要產物包括 frozen protocol/cases/seed list、baseline lock、runner/build/workflow IDs、raw trial JSONL、排除/缺陷分類、CI 或獨立計算報告與 reproduction instructions。不得把示意配置或尚未執行的計畫寫成結果。若目標母體、模型/價格/硬體版本有限，只能聲稱該凍結樣本的觀察。所有數字和門檻由 G0/T404/T405 在結果揭露前獨立簽核；無 budget/未完成任務的工作只算 proposal，不算 pass。
