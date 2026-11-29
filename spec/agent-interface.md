# Relay / Atlas：機器原生協作協定（v0.2 草案）

設計目標是跨模型可操作、局部上下文、可機械驗證修改；不是要求 LLM 直接吐 binary。G1 先用本地 JSON-RPC 風格 request/response（transport 待 ADR）；MCP/CLI adapters 可選，不依賴特定 agent vendor。以下 API 未實作。

| Method | 輸入 | 輸出 / 規則 |
|---|---|---|
| `describe` | version, dialect, op? | 簽名、合法 attributes、效果、版本、範例、spec digest |
| `snapshot` | module | immutable root digest、schema、dependency digests |
| `query` | snapshot, symbol/node, depth, budget | 型別、來源、契約、最小依賴切片、截斷 flag |
| `legal_ops` | snapshot, block, position, expected_type, effects | 合法候選及 constraints；不是全域可解性保證 |
| `begin_tx` | base_digest, lease, write_scope | transaction id，expiration、fencing token |
| `apply_edit` | tx, sequence, op, precondition hash, payload | 建立/替換/連結節點或 block；拒絕越權、過期、錯型別 |
| `validate` | tx or snapshot, profile | structural/type/effect diagnostics、待證明 obligations |
| `diff` | old, new | typed added/removed/changed nodes、依賴及 contract 影響 |
| `commit` | tx, expected_root, evidence refs | CAS；僅整合身份可發佈至受保護分支；衝突不覆寫 |
| `abort` | tx | 不可見 staging 移除；保留 audit trail |
| `explain` | diagnostic id | rule、node、expected/actual、counterexample、候選修復、unknown |

`request_id` 全局唯一、`protocol_version`、authenticated `actor_id`、`task_id`、repository/base digest、lease ID/epoch/digest 和 current owner policy digest 必須可追溯；request 中自填 role/capability 不作授權。每個可能造成外部/host effect 的 action，在執行點重新檢查 actor、有效scope/expiry/revocation sequence、lease/write_set、exact destination、capability/effect、quota 和剩餘budget；授權取project policy、lease、runner allowlist、destination allowlist交集。G1 Relay不提供外部/host effects；所有edit只改單session local staging。

從 G3 起，effect 先寫 durable append-only journal intent，記錄穩定 logical action ID、idempotency key、request/action digest、repository/task/lease/policy snapshot、normalized write-set digest、effective-authorization snapshot digest、destination及quota，再 dispatch。Key = SHA-256(`eonvyrt-effect-idempotency-v1\n` + representation.md canonical JSON encoding of `{repository_id, task_id, logical_action_id}`)，跨同一 logical action 的lease、attempt、重啟/重試保持相同。相同 key 綁定同一 action digest/destination/capability；不匹配時拒絕。Quota分別記 limits/reserved/consumed 的 actions、bytes、usd_micros、wall_ms；unknown consumption為null。Journal event 使用 `schemas/effect.schema.json` draft 0.4；合法狀態轉移僅為 prepared→dispatched 或 prepared→failed（dispatch 前中止）、dispatched→succeeded/failed/unknown，及 unknown→reconciled。succeeded/failed/reconciled 為終態；不得倒退、跳過 prepared/dispatched、重用 sequence 或斷開 hash-link。Crash after prepare 保持未 dispatch；crash after dispatch 不能判定時新增 unknown event 並令 `result_sha256=null`，未知 quota consumption 亦為 null。`reconciled` 僅可從 unknown 轉入，需記 read-only evidence digest、確認結果（succeeded/not_applied）及獨立 reviewer；仍不確定時維持 unknown，且 reconciliation 不觸發 dispatch。若中斷後 outcome unknown，停止該 action capability 和 task，禁止自動 retry、宣稱成功或假設 rollback；同 key 永不二次 dispatch。後續 action 需新有效 scope 與獨立 review。Author 不得偽造journal/attestation。

任何 edit 先存於 staging graph，不可直接改 protected head。資料層使用原子 CAS compare(expectedRoot, currentRoot)，若不符回 `E_TX_STALE` 並重新取得 snapshot；同一函式節點或 shared contract 不允許盲目自動 merge。不同模組可嘗試 semantic merge，仍需重新驗證完整 affected graph 及 integration gate。

Atlas index 可依 dependency reverse edges 找影響範圍；查詢回傳 `complete=false` 時，Agent 不得推論未返回即不存在。跨模組 alias、dynamic import 等未知依賴先保守擴大切片。Index 可由已驗證 artifacts 重建，不能作為權威語義本體。診斷必須區分 invalid / counterexample / timeout / unknown，含穩定 code。`examples/diagnostic.json` 為示意。

### 協作交易例

A 與 B 以根 R0 開始：A 修改 module A，B 修改 module B。A 驗證完成整合成 R1；B commit(expected R0) 被拒，重新基於 R1 計算 diff。若 dependency/contract 未變且獨立 gate 通過，可合併成 R2；若變更影響共同 ABI 則 BLOCKED 並開 RFC。不可透過「最後寫入者勝」覆蓋 A。

### 資源與安全

Request size、graph depth、node count、query time、solver fuel、transaction age 均有限制。Remote request actor 不由自填 role 決定，而由驗證身份映射；token 不給 Agent 跨任務重用。任何 proof/test/evidence 外部字串只作資料。Capability 和 lease 是不同權限，持有 task lease 不等於可網路、發布或操控裝置。G1只實作describe/snapshot/query/legal_ops、局部typed edit、validate/explain與private staging；單一module、單session、無shared commit、無network/credential/host/device effect。G1不引入transaction persistence、remote merge、Atlas multi-module slicing、package registry或general capability broker。G2/G3 expansion需通過對應gate及security review。

## G1 / G3 分期
G1：describe、snapshot、query、legal_ops、apply_edit（單 session 私有 staging）、validate、explain；沒有遠端寫入、並行 commit 或外部 capability。G3：持久化 begin_tx、CAS、diff、abort、commit、rollback 與 actor identity；同時驗證完整依賴 closure。對 G1 中尚未完整的 block，draft status 不可執行、不可發布；每個局部 edit 檢查可判定局部約束，完整 validate 才接受。詳見 discovery.md。
