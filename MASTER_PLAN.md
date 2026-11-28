# Eonvyrt — Machine-Native Computational & Engineering System
## 多 Agents 協同研發執行計畫書 v0.2.0

**2026-11-28 | 研發基線，未實作 | 繁體中文 / machine-readable contracts**

> Built by Intelligence. Bound by Truth.

## 1. 使命與邊界
Eonvyrt 是一門結構原生、數學語義明確、面向自主 AI 工程的系統級語言及其工程基礎設施。程式的權威本體不是人類手寫的文字，而是受型別與契約約束的版本化結構。Agents 直接查詢、建構、驗證及修改結構；Forge 將其降階至現有機器指令、Wasm 或其他目標；Matter 描述目標硬體及未知資訊；Genesis 依目標需求組合必要的執行環境。Proof 管理獨立可重播的證據；Atlas 提供依賴索引；Relay 是機器操作協定；Bench 量測效益。人類不必閱讀原始碼，但必須能審查需求、證據、權限與風險，並可終止部署。

不是直接讓 LLM 吐 0/1，也不是無形式規則的「無語言」。語法不必是文字；結構、型別、運算及可觀測語義仍必須精確。低階能力是可達到的目標，不要求所有工程都以低階指令建模。硬體本身仍須有運算能力；未知電路不能憑空推知；裸機不需通用 OS，但仍需啟動與必要 runtime。願景不等同首版承諾，Eonvyrt 的存在價值由成果決定而非取代現有語言。

北極星：在同等需求、硬體、測試、權限與總預算下，提升獨立驗收成功率並降低每個成功任務的總成本。首個研究產品是小型可驗證語言與 Agent 結構操作，而不是全域平台。G0–G4 是初期可行性計畫；G5、G6 另行批准。Blueprint v0.2.0 不是 compiler/EVIR 版本，也不代表語言已發布。

## 2. 識別與外部狀態
正式名稱 Eonvyrt；品牌 `eonvyrt`；CLI `eonvyrt`、短名 `evc`、`.evy`、EV0、EVIR、Forge、Proof、Atlas、Relay、Core、Bench，新增 Matter 與 Genesis（內部工作名稱）。`eonvyrt-lang.org`、`github.com/eonvyrt-lang`；正式 Eonvyrt 實作專案 `eonvyrt-lang/eonvyrt` 與 Blueprint 是不同專案，正式專案維持 private。Blueprint 是獨立規劃專案，repo 身分為 `eonvyrt-lang/eonvyrt-blueprint`。此前 Cloudflare 已回報網域 active、轉寄規則啟用；使用者已建立 GitHub 組織。DNS 同步/實收、GitHub App 授權及正式主 repo 狀態未重新驗證；不重複建立外部資源，不在包中保存私人地址、憑證或帳戶 ID。T001 核對外部名稱/registry/商標；不擅自改名。見 identity.md。

## 3. 研究依據與可證偽假說
原 v0.1.1 的 54 筆來源登錄、語言與 AI 風險研究完整保留，v0.2 新增 29 筆來源記錄（含重核重要既有來源）。研究範圍是公開資料抽樣；不代表全網普查、所有 URL 重訪或獨立實驗。MPS 2026.1 已能讓 Agent 直接改 AST [S55,S81]，MLIR/CIRCT 已有多層 IR [S61,S62,S77]，Sail 已提供形式 ISA 模型 [S56]，SVD/DT 具硬體描述先例 [S57,S58]，Unikraft 與 Rust no_std 已有選配 OS/裸機能力 [S60,S69,S82]。不是單項發明優先權競賽。AlphaProof Code、CompCert、Alive2 提供分層驗證先例 [S65,S68,S78]，不能直接轉移保證。詳見 research/03-frontier.md。

| ID | 假說 | 反證與量測 |
|---|---|---|
| H1 | 結構化生成可降低無效 edit/重試 | 同 EV0、同模型、JSON vs Relay，無收益則改 API 或保留文字 projection |
| H2 | 查詢式依賴切片降低上下文 | 相同 task，計 input/cache bytes、延遲及錯誤遺漏 |
| H3 | 獨立證據與 capability 降低逃逸缺陷 | mutation/hidden oracle，不以 proof 數量取代缺陷率 |
| H4 | 多 Agent 提升可分解工作吞吐 | 同總成本單 Agent 對照，重試/鎖成本計入 |
| H5 | 共同語義能跨域 | G4 SYSTEM；G5 選定一域比基線，未選域不得宣稱支持 |
| H6 | 新模型可透過 self-description 冷啟動 | First Thought，測工具探索、查詢成本、模型差異 |
| H7 | 硬體模型與環境組合可降低移植成本 | First Contact，同 QEMU target 比 Rust no_std，保留 firmware/linker 假設 |
| H8 | Agents 在具備自由選擇時會選 Eonvyrt | First Choice，自由選擇與強制語言實驗分開；選擇不等於效率 |

## 4. 架構與責任分離
```mermaid
flowchart TD
 A[Agents] --> R[Relay typed operations / Atlas index]
 I[Intent + approved policy] --> M[Engineering Model]
 R --> M
 M --> G[EVIR authoritative typed CFG]
 G --> V[EV0 semantics + validator]
 M --> P[Proof / independent evidence]
 V --> F[Forge lowering]
 T[Matter target + provenance] --> F
 T --> N[Genesis environment closure]
 M --> N
 F --> L[Link / image]
 N --> L
 L --> P
 P --> X[Authorized emulator / runtime]
 X --> E[Trace / measurements]
 E --> R
```
Engineering Model 是關聯不同 artifact 的 manifest，並不是把需求全文、證明與硬體全部塞進可信核心。EV0 語義、EVIR 表示、target descriptor、編譯器 build、政策、契約與證據各自版本化、分別 hash。Atlas 索引可重建。G1 用受限 canonical JSON，不需要自訂文字 parser；G1 Relay 單 session；G3 多 session CAS。選擇 JSON 是可驗證的 bootstrap 假設，不是永久格式。首版使用 Rust workspace / Lean formalization；後端採 direct Wasm emitter、既有 native backend 或受限 LLVM/Cranelift 方案，G0 比較並 pin。MLIR 用於後續複雜方言時再決策，不在 G1 強制引入整套依賴。

## 5. 階段與 Gate（不可跳過）
| Gate | 範圍與放行證據 | 明確不做 |
|---|---|---|
| G0 / Foundation | T007；威脅模型、版本鎖、CI/harness 實測、獨立 oracle、研究選型與預算 | 實作整套語言 |
| G1 / First Computation | T109；純整數/布林/CFG、型別驗證、參考直譯、Lean 純片段、最小 Relay、First Thought pilot；1,000 seeded cases | heap、GC、泛型、async、裸機 |
| G2 / Native Execution | T210；region/ownership/effect/capability，Linux x86-64/Wasm bounded native，ABI/profile，10,000 差分例且未解 mismatch=0 | 生產級 FFI、任意 raw pointer、多執行緒 |
| G3 / First Bare Metal | T308；持久交易與安全測試、Matter、Genesis、限定 RV64I QEMU virt、First Contact、target ledger | 真機燒錄、任意硬體辨識、通用 OS |
| G4 / Agent Superiority Experiment | T407；SYSTEM demo、60 正式題、三模型家族、First Choice、遷移與 alpha go/pivot/stop | UI/Tensor 全支援、所有 AI 首選宣稱 |
| G5 / Engineering Expansion | T501 後單一分支；T508–T511 之一；對照基線、可重播證據 | 同時開四分支、高風險實機部署 |
| G6 / Self-Hosting | T601–T603；另立授權，獨立 bootstrap / replay / rollback | 自行改寫可信核心並自行驗收 |

先 G1 檢驗冷啟動是否有基本效用，若 First Thought 失敗則優先縮小介面或 pivot，不為了追求裸機而掩蓋核心失敗。G2 後可評估 G3 的 RISC-V 試點是否具資源；任何縮減必須走 RFC，不能以跳過 gate 冒稱完成。G3 的機器碼證明小實驗若 unknown，僅可 release tested scope，不宣稱 proven；必需安全與功能測試仍須通過。G4 未達正式門檻只可發布明確標示的實驗成果，不可宣稱達到優勢或自動擴張。G6 可在 G4 後單獨批准，不依賴任意 G5 分支完成；G5/G6 預設未批准。

## 6. 多 Agent 研發控制面
12 角色保持原設計：ORCH、ARCH、FORMAL、IR、BACKEND、RUNTIME、AGENTAPI、QA、SEC、EVAL、DOMAIN、RELEASE。角色不等於 Agent 數或授權身份。G0 先用 1 個隔離執行器及獨立 reviewer 做驗收，然後 2–4 workers，只有在證據顯示吞吐改善時擴到 8。T004 應實作 lease、epoch、預算、crash/replay；T005 建獨立 runner。排程器權威事件狀態與 Git working tree 分離；lease 保護共享提交，worker 本地隔離不得持有整合憑證。所有者設定 project scope、預算、release policy 與實體操作權限，不參與程式撰寫。符合預先核准範圍且通過獨立 evidence gates 的 release 由 RELEASE role 執行，不逐次要求 owner 簽核；超出 scope 的發布、部署及實體操作另行授權。任務依據 execution/tasks.json（62 項；含互斥選項）、gates.json、WORKFLOW。每個任務具 write_set_repository、write_set、dependencies、requirements、deliverables、acceptance、reviewer、bounded attempts。現有任務的 write_set_repository 均指向獨立 private eonvyrt-lang/eonvyrt repo；本 public Blueprint 保存計畫及規格文件，絕不作為 execution write_set 的 fallback root。正式 repo 不可存取或驗證時，任務 BLOCKED。不得自行更改驗收、越權、以 majority vote 作證明。

## 7. 成本、資源與容量
先批准 G0，未核准成本=不派工。以下是規劃分配，不是報價/承諾：G0 10%、G1 25%、G2 20%、G3 20%、G4 15%、reserve 10%。例如 US$5,000 上限為 $500/1250/1000/1000/750/500；G5/G6 另計。初始容量窗口可估 2/4/6/6/6 週（總 24 週）但以實際 throughput 與 gate 成果重估，非完成預測。每次 attempt 最大 90 分鐘、3 次、15 分鐘無進展停止；lease/heartbeat 見 workflow。模型、cache、工具、CI、儲存、電力及獨立驗證成本均計；80% 告警，100% 停止新工作且保留取消與收尾預算。並發必須先原子 reserve 成本，不能每個 worker 以為可使用全部剩餘金額。未知費率禁止 paid dispatch。實驗若負擔不起正式樣本，記 pilot-only，gate 不宣稱達標。

## 8. 獨立證據、驗收與退出
R01–R24 參照 constitution；追溯矩陣是任務覆蓋，不等於已達成。證明的假設/結論與 artifact digest 綁定；Lean kernel、parser、編譯器、OS/firmware、ISA、物理假設及 CI 皆有 TCB ledger。所有必要 conformance=100%；禁止 known critical/high regression；任何 proof unknown 不能算 proven。G4 依預註冊主要指標（non-inferiority -5pp 且成本改善≥20% 或成功率提升≥10pp，配合 CI），core runtime≤1.20× / RSS≤1.25×（事前可另限定研究例外，不可勝利宣稱）。具體統計與分支決策見 benchmark、experiments、stop-conditions。若 graph 有收益但 native 無優勢則 pivot 為 Agent IR；若圖 API 無收益則維持文字 projection；若證據鏈不可信就暫停，不以增加 Agents 解決。

## 9. 工程擴展與安全
SYSTEM、WEB/UI、TENSOR、REALTIME、ROBOTICS、INDUSTRIAL、PHYSICS、CIRCUIT、AEROSPACE、MEDICAL、SEMICONDUCTOR 是願景，不是現成功能。保留 SI unit、時間、誤差、故障模型、hazard、安全 envelope、認證追溯等專域規格；共用 evidence/contract 不強行共用 opcode。G3 只在虛擬硬體；Matter unknown/矛盾 fail closed；不自動掃描、連線、試電、燒錄陌生板。G5 亦只模擬，真實醫療、航太、工控、重機及光刻設備需獨立工程責任、適用規範、授權、HIL、實體安全回路及認證。軟體 proof 無法保證物理模型真實。

## 10. 發布、供應鏈、自舉
Blueprint 維持為獨立規劃 repository；正式 Eonvyrt 實作專案是另一個 repository 並維持 private，不得合併為 monorepo 或因 Blueprint 公開而公開。Blueprint 內容依 root `LICENSE` 採 Apache-2.0；此授權依據是 owner 於 2026-11-29 確認其有權授權這些 Blueprint 內容，並表示計畫由 agents 產出。此範圍不含正式 private 專案；外部連結或引用內容仍依其自身條款，引用不轉移第三方權利。當日追蹤內容盤點未發現需要獨立 NOTICE 的第三方來源成品，因此未新增 NOTICE。CI 無外網、無長效 secrets；broker allowlist 與 lock/digest；SBOM、簽章、可重現建置、獨立 oracle。語義與交換格式、dialect、profile、compiler build 分離版本；stable opcode 不重用；未知 schema 只 inspect，拒絕 execute；保留可稽核 projection。G6 重寫自身工具鏈的部分組件並交叉比較；不可撤除舊信任根、修改驗收以通過。未來 1.0 至少兩個相容版本與遷移演練、公開 conformance、安全通報；0.x 破壞性變更也需 ADR/RFC。

## 11. v0.2 接手與限制
使用者確認研發仍未開始，並要求 v0.2 替代舊包。本包重整舊 46 項任務，保留既有 ID（3 個被替換，映射在 migration.json），其餘新增；所有 status BACKLOG，未帶入任何外部已完成狀態。先驗證包，再與已接手 Agent 確認是否已有 commit/lease/evidence；不能覆蓋其工作。若有進展，由 owner 決定遷移，逐項對照，停止 stale dispatch。沒有修改 GitHub、Cloudflare 或其他服務。本版自主決策包括 Matter/Genesis、RV64I 虛擬目標、分支互斥、早期 Relay、成本示例、初期 gate 與研究門檻。研究依公開搜尋摘錄與部分既有資料，非逐篇完整論文審查、非效能或安全實測。計畫檢查不是 compiler、scheduler、proof 或真實硬體驗證。詳見 VALIDATION.md、CHANGELOG.md。
