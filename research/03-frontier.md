# v0.2 前沿研究：結構、硬體、證據與 Agents
研究日期 2026-11-28。此篇為新增研究與決策映射。來源 ID 連結 research/sources.csv；原語言痛點、社群與 Agents 研究見 01/02。採公開搜尋與索引摘錄，對官方規格、論文/預印本、issue 分級，不宣稱完整全文審查、普查或復現。以下對策是 Eonvyrt 設計推論，非來源聲稱 Eonvyrt 可行。

## 1. 結構化程式生成
MPS 2026.1 的 Projectional Agent Toolkit [S55,S81] 允許 AI 經 MCP 導航/修改語言模型與節點、查 dataflow。這是非常直接的競爭對照，說明文本 parser 非唯一入口。MLIR 的 ODS 及多層 IR [S61,S77] 則提供 opcode metadata、regions、verifiers 和方言重用。Type-Constrained Code Generation [S63]、ChopChop [S64] 研究將語法以外約束加入生成；TreeCoder [S52] 比較解碼/限制。這些不等於所有約束都能在 decoding 時求解。

**研究問題**：Agent 操作圖是否真比成熟文字工具省 token、修復、latency？圖 API 是否增加大量工具往返？節點穩定身份能否抵抗重構？對策：G1 小型 typed API + deterministic codec；G4 Relay vs 同 EV0 JSON，另有 MPS/MLIR-inspired structural tooling comparator；不能把更好的 harness 效益全歸給語言。完整 MPS 競品實作成本需 G0 估算；若不可行只能描述性比較，不宣稱擊敗 MPS。

## 2. 硬體語義與新板支援
Sail RISC-V [S56] 可從 ISA 描述派生 emulator、測試、proof assistant 定義，降低重複定義；RISC-V ACT [S66,S83] 提供 ISA conformance 機制，但通過測試不代表所有實作正確。Zephyr Devicetree [S58] 描述 board topology 與 bindings；CMSIS-SVD [S57] 表達 registers/fields/read/write side effects。SVDtools [S70] 提供修補 vendor 檔的工具；svd2rust #969 [S71] 與 #890 [S72] 是範圍檢查與多 bit 欄位寫入的工程問題案例，不代表該工具整體不可靠，未查證修復狀態或重現。人與 AI 均可能錯誤相信 vendor XML 或默認普通 load/store；AI 也可能補齊未提供的地址、假設未經批准的 RMW。解法：Matter provenance、unknown/conflicting、限定 adapter、實體禁止、獨立 fixtures。Sail/DT/SVD 各自不是完整硬體真相；模型規格和實物一致性仍需工程驗證。

## 3. 無通用 OS、但非無系統
QEMU virt [S59] 提供可控 RISC-V 虛擬板與不同 boot firmware 路徑；預設 OpenSBI 的存在必須明示。Embedonomicon [S69,S82] 展示 Rust no_std / SoC port 仍需 startup、linker、runtime/support，故 Eonvyrt 裸機不具有先驗優越性。Unikraft [S60] 將 OS 功能以庫組合；Genesis 借鑑 closure/manifest 思想。G3 只要可重現的純運算 + virtual UART、不依賴通用 OS；與 Rust no_std 同板/firmware/需求對照。自動挑選 runtime 功能是工程實驗，不是語言全部的性能保證。

## 4. 數學證明與機器碼
CompCert [S65] 的 formal compiler correctness 是語義保持先例；LLVM UB [S67] 指出 poison、undef 等語義不能當作 Eonvyrt checked trap；Alive2 [S68] 可作支援 transform 的有限翻譯驗證。2026-11 AlphaProof Code [S78] 採核准 Lean 規格、machine semantics、獨立 prover team 和 kernel 驗證；它不保證所有程式或物理世界。Eonvyrt 先獨立 EV0 模型及有限 theorem，G3 target ledger，逐步降低 TCB；驗證成本也列入 benchmark。避免 vacuous proof、偷偷改前提、假 attestation 和 oracle 同源錯誤。

## 5. 多 Agent 工程控制面
Anthropic 編譯器案例 [S79] 自述約 16 Agents、2,000 sessions、US$20k；不等同可複製品質、成本或生產成熟度。OpenAI Harness engineering [S80]、Symphony [S76] 強調可查詢 repo、isolated workspace、task control plane；2026-09 Agents API [S75] 提供 harness/sandbox 分離選項；不將 Eonvyrt 綁定單一服務。多 Agent failure 與 communication 研究（原 S23 等、S53）及 2026-09 安全 SoK 預印本 [S74] 提醒個別安全不代表組合安全。工程對策：bounded lease、CAS、隔離 reviewer、獨立 evidence、budget reservation、checkpoint、prompt injection treat as data、不可把 Agent 數量當成性能。G0 比較本地 SQLite + runner、Symphony-like 或管理服務，必須用實測負例決定。

## 6. 其他領域與標準
CIRCT [S62] 適合 HW dialect/RTL 後端，不需先重造整套 EDA；可做 G5 Circuit 選項。UI 使用現有 web API、狀態及 a11y；Tensor 使用 dtype/shape/device/precision、CPU reference 與成熟 GPU 後端；Realtime 使用 logical clock/units/fault model；航空、工控、醫療、重工與半導體均另有認證和物理限制，延續原 domains.md。通用工程統一的是語義關聯、權限及證據介面，不是把一切變為 EV0 算術。

## 7. 研究採用與拒絕決策
| 技術 | 決策 | 驗收責任 |
|---|---|---|
| MPS / structural editing | compare，借鑑 machine discovery；不以 MPS 作必需 runtime | T008,T110,T405 |
| MLIR / CIRCT | evaluate，G5 專域才選；G1 small EVIR 自有語義 | T008,T101,T504 |
| JCS / canonicalization | adapt 受限 JSON；不得混稱完全相容 | T103 |
| Sail / ACT | reuse finite ISA model/tests；不證 board | T309,T312,T314 |
| DT/SVD / svdtools | import limited metadata、provenance / unknown | T309,T310 |
| Rust no_std / QEMU | use as independent baseline/controlled target | T311,T313 |
| Unikraft | borrow component model，非 G3 直接依賴 | T311 |
| Lean/CompCert/Alive2 | Lean core；研究 translation validation，不移植未證明 claims | T102,T107,T209,T314 |
| Symphony/harness/managed agents | adapter evaluate；permissions separate | T004,T304,T305 |

G0 以官方 release/commit/license/hash 重新確認實際版本。研究可能過時或部分摘錄不足；任何高成本或核心依賴在採用前完成 source-level review。若新資料否定假說，RFC 修正而非隱藏。
