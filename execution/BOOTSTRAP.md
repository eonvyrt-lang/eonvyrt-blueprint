# 啟動操作：從計畫包到實際多 Agent 專案

## 1. 所有者的啟動配置（未提供時不假設）

依 `spec/identity.md` 使用獨立 Blueprint repository `eonvyrt-lang/eonvyrt-blueprint`；正式 Eonvyrt implementation repository `eonvyrt-lang/eonvyrt` 是另一個 private project，不得混入或公開。依 project-level 設定 repo 路徑、允許的 Agent runner/model、API 費率/總預算、CI/容器環境、外部網路 allowlist、merge bot/reviewer 身份、artifact retention、最大並行數、截止條件及 release policy。預設 G0 only、並行 2、無生產或設備權限；release 可在預先授權的 project scope 內由 RELEASE role 依 evidence gates 執行，不逐次要求 owner 簽核。未列入 scope 的外部發布/部署不因此獲准；真實 credentials 由 secret manager 發放給最小權限的 broker，禁止寫入 repo。

## 2. 本地準備（可直接執行）

```sh
cd Eonvyrt-Blueprint
python3 tools/validate_plan.py
python3 tools/test_plan.py
python3 tools/validate_plan.py --ready
# 此資料夾若沒有 .git，先停止並確認 repo 邊界；不可在 parent 初始化。
# 不要在正式 Eonvyrt private repo 執行 git init / git add。
# Blueprint 專用 local Git repo 已建立；確認 Git root 為本目錄後才提交。
```

此 Blueprint 目錄已是獨立 local Git repository；先確認 Git root 是 `Eonvyrt-Blueprint`，只 stage 這個資料夾內的檔案，絕不可在 parent/formal project 初始化、stage 或 commit。若 Git identity 未配置，使用者須自行配置；不假造身份。不要把 ZIP/secret 放入 repo。`validate_plan.py` 只驗證計畫，不執行 task。

## 3. 主協調 Agent 的初始任務提示（可直接貼上）

> You are Eonvyrt ORCH. Read AGENTS.md, spec/identity.md, constitution, MASTER_PLAN and execution/WORKFLOW.md. Validate the task DAG using the provided tool. Do not claim any compiler exists. Establish the owner-approved budgets, identities and sandbox configuration before dispatch. Select READY G0 tasks with disjoint write sets, give each worker a separate workspace and lease, freeze the spec/context digest, require the handoff format and independent evidence. Do not implement the entire language or dispatch G1 before G0 passes. If blocked, return a structured blocker with missing evidence/permission. Stop when budget/time limit is reached. Produce an execution ledger and gate decision, never self-certify. All code may be authored by agents; deployment authority remains separate.

## 4. 第一批工作

執行 `--ready` 可得 G0 的獨立任務。先啟動研究/名稱清查（名稱已選定）、範圍與信任模型、執行環境規格；無完整 scheduler 時以 owner 授權的手動隔離工作區與外部 tracker 驗證 bootstrapping，不能假裝已有 lease service。建立 G0 fixture 後，試行兩個模擬 worker 對同一 write_set 的競爭、過期 lease、CI 偽造、成本超額、crash recovery。全部通過且實際 G0 gate 核准後才進 G1。

## 5. 每個 Agent 的任務提示生成

```
TASK: <task object from execution/tasks.json>
LEASE: <scheduler-issued actor/epoch/base/scope/budget>
CONTEXT: <frozen spec + dependency artifacts + ADR digests>
Your role is <owner_role>. Do not write outside authorized paths.
Acceptance is <acceptance>, evaluated by <reviewer_role> and independent CI.
Produce <deliverables> and a handoff using templates/handoff.md.
Report failures or unknown honestly; never change the acceptance oracle.
```

任何模型不支援 structured output 時可要求 JSON，但由 schema validator 檢查；不合格不能發布。初期以最小 work item 驗證一個 worker 的能力，再啟動更多。G0 任務完成後會建立真正 build/test/review commands，更新本入口但不得削弱 constitution。

## 6. 版本交接
若另一個 Agent 已接手舊包，先只讀其狀態與新舊 digest，暫停 stale dispatch，保存 worktree，使用 migration.json 對照；owner 確認後以獨立 commit 更新基線。不可將原本 BACKLOG 當已完成，亦不可將實際 DONE 無理由抹除。先前已建立 GitHub organization / Cloudflare forwarding 不重複執行。外部狀態未由本包查核。G0 owner 配置須包含允許階段（初始 G0）、selected branch（null）、G6 approval（false）、budget、worker capacity、sandbox、runner identities 與 external effects allowlist。gates.json 是規劃規則，不是執行授權。
