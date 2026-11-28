# Blueprint v0.2.0 — 原始套件驗證紀錄
日期：2026-11-28。以下是隨提供的 v0.2.0 套件交付的歷史紀錄，不是本次 repository-readiness 修訂的驗證報告，也不是語言實作或運行安全保證。該歷史紀錄未在本次工作中重新執行或獨立確認。

## 實際執行
- `python3 tools/validate_plan.py`：PASS；62 個 task IDs、24 項需求追溯、83 筆來源記錄、DAG 無循環、G0–G4 gate 前置與 closure、G5 各互斥分支、G6 獨立前置、46 個舊 ID 遷移映射檢查。
- JSON Schema：PASS；6 份 Draft 2020-12 schema 定義、62 個 task instances、3 個 illustrative JSON instances。這不代表真實 hardware schema 語義、權限、attestation 或 compiler 已驗證。
- `python3 tools/test_plan.py`：13 個測試通過（1 個正例、12 個負例）；cycle、提前 gate、跨分支依賴、假 DONE、未授權預算、unsafe default、跨 gate、self-review、path escape、scope、unknown done、非 dependency-closed done 均拒絕。測試僅針對離線 metadata validator。
- `python3 tools/validate_plan.py --ready`：T001、T002、T003；是初始假設候選，非實際派工權限。
- 所有 JSON 解析、UTF-8 文件讀取、任務目錄與 task ID 比對、來源 ID 引用抽查、SHA-256 清單與 ZIP archive integrity：本包完成後重新檢查。

## 研究與設計限制
54 筆舊來源記錄原樣保留並標 inherited；新增 29 筆研究記錄（其中含重要舊研究的重新查詢或相關文件），總 83 筆記錄並非 83 篇彼此獨立的完整審閱論文。公開搜尋結果／索引摘錄與原計畫資料是本版基礎；未逐一重訪全部 URL、未重現 issue、未跑編譯器、Lean、QEMU、Sail、硬體、模型或 Agent benchmark；未查付費標準全文。所有驗收數值、成本分配、技術選型與階段為計畫提案。0.2.0 是 blueprint 版本，不是已發布 compiler 或已證明語言版本。真實 scheduler、CI、EV0/EVIR、Matter、Genesis、proof、Agent experiments 均待開發。JSON examples 為 illustrative，不得執行或部署。

未對 GitHub / Cloudflare 進行任何新操作。網域與組織為先前已建立狀態，實收信件、DNS 同步、主 repo、connector 授權、商標與 package identity 仍待 G0 核對。若舊 Agent 已開始工作，需按 migration.json reconcile；此包不是外部狀態權威來源。無預算/執行授權，本包不會啟動任務。

## Repository-readiness revision — 2026-11-29

This revision clarified the standalone public Blueprint repository boundary, kept the formal Eonvyrt implementation project private, added contribution/security/support/provenance documentation, and recorded unresolved license status. The task plan now maps each `write_set` to the separate private formal repository; bootstrap and example docs forbid creating those paths in this public Blueprint checkout. A read-only GitHub check confirmed that private vulnerability reporting is enabled for the Blueprint; `SECURITY.md` records the confidential Security/Advisories route, public Issues for non-sensitive reports, and the unverified reporting route for the separate formal project. No project scripts or tests were run for this revision. `SHA256SUMS` is regenerated for the local changes; independent rights and notice clearance remains open. This local work did not push files, change GitHub settings, or publish a product release.
