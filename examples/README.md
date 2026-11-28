# 示意資料（不可部署）
module.evy.json / diagnostic.json 是 EVIR 與診斷草案。新增 target、Genesis、Engineering Model 的 illustrative JSON 供格式檢查；位址非 QEMU 真實 map，零 digest 是占位符，不能用於 build、證明或授權。JSON Schema 只驗證結構；重疊、capability、trust、dependency closure、signature 等由未來工具實作。所有 examples 不代表已驗證程式或硬體。

## Execution task path example

`execution/tasks.json` describes proposed future work. Every task declares `write_set_repository: "eonvyrt-formal-private"`; its paths are relative to the separate private `eonvyrt-lang/eonvyrt` repository. For example, a task with `write_set: ["orchestrator/"]` and `deliverables: ["orchestrator/README.md"]` targets that private repository. This fragment does not request or authorize creating `orchestrator/` in the public Blueprint repository. If the private repository is unavailable or its identity cannot be verified, the task must be blocked.
