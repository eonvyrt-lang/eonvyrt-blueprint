# 02｜前沿多 Agents 研發方法與證據

## 1. 研究發現與導入決策

| 研究/案例 | 可吸收做法 | 證據限制 | 本計畫落點 |
|---|---|---|---|
| Anthropic 2026-02-05 C compiler [S21] | 16 Agents、隔離容器、Git 任務鎖、可機械判斷的測試、專長分工 | 約 2,000 sessions、US$20,000 是該研究成本，不是新語言估價；原型有侷限，C 有既有編譯器及測試 oracle | lease/CAS、分離 oracle、工作區與小步提交；不採無限 loop |
| OpenAI Harness Engineering 2026 [S22] | 讓 repo 可被 Agent 查詢、操作、觀測；規格入 repo、機械化架構規則 | 團隊經驗，不代表所有專案吞吐 | AGENTS.md 短入口、結構化證據、可觀察 CI |
| OpenAI Symphony 2026-04-27 [S23] | 任務 tracker 作控制面、DAG dependencies、每任務 workspace、重啟與 workflow 文件 | PR 增長是特定團隊自述；參考實作不等於 production 平台 | `tasks.json`、`WORKFLOW.md`、deterministic scheduler |
| GitHub Spec Kit [S24] | constitution → spec → plan → tasks → analyze → implement → converge | 工具不能取代驗證；各專案須選擇規格持久化 | 規格為永久語義來源，task plan 是衍生物 |
| MAST/NeurIPS 2025 [S25] | 系統設計、Agent 失調、驗證與終止三類失敗 | 既有框架與樣本；非所有未來 Agents 的估計 | 任務狀態機、獨立驗收、資源限制與停止 |
| Google scaling agents 2026 [S26] | 多 Agent 對可並行工作有利，序列工作可能退步 | 180 configurations、四類 benchmark，不是 compiler 實驗 | 依 DAG 寬度/衝突自動調整並行度；單 Agent baseline |
| AlphaProof Code 2026-11-10 [S16] | 規格經核准，Lean 模型與多 prover agents，證明由獨立 checker 裁決 | 特定 Signal 安全性質與 AArch64 模型；不是完全自主規格，也非任意軟體無 Bug | `spec/verification.md` 的 spec/prover/gate 三分離、後端證明研究 |
| Google Antigravity /teamwork 2026-11 [S33] | 平行提出候選，獨立 falsifier：測試、Lean、模擬器及硬體計數器 | 研究自述、非同一 benchmark 的比較 | 專家候選分支、只選經驗證/度量者 |
| USENIX 2025 package hallucination [S19] | 查真實套件、鎖定依賴、掃描供應鏈 | 特定模型、語言和提示樣本；頻率不可外推 | Agent 無網下載，registry broker、lockfile |
| 2026 coding-agent misalignment [S20] | 關注需求、規則、操作界線、真實回報 | 預印本；以使用者可見反饋識別，不涵蓋所有隱性錯誤 | 事件證據、review 可拒絕、禁止無根據成功 |
| METR 2025/2026 [S34] | 計入完整人工/工具時間與選樣偏誤 | 2025 研究在特定熟悉 repo 中發現約 19% 變慢；2026 更新說新樣本偏差令效果難估 | 成本/正確率皆事前註冊，禁止只比 lines of code |
| Type-constrained generation / ChopChop [S35–S36] | 生成期以型別/語義約束限制候選 | 不保證符合人類需求；支援的語言子集、計算代價有限制 | 結構化 edit API，型別候選服務，A/B 自由文字 |

## 2. 研發協作的三層模式

- 控制面：固定規則排程、原子 lease、预算、快照、重試、狀態機。Agent 可以提出計畫，不能替代執行權限規則。
- 工作面：可變的專門 Agents，讀最小可充分上下文，在獨立工作區提出 patch/證明/實驗。禁止共用可寫工作區及長期任務占用。
- 證據面：獨立 checker、CI、fuzz、formal model、測試 oracle、policy engine。Agent reviewer 提供可查證反例，工具結果優先於宣稱。

針對探索型問題，允許多個 Agent 提出替代方案；對憲法、核心語義、opcode ID、ABI、release 這類共享界面，採單一變更作者、串行 RFC 與獨立 review，並由 project-level policy 規範核准範圍；符合既定 release policy 與 evidence gates 的 release 不逐次要求 owner 簽核。對 QA、fuzz、proof search、文檔和各獨立後端，可 fan-out，最後集中整合。不要以固定 16/100/1000 個 Agent 作 KPI。

## 3. 計畫書必須可執行

願景文件不足以避免 AI 漂移。每個工作單元需有 frozen requirement hash、write-set、依賴結果、預期產物、獨立驗收、時間/金額預算、審查身份、阻礙和 checkpoint。各階段的 input/output 應以機讀 schema 限制。每個 gate 都有 negative tests，尤其是 compiler 自身的 oracle 與證明通道。所有重要決策使用 ADR；刪除、改弱測試或規格不屬一般 implementation task。

採用永久規格 + 可重建任務 DAG，而非任意一份聊天記錄成為 SSOT。開發可完全由 Agents 產生程式與證明，但「誰批准目標、資金、資料與實體設備權限」是獨立治理問題；本計畫不把 100% AI coding 誤稱為 100% 無責任主體。

補充來源：AGENTS.md [S47]、SLSA provenance [S48]、TreeCoder [S52]、2026 多 Agent 溝通失敗預印本 [S53]、metaswarm 開源協作框架 [S54]。這些可供實作者調查其具體版本，不代表本計畫已整合或執行這些工具。
