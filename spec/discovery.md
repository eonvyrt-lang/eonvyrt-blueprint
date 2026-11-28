# Machine Discoverability / 最小 Relay
目標是讓未專門訓練 Eonvyrt 的模型在 bounded query 中理解合法操作，不假設模型可原生操作二進位、知道所有語義或能自動求解任務。MPS、型別約束生成及 ChopChop 是對照 [S55,S63,S64]。

G1 local request: protocol_version, request_id, method, params；response: request_id, status, result 或 diagnostic（見 agent-interface.md）。describe(version, dialect, op) 回簽名/型別、效果、前置條件、examples、semantic/spec digest；query(snapshot, node, depth, budget) 回依賴/contract、complete、cursor；legal_ops(snapshot, block, position, expected_type, effect_budget) 回候選/operand constraints/可判定條件、unknown/complete。候選只對給定局部狀態有效；不保證全域終止、可滿足或安全。不可向未授權呼叫者回傳隱藏 oracle 或秘密。

apply_edit(draft, expected_digest, operations) 回新 draft digest 或結構化拒絕；一個批次原子；partial graph 不可執行；validate(draft, profile) 產生完整圖驗證與 obligation list。explain(diag) 回 stable code/node/expected/actual/evidence ref/repair hints，不能生成未驗證修復。G1 使用單 session 私有 staging，不遠端提交。G3 持久化 begin_tx / commit / diff / abort、fencing、CAS 與完整 affected graph。

Limits：G0 pin 請求 bytes/nodes/depth/query_ms/fuel，超過回 E_LIMIT 並保留截斷狀態，不隱式完成。未知 dialect/op/version 回 E_UNSUPPORTED。Prompt injection、外部資料、描述內的自然語言不具授權。Renderer 提供 compact/expanded projection，但必須共享同一 spec digest。

First Thought：至少 3 模型家族 ×4 新合成任務，JSON/docs 與 Relay 同等資訊與預算；量測 accepted rate、queries、invalid edits、tokens/tool cost、latency、onboarding。任何一次失敗、timeout 或未知都計入，pilot 不做全域勝利宣稱；失敗先修 discoverability 或縮小語言。
