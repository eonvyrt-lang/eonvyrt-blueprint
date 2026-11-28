# 啟動操作：從計畫包到實際多 Agent 專案

## 1. 所有者的啟動配置（未提供時不假設）

依 `spec/identity.md` 使用獨立 Blueprint repository `eonvyrt-lang/eonvyrt-blueprint`；正式 Eonvyrt implementation repository `eonvyrt-lang/eonvyrt` 是另一個 private project，不得混入或公開。依 project-level 設定 repo 路徑、允許的 Agent runner/model、API 費率/總預算、CI/容器環境、外部網路 allowlist、merge bot/reviewer 身份、artifact retention、最大並行數、截止條件及 release policy。預設 G0 only、並行 2、無生產或設備權限；release 可在預先授權的 project scope 內由 RELEASE role 依 evidence gates 執行，不逐次要求 owner 簽核。未列入 scope 的外部發布/部署不因此獲准；真實 credentials 由 secret manager 發放給最小權限的 broker，禁止寫入 repo。

## 2. Blueprint 計畫包準備（只處理規劃資料）

```sh
cd Eonvyrt-Blueprint
python3 tools/validate_plan.py
python3 tools/test_plan.py
python3 tools/validate_plan.py --ready
# 僅在此 Blueprint checkout 驗證計畫檔；--ready 只是候選列表，不是執行授權。
```

本節只指向 public Blueprint repository，裡面保存 plans、specifications、schemas、examples 及文件。`execution/tasks.json` 的每個 `write_set_repository` 目前都是 `eonvyrt-formal-private`；其 `write_set` / `deliverables`（包括 `orchestrator/`、`ci/` 等路徑）以獨立 private `eonvyrt-lang/eonvyrt` repository 為根，絕不可在 Blueprint checkout 建立。Blueprint 中的 `spec/`、`schemas/` 等是本計畫包自身的內容，不是那些 task outputs。`validate_plan.py` 和 `test_plan.py` 只處理這份計畫包；不會執行任務。

實際派發 task 前，為每個 worker 建立目標 private repository 的獨立 worktree/container clone，確認 repo 身分、存取權和 `write_set_repository` 相符，並把 lease 路徑相對該 root 正規化。若正式 repo 不可用或無法驗證，將 task 標成 BLOCKED；不可退回 Blueprint checkout 寫入。不要在 parent 初始化 repository。只在正確 repository、隔離工作目錄及有效 lease 內 stage/commit；不要把 ZIP、secret 或 private-project 內容放進 Blueprint。

## 3. 主協調 Agent 的初始任務提示（可直接貼上）

> You are Eonvyrt ORCH. Read AGENTS.md, spec/identity.md, constitution, MASTER_PLAN and execution/WORKFLOW.md. Validate the task DAG using the provided tool. Do not claim any compiler exists. Establish the owner-approved budgets, identities and sandbox configuration before dispatch. For each task, honor `write_set_repository`: create a separate worker workspace from the verified target repository, resolve `write_set` and `deliverables` only beneath that repository root, and never create execution paths in the Blueprint checkout. If the target repository is unavailable or cannot be verified, block the task. Select READY G0 tasks with disjoint repository-scoped write sets, give each worker a separate workspace and lease, freeze the spec/context digest, require the handoff format and independent evidence. Do not implement the entire language or dispatch G1 before G0 passes. If blocked, return a structured blocker with missing evidence/permission. Stop when budget/time limit is reached. Produce an execution ledger and gate decision, never self-certify. All code may be authored by agents; deployment authority remains separate.

## 4. 第一批工作

在 Blueprint checkout 執行 `--ready` 只能取得規劃中的 G0 候選清單。實際派發前，先為其 `write_set_repository` 指定的 private formal repository 驗證存取與身份，並在該 repo 的隔離工作區作業；若無法驗證，BLOCKED。先啟動研究/名稱清查、範圍與信任模型、執行環境規格；無完整 scheduler 時以 owner 授權的手動隔離工作區與外部 tracker 驗證 bootstrapping，不能假裝已有 lease service。建立 G0 fixture 後，試行兩個模擬 worker 對同一 repository + write_set 的競爭、過期 lease、CI 偽造、成本超額、crash recovery。全部通過且實際 G0 gate 核准後才進 G1。

## 5. 每個 Agent 的任務提示生成

```
TASK: <task object from execution/tasks.json>
REPOSITORY: <verified private checkout/root mapped from TASK.write_set_repository>
LEASE: <scheduler-issued actor/epoch/base/scope/budget>
CONTEXT: <frozen spec + dependency artifacts + ADR digests>
Your role is <owner_role>. Resolve write_set and deliverables only beneath REPOSITORY; never use the Blueprint checkout as a fallback. If the mapped repository is unavailable or cannot be verified, report BLOCKED and do not create the task paths.
Acceptance is <acceptance>, evaluated by <reviewer_role> and independent CI.
Produce <deliverables> and a handoff using templates/handoff.md.
Report failures or unknown honestly; never change the acceptance oracle.
```

任何模型不支援 structured output 時可要求 JSON，但由 schema validator 檢查；不合格不能發布。初期以最小 work item 驗證一個 worker 的能力，再啟動更多。G0 任務完成後會建立真正 build/test/review commands，更新本入口但不得削弱 constitution。

## 6. 版本交接
若另一個 Agent 已接手舊包，先只讀其狀態與新舊 digest，暫停 stale dispatch，保存 worktree，使用 migration.json 對照；owner 確認後以獨立 commit 更新基線。不可將原本 BACKLOG 當已完成，亦不可將實際 DONE 無理由抹除。先前已建立 GitHub organization / Cloudflare forwarding 不重複執行。外部狀態未由本包查核。G0 owner 配置須包含允許階段（初始 G0）、selected branch（null）、G6 approval（false）、budget、worker capacity、sandbox、runner identities 與 external effects allowlist。gates.json 是規劃規則，不是執行授權。
