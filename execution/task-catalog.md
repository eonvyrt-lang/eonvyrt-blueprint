# 任務目錄 v0.2（由 tasks.json 生成）
全部 BACKLOG；條件分支需另行授權。依賴為拓撲順序，不以 ID 數字順序派工。每項 `write_set` 與 `deliverables` 路徑均以 `write_set_repository` 指定的 `eonvyrt-formal-private`（獨立 private `eonvyrt-lang/eonvyrt`）為根；不以本 public Blueprint repo 為根。此目錄列出的 `orchestrator/`、`ci/` 等都是該 private repo 內的未來規劃路徑。無法驗證或取得 private repo 時應 BLOCKED，不可在 Blueprint checkout 建立這些路徑。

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
G0 / SEC → QA | branch=- | conditional=False
依賴：無；需求：R06, R09, R12, R24
寫入：security/
交付：security/threat-model.md, security/policy.json
驗收：
- 界定信任邊界與攻擊情境
- 預設 deny 且 owner 核准預算/權限

## T003 — 預註冊 pilot 與基線
G0 / EVAL → QA | branch=- | conditional=False
依賴：無；需求：R16
寫入：benchmarks/protocol/
交付：benchmarks/protocol/protocol.md, benchmarks/protocol/cases.jsonl
驗收：
- 至少24候選任務與公平基線
- 固定主要指標及 holdout 保管
- 不聲稱已有結果

## T004 — 執行 harness 與 lease 狀態機
G0 / ORCH → SEC | branch=- | conditional=False
依賴：T002；需求：R09, R11
寫入：orchestrator/
交付：orchestrator/README.md, orchestrator/lease-tests.json, orchestrator/implementation/, orchestrator/tests/
驗收：
- 同 write scope 競爭僅一 winner
- 過期 epoch 拒絕
- 預算超限停止與 crash recovery 可重播
- 實際可執行 lease/epoch/budget reserve/recovery 測試，而非僅規格文件；worker 無整合憑證

## T005 — 固定工具鏈與隔離 CI
G0 / RELEASE → SEC | branch=- | conditional=False
依賴：T002；需求：R10, R12
寫入：ci/, toolchains/
交付：ci/README.md, toolchains/lock.json, ci/scripts/
驗收：
- 工具版本/容器 digest 實際驗證
- 無 secrets/外網 runner
- 提供可執行 test command
- 實際執行乾淨 runner 測試、退出碼及不可變 evidence；未建立外部服務時採本地獨立 runner

## T006 — 建立獨立 oracle 與測試權限
G0 / QA → ARCH | branch=- | conditional=False
依賴：T001, T003；需求：R01, R07, R16
寫入：tests/oracle/
交付：tests/oracle/README.md, tests/oracle/manifest.json
驗收：
- 凍結正負例及 hidden suite 策略
- 作者不能改 oracle
- 測試故意錯誤可被抓到

## T007 — G0 啟動 Gate
G0 / RELEASE → QA | branch=- | conditional=False
依賴：T001, T002, T003, T004, T005, T006, T008；需求：R06, R09, R16, R24
寫入：releases/g0/
交付：releases/g0/gate.json
驗收：
- 全部七個依賴的獨立證據齊全（含 T008 新架構選型）
- owner budget 已確認
- 無 critical 缺陷且 G1 可派工

## T008 — 凍結 v0.2 架構與研究技術選型
G0 / ARCH → SEC | branch=- | conditional=False
依賴：T001, T002；需求：R18, R19, R20, R21, R22, R23, R24
寫入：adr/v02/
交付：adr/v02/architecture.md, adr/v02/research-matrix.md
驗收：
- 比較 MPS/MLIR/Sail/Zephyr/Rust no_std/Unikraft；每項採用或拒絕有理由
- 明定 EV0/EVIR/Engineering Model/target separation 與 G3 模擬邊界
- 凍結 profile、TCB、原始來源 hash；無未決關鍵衝突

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
- 1000 seeded 程式可重播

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
- 1,000 seeded cases
- 未完成 proof 不虛報
- 最小 Relay API 及 First Thought pilot evidence；冷啟動不可行則停或 RFC pivot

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
- 至少三模型家族各完成四個新合成純核心任務的試驗；未成功計分母
- 同模型 JSON vs Relay；同等資訊及預算，記錄工具/修復成本
- 結果只作可行性，失敗須提出縮小或改善方案；不冒充正式 G4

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
G2 / RUNTIME → SEC | branch=- | conditional=False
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
G3 / SEC → QA | branch=- | conditional=False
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
G3 / QA → ARCH | branch=- | conditional=False
依賴：T302, T303, T304, T305, T306；需求：R02, R08, R09, R12
寫入：tests/relay/
交付：tests/relay/report.md
驗收：
- 模擬 concurrent edits/lease expiry/crash
- false acceptance 測試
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
G3 / ARCH → SEC | branch=- | conditional=False
依賴：T210, T008；需求：R19, R20, R23, R24
寫入：spec/matter/, targets/matter/
交付：spec/matter/contract.md, targets/matter/qemu-virt.json
驗收：
- 鎖定單一 QEMU RISC-V virt 版本/ISA/boot mode；資料來源與未知欄位明示
- 規格與實際 simulator 配置一致；拒絕衝突/未核准裝置
- 不推測真實電路板、不允許實機操作

## T310 — Matter descriptor 檢查與有限匯入
G3 / IR → SEC | branch=- | conditional=False
依賴：T309；需求：R19, R23, R24
寫入：crates/matter/
交付：crates/matter/Cargo.toml, crates/matter/tests/
驗收：
- 驗證 memory ranges、access width、side effect、IRQ 與 capability closure
- SVD/DT 任選一個有限匯入樣例，未知保留，不自行填值
- 負例：overlap、overflow、read-clear、reserved bits、digest mismatch

## T311 — Genesis 最小 boot/runtime 組合
G3 / RUNTIME → FORMAL | branch=- | conditional=False
依賴：T309, T310, T211；需求：R20, R21, R23
寫入：crates/genesis/, targets/boot/
交付：crates/genesis/Cargo.toml, targets/boot/manifest.json, targets/boot/tests/
驗收：
- manifest 決定 startup/stack/sections/trap/uart；無 OS syscall、無動態依賴
- 缺件、循環、重疊、target mismatch 拒絕
- 獨立 build 可重現；列出 boot ROM/firmware 是否使用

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
G3 / QA → SEC | branch=- | conditional=False
依賴：T312, T311；需求：R07, R19, R20, R21, R23, R24
寫入：tests/first-contact/
交付：tests/first-contact/report.md, tests/first-contact/fixtures.jsonl
驗收：
- pin QEMU、boot path、image SHA；OS 無依賴證據
- UART 輸出預先凍結的純整數結果；執行有 timeout 並保留 trace
- 至少 20 正負 fixture；未知 register、錯 target、超界、禁止真機、非法 manifest 均拒絕
- 不宣稱 simulator 等於實體硬體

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
交付：benchmarks/results/raw.jsonl, benchmarks/results/report.md
驗收：
- 正式60題（40 core/20 maintenance）及預註冊樣本；資金不足 pilot-only/inconclusive，不算 superiority pass
- 失敗納入分母
- CI 與原始資料
- 依門檻給 go/no-go/unknown
- 分離自由選擇率與強制語言比較、Relay vs JSON/結構基線
- 以至少60 core/maintenance 題與預先登記門檻作 G4 決策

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
- 在已設定的 project-level release policy 範圍內，由 RELEASE role 依 gate evidence 與獨立 review 發布；不逐次要求 owner 簽核
- G4 報告不宣稱 UI/Tensor/真實硬體已完成；選擇 go/pivot/stop 並明列未達項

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
