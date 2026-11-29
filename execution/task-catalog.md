# 任務目錄 v0.2（由 tasks.json 生成）
全部 BACKLOG；條件分支需另行授權。依賴為拓撲順序，不以 ID 數字順序派工。依 `task.schema.json` 每項都明列 `protected_change` 與 binding `required_reviewer_roles`；舊 `reviewer_role` 只表示顯示 lead，受保護 task 必須至少兩個 roles 並含 SEC/FORMAL，且覆蓋 owner policy 的 protected-role floor。每項 `write_set` 與 `deliverables` 路徑均以 `write_set_repository` 指定的 `eonvyrt-formal-private`（獨立 private `eonvyrt-lang/eonvyrt`）為根；不以本 public Blueprint repo 為根。此目錄列出的 `orchestrator/`、`ci/` 等都是該 private repo 內的未來規劃路徑。無法驗證或取得 private repo 時應 BLOCKED，不可在 Blueprint checkout 建立這些路徑。

## T001 — 鎖定語言範圍及 Eonvyrt 名稱清查
G0 / ARCH → QA | branch=- | conditional=False
依賴：無；需求：R01, R02, R17, R18
寫入：adr/, scope/
交付：adr/0001-scope.md, scope/name-clearance.md
驗收：
- 核心與非目標清楚
- 核對 spec/identity.md；逐一紀錄網域、GitHub 組織、registry、商標及短命令查核與不確定項；衝突交由所有者裁決
- 核准 scope hash

## T002 — 威脅模型及執行權限
G0 / SEC → QA+SEC (required roles; QA lead) | branch=- | conditional=False
依賴：無；需求：R06, R09, R12, R24
寫入：security/
交付：security/threat-model.md, security/policy.json
驗收：
- 界定信任邊界與攻擊情境
- 預設 deny；owner scope record有版本/digest、有限expiry、撤銷序號、精確destination/capability/resource allowlist與逐action檢查
- 以 public schemas/owner-scope.schema.json 驗證 security/policy.json；只接受allowlisted簽章算法並以可信身份provider核驗issuer及key，signature.key_id須等於issuer key_id、signed_scope_digest須等於重算後scope_digest（canonical JSON排除scope_digest/signature）；task scope最多24h、release scope最多168h，renewal必須建立新version/digest；每action前查fresh revocation sequence、UTC expiry、stage、精確repository/write-set/destination/capability與action/byte/USD-micro/wall-time/CPU/memory/disk limits；不匹配、超期、撤銷、缺欄位、wildcard/路徑逃逸或未知capability一律deny。
- 無有效policy record時無dispatch、release、publish、deployment或physical capability
- task schema與owner-scope schema驗證protected reviewer roles；role floor缺失或未覆蓋時BLOCKED

## T003 — 預註冊 pilot 與基線
G0 / EVAL → QA | branch=- | conditional=False
依賴：無；需求：R16
寫入：benchmarks/protocol/
交付：benchmarks/protocol/protocol.md, benchmarks/protocol/cases.jsonl
驗收：
- 凍結恰24個新合成候選task cases（16 core、8 maintenance）× 3個固定model families × S0/S1/S2 = 216個case-family-seed cells；僅定義完整矩陣，不執行model trials
- 從候選池事前固定4個First Thought pilot cases及20個保留案例；E001只用S0/S1，S2與保留案例不得事後替換或混入
- 固定metrics、paired arms、budget formula、排除規則、holdout保管及go/no-go/inconclusive門檻
- 不聲稱已有結果

## T004 — 執行 harness 與 lease 狀態機
G0 / ORCH → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T002, T008；需求：R09, R11
寫入：orchestrator/
交付：orchestrator/README.md, orchestrator/lease-tests.json, orchestrator/implementation/, orchestrator/tests/
驗收：
- 同 write scope 競爭僅一 winner
- 過期 epoch 拒絕
- 預算超限停止與 crash recovery 可重播
- 實際可執行 lease/epoch/budget reserve/recovery 測試，而非僅規格文件；worker 無整合憑證
- manual lease只能在可審計tracker、非null owner/task預算reserve及單一active lease下產生隔離patch；G0 shared integration仍要求T008選定的已操作scheduler，否則T004/T007 BLOCKED
- 依schemas/effect.schema.json draft 0.6測試durable journal、per-action reauthorization、idempotency與unknown停止；model-call reservation需一對一、actions=1且usd_micros/wall_ms皆正數；reserve失敗/null/0時呼叫前deny，unknown不得重放並須獨立reconcile
- 測試合法/非法 state transition、prepared/dispatched crash、hash-link/sequence、同key重放及digest mismatch；unknown 的 result_sha256 必須 null，只可 read-only reconcile 並由獨立 reviewer 確認
- manual lease 僅可產生隔離 local patch；shared push/commit/integration/merge 與外部 effect 必須重新取得 scheduler lease、核對最新 base/scope 並重跑 review/CI
- 驗證manual expiry≤5分鐘、60秒heartbeat、不可原地續期及90分鐘/3 attempts總上限；terminal journal quota.consumed不可null
- 每筆lease符合`schemas/lease.schema.json` draft 0.2；provider_trust綁T008選定policy ID/version/digest、provider ID/identity、key ID及DER-SPKI public-key fingerprint；signature fields須逐欄吻合，僅接受Ed25519或ECDSA-P256-SHA256，unknown algorithm/policy/version/key於dispatch前deny。0.4 events中的lease_sha256綁完整canonical record並逐欄核對task/attempt/actor/epoch/provider/expiry/policy/scope/revocation/repository/write-set/base/reservation；runner驗expiry arithmetic、non-null budget caps/atomic reservation與provider狀態

## T005 — 固定工具鏈與隔離 CI
G0 / RELEASE → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T002；需求：R10, R12
寫入：ci/, toolchains/
交付：ci/README.md, toolchains/lock.json, ci/scripts/
驗收：
- 工具版本/容器 digest 實際驗證
- 無 secrets/外網 runner
- 提供可執行 test command
- 實際執行乾淨 runner 測試、退出碼及不可變 evidence；未建立外部服務時採本地獨立 runner
- build evidence綁定repo identity+commit、task/attempt/lease epoch、policy/spec/test digests、builder/workflow digests及task預期artifact identity與實際digest
- evidence schema draft 0.7 必須要求 build_sha256（canonical build-input digest，獨立於builder/artifact digest）並綁定 task 預期 artifact name/path/kind/contract digest與實際 artifact digest；snapshot 漂移即須重跑

## T006 — 建立獨立 oracle 與測試權限
G0 / QA → ARCH+SEC (required roles; ARCH lead) | branch=- | conditional=False
依賴：T002, T004, T005, T008；需求：R01, R07, R09, R10, R12, R16
寫入：tests/oracle/
交付：tests/oracle/README.md, tests/oracle/manifest.json
驗收：
- 凍結正負例、hidden suite與至少70個非等價G0 mutants；七個G0類別各至少10個：evidence/spec/build/artifact digest、lease epoch/expiry/write-set/base/CAS、owner identity/signature/expiry/revocation、capability/destination/quota/budget reserve、scheduler/provider trust及unavailable/misissued lease、effect journal/idempotency/crash/unknown、oracle/test/policy tampering與reviewer separation；每個mutant由獨立QA事前標severity。Matter/Genesis field/closure類別排除於T006 denominator/score，延至G3 tasks
- 作者不能改 oracle
- oracle subject與直接依賴明確限於T002 owner-scope validation、T004 lease/effect journal、T005 runner/build evidence及T008 scheduler/provider trust selection；expected verdict由獨立oracle制定。T001/T003不是T006試驗單位或分母來源；Matter/Genesis欄位及closure另由T310/T311/T313驗收，不計入T006分數
- Critical/High mutant false acceptance=0，整體mutation detection至少95%；違反即G0 no-go

## T007 — G0 啟動 Gate
G0 / RELEASE → QA+SEC (required roles; QA lead) | branch=- | conditional=False
依賴：T001, T002, T003, T004, T005, T006, T008；需求：R06, R09, R16, R24
寫入：releases/g0/
交付：releases/g0/gate.json
驗收：
- 全部七個依賴的獨立證據齊全（含 T008 新架構選型）
- owner budget 已確認
- owner policy scope具精確stage/repository/destination/capability/resource清單、scope version/digest、UTC expiry及revocation sequence；過期即deny
- T008已選定且已操作scheduler；lease與0.4 event符合lease schema且逐欄/digest相符，T004 expiry/fencing/budget/replay evidence完整；manual lease不授權shared completion
- 有效owner scope、非null owner-approved G0 USD cap及task caps/atomic reserves存在前不得GO；缺少時BLOCKED且task statuses維持BACKLOG
- G0 execution前須驗證已操作external lease provider；無已部署manual tracker時先驗證scheduler/provider，兩者皆缺或不可核驗則G0 BLOCKED；manual只許local patch，shared completion仍須scheduler lease符合schemas/lease.schema.json
- 無 critical 缺陷且 G1 可派工

## T008 — 凍結 v0.2 架構與研究技術選型
G0 / ARCH → ARCH+SEC (required roles; SEC floor) | branch=- | conditional=False
依賴：T001, T002；需求：R18, R19, R20, R21, R22, R23, R24
寫入：adr/v02/
交付：adr/v02/architecture.md, adr/v02/research-matrix.md
驗收：
- 比較 MPS/MLIR/Sail/Zephyr/Rust no_std/Unikraft；每項採用或拒絕有理由
- 明定 EV0/EVIR/Engineering Model/target separation 與 G3 模擬邊界
- 凍結 profile、TCB、原始來源 hash；無未決關鍵衝突
- T008為protected architecture/trust-authority change，required roles為ARCH+SEC，須至少兩個author以外且彼此獨立的role approvals；實際review record須符合schemas/review.schema.json，其unique participant identity digests以schema位置契約強制author/reviewer separation
- G0 execution前驗證已操作external lease provider；若無已部署且可稽核manual tracker，須選定並驗證scheduler/provider。缺少兩者或驗證失敗則G0/T004/T007 BLOCKED；manual tracker只授權local patch，shared write/integration必須scheduler lease
- 記錄provider identity/deployment-health evidence、lease schema/version、scope/expiry/revocation、epoch/fencing、repo/write-set/base、atomic non-null budget reservation、append-only audit及shared integration authorization；不准候選scheduler自批自身首個整合
- T008選定並固定versioned provider signing trust-policy ID/version/digest及精確provider/key identity/fingerprint；policy允許算法僅Ed25519/ECDSA-P256-SHA256，schema/runtime拒絕未知算法、policy/version/key mismatch或無效簽章，任何provider未驗證仍BLOCKED

## T101 — 凍結 EV0 opcode 與 IR RFC
G1 / ARCH → FORMAL | branch=- | conditional=False
依賴：T007；需求：R01, R02, R18, R20
寫入：spec/, adr/
交付：spec/ev0-opcodes.md, adr/0002-ir.md
驗收：
- 每 opcode 型別及 step/trap 明確
- 版本和 hash 正規化規則可測
- G1 非目標明確

## T102 — Lean 純核心語義模型
G1 / FORMAL → QA | branch=- | conditional=False
依賴：T101；需求：R01, R07
寫入：formal/
交付：formal/Syntax.lean, formal/Typing.lean, formal/Step.lean
驗收：
- Lean build 成功且無未批准公理
- 定義 well-typed states 及 fuel
- 至少三個可重播樣例

## T103 — EVIR schema 與 canonical codec
G1 / IR → QA | branch=- | conditional=False
依賴：T101；需求：R02, R10, R18
寫入：crates/evir-schema/
交付：crates/evir-schema/Cargo.toml, crates/evir-schema/tests/
驗收：
- round-trip golden
- 拒絕 duplicate keys/unknown op/深度超額
- hash 穩定
- G1 每份 exchange unit 恰一個 module；正例僅含同module local calls/frozen EV0 intrinsics；拒絕 import 宣告與跨-module call，除非後續 RFC/task 加入對應正負 fixtures

## T104 — 整數及 CFG conformance corpus
G1 / QA → FORMAL | branch=- | conditional=False
依賴：T101；需求：R01, R07
寫入：tests/conformance/
交付：tests/conformance/ev0.jsonl
驗收：
- 每 opcode 正負與邊界
- 溢位除零分支 fixture 凍結
- 不依賴 implementation 產生 expected

## T105 — 型別、SSA、CFG validator
G1 / IR → QA | branch=- | conditional=False
依賴：T103, T104；需求：R01, R02, R08
寫入：crates/evir-validate/
交付：crates/evir-validate/Cargo.toml, crates/evir-validate/tests/
驗收：
- 拒絕錯型別/缺 terminator/未支配 uses
- 穩定診斷 code
- 全部 required 負例通過

## T106 — 參考 EV0 interpreter
G1 / BACKEND → QA | branch=- | conditional=False
依賴：T103, T104；需求：R01, R04, R11
寫入：crates/ev0-interp/
交付：crates/ev0-interp/Cargo.toml, crates/ev0-interp/tests/
驗收：
- checked/wrap/div 結果符合 oracle
- fuel/stack trap
- 使用凍結 generator 版本與 generator seed values 0–999，重播恰好 1,000 個 bounded pure-core programs；每個 program 遵守 T103 的 byte/node/depth limits 及凍結 fuel cap
- 這 1,000 個是 interpreter 的 deterministic software fixtures，不是 T003/E001 benchmark cases、model trials 或額外研究樣本；固定 generator/seed/input/output digests
- G1 interpreter 僅執行單module中的 local calls/frozen EV0 intrinsics；拒絕 imported/cross-module call，1,000 fixtures 不引入多模組/import semantics

## T107 — 純片段 preservation/progress 初步證明
G1 / FORMAL → SEC | branch=- | conditional=False
依賴：T102, T104；需求：R07, R11
寫入：formal/
交付：formal/Arithmetic.lean, formal/Safety.lean
驗收：
- 指定 theorem statements digest 凍結
- kernel check 且 axiom audit
- 範圍及未證性質明列

## T108 — 最小 CLI 與 JSON diagnostics
G1 / AGENTAPI → QA | branch=- | conditional=False
依賴：T105, T106；需求：R08, R10
寫入：crates/cli/
交付：crates/cli/Cargo.toml, crates/cli/tests/
驗收：
- validate/interpret 實際 exit codes
- invalid module 不執行
- golden diagnostics

## T109 — G1 核心 Gate
G1 / RELEASE → QA | branch=- | conditional=False
依賴：T102, T103, T104, T105, T106, T107, T108, T110, T111；需求：R01, R02, R07, R10, R22, R18
寫入：releases/g1/
交付：releases/g1/gate.json
驗收：
- 全部預先定義 fixtures PASS
- T106 同一組 1,000 個 deterministic pure-core software fixtures 全數可重播；不另加 1,000 個 G1 benchmark cases 或 model trials
- 未完成 proof 不虛報
- E001 4 cases × 3 model families × S0/S1 × 2 paired arms = 24 blocks / 48 trials；每arm trial最多30分鐘、全體model-runner wall time上限24小時；H1 invalid-edit incidence固定分母24 delivered trials/arm；repair rounds=reject後下一次edit，sum/24；timeouts仍failure並留在接受率分母，送達後retry令cohort INCONCLUSIVE；T109 GO須同時滿足feasibility GO及H1改善門檻
- feasibility通過但H1未支持時記PIVOT並保留JSON/text projection；Relay路線不得派G2，改走文字投影需新RFC、scope/protocol及有效owner cap
- T111須先有有效G1/EVAL owner scope及非null cap；目前無scope且budget null，維持BACKLOG/BLOCKED並禁止paid calls

## T110 — 最小 Relay 與 self-description
G1 / AGENTAPI → QA | branch=- | conditional=False
依賴：T103, T105, T106, T108；需求：R02, R08, R18, R22
寫入：crates/relay-min/
交付：crates/relay-min/Cargo.toml, crates/relay-min/tests/
驗收：
- describe/query/legal_ops 可查詢版本、候選、限制及 unknown
- 單 session staging；局部 edit 與完整 validate 分離
- 拒絕非法 opcode、超額查詢；工具可發現而不依賴文字教材

## T111 — First Thought pilot（先驗證冷啟動）
G1 / EVAL → QA | branch=- | conditional=False
依賴：T110, T003；需求：R16, R22
寫入：benchmarks/first-thought/
交付：benchmarks/first-thought/protocol.json, benchmarks/first-thought/report.md
驗收：
- 4個凍結cases × 3 model families × S0/S1 × JSON/Relay paired arms，共24 blocks/最多48個已送達 arm trials；每trial最多30分鐘，累計model-runner time上限24小時；所有送達後失敗、timeout與budget stop計入分母
- 一個凍結cohort；送達後不得重試/替換trial。T111 task attempts只可恢復未送達的cells；QA確認的pre-input故障只按frozen exclusion/reserve規則處理，不能完成24 blocks即INCONCLUSIVE；全 cohort 重開需要新 task/protocol digest/scope/budget
- H1 invalid-edit incidence為每arm「24個已送達assigned trials中至少有一次validator-rejected edit的trial數 / 24」；repair rounds為reject後下一次edit submission，`sum/24`。送達後retry為protocol breach並令cohort INCONCLUSIVE；timeout/tool denial/budget stop/no output均未accepted且留在24個accepted-rate分母；cost_per_accepted以frozen ledger中所有delivered trials實際model/tool/runner/CI/storage費用（含失敗；直接成本歸該arm，共享固定成本依benchmark.md預先凍結規則平均分配至paired arms）除accepted數，0 accepted時undefined。JSON/Relay同一公式；改善門檻按benchmark.md。
- 兩arms收到相同describe/query/legal-ops回應、規格、model settings及oracle，並使用相同compiler/validator版本與feedback規則；diagnostics按當前arm edit產生；只比較edit representation/transport，不估計introspection的因果效果
- T111 USD cap必須在派工前為有效owner-approved非null上限且不高於剩餘EVAL scope；目前null時不執行paid model calls
- 結果依benchmark.md門檻，只作feasibility；不得冒充正式G4或superiority

## T201 — 區域/線性資源/效果 RFC
G2 / ARCH → FORMAL | branch=- | conditional=False
依賴：T109；需求：R03, R04, R06
寫入：spec/, adr/
交付：spec/memory.md, spec/effects.md
驗收：
- 所有權與 CFG join 規則
- cap authenticity/trap semantics
- 不承諾 general concurrency

## T202 — Lean region 模型與不變量
G2 / FORMAL → QA | branch=- | conditional=False
依賴：T201；需求：R03, R07
寫入：formal/
交付：formal/Memory.lean
驗收：
- allocation/live/init/borrow 規則
- 核准 subset 證明
- 假設與 checker evidence

## T203 — 記憶體/效果負例與獨立 oracle
G2 / QA → SEC | branch=- | conditional=False
依賴：T201；需求：R03, R06, R07
寫入：tests/memory/
交付：tests/memory/fixtures.jsonl
驗收：
- UAF/double-free/OOB/alias/未授權效果
- 負例不可被作者改
- mutation 應拒絕

## T204 — 線性資源及 effect checker
G2 / IR → QA | branch=- | conditional=False
依賴：T201, T203；需求：R03, R04
寫入：crates/evir-ownership/
交付：crates/evir-ownership/Cargo.toml, crates/evir-ownership/tests/
驗收：
- join 與 ownership transfer 驗證
- 拒絕資源複製與借用逃逸
- 負例 PASS

## T205 — runtime region/capability/host sandbox
G2 / RUNTIME → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T201, T203；需求：R03, R04, R06, R11
寫入：crates/runtime/
交付：crates/runtime/Cargo.toml, crates/runtime/tests/
驗收：
- 初始化/越界/live 檢查
- capability 不可偽造/撤銷
- 無權限 host 操作被拒

## T206 — 擴展 interpreter
G2 / BACKEND → QA | branch=- | conditional=False
依賴：T201, T204, T205；需求：R03, R04, R05
寫入：crates/ev0-interp/
交付：crates/ev0-interp/src/memory.rs, crates/ev0-interp/tests/
驗收：
- 資源及 trap 行為一致
- 所有 G1 regression PASS
- 禁止非法 graph 執行

## T207 — Wasm 純核心 emitter POC
G2 / BACKEND → FORMAL | branch=- | conditional=False
依賴：T101, T109；需求：R05, R10
寫入：crates/backend-wasm/
交付：crates/backend-wasm/Cargo.toml, crates/backend-wasm/tests/
驗收：
- 以實際 pinned engine 跑純運算
- overflow trap 等價
- 不支援 opcode 拒絕

## T208 — Linux x86_64 純核心 native POC
G2 / BACKEND → FORMAL | branch=- | conditional=False
依賴：T101, T109；需求：R05, R10
寫入：crates/backend-native/
交付：crates/backend-native/Cargo.toml, crates/backend-native/tests/
驗收：
- 指定 ABI/target descriptor
- 純運算測試
- 列出 LLVM/其他 backend 假設

## T209 — 跨後端差分與翻譯驗證試驗
G2 / QA → FORMAL | branch=- | conditional=False
依賴：T202, T206, T207, T208, T211；需求：R05, R07, R10
寫入：tests/differential/
交付：tests/differential/report.md, tests/differential/seeds.json
驗收：
- 至少10,000 bounded cases
- 0 unresolved mismatch
- 記憶體若只 interpreter 支援須明列

## T210 — G2 安全核心 Gate
G2 / RELEASE → SEC | branch=- | conditional=False
依賴：T202, T203, T204, T205, T206, T207, T208, T209, T211；需求：R03, R05, R07
寫入：releases/g2/
交付：releases/g2/gate.json
驗收：
- 完整 proof/assumption ledger
- 所有負例與差分證據
- 不支援範圍明列
- 至少10,000限定差分案例，未解 mismatch 為0；兩 target profile 明示 ABI/host effects

## T211 — 目標 profiles 與 ABI/boot 分離
G2 / BACKEND → FORMAL | branch=- | conditional=False
依賴：T201, T207, T208；需求：R05, R10, R20, R23
寫入：targets/profiles/
交付：targets/profiles/hosted.json, targets/profiles/wasm.json, targets/profiles/abi-tests.md
驗收：
- OS/host imports、ABI、trap、pointer layout、target digest 顯式
- 拒絕未知 target/ABI；禁止把 target property 當 EV0 guarantee
- 同一純程式在兩後端保持指定可觀測行為

## T301 — Relay API 與 CAS RFC
G3 / ARCH → SEC | branch=- | conditional=False
依賴：T210；需求：R08, R09, R17
寫入：spec/, adr/
交付：spec/relay-api.md, adr/0003-transactions.md
驗收：
- 版本及 request/error schema
- stale lease/transaction 明確
- 無 last-writer-wins

## T302 — Atlas 依賴索引與完整自我描述擴展
G3 / AGENTAPI → QA | branch=- | conditional=False
依賴：T301, T110；需求：R02, R08, R22
寫入：crates/atlas/
交付：crates/atlas/Cargo.toml, crates/atlas/tests/
驗收：
- 查詢型別/契約/截斷標記
- 合法候選與 verifier 一致
- 舊 snapshot 可查
- 沿用 G1 API version，跨模組依賴與截斷標記；complete=false 不推論不存在
- T302只驗Atlas feature/API correctness，不是H2 EVAL benchmark；不比較full context與Atlas query slice、不測/報H2 context/cost/latency/omission結果，T302/T405 acceptance不構成H2 evidence。H2 deferred至新獨立EVAL task凍結抽樣框、matched baseline、metrics、dependency-omission falsifier、decision rule與owner-approved budget

## T303 — 交易、CAS、語義 diff 與 rollback
G3 / AGENTAPI → SEC | branch=- | conditional=False
依賴：T301；需求：R06, R09
寫入：crates/relay/
交付：crates/relay/Cargo.toml, crates/relay/tests/
驗收：
- 過期 base/lease 拒絕
- 同 node conflict 不覆寫
- 回滾並保留 audit

## T304 — Agent adapter 與恢復演練
G3 / ORCH → SEC | branch=- | conditional=False
依賴：T301；需求：R09, R11
寫入：orchestrator/
交付：orchestrator/adapters/, orchestrator/recovery-tests.md
驗收：
- 至少兩個隔離 session 或模擬 worker
- 重啟恢復及預算停止
- 不直接發布

## T305 — 對抗 Agent/證據/供應鏈測試
G3 / SEC → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T301；需求：R06, R09, R12
寫入：security/, tests/adversarial/
交付：security/redteam-report.md, tests/adversarial/fixtures.jsonl
驗收：
- 外部指令注入、假證據、越權及 stale lease 負例
- 無 critical 未修復

## T306 — 可重現套件與 provenance
G3 / RELEASE → SEC | branch=- | conditional=False
依賴：T210, T301；需求：R10, R12, R17
寫入：ci/release/, packaging/
交付：packaging/manifest.json, ci/release/reproduce.md
驗收：
- 兩個乾淨 runner hash 相符或列明例外
- SBOM、lockfile、簽章身份隔離

## T307 — 跨 Agent 交易及 API 整合測試
G3 / QA → QA+SEC (required roles; QA lead) | branch=- | conditional=False
依賴：T302, T303, T304, T305, T306；需求：R02, R08, R09, R12
寫入：tests/relay/
交付：tests/relay/report.md
驗收：
- 模擬 concurrent edits/lease expiry/crash
- 重播G0凍結的mutant corpus與effect journal fault cases；Critical/High false acceptance=0，整體mutation detection至少95%
- unknown external-effect outcome必須stop且禁止auto-retry；同logical action重啟仍使用相同idempotency key
- 全 gate 重跑

## T308 — G3 協作 Gate
G3 / RELEASE → QA | branch=- | conditional=False
依賴：T302, T303, T304, T305, T306, T307, T309, T310, T311, T312, T313, T314；需求：R09, R10, R12, R19, R20, R21, R23, R24
寫入：releases/g3/
交付：releases/g3/gate.json
驗收：
- 全 required security/coordination PASS
- 可重現包
- 無未授權外部動作
- First Contact mandatory fixtures、兩次乾淨 build、target evidence ledger；機器碼研究 unknown 不冒充 proven

## T309 — Matter 硬體描述與信任政策
G3 / ARCH → SEC+ARCH (required roles; SEC lead) | branch=- | conditional=False
依賴：T210, T008；需求：R19, R20, R23, R24
寫入：spec/matter/, targets/matter/
交付：spec/matter/contract.md, spec/matter/bare-sim-profile.schema.json, targets/matter/qemu-virt.json, targets/matter/qemu-virt.profile.json
驗收：
- 鎖定單一 QEMU RISC-V virt版本/ISA/boot mode；每個影響codegen/boot/memory/effect的required field具field path、value digest、source artifact digest/revision、status、verification method、reviewer及適用unit/time。
- field evidence與target descriptor、simulator_binary_sha256及simulator_config_sha256一致；required missing/unknown/conflicting/duplicate/stale/digest-mismatched欄位拒絕。
- 交付bare-sim profile artifact/schema並凍結完整launch_config；config_sha256 = SHA-256(UTF-8("eonvyrt-qemu-config-v1\n" || canonical JSON bytes of launch_config))，依spec/representation.md（ASCII keys排序、arrays保留語義順序、UTF-8、無多餘空白與尾端換行）。launch_config包含target-matching expected_resolved_executable_path、原樣argv token邊界/順序、明列environment allowlist且deny ambient inheritance、normalized working_directory，以及每個BIOS/-bios、OpenSBI、ROM、kernel/image/initrd/DTB/loader、explicit QEMU config file的logical name/profile-relative path/actual-byte digest；-L firmware directory列完整regular-file inventory及逐檔digest。預設/隱式QEMU config與未列輸入一律deny；若確需config，必須明確列入/hash；不得shell expansion。
- JSON Schema只驗欄位形狀、enum、path/digest格式；獨立semantic verifier重算config與實際input hashes，檢查target/profile/field-evidence一致及normalized path。runner將profile與launch_config canonical snapshot、QEMU executable和全部input放入content-addressed immutable staging，驗證後保持同一不可變snapshot/handle直到launch；無法保證同一digest/identity則拒絕。T313須提供profile/launch_config已hash驗證後遭替換的獨立拒絕fixture。
- target schema 0.5、profile與field evidence綁定同一QEMU executable/version/source revision/expected path/binary/config digests；不推測真實電路板、不允許實機操作。

## T310 — Matter descriptor 檢查與有限匯入
G3 / IR → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T309；需求：R19, R23, R24
寫入：crates/matter/
交付：crates/matter/Cargo.toml, crates/matter/tests/
驗收：
- 驗證 memory ranges、access width、side effect、IRQ 與 capability closure；每個 execution-relevant field path 恰一個 active field-evidence claim，value digest 必須吻合 descriptor
- SVD/DT 任選一個有限匯入樣例，未知保留，不自行填值；每個適用 field record 綁 source revision及QEMU binary/config digest
- 每個 required field path 都有 duplicate-active-claim、stale source revision/config/binary digest、unknown status、conflicting values、value-digest mismatch 負例；拒絕需列精確 field path/reason

## T311 — Genesis 最小 boot/runtime 組合
G3 / RUNTIME → FORMAL+SEC (required roles; FORMAL lead) | branch=- | conditional=False
依賴：T309, T310, T211；需求：R20, R21, R23
寫入：crates/genesis/, targets/boot/
交付：crates/genesis/Cargo.toml, crates/genesis/schema/catalog.schema.json, crates/genesis/schema/provider-lock.schema.json, crates/genesis/schema/boot-recipe.schema.json, targets/boot/manifest.json, targets/boot/tests/
驗收：
- closure由requested roots/capabilities作transitive requires；只接受approved catalog及exact component version+digest
- missing provider、ambiguous provider、cycle、conflict、overlap、target mismatch、未核准effects均拒絕；不得以latest/highest privilege自動選擇，未解tie需明確lock
- manifest固定catalog digest、resolver version、closure digest、component set與deterministic topological boot order
- 無OS syscall/動態依賴；列出boot ROM/firmware
- 交付並驗證 catalog、exact provider-lock、boot-recipe 三個獨立 schema；public schemas/genesis.schema.json 僅是 closure output schema，不替代私有專案的輸入/recipe schemas
- boot recipe 由 frozen closure/lock/target/profile digest 重建，明示 entry/stack/sections/trap/UART/imports/ROM-firmware；schema/evidence 缺失不得進 T312

## T312 — 受限 RISC-V codegen 與啟動映像
G3 / BACKEND → FORMAL | branch=- | conditional=False
依賴：T310, T311, T209；需求：R05, R19, R20, R23
寫入：crates/backend-riscv/
交付：crates/backend-riscv/Cargo.toml, crates/backend-riscv/tests/
驗收：
- 只需 RV64I 或經核准較小 subset；不承諾全部 ISA
- 固定 linker/entry/section、精確 trap；禁止 unsupported opcode
- Sail 或獨立 reference 檢查有限純指令序列，記錄未證明的 boot/外設

## T313 — First Contact：虛擬裸機獨立驗收
G3 / QA → SEC+QA (required roles; SEC lead) | branch=- | conditional=False
依賴：T312, T311；需求：R07, R19, R20, R21, R23, R24
寫入：tests/first-contact/
交付：tests/first-contact/report.md, tests/first-contact/fixtures.jsonl
驗收：
- pin QEMU executable/version/source revision/binary SHA-256、expected resolved path、exact config SHA-256、boot path與image SHA；target schema 0.5/profile digest一致
- UART 輸出預先凍結的純整數結果；執行有 timeout 並保留 trace
- 至少20正負fixture；對每個required Matter field path消費T310 duplicate/stale/unknown/conflict/digest-mismatch變體並確認在執行前拒絕，另含unknown register、錯target、超界、禁止真機及非法Genesis manifest；報告逐欄映射拒絕原因
- field evidence/closure/build evidence綁定同一repo、commit、task/lease、policy/spec/tests、builder/workflow與expected artifact
- 不宣稱 simulator 等於實體硬體
- 一個positive pinned-binary/config/profile fixture；每項威脅獨立negative fixture：binary/config/profile digest drift、resolved executable path mismatch、PATH shadow、executable symlink/alias、workdir mismatch、profile-relative input traversal/alias、ambient environment injection、default-config injection、各自獨立的unlisted BIOS、OpenSBI、ROM、kernel/image/initrd/DTB/loader及explicit config input、`-L` inventory missing declared file、`-L` inventory extra undeclared file、hash後QEMU staged-object replacement、hash後firmware/input staged-object replacement、hash驗證後profile/launch_config snapshot替換並記錄expected/attempted digests；證明runner保留immutable validated snapshot且拒絕launch；全部launch前拒絕並於G3 freeze前驗證。H7 porting-cost claim與Rust no_std comparison deferred，E002/T313僅作sampled feasibility，不代表G3 readiness

## T314 — 目標證據鏈與機器碼 refinement 小實驗
G3 / FORMAL → QA | branch=- | conditional=False
依賴：T309, T312, T313；需求：R07, R23
寫入：formal/target/
交付：formal/target/README.md, formal/target/claims.json
驗收：
- 至少一段限定純算術的 machine-level 對照/證明可重播，測試與證明分類
- 綁定 IR/pass/ELF/ISA/boot/target digest；未證明部分明列
- 若機器碼證明不可行，標 unknown 並限定 release claim，不以測試冒充 proof

## T401 — SYSTEM CLI demo
G4 / DOMAIN → QA | branch=- | conditional=False
依賴：T308；需求：R06, R13
寫入：demos/system/
交付：demos/system/README.md, demos/system/module.evy
驗收：
- 真實編譯及執行
- 受控 host input
- 功能及資源契約通過

## T404 — Benchmark runner、模型與基線實作
G4 / EVAL → QA | branch=- | conditional=False
依賴：T308, T003；需求：R16
寫入：benchmarks/runner/, benchmarks/baselines/
交付：benchmarks/runner/reproduce.sh, benchmarks/baselines/lock.json
驗收：
- 實際 model/tool/price/hardware 版本
- paired trials
- hidden corpus 不給作者

## T405 — First Choice 與正式盲測、成本/正確性分析
G4 / EVAL → QA | branch=- | conditional=False
依賴：T401, T404, T111, T313；需求：R16
寫入：benchmarks/results/
交付：benchmarks/results/raw.jsonl, benchmarks/results/report.md, benchmarks/results/protocol-lock.json, benchmarks/results/matrix-validation.json, benchmarks/results/model-call-attestations.jsonl, benchmarks/results/oracle-audit.json, benchmarks/results/false-acceptance-report.json
required_check_ids（15個per-call authorization IDs唯一權威來源為execution/t405-sensitivity-matrix.json#/validation_contract/required_check_ids；tasks.json及schemas/task.schema.json完整鏡像；matrix-validation report只驗證ID array/digest match、不要求call發生前不存在的per-call結果；另列恰19個semantic validator checks；SHA-256(UTF-8("eonvyrt-t405-required-checks-v1\n" || canonical_json(list)))=eaa248fc90f58d3b8d8e705138a699249eab5dfed8265c8f9b1f42e8150efeb4）：blueprint_task_commit_matches_authorized_contract; private_repository_commit_and_write_set_match_lease; task_attempt_matches_current_lease; lease_identity_epoch_digest_scope_base_and_expiry_are_current; owner_policy_is_current_unrevoked_unexpired_and_budgeted; model_call_id_configuration_and_capability_match_scope; provider_identity_and_model_policy_are_verified; protocol_matrix_lock_and_all_schema_digests_match; semantic_validator_source_or_image_and_tool_digests_are_pinned; runner_workflow_identity_and_digests_match; review_policy_schema_task_acceptance_and_evidence_checks_match; author_and_reviewer_identities_are_trusted_distinct_principals; validated_immutable_snapshot_is_reused_without_replacement; attestation_signature_is_trusted_and_valid; zero_accepted_bootstrap_rule_forbids_all_go_paths
驗收：
- 正式樣本恰為60個新合成cases（固定40 core/20 maintenance；不得用至少60、擴增或結果後替換）× 3個固定model families × 5個matched repetitions R0-R4 × 2 arms，共900 paired blocks/1800 arm trials；失敗納入分母
- Free-choice獨立exploratory cohort恰60個frozen prompts × 3 families = 180 choices；選項限Eonvyrt/pinned Rust/兩者皆不偏好/資訊不足或無法選擇，報各選項count及占180已送達比例；無效/空白列入分母且不算有效偏好，自由文字不評分；confirmatory H8 deferred
- T405須先有有效G4/EVAL owner scope及非null owner-approved USD cap，並凍結每arm time cap與含180 free-choice calls的總wall time、價格/工具/取消/保留費；目前無scope且budget null，維持BACKLOG/BLOCKED、禁止正式paid run
- Provider ID、model ID與適用的versioned provider/model policy必須來自已驗證且current的trust source並符合owner scope；provider/policy缺失、revoked或mismatch時，T405保持BACKLOG/BLOCKED且不發模型呼叫。
- 依benchmark.md以paired task-cluster bootstrap與凍結seed/實作計CI；接受率non-inferiority的單側95% CI下界須>-5pp；現行唯一GO改善路徑是接受率差的單側97.5% CI下界>+10pp，且+15pp alternative的模擬decision sensitivity須>=0.80；此門檻只適用primary scenario p0=.70/p1=.85/ICC=.10/conditional Frechet lambda=.50；全部120個有效ICC/dependence cells逐格報告，未達門檻的cells不支持敏感度/robustness claim；成本改善路徑disabled。固定10,000個resamples中若任一resample任一arm為0 accepted，相關accepted-denominator metric/CI unavailable，不得刪除/替換resample，整個E003/T405 INCONCLUSIVE且任何路徑均不得GO；H8 free-choice只作exploratory，不解鎖gate
- GO須符合上述唯一可用的acceptance-rate改善門檻、100% required conformance、Critical/High false acceptance=0及benchmark.md runtime/RSS上限；cost/cost-per-accepted不得支援GO或成本優越claim。E003不測H2，T302的Atlas feature acceptance不是H2 evidence；不得在T405報告H2結果或泛化主張。其他依凍結門檻給NO-GO/INCONCLUSIVE
- 分離自由選擇率與強制product-bundle比較；Relay vs JSON/結構基線是獨立消融，須另有task/protocol/預算，不可混入E003
- 在首個model call前必須凍結並交付benchmarks/results/protocol-lock.json及benchmarks/results/matrix-validation.json。矩陣唯一來源execution/t405-sensitivity-matrix.json，protocol=T405-E003-SENSITIVITY-v1.3；canonical semantic SHA-256=1606e08aede8befe2dadaec01f3db8ce845fc5505e98ef2468b567b85c047412；raw file-byte SHA-256（SHA256SUMS）=e200b55fa77e6fe36625bb0ffce143111d85bad2d7e37e04c47d5541ffc8b169；兩個digest不可互換。矩陣Schema SHA-256=44a9f02520cbc84fb7b4517bda5688b6c2d6f9937bfa8d8ae8a66e6dbf9654a8；lock schema=schemas/t405-protocol-lock.schema.json（byte SHA-256=2fb9bcf34bd6c84fddbbe9072271cbbea2fd16ea802ed1b23a3cbb5f0c9bbe44），report schema=schemas/t405-matrix-validation.schema.json（byte SHA-256=053841f6922087b2fd0f59bd25156af80139bf28f845ac4ea442fbd6a6df6e2c），protocol lock pinning matrix/matrix-schema/effect/call-attestation/task/evidence/review/report-schema digests，lock-schema digest亦由凍結T405 task/Blueprint commit pin。Lock必須列canonicalization/domain separator、matrix/schema digests、validator ID/version（eonvyrt.t405.matrix-validation 1.3.0）、algorithm reference、15個per-call authorization IDs與19個semantic validator IDs兩個完整清單、counts及成本/zero-accepted限制；report必須依matrix-validation schema列出protocol-lock、matrix、所有schema的expected/observed SHA-256與狀態、恰19個semantic檢查各自PASS/FAIL，另列per-call ID清單/digest match（不偽稱per-call結果）、computed counts、validator ID/version、UTC時間、review status及獨立QA reviewer identity；reviewer identity digest必須與author identity digest不同且review PASS。獨立驗證者須實際依凍結algorithm執行，重算10 marginal pairs、完整120 acceptance與18 cost Cartesian cells、p1=p0+delta、strict interior probabilities、positive beta parameters和Frechet四格nonnegative；只有lock/artifact/schema digest、所有semantic checks及review皆PASS才可開始任何model call；任何missing/mismatch/non-PASS均fail closed/BLOCKED，沒有fallback或默認PASS。p1=1.00和1.05均排除。
- 18-cell cost_ratio是candidate/pinned Rust baseline的mean all-in cost per assigned arm trial；paired lognormal兩臂同CV，cost pairs只在matched block內有指定correlation，失敗成本與per-assigned-trial單位保留。cost draws與acceptance獨立僅為unsupported simulation assumption：目前無paired empirical evidence，成本與cost-per-accepted只供sensitivity/pilot描述、不得作T405 GO或成本優越claim；恢復須另立pre-run EVAL task、有效owner scope/non-null USD cap，並提交足夠paired independence evidence或有理據的joint model及新decision rule。
- 所有failed/timeout/invalid/cancelled/no-output/post-prompt retry與model/tool/runner已發生成本保留、不替代trial；post-prompt retry使cohort INCONCLUSIVE。QA確認的prompt前harness reserve recovery成本納入USD cap並平均分配到兩arm，shared fixed costs亦按assigned trials平分。
- runtime/RSS使用三fixture medians的中位數≤1.20×及最大值≤1.50×，不用三個fixture medians估p95；RSS≤1.25×。T404凍結runner/image、CPU、1-core/2-GiB boundary、tools與wrapper/input/output digests；缺pin即BLOCKED/INCONCLUSIVE
- 每個實際model call前，可信runner須驗證、簽章並追加一筆schemas/t405-call-attestation.schema.json格式記錄至model-call-attestations.jsonl，完整綁定public Blueprint及task commit、private repo/commit、task attempt、call ID/config、lease ID/epoch/digest/scope/base/expiry、owner policy ID/digest/revocation sequence/expiry/cap、verified provider/model policy、protocol/matrix/全部schema digests、validator source或pinned-image及tool digests、runner/workflow identity+digest、review record及signature；所有expected/observed必須相等且使用同一immutable validated snapshot，否則該次dispatch前DENY。
- ALLOW須要求被digest綁定的matrix-validation report與其per_call_check_contract.status都PASS，並綁定pre-call oracle-audit digest/status=PASS。Attestation須檢查reviewer policy仍有效，並以可信憑證及簽章驗證作者和reviewer是互異principal、角色覆蓋T405 task及owner-policy要求；task/schema/evidence required_check_ids須與凍結的15項清單完全一致，required_check_results key set一致且全PASS。每筆缺失/重複、過期/撤銷scope、任何不符/UNKNOWN、身份或簽章無效均fail closed；schema shape PASS本身不授權model call。
- 每個實際model call必須恰有一筆新鮮、簽章有效且`dispatch_decision=ALLOW`的attestation；`record_id`和`model_call_id`在JSONL各自唯一，raw trial及T405 evidence以同一model_call_id關聯並保存該attestation與精確PASS `matrix-validation.json` artifact的SHA-256以及其`per_call_check_contract.status=PASS`。Attestation schema是closed object；所有expected/observed commit/digest均需field-level equality PASS，且綁定矩陣canonical semantic及raw-byte digests、oracle-audit digest/status、Blueprint task commit/record、private repo/base/write set、attempt、live lease ID/epoch/record/scope/base/expiry、owner policy ID/digest/revocation sequence/expiry與non-null positive USD cap、provider/model trust、protocol/matrix/lock/validation report/all schema digests、validator source-or-image/tool、runner/workflow、task acceptance/evidence required checks/results、immutable snapshot，以及已驗證互異author/reviewer principals及角色coverage。任一缺欄、預期/觀察值不等、任何check非PASS、信任/簽章/期限/撤銷不符、snapshot替換或重複/缺失call record均於模型呼叫前DENY。
- Attestation簽章只允許Ed25519或ECDSA-P256-SHA256；簽署bytes為拒絕duplicate JSON keys後按RFC 8785 JCS UTF-8 canonicalize的完整record，排除`attestation_signature`本身但包括`dispatch_decision`，並以`eonvyrt-t405-call-attestation-v1`加單一LF作domain separator。簽名payload expected/observed digest、可信runner policy和freshness皆須PASS；schema-shape PASS不授權dispatch。
- Protocol lock及matrix-validation report必須記錄effect/call-attestation/task/evidence/review schema與validator implementation/source-or-image及tool的expected/observed byte digests；validator name/version不能替代implementation/tool pin。T405維持BACKLOG/BLOCKED，直到有效owner policy/provider及non-null owner-approved USD cap均已驗證。
- 固定pins：matrix canonical semantic digest 1606e08aede8befe2dadaec01f3db8ce845fc5505e98ef2468b567b85c047412；raw matrix file-byte SHA-256 e200b55fa77e6fe36625bb0ffce143111d85bad2d7e37e04c47d5541ffc8b169；matrix schema 44a9f02520cbc84fb7b4517bda5688b6c2d6f9937bfa8d8ae8a66e6dbf9654a8；protocol-lock schema 2fb9bcf34bd6c84fddbbe9072271cbbea2fd16ea802ed1b23a3cbb5f0c9bbe44；validation schema 053841f6922087b2fd0f59bd25156af80139bf28f845ac4ea442fbd6a6df6e2c；effect schema dafa6cad73e8f195f748aa965eaac5ef5f6cb66d82d39d41acbe28173347e742；call-attestation schema 72df56896f460f09f032f04053c0450f1c1fcfcd10ae3290ed51819a36cce55c；task schema 492ed8e62987f6c9f73a87372b5d69c172bc622197dccbaa1c5b0985945412b5；evidence schema b950c792c0414aec5468c3e8e3e731b3401cf8deb67db3097dad86461916048e；review schema bbaed3ad46de896fb200531cc015faa15fc782d762e4b94ad75615d750265feb。required_check_list_sha256= eaa248fc90f58d3b8d8e705138a699249eab5dfed8265c8f9b1f42e8150efeb4；其domain separator為eonvyrt-t405-required-checks-v1及canonical JSON list。所有pins須逐項出現在預先鎖定protocol與expected/observed validation evidence。
- 每個實際T405 provider call（含180個free-choice calls）須先有一筆`schemas/effect.schema.json` 0.6-draft prepared reservation：唯一model_call_id一對一綁reservation_id、logical_action_id、idempotency_key、prepared-event ID及SHA-256；每call action cap=1，USD-micro與wall-time cap為正，且成功原子reserve後才能呼叫。attestation須以expected/observed與PASS狀態驗證所有identity/caps並簽章；evidence記錄同一reservation/action/key/prepared-event/caps與effect schema digest。task/owner USD cap null/0、費用未估或reserve失敗時無paid call。Dispatched/unknown outcome不得自動重放；unknown需獨立read-only reconciliation及review，T405 dispatch後trial retry使cohort INCONCLUSIVE。
- Provider request action identity：每筆prepared effect event及簽章call attestation須含完全相同的closed canonical provider_request欄位（model_call_id、provider_id、provider_policy_sha256、model_id、model_configuration_sha256、payload_ref、payload_sha256）。以SHA-256(UTF-8("eonvyrt-t405-provider-request-v1\n") || RFC 8785 JCS UTF-8 canonical JSON；拒絕duplicate keys)計算，且digest必須等於effect action_sha256、attestation expected/observed request與prepared action digest；T405 evidence列provider_request_sha256、effect_action_sha256及provider_payload_sha256並由可信runner重算一致。payload_ref須指向不可變、存取受控payload；只存reference/digest，絕不記錄prompt/payload bytes。該核對納入既有`model_call_id_configuration_and_capability_match_scope` required check；任一不等即呼叫前DENY。
- E003 primary estimand is the complete frozen Eonvyrt agent-development product bundle (language plus locked Agent toolchain/interface) versus pinned Rust on the same eligible synthetic software tasks; report a product-bundle effect, not a language-only causal effect. Language-only attribution needs a separate factorial/ablation study isolating Relay, query/self-description, context and other tooling.
- Before any call, independent QA audits the exact 60-case hidden task/oracle manifest, adequacy, custody, case/oracle/scoring digests, scoring and leakage; `oracle-audit.json` conforms to `schemas/t405-protocol-lock.schema.json#/$defs/oracle_audit`, and its digest/status is bound by protocol lock, matrix-validation report and every attestation. The report PASS schema condition requires oracle-audit checks and `per_call_check_contract.status=PASS`; ALLOW also requires both.
- The 30-minute/call and 450-hour/forced-arm, 90-hour/free-choice and 990-hour total limits are summed call-wall ceilings, not calendar duration, owner scope or USD budget. Stop before exceeding any ceiling; cap exhaustion or incomplete cohort is INCONCLUSIVE/no GO.
- T405 false-acceptance evidence is `benchmarks/results/false-acceptance-report.json`: apply the same 120 eligible negative controls to each arm's frozen acceptance/scoring pipeline, at least 20 per class across six predeclared classes (oracle/test/custody, semantic constraint, artifact/hash, provenance/evidence, unauthorized capability/effect, scoring/reviewer tampering). QA preclassifies severity and an independent checker adjudicates; zero Critical/High false accepts required in each arm, any such accept is NO-GO, and missing quotas/evidence or UNKNOWN is INCONCLUSIVE/no GO. H3/T006's 70 G0 control-plane mutants remain separate and cannot count toward this quota.
- Report sensitivity for all 120 valid acceptance cells; the >=80% simulated decision-sensitivity threshold applies only to the primary scenario p0=.70, p1=.85, ICC=.10, conditional Frechet lambda=.50 at the +15pp alternative. Cells below threshold support no robustness claim.


## T406 — 語義版本、遷移及自舉策略
G4 / ARCH → FORMAL | branch=- | conditional=False
依賴：T308；需求：R10, R17
寫入：spec/, adr/
交付：spec/migration.md, adr/0004-self-host.md
驗收：
- 兩版本 migration fixture
- 未知 op fail closed
- 自舉根信任與 rollback 計畫

## T407 — Alpha release decision / G4
G4 / RELEASE → SEC | branch=- | conditional=False
依賴：T401, T405, T406；需求：R07, R10, R12, R16, R17
寫入：releases/g4/
交付：releases/g4/gate.json, releases/g4/limitations.md
驗收：
- 依預註冊門檻
- 安全 regression 不放行
- 列出實際未完成項
- 只在未過期、未撤銷、版本化owner policy明列的destination/capability/resource範圍內，由RELEASE role依gate evidence與獨立review發布；不逐次要求owner簽核
- G4 報告不宣稱 UI/Tensor/真實硬體已完成；決策為 go/pivot/stop/inconclusive 並明列未達項

## T501 — 核准 G5 單一研究分支與額外預算
G5 / ARCH → SEC | branch=- | conditional=True
依賴：T407；需求：R14, R15, R17
寫入：adr/g5/
交付：adr/g5/scope.md
驗收：
- G4 證據支持擴張
- owner 另行核准
- 未選分支 deferred/cancelled，而非假 DONE
- 只選 ui/tensor/realtime/circuit 之一；未選不派工且不宣稱完成

## T502 — Tensor 研究 POC（有條件）
G5 / DOMAIN → QA | branch=tensor | conditional=True
依賴：T501；需求：R14
寫入：dialects/tensor/
交付：dialects/tensor/spec.md, dialects/tensor/tests/
驗收：
- 僅在選定分支時執行
- CPU reference/shape/gradient 測試
- 精度政策

## T503 — 即時/物理控制模擬 POC（有條件）
G5 / DOMAIN → SEC | branch=realtime | conditional=True
依賴：T501；需求：R15
寫入：dialects/realtime/
交付：dialects/realtime/spec.md, dialects/realtime/simulation/
驗收：
- 僅選定時執行
- tick/deadline/故障模型
- 無實體設備控制

## T504 — 硬體電路模擬 POC（有條件）
G5 / DOMAIN → FORMAL | branch=circuit | conditional=True
依賴：T501；需求：R15
寫入：dialects/hw/
交付：dialects/hw/spec.md, dialects/hw/tests/
驗收：
- 僅選定時執行
- clock/reset/width/等價測試
- 不宣稱實體工藝驗證

## T506 — UI state/event dialect 與瀏覽器 demo
G5 / DOMAIN → ARCH | branch=ui | conditional=True
依賴：T501；需求：R13
寫入：dialects/ui/, demos/ui/
交付：dialects/ui/spec.md, demos/ui/README.md
驗收：
- 與 TS strict 基線；狀態/事件/契約明確
- 瀏覽器宿主能力受限；原型不替代 DOM 標準

## T507 — UI 鍵盤、多尺寸與獨立安全測試
G5 / QA → SEC | branch=ui | conditional=True
依賴：T506；需求：R06, R13
寫入：tests/ui/
交付：tests/ui/report.md
驗收：
- 鍵盤導航、錯誤狀態、多尺寸、未授權效果負例
- 無障礙需實測，非僅 screenshot；與 SYSTEM 契約互通

## T508 — G5 ui 研究 Gate
G5 / RELEASE → QA | branch=ui | conditional=True
依賴：T507；需求：R13, R16, R24
寫入：releases/g5/ui/
交付：releases/g5/ui/gate.json
驗收：
- 獨立核對單一分支 evidence、預算、域基線和 scope
- 未選分支標 deferred；不得宣稱跨域或安全認證全部完成

## T509 — G5 tensor 研究 Gate
G5 / RELEASE → QA | branch=tensor | conditional=True
依賴：T502；需求：R14, R16, R24
寫入：releases/g5/tensor/
交付：releases/g5/tensor/gate.json
驗收：
- 獨立核對單一分支 evidence、預算、域基線和 scope
- 未選分支標 deferred；不得宣稱跨域或安全認證全部完成

## T510 — G5 realtime 研究 Gate
G5 / RELEASE → QA | branch=realtime | conditional=True
依賴：T503；需求：R15, R16, R24
寫入：releases/g5/realtime/
交付：releases/g5/realtime/gate.json
驗收：
- 獨立核對單一分支 evidence、預算、域基線和 scope
- 未選分支標 deferred；不得宣稱跨域或安全認證全部完成

## T511 — G5 circuit 研究 Gate
G5 / RELEASE → QA | branch=circuit | conditional=True
依賴：T504；需求：R15, R16, R24
寫入：releases/g5/circuit/
交付：releases/g5/circuit/gate.json
驗收：
- 獨立核對單一分支 evidence、預算、域基線和 scope
- 未選分支標 deferred；不得宣稱跨域或安全認證全部完成

## T601 — 另行授權自舉 RFC 與信任模型
G6 / ARCH → SEC | branch=- | conditional=True
依賴：T407；需求：R10, R17, R23
寫入：adr/g6/
交付：adr/g6/scope.md
驗收：
- 所有者獨立批准 G6，選定單一可重寫子系統
- 獨立 bootstrap/checker 路徑與 rollback；禁止重寫 TCB 自我批准

## T602 — 最小自舉與獨立交叉驗證
G6 / RELEASE → FORMAL | branch=- | conditional=True
依賴：T601；需求：R10, R17, R23
寫入：bootstrap/
交付：bootstrap/README.md, bootstrap/evidence.json
驗收：
- 保留舊 bootstrap；兩條途徑比較可觀測行為與 build provenance
- 證據不充分停止，禁止將自舉等同自證正確

## T603 — G6 自舉研究 Gate
G6 / QA → SEC | branch=- | conditional=True
依賴：T602；需求：R07, R10, R17
寫入：releases/g6/
交付：releases/g6/gate.json
驗收：
- 獨立重播及遷移/rollback；信任根未被未授權替換
- 明列證明/測試/假設/unknown；不自動批准發行
