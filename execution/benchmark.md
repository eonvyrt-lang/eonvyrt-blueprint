# 研究實驗與基準測試：Eonvyrt 是否值得成為 Agents 首選？

## 1. 預先登記（實驗前鎖定）

在任何正式比較之前，由 EVAL 建立 benchmark protocol digest、model/API version、temperature 或同等配置、runner、工具權限、硬體、編譯 flags、資料及 seed 清單、預算、評估 oracle、排除規則及統計方法。QA 保管 hidden fixtures 於作者無法讀寫的獨立環境；使用 synthetic data，避免隱私及資料洩漏。訓練污染無法完全排除，使用新合成任務和 holdout 變體，公開已知限制。禁止因新語言成績不佳修改隱藏題目或門檻。

## 2. 實驗組、對照組與樣本

| 任務類別 | 比較基線 | 內容（候選，G0 審查後凍結） |
|---|---|---|
| Core/system | Rust stable + Cargo；C/C++ 作第二基線 | checked arithmetic、binary decoder、bounded allocator、state machine、資料結構、CLI |
| 維護/修復 | Rust + 相同測試與任務、必要的 repo context | 修改 contract、跨 module API、修回歸、診斷、版本遷移 |
| Web/UI（G5 選擇 UI 時） | TypeScript strict + 適合的 Vue/React | 表單、事件與 state、無障礙、API payload、錯誤處理 |
| 工具/資料 | Python + type checker/lockfile | 純資料處理、validation、批次工具 |
| GPU/tensor（G5 選擇 Tensor 時） | PyTorch CPU/Triton 或 CUDA 同 hardware | shape、gradient、數值誤差、矩陣/歸約 |
| 多 Agent | 同模型單 Agent、同模型多 Agent | 獨立任務/強依賴任務、衝突、handoff、成本 |

先 24 個任務（16 core、8 maintenance；每類含負例），3 個不同模型家族、每題每組 3 次獨立 seeds；G4 正式擴至至少 60 題（40 core/20 maintenance），模型固定版本、每題至少 5 次；若資金不足先做 pilot，不以小樣本作勝利宣稱。使用匹配比較（同任務/模型/seed/budget），randomize 語言與提示次序。用各語言最成熟、合理的標準工具，不刻意禁用 Rust 的編譯診斷或 TS strict。分開報告兩種 onboarding：同等工具權限與等長文件；各語言原生最佳工具鏈。Eonvyrt 額外提供 self-description/tool API 時需單獨報告，隔離語言 vs 工具效果。另一組只用 Eonvyrt canonical text/JSON vs structured edit API，量測 H1/H2；凍結 spec + proof vs 一般 tests 量測 H3。多 Agent 設固定總預算，非每 Agent 同預算。

## 3. 指標與算式

| Metric | 定義 |
|---|---|
| Accepted success rate | 通過全 hidden required tests + review/constraints 的 trials / 所有啟動 trials（timeout、blocked、budget fail 計失敗） |
| Cost per accepted task | 所有試驗的模型、工具、CI 費用總和 / accepted 數（0 成功則未定義/無限成本） |
| End-to-end latency | 從 task dispatch 到獨立 gate 通過的 wall clock，報中位數/p95，失敗另外標記 |
| Invalid generation rate | 被 schema/type validator 拒絕 edits / all edit attempts |
| Repair rounds | 首次生成到 gate 的 edit/compile/test cycles；失敗保留 censored 資料 |
| Context use | 模型 input tokens、cache tokens、工具回傳 bytes；不同 tokenizer 另列，不直接比原始 token 數 |
| Escaped defects | 盲測後 adversarial/holdout 發現的安全、功能、資源缺陷，按嚴重性及任務報告 |
| False acceptance | 已植入錯誤卻通過 gate 的 mutants / all mutants，等價 mutants 事前規則排除 |
| Runtime / size / memory | 同硬體 workload、相同輸入，預熱後多次測量 median/p95、峰值 RSS、binary bytes；編譯成本另列 |
| Coordination overhead | lock wait、merge conflict、stale retries、handoff bytes、review/agent cost，按 accepted task 正規化 |

保存每 trial：task_id、spec hash、language/toolchain、model version、prompt version、seed、start/end、tokens/rates、tool cost、runner hash、agent_count、result/evidence、failure_category、runtime/RSS。報告 paired bootstrap 95% CI（以 task 為 cluster，避免把 repeated seed 當獨立任務）、原始分布、分層結果，不只平均數；success 差異可採 matched pairs 的分析。失敗未完成計入分母；時間、成本不能只挑成功試驗。若 API model 無 seed 保證則記錄實際可用性與 non-determinism。

## 4. 事前決策門檻（研發假設，非實測）

G4 優先主終點：core/maintenance accepted rate 至少不低於 Rust 5 個百分點以上（non-inferiority margin -5pp），且成本/accepted 至少降低 20% 或成功率提升 10pp；報 CI，若 CI 未支持門檻，結論是未確定而非成功。任何已知 critical 逸出缺陷或安全 regression 直接不放行；必要 conformance 100%。在共同 core workload 上 median runtime 不超過基線 1.20 倍、峰值 RSS 不超過 1.25 倍（研究 prototype 可在 ADR 限定例外，但不得宣稱優於 Rust）。若 G5 選擇 UI，另以功能、a11y、bundle/latency 分開評估，不計入 G4 主終點。多 Agent 只有在總成本/accepted 或 latency 有提升、且成功率不降時才擴容。正式門檻由 G0 EVAL 與 QA 在看到結果前簽核。

若 2 個以上模型對新語言 onboarding 遇到明顯劣勢，優先改善自我描述/API，而非增加語法；若後端性能不足但 graph tooling 有收益，pivot 為通用 Agent IR；若規格成本抵銷收益，縮小 proof obligations 到高風險核心；若無法可靠驗證，終止安全關鍵擴張。

## 5. 可重現產物

`benchmarks/protocol/protocol.md`, `benchmarks/protocol/cases.jsonl`, `baseline.lock`, `runner/`, `results/raw.jsonl`, `report.md`, `failure-taxonomy.csv`, `reproduce.sh`。這些由任務建立，本包不包含假造的實驗結果。每次公開報告要列模型、價格和日期，不能以 2026 結果宣稱未來所有 Agents 偏好。

## 6. v0.2 實驗補充
G1 First Thought 小型 pilot（4 題/模型），G3 First Contact（QEMU bare-metal/Rust no_std 同條件），G4 First Choice 的自由選擇與 paired forced arms 分開。見 experiments.md。G4 預註冊主終點以 core/maintenance 為準；若 60 題、模型/重複次數無法負擔，明示 pilot-only / inconclusive，不能當成 G4 superiority pass。比較 95% cluster CI 是否支持 non-inferiority 及至少一個改善門檻，預先定義多重比較/缺失值處理，避免 post-hoc 選擇有利模型；報所有模型分層與 pooled，不能宣稱所有 Agents 都偏好。G0 需事前估算總 trials × budget；First Choice 自由選擇以可行子集報告，不混入強制組。若額外結構對照無可比性，列限制而不虛構結果。
