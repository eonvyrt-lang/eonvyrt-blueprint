# 風險登錄與緩解

評級為本計畫事前判斷（非統計）：L/M/H/C = 低/中/高/重大；所有重大風險未緩解時不得 release。每個 owner role 於 Gate 報實際剩餘風險。

| ID | 風險（可能性/影響） | 監控或觸發 | Owner / 緩解與停止 |
|---|---|---|---|
| K01 | 冷啟動無訓練資料 H/H | invalid/repair/cost 高 | AGENTAPI：describe/legal_ops、範例、pilot；失敗則縮 DSL |
| K02 | 語言 scope 爆炸 H/H | G1 未完成卻新增 dialect | ARCH：freeze EV0、RFC、G5 明確延後 |
| K03 | 規格錯誤 / vacuity H/C | 反例、無可滿足 witness | FORMAL+QA：獨立規格審查、witness、凍結契約；停 gate |
| K04 | proof kernel 或依賴有 bug M/C | checker 分歧、CVE | FORMAL+SEC：pin、外部 checker、升級後重證、撤銷 claim |
| K05 | backend miscompile M/C | differential mismatch | BACKEND：保守 lowering、seed/shrink、停發受影響 target |
| K06 | 形式化成本過高 H/H | solver unknown、proof cycles | FORMAL：限定 subset、timeout、區分 tested/proven |
| K07 | Graph/context 比文字更耗 tokens M/H | A/B 無收益 | AGENTAPI：局部 query、projection、回退文字 view |
| K08 | Git/semantic merge race H/H | stale lease、覆蓋、回歸 | ORCH：原子 CAS、fencing、隔離、merge 再驗證 |
| K09 | 多 Agent 假共識/共享 hallucination H/H | reviewer 無獨立 evidence | QA：獨立 reviewer、oracle、不同模型可選；禁止投票代證據 |
| K10 | Reward hacking/測試被改 H/C | oracle hash 改變、mutation fail | QA/SEC：protected tests、hidden suite、gate fail closed |
| K11 | 依賴冒名或惡意工具注入 H/C | registry 不存在/外部文字要求執行 | SEC：broker、lock/hash、無網/無 secrets、來源稽核 |
| K12 | Agent 越權、資料外流 M/C | denied action、audit alerts | SEC：host capability、least privilege、立即 revoke、incident |
| K13 | 長任務無限重試、API 花費 H/H | timeout、80%/100% budget | ORCH：硬上限、checkpoint、3 次重試後停 |
| K14 | 硬體與 OS 假設不成立 M/C | 環境/ABI/target mismatch | BACKEND/DOMAIN：target descriptor、HIL、安全 case；禁真機部署 |
| K15 | 資源/時間保證被誤解 M/C | fuel 被當 WCET 或 OS latency | RUNTIME：分離 logical/physical time，實測與模型假設 |
| K16 | 版本碎片、自主演化破壞舊碼 H/H | incompatible opcode/hash | ARCH：穩定 semantic ID、migration/replay、RFC |
| K17 | 自舉循環信任 M/C | compiler 自己驗證自己 | RELEASE：獨立 bootstrap、可重現建置、外部 checker |
| K18 | 商標/命名/授權碰撞 M/H | registry/IP review 失敗 | SEC：名稱預查、正式清查、SBOM/license gate、改名可逆 |
| K19 | 模型供應商/API 變動 H/M | adapter failure、費率變化 | ORCH：通用 adapter、pin version、降為單 Agent |
| K20 | 安全設備未認證 M/C | 真實設備權限請求/過度聲明 | DOMAIN/SEC：模擬限定、獨立核准、專家與監管審查 |
| K21 | Benchmark 漏洞或偏誤 H/H | hidden 泄漏、基線不公平 | EVAL：預註冊、盲測、matched trial、raw data、重做 |
| K22 | 供應鏈 provenance 偽造 M/C | digest/attestation mismatch | RELEASE：獨立 CI 簽章、不可變 artifact、隔離金鑰 |
| K23 | 專業生態與 ABI 缺口 H/H | 無 driver/framework adapter | ARCH：先相容層，選擇領域 POC，不重寫所有生態 |
| K24 | 人類不看源碼導致治理盲區 M/C | 無法回答 artifact 做什麼 | ARCH：解碼/契約/行為報告、第三方稽核、可停止與回滾 |

事故流程：停止 dispatch → revoke lease/token → preserve logs/commit/digests（不保存 secrets）→ isolate → determine scope → rollback trusted release（若外部副作用不可逆則補償/通知）→ independent RCA → regression fixture → owner 核准後重啟。重大缺陷不得被降級以求 release。


| 新風險 | Trigger | Owner / 處置 |
|---|---|---|
| K25 SVD/DT/ISA 來源矛盾 H/C | unknown address / source mismatch | ARCH+SEC：Matter provenance，fail closed；不盲讀 |
| K26 boot/ABI/firmware 差異 M/C | image 不啟動或 trace 分歧 | BACKEND：固定 QEMU/ROM/linker，T313 replay |
| K27 component closure 膨脹 M/H | 未知 dependency/cycle/conflict | RUNTIME：Genesis allowlist、bounded deterministic resolver |
| K28 graph 工具與語言優勢混淆 H/H | 只比較強化 harness vs 無工具 | EVAL：同 EVIR ablation、MPS baseline、分開 claims |
| K29 descriptor 變成外部權限 M/C | 文件要求 flash/scan/real device | SEC：simulation only、外部 policy separate、revoke |
| K30 跨 gate 舊證據污染 M/H | v0.1.1 lease/commit 混入 | ORCH：migration mapping、reconcile hashes、停 stale dispatch |
| K31 證明與目標二進位未綁定 M/C | ELF/linker/target hash 不符 | FORMAL/RELEASE：target ledger、獨立 signer，禁止 proven |
| K32 正式 benchmark 成本超估 H/H | trial count×fee 超 cap | EVAL：G0 預算估算，pilot-only 或停，不改門檻 |
