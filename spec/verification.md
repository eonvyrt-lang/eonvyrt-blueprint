# 可信驗證、Lean 及證據制度

## 1. 保證的邊界

Lean 是相依型別理論的 proof assistant/程式語言，tactic 及 AI 可搜尋 proof term，由 kernel 檢查。其工作是驗證命題在給定定義、邏輯與假設下成立，不是自動知道世界真相。Lean 4.34.0 的修復記錄也提醒我們 kernel 本身可能有錯。[S13–S14] 因此 Eonvyrt 先借助 Lean，而非從零建立新邏輯。採獨立形式模型與 checker，不能只讓 Rust compiler 對自己的輸出說「正確」。

AlphaProof Code 的做法值得直接研究：凍結規格、模擬目標 machine code、由不同 prover agents 找證明、checker 裁決。其 Signal 案例只證明指定安全性質，並非所有執行、環境或軟體皆無錯。[S16] G2 先證明 EV0 有限片段的性質；native backend 先差分測試，完整機器碼 refinement 是後續獨立研究，不可宣稱已完成。

## 2. 信任鏈 / TCB ledger

| 元件 | 初期角色 | 風險 / 證據 |
|---|---|---|
| 規格/需求 | 批准命題 | 規格可能錯，獨立需求審查、反例、可達性與非空前提 |
| Lean kernel + runtime | 檢查 proof terms | 固定版本、外部 checker 評估、供應鏈、核漏洞追蹤 |
| EVIR serializer/parser | 連接 artifact 與數學模型 | canonical hash、round-trip、schema 對照、獨立 parser tests |
| Rust validator | 實際拒絕非法程式 | 與 Lean typing relation 的對照；未有 soundness proof 前標 tested |
| Interpreter | executable semantics oracle | 獨立 reference、golden cases；不可由同一 implementation 自證 |
| LLVM/Wasm/native backend | 生成可執行碼 | translation validation、差分測試；未涵蓋的 pass/ABI 明列假設 |
| Host/OS/hardware | 執行與物理環境 | target profile、隔離、HIL；資料、感測、DMA 不自動在證明內 |
| CI/簽章/排程器 | 保存及驗證 evidence | 独立 runner、固定 image、簽章 key 隔離、重現性 |

每個 property 都要登錄：claim ID、spec digest、artifact digest、scope、preconditions、assumptions、tool version、proof/test log digest、verdict 及獨立 reviewer。無法重播的紀錄只能標 unknown。

## 3. Profile（不得以一個勾勾代替全部）

| Profile | 要求 | 可以聲稱 |
|---|---|---|
| Experimental | schema + basic verifier | 結構合法；不得直接進 production |
| Checked | 型別、資源、效果/能力驗證 + 測試 | 在指定版本及 profile 的檢查通過 |
| ProvenSubset | Checked + 指定 proof obligations 的 kernel check | 僅對列舉 property、輸入域和假設成立 |
| TargetValidated | 以上證據 + 指定 target/pass equivalence 或限定 differential evidence | 按證據標 proven/tested；不能混淆 |
| SafetyCandidate（G5+） | hazard analysis、獨立 V&V、環境測試、適用審查 | 僅認證候選，不宣稱獲認證 |

## 4. G1/G2 形式模型工作

Lean 專案由 FORMAL 建立，`Syntax.lean`, `Typing.lean`, `Step.lean`, `Arithmetic.lean`, `Safety.lean`, `Memory.lean`。先建 bitvector/範圍解釋與純 CFG，定義 `WellTyped`, `step`, `evalFuel`，建立 preservation（對 Next）、progress（對合法 state 可 step/return/trap，含 fuel/overflow），證明 checked/wrap/div 精確性及對小程式的 deterministic replay。G2 對區域子集證明 live allocation/initialized/ownership invariant，證明已核准 subset 的不變量，不聲稱 full general memory safety 直到 validator/model/host 的整體鏈成立。

Proof pipeline：spec owner 先鎖定 property、參數、假設與語義版本；prover 可反覆嘗試；gate 在乾淨 runner 編譯 Lean、檢查依賴/axiom、保存工具輸出。禁止 `sorry`, `admit`, 任意自增 axiom、未審核 `unsafe`/外部執行作可信證明。不能單靠 grep；以環境中 theorem dependency/axiom 檢查和 CI 執行 policy 作判斷，核准經典公理等基礎清單需 ADR。timeout/unknown 為未證明，不能轉成 PASS。新增 proof property 若 vacuous（不可滿足前提）或弱化結論，由 QA 產生可達 witness 和 adversarial counterexample。

## 5. 測試分層

- Unit：每 op 正例、邊界、負例（溢位、除零、符號、支配、CFG）。
- Property/metamorphic：canonical round-trip、重命名後行為一致、alpha 等價需驗證；隨機合法/非法程式與 shrink。
- Differential：獨立參考模型、EV0 interpreter、Wasm/native；相同輸入、trap、observable effects，fuel 不當作 runtime latency。
- Fuzz：parser 深度/大小、duplicate keys、invalid types、stale node、FFI/host adapters；保存 seed、最小反例。
- Mutation：QA 故意引入已知錯誤，測試應抓到；至少包括錯誤 overflow、忽略 capability、漏掉借用狀態、假 proof digest、stale lease。
- Translation validation：Alive2 類工具可驗證支援的 LLVM transforms，但有限模型及 UB 假設需記錄；unsupported pass 不宣稱 proven。[S15]
- End-to-end：乾淨 build、兩個 runner、固定目標與 hash，不能只貼測試輸出截圖。安全實體另做 HIL、hazard、專家驗證。

## 6. Gate 所需資料

每個 CI job 由 runner 發出與 commit digest 綁定的 evidence（`schemas/evidence.schema.json`）。Agent 不持有 attestation 私鑰。證據儲存為 immutable blob，log hash 與 artifact hash 必須重算；reviewer 以乾淨工作區重播。若任何 required check failure/unknown/missing，Gate fail closed。時間壓力不允許刪測試；可將未實作功能自發布範圍排除並清楚標示，而不能將未通過功能標成功。

## 7. v0.2 證據鏈擴展
G1 的 proof 與最小 Relay 同步；G2 profile/ABI 見 execution-profiles；G3 新增 Matter/Genesis 的 descriptor、linker/boot、firmware、QEMU 版本與 trace。target-verification.md 定義分層 claims。Assumed 是假設而非通過的驗證，對 required obligation 不能 PASS。Evidence schema 的 `target_sha256`、`semantic_sha256`、`profile_sha256` 等 claim-specific 欄位只在適用範圍提供；G3 target/Genesis claim policy 必須要求精確 target/profile digest，Genesis manifest 也必須綁 `profile_sha256`。Schema 本身不能斷言可信。G3 未達機器碼 theorem 的研究目標可標 unknown，但不能聲稱 target proved。獨立 runner 驗證 signature、actor separation、fresh base、policy digest，未實作之前僅為規範。

## 8. Evidence subject and build binding
Evidence is a separate attestation, never a field in the subject whose digest it evaluates. `semantic_sha256` identifies the versioned EV0 semantics/opcode registry plus executable module closure and exact imported interface/contract digests; it excludes target/profile, compiler/build settings, tests and evidence. `profile_sha256` identifies target/ABI/layout/runtime imports/boot/resource/capability profile bytes; it is separate from EV0 semantics. `artifact_sha256` identifies exact subject bytes; `commit_id` is the source repository's 40- or 64-hex Git object ID, not a SHA-256-only field. `write_set_sha256` commits to the normalized repository-relative lease write set. `spec_sha256`, test/oracle digest, owner-policy digest, task/lease identity+digest, runner, builder image/toolchain, workflow+file digest and predeclared expected-artifact contract are bound alongside the actual artifact digest. An effect record additionally binds `authorization_sha256`, the effective per-action intersection of actor, owner scope/revocation sequence, lease/write set, exact destination, capability, runner allowlist and quota. If any source commit, scope, spec/test, builder/workflow or expected-artifact input changes, the attestation is stale and required evidence must be regenerated. The schema is a draft shape; trusted actor verification, digest recomputation, signature checking and independent replay remain runner duties.
