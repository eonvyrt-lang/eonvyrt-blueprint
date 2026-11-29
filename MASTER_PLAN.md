# Eonvyrt — Machine-Native Computational & Engineering System（長期願景）
## 多 Agents 協同研發執行計畫書 v0.2.0

**2026-11-28 | 研發基線，未實作 | 繁體中文 / machine-readable contracts**

> Built by Intelligence. Bound by Truth.

## 1. 使命與邊界
Eonvyrt 的起點是一門 AI programming language，核心定位是 AI-native programming language，目前規劃層級是 AI-native systems programming language。Machine-Native Computational & Engineering System 是長期願景，不是目前產品能力。程式的權威本體不是人類手寫的文字，而是受型別與契約約束的版本化結構；Agents 可在核准範圍內查詢、建構、驗證及修改結構。G0/G1 只研究窄範圍軟體語言契約與 Agent 介面；韌體、機器人與工業系統、物理、電路、半導體及更廣泛工程屬後續願景，須另有 scope、證據及 gates。Forge、Matter、Genesis 等架構方向不代表上述能力已實作。人類須能審查需求、證據、權限與風險，並可停止部署。

不是直接讓 LLM 吐 0/1，也不是無形式規則的「無語言」。語法不必是文字；結構、型別、運算及可觀測語義仍必須精確。低階能力是可達到的目標，不要求所有工程都以低階指令建模。硬體本身仍須有運算能力；未知電路不能憑空推知；裸機不需通用 OS，但仍需啟動與必要 runtime。願景不等同首版承諾，Eonvyrt 的存在價值由成果決定而非取代現有語言。

北極星：在同等需求、硬體、測試、權限與總預算下，提升獨立驗收成功率並降低每個成功任務的總成本。約十年目標是假設 Agent 會在合適專案中優先選擇 Eonvyrt；這是待測假說，不是保證、目前能力或 first/only claim。首個研究產品是小型可驗證語言與 Agent 結構操作，而不是全域平台。G0–G4 是初期窄範圍軟體可行性計畫；G5、G6 另行批准。Blueprint v0.2.0 不是 compiler/EVIR 版本，也不代表語言已發布。

## 2. 識別與外部狀態
正式名稱 Eonvyrt；品牌 `eonvyrt`；CLI `eonvyrt`、短名 `evc`、`.evy`、EV0、EVIR、Forge、Proof、Atlas、Relay、Core、Bench，新增 Matter 與 Genesis（內部工作名稱）。`eonvyrt-lang.org`、`github.com/eonvyrt-lang`；正式 Eonvyrt 實作專案 `eonvyrt-lang/eonvyrt` 與 Blueprint 是不同專案，正式專案維持 private。Blueprint 是獨立規劃專案，repo 身分為 `eonvyrt-lang/eonvyrt-blueprint`。此前 Cloudflare 已回報網域 active、轉寄規則啟用；使用者已建立 GitHub 組織。DNS 同步/實收、GitHub App 授權及正式主 repo 狀態未重新驗證；不重複建立外部資源，不在包中保存私人地址、憑證或帳戶 ID。T001 核對外部名稱/registry/商標；不擅自改名。見 identity.md。

## 3. 研究依據與可證偽假說
原 v0.1.1 的 54 筆來源登錄、語言與 AI 風險研究完整保留，v0.2 新增 29 筆來源記錄（含重核重要既有來源）。研究範圍是公開資料抽樣；不代表全網普查、所有 URL 重訪或獨立實驗。MPS 2026.1 已能讓 Agent 直接改 AST [S55,S81]，MLIR/CIRCT 已有多層 IR [S61,S62,S77]，Sail 已提供形式 ISA 模型 [S56]，SVD/DT 具硬體描述先例 [S57,S58]，Unikraft 與 Rust no_std 已有選配 OS/裸機能力 [S60,S69,S82]。不是單項發明優先權競賽。AlphaProof Code、CompCert、Alive2 提供分層驗證先例 [S65,S68,S78]，不能直接轉移保證。詳見 research/03-frontier.md。

| ID | Gate / evidence | Falsifier / deferral |
|---|---|---|
| H1 | G1 E001/T111 paired JSON vs Relay edit arms; fixed-denominator invalid-edit incidence, accepted rate, repair rounds/cost | `invalid-edit incidence = delivered trials with ≥1 rejected edit / 24 assigned trials per arm`; timeouts/no-output remain nonaccepted in the 24-trial acceptance denominator; prompt-delivered retry is a protocol breach and makes the cohort inconclusive. Formulas/repair aggregation are identical across arms. T109 GO requires feasibility GO and a predeclared improvement; unsupported H1 means PIVOT to JSON/text projection and no Relay-path G2 dispatch. |
| H2 | Deferred: T302 is Atlas feature work, not an EVAL benchmark and has no matched comparator or benchmark acceptance | T302/T405 produce no H2 comparison/result. No dependency-slicing/context/cost-saving claim until a separate EVAL task freezes a sampling frame, baseline, omission falsifier, metrics, decision rule and budget; G1 multi-module slicing remains deferred. |
| H3 | Narrowed to measurable G0 T006 detection on 70 non-equivalent mutants of T002/T004/T005/T008 control-plane artifacts and behavior, ≥10 in each of seven G0 categories | Critical/High false acceptance=0 and overall detection≥95%; Matter/Genesis categories are excluded from T006's denominator/score and deferred to G3 tasks. This claim applies only to frozen G0 fixtures, not general safety or later G2/G3 mitigations. |
| H4 | Separate fixed-total-budget single-vs-multi-agent study after G4, with accepted tasks/cost/latency/lock overhead | Deferred; no throughput claim or concurrency expansion without that study. |
| H5 | G4 T401/T407 assesses SYSTEM only; a selected G5 domain gets its own contract, fixtures and mature baseline | Other domains and unselected G5 branches remain deferred/unsupported. |
| H6 | G1 E001/T110/T111; descriptive cold-start success, query count, bytes and per-family results for the frozen model cohort | E001 gives both edit arms identical introspection context, so it cannot estimate introspection's causal effect; no GO means stop/revise G1. |
| H7 | G3 E002/T309–T314 is simulator feasibility only: sampled QEMU field/closure/boot evidence; no porting-cost comparison or H7 cost-reduction result | Rust no_std comparison and the H7 porting-cost reduction claim are deferred because no matched workload/baseline, cost protocol or approved budget exists. Required unknown/conflicting fields, ambiguous closure, QEMU binary/config/profile drift, boot mismatch or high-severity false acceptance is no-go. No Rust cost, real-world/generalization or physical-hardware claim until separately scoped evidence exists. |
| H8 | G4 E003/T405 separate free-choice cohort: 60 frozen synthetic prompts × 3 families = 180 choices from four fixed options; report category counts/proportions and descriptive task-clustered CI | CI upper bound ≤50% shows no preference signal for this cohort; all other results remain exploratory and do not unlock a gate or superiority claim. Confirmatory claim deferred pending a separately frozen protocol/power analysis. |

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
| G1 / First Computation | T109；純整數/布林/CFG、型別驗證、參考直譯、Lean 純片段、單module/單session Relay、同module local calls、First Thought pilot；T106 固定 1,000 個 deterministic pure-core software fixtures（不是 benchmark/model trials） | heap、GC、泛型、async、裸機、all imported modules/cross-module calls、registry、multi-module Atlas、shared commit、host/network/device effects |
| G2 / Native Execution | T210；region/ownership/effect/capability，Linux x86-64/Wasm bounded native，ABI/profile，10,000 差分例且未解 mismatch=0 | 生產級 FFI、任意 raw pointer、多執行緒 |
| G3 / First Bare Metal | T308；持久交易與安全測試、Matter、Genesis、限定 RV64I QEMU virt、First Contact、target ledger | 真機燒錄、任意硬體辨識、通用 OS |
| G4 / Agent Product-Bundle Evaluation | T407；SYSTEM demo、60 合成題、三模型家族、First Choice；E003估計凍結Eonvyrt agent-development bundle相對pinned Rust的product-bundle effect | UI/Tensor 全支援、語言-only因果歸因、first/only或真實採用宣稱 |
| G5 / Engineering Expansion | T501 後單一分支；T508–T511 之一；對照基線、可重播證據 | 同時開四分支、高風險實機部署 |
| G6 / Self-Hosting | T601–T603；另立授權，獨立 bootstrap / replay / rollback | 自行改寫可信核心並自行驗收 |

先 G1 檢驗冷啟動是否有基本效用，若 First Thought 失敗則優先縮小介面或 pivot，不為了追求裸機而掩蓋核心失敗。G2 後可評估 G3 的 RISC-V 試點是否具資源；任何縮減必須走 RFC，不能以跳過 gate 冒稱完成。G3 的機器碼證明小實驗若 unknown，僅可 release tested scope，不宣稱 proven；必需安全與功能測試仍須通過。G4 未達正式門檻只可發布明確標示的實驗成果，不可宣稱達到優勢或自動擴張。G6 可在 G4 後單獨批准，不依賴任意 G5 分支完成；G5/G6 預設未批准。

## 6. 多 Agent 研發控制面
12 角色保持原設計：ORCH、ARCH、FORMAL、IR、BACKEND、RUNTIME、AGENTAPI、QA、SEC、EVAL、DOMAIN、RELEASE。角色不等於 Agent 數或授權身份。G0 先用 1 個隔離執行器及獨立 reviewer 做驗收，然後 2–4 workers，只有在證據顯示吞吐改善時擴到 8。T004 實作 lease、epoch、budget、crash/replay；T005 建獨立 runner。T008 是 protected architecture/trust-authority task，須 ARCH+SEC 或 SEC+FORMAL 獨立 role approvals；schemas/review.schema.json以唯一participant identity digests的位置契約拒絕author/reviewer重複。G0 execution前須驗證已操作的external lease provider；若沒有已部署manual tracker，必須先驗證scheduler/provider。Manual lease record須符合schemas/lease.schema.json、只能留隔離patch；shared work及T004/T007 completion仍須有效scheduler lease。缺少或未驗證provider時G0/T004/T007 BLOCKED。排程器權威事件狀態與 Git working tree 分離；lease 保護共享提交，worker 本地隔離不得持有整合憑證。所有者設定 project scope、預算、release policy 與實體操作權限，不參與程式撰寫。符合預先核准範圍且通過獨立 evidence gates 的 release 由 RELEASE role 執行，不逐次要求 owner 簽核；超出 scope 的發布、部署及實體操作另行授權。任務依據 execution/tasks.json（62 項；含互斥選項）、gates.json、WORKFLOW。每個任務具 write_set_repository、write_set、dependencies、requirements、deliverables、acceptance、required_reviewer_roles、protected_change、bounded attempts。現有任務的 write_set_repository 均指向獨立 private eonvyrt-lang/eonvyrt repo；本 public Blueprint 保存計畫及規格文件，絕不作為 execution write_set 的 fallback root。正式 repo 不可存取或驗證時，任務 BLOCKED。不得自行更改驗收、越權、以 majority vote 作證明。

Owner policy 須符合 `schemas/owner-scope.schema.json`，是版本化、簽署、帶canonical digest、有限expiry與revocation sequence的可撤銷記錄；T002驗證issuer identity/signature、digest、expiry/revocation、stage、repository/write set、exact destination、capability、quota/resource limit、hard budget與protected reviewer role floor。Task schema要求每個任務明列protected_change及required_reviewer_roles；受保護變更至少兩角色、含SEC或FORMAL，且覆蓋owner policy所列角色；實際 reviewer identities須互異且與作者不同。Task scope最長24小時、release scope最長168小時；baseline無active grant。RELEASE role可在有效policy指定的範圍內執行多個release，不逐次申請owner簽核；超出範圍的目標或能力須另行核准。Manual lease最多5分鐘、60秒heartbeat，須由外部append-only tracker記expiry與非null USD reserve，僅生隔離local patch；過期不可原地續期、budget/消耗 unknown 即 BLOCKED。G0 shared push/commit/integration/merge從起始即必須持有效scheduler lease；manual lease不是自我啟動路徑。

## 7. 成本、資源與容量
先批准 G0，未核准成本=不派工。以下是規劃分配，不是報價/承諾：G0 10%、G1 25%、G2 20%、G3 20%、G4 15%、reserve 10%。例如 US$5,000 上限為 $500/1250/1000/1000/750/500；G5/G6 另計。初始容量窗口可估 2/4/6/6/6 週（總 24 週）但以實際 throughput 與 gate 成果重估，非完成預測。每次 attempt 最大 90 分鐘、3 次、15 分鐘無進展停止；lease/heartbeat 見 workflow。模型、cache、工具、CI、儲存、電力及獨立驗證成本均計；80% 告警，100% 停止新工作且保留取消與收尾預算。並發必須先原子 reserve 成本，不能每個 worker 以為可使用全部剩餘金額。未知費率禁止 paid dispatch。實驗若負擔不起正式樣本，記 pilot-only，gate 不宣稱達標。

## 8. 獨立證據、驗收與退出
R01–R24 參照 constitution；追溯矩陣是任務覆蓋，不等於已達成。Evidence分別綁定repository+commit、task/lease、policy/spec/tests、builder/workflow/build digest、expected+actual artifacts、target/profile/program digest；digest邊界見representation.md與target-verification.md。所有必要conformance=100%；Critical/High false acceptance=0，G0至少70個非等價mutants（七類各至少10個G0 control-plane類別）且整體mutation detection≥95%；T006不納入Matter/Genesis G3類別。proof unknown不能算proven。G1 E001固定4 cases × 3 model families × 2 seeds × 2 arms = 48 arm trials/24 paired blocks；invalid-edit incidence按每arm delivered assignments固定分母24，retries/timeouts/repair-round aggregation依benchmark.md，只有feasibility GO且H1達成預註冊改善門檻T109才GO；否則保留JSON/text projection並PIVOT，Relay路線不得派G2。T111在owner scope與non-null USD cap未提供前保持BACKLOG且禁止paid run。G4恰60個固定合成cases，須預先報power/sensitivity並使用命名runtime/RSS fixtures/工具界線；接受率NI單側95% CI下界須>-5pp，現行唯一GO改善路徑是接受率差單側97.5% CI下界>+10pp且+15pp alternative sensitivity≥80%；成本改善路徑disabled，因成本/接受率獨立性僅為無配對實證支持的simulation assumption，cost情境只作sensitivity/pilot且不能支持gate或成本優越claim。固定10,000個bootstrap中任一resample任一arm為0 accepted時，不刪除或替換resample、相關accepted-denominator metric/CI unavailable，整體T405 INCONCLUSIVE並禁止所有GO路徑（包含接受率改善）；受影響resample count須報告。每個實際model call恰有一筆trusted-runner簽章的closed per-call attestation；簽名綁定exact PASS `matrix-validation.json` digest、Blueprint/task及private repo commits、task/attempt/call配置、current lease與owner policy、protocol/所有schema/validator/runner/workflow digests、reviewer policy、互異可信author/reviewer principals/roles、required-check ID/results與immutable snapshot；每call canonical provider_request digest必須等於prepared effect action_sha256及observed provider request，prompt bytes不入log。每個expected/observed值及equality status都由runner重算，完整record依RFC 8785 JCS UTF-8簽署（去除attestation_signature本身、保留dispatch_decision，前綴固定domain separator）；任一缺失、不等、重複、過期、撤銷、UNKNOWN或不信任均在dispatch前DENY。三個fixture median-ratio的中位數≤1.20×、最大值≤1.50×、RSS≤1.25×，不由三個點估p95，超限不得GO；matrix digest/semantic evidence及validator source/image與tool digest須依凍結lock/report驗證。T405在owner scope和non-null USD cap提供前保持BACKLOG且禁止paid run。H2 comparison deferred，T302/T405不產生H2 results；H7 porting-cost/Rust comparison deferred，E002只報sampled QEMU feasibility。H4多Agent效益、confirmatory H8、未選G5、真實使用/泛化與physical-hardware claims亦明確deferred，理由及恢復條件見hypothesis表與benchmark。若graph有收益但native無優勢則pivot為Agent IR；若圖API無收益則維持文字projection；若證據鏈不可信就暫停，不以增加Agents解決。

E003/G4只比較完整凍結的Eonvyrt agent-development bundle（語言及protocol lock所列Agent toolchain/interface）與pinned Rust baseline，且兩臂使用同一eligible synthetic software task cohort；結果是product-bundle effect，不是language-only causal effect。要識別Relay、query/self-description、context或其他tooling的單獨效果，須另立factorial/ablation study。G4先驗凍結所有120個ICC/dependence acceptance cells，逐格報告敏感度；≥80%僅為p0=.70、p1=.85、ICC=.10、conditional Frechet lambda=.50的+15pp primary scenario門檻，不能把未達門檻的cells概括為robust。

T405的oracle-audit須於第一個call前由獨立QA完成並綁定在protocol lock、matrix-validation report及每call attestation。Model-call wall ceiling為30分鐘/次、450小時/每個900-trial forced arm、90小時/180個free-choice calls，全體990小時；任何cap耗盡或cohort不完整均INCONCLUSIVE/no GO。每個arm還須獨立評估同一120個負控制（六類各至少20），Critical/High false acceptance必須為0；配額/證據不足或unknown為INCONCLUSIVE，任何Critical/High false accept為NO-GO。此G4 evidence與H3/T006的G0 control-plane mutant分開。T405仍BACKLOG/BLOCKED，直至有效owner scope、verified provider/runner及positive non-null USD cap到位；本計畫沒有readiness consensus或G3 readiness。

## 9. 工程擴展與安全
SYSTEM、WEB/UI、TENSOR、REALTIME、ROBOTICS、INDUSTRIAL、PHYSICS、CIRCUIT、AEROSPACE、MEDICAL、SEMICONDUCTOR 是願景，不是現成功能。保留 SI unit、時間、誤差、故障模型、hazard、安全 envelope、認證追溯等專域規格；共用 evidence/contract 不強行共用 opcode。G3 只在虛擬硬體；Matter unknown/矛盾 fail closed；不自動掃描、連線、試電、燒錄陌生板。G5 亦只模擬，真實醫療、航太、工控、重機及光刻設備需獨立工程責任、適用規範、授權、HIL、實體安全回路及認證。軟體 proof 無法保證物理模型真實。

## 10. 發布、供應鏈、自舉
Blueprint 維持為獨立規劃 repository；正式 Eonvyrt 實作專案是另一個 repository 並維持 private，不得合併為 monorepo 或因 Blueprint 公開而公開。Blueprint 內容依 root `LICENSE` 採 Apache-2.0；此授權依據是 owner 於 2026-11-29 確認其有權授權這些 Blueprint 內容，並表示計畫由 agents 產出。此範圍不含正式 private 專案；外部連結或引用內容仍依其自身條款，引用不轉移第三方權利。當日追蹤內容盤點未發現需要獨立 NOTICE 的第三方來源成品，因此未新增 NOTICE。CI 無外網、無長效 secrets；broker allowlist 與 lock/digest；SBOM、簽章、可重現建置、獨立 oracle。語義與交換格式、dialect、profile、compiler build 分離版本；stable opcode 不重用；未知 schema 只 inspect，拒絕 execute；保留可稽核 projection。G6 重寫自身工具鏈的部分組件並交叉比較；不可撤除舊信任根、修改驗收以通過。未來 1.0 至少兩個相容版本與遷移演練、公開 conformance、安全通報；0.x 破壞性變更也需 ADR/RFC。

## 11. v0.2 接手與限制
使用者確認研發仍未開始，並要求 v0.2 替代舊包。本包重整舊 46 項任務，保留既有 ID（3 個被替換，映射在 migration.json），其餘新增；所有 status BACKLOG，未帶入任何外部已完成狀態。先驗證包，再與已接手 Agent 確認是否已有 commit/lease/evidence；不能覆蓋其工作。若有進展，由 owner 決定遷移，逐項對照，停止 stale dispatch。沒有修改 GitHub、Cloudflare 或其他服務。本版自主決策包括 Matter/Genesis、RV64I 虛擬目標、分支互斥、早期 Relay、成本示例、初期 gate 與研究門檻。研究依公開搜尋摘錄與部分既有資料，非逐篇完整論文審查、非效能或安全實測。計畫檢查不是 compiler、scheduler、proof 或真實硬體驗證。詳見 VALIDATION.md、CHANGELOG.md。
