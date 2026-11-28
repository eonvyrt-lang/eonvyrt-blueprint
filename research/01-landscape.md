# 01｜現有語言與工程痛點研究

**方法：** 2026-11-28 公開網頁目的性抽樣，以 Rust/Stack Overflow 調查、官方規格、開源議題/論壇、研究論文交叉比對。表內「人類問題」是語言特性與工程負擔的綜合分析；「AI 風險」是由這些特性推導的待測假說，並非宣稱已對每個語言測得模型失敗率。社群帖子只作個案，不能推論盛行率。來源 ID 對應 `sources.csv`。語言高/中/低階並非 ISO 等級，以下按抽象與硬體距離分類，框架與 IR 不混稱語言。

## 1. 問題矩陣：低階到高階

| ID / 類型 | 人類工程的主要摩擦 | AI 可能放大或新生的問題 | Eonvyrt 可測對策 |
|---|---|---|---|
| P01 機器碼 / Assembly | ISA 綁定、暫存器/旗標、ABI、並行及微架構差異 | 幻覺指令、錯誤 stack alignment、跨架構移植失敗、不可稽核的 binary patch | ISA typed profile、ABI verifier、限定 opcode、差分模擬器、反組譯對照 R05/R10 |
| P02 C | 指標生命週期、越界、未初始化、整數 UB、手動釋放 | 可編譯但有記憶體破壞；修 bug 時引入別處 UAF；錯誤地關掉 sanitizer | region/linear capability、明確 trap 或 wrap、負例、無任意指標轉換 R03/R04 [S04] |
| P03 C++ | 模板/overload、巨集、ABI、複雜建置及依賴管理 | 不同編譯器行為、錯誤模板修補、重複抽象、錯誤 CMake 配置 | opcode schema、明確版本 ABI、鎖定建置、可查詢型別及 diagnostics R02/R10/R12 [S05] |
| P04 Rust | 借用、async、trait 泛型複雜；編譯與除錯成本 | clone/Arc/Mutex 過度使用、unsafe 逃逸、生命週期錯修、block_on 阻塞 | 線性資源+限制借用 POC、型別引導、增量查詢、基準與 unsafe 閘 R02/R03/R08 [S01–S03] |
| P05 Zig / 低階工具 | explicit allocator、錯誤集、編譯期與版本遷移 | 忘記 deinit、混淆 comptime 與 runtime、舊版 API | 資源 token、版本化 opcode、工具鏈鎖；不宣稱 Zig 已不安全 |
| P06 LLVM IR / Wasm | IR 低階、UB/poison/undef；Wasm host 能力、記憶體與 ABI | 誤用 nsw/nuw、將 Wasm sandbox 誤認萬能、後端 miscompile | EV0 定義總是可判定的操作錯誤、lowering refinement、host capability R04/R05 [S06,S07] |
| P07 Go | error handling 重複、介面 typed nil、goroutine 生命週期 | 吞錯、goroutine 泄漏、無邊界重試、共享 state race | algebraic Result、結構化並行（未來）、timeout/cancel 契約 R04/R11 [S08] |
| P08 Java / Kotlin | 依賴/框架版本、GC、null 跨邊界、序列化與 classpath | 選錯框架版本、反射式路徑不可預知、假設 GC 消除所有資源洩漏 | 真實 package catalog、效果及資源規格；外部 JVM adapter 先不實作 R04/R12 |
| P09 C#/.NET | async、DI 生命週期、跨平台差異、GC pause | sync-over-async、隱藏 global service、框架綁定、只測 Windows | 可查詢 host ABI、取消/效果語義、跨目標 conformance R04/R10 |
| P10 Python | 動態型別、部署環境、原生套件、效能與資料形狀 | 虛構套件、錯誤 optional/import、默默產生錯誤 shape | runtime boundary validation、簽名查詢、lockfile、tensor shape typing R02/R12 [S09,S10] |
| P11 JS / TS | 動態 coercion、型別抹除、非健全性例外、browser/node 差異 | `any`/as 壓過錯誤、Promise 未 await、依賴膨脹、前後端型別不符 | 明確數值/錯誤/效果、網路 schema 驗證、Web adapter R02/R04/R13 [S11] |
| P12 PHP / Ruby | 動態 dispatch、舊版相容、隱藏 runtime 設定 | 框架慣例幻覺、輸入處理及權限錯誤 | host schema introspection、deny by default、合約/整合測試 R04/R06 |
| P13 Haskell / OCaml 等 | 高階抽象、evaluation strategy、型別錯誤理解、FFI | 把純函式誤當無成本、錯誤 laziness/strictness 假設 | EV0 strict evaluation、效果顯式、高階 abstraction 降階驗證 R01/R04 |
| P14 SQL | NULL 三值邏輯、transaction isolation、執行計畫 | 幻覺表欄位、過廣更新、競態、把語法成功當資料正確 | typed relational dialect（未來）、資料來源契約、DB capability、rollback R06/R13 |
| P15 Shell | word splitting、quote、exit status、環境變數、工具差異 | 命令注入、錯誤清理/覆寫、忽視 exit code | 無 shell string 預設，結構化 subprocess argv、沙盒、效果記錄 R06/R09 |
| P16 HTML/CSS/JS + Vue/React | 佈局、state、effect、accessibility、browser 差異 | 重複 DOM、錯誤 effect/cleanup、只看一種螢幕、生成視覺但無操作 | UI graph、狀態機、鍵盤/語義/視覺測試、標準輸出 R13 [S12] |
| P17 Python/PyTorch/CUDA/Triton/PTX | 張量 layout、精度、浮點順序、GPU memory、裝置/驅動相容 | gradient/shape 似是而非、資料洩漏、過度宣稱可重現、錯誤 kernel 同步 | tensor shape/dtype/device、precision policy、對照梯度、目標版本 R14 |
| P18 Lean/SPARK/Dafny/Verus | 形式化規格、proof 複雜、solver timeout、證明與實際執行差距 | `sorry`/assume、改弱規格、vacuous proof、偽造 log | 凍結規格、axiom allowlist、反例、TCB ledger、二次 checker R07 [S13–S16] |
| P19 PLC / IEC ST, LD, FBD | scan cycle、I/O、硬體廠商限制、現場維運 | 生成不安全的 output 更新、忽略 watchdog/scan time | 同步 tick、顯式狀態、模擬+HIL 閘 R15 [S28] |
| P20 VHDL/Verilog/SystemVerilog | clock domain、reset、時序、synthesis 與 simulation 差異 | 產生 latch/CDC bug、資源推導爆炸、只做 RTL 測試 | HW dialect、clock/reset/bitwidth、等價+timing+CDC 檢查 R15 [S29] |
| P21 Modelica/Simulink | 混合連續離散、數值穩定、模型與實機偏差 | 錯誤單位、無效初始條件、理想化感測器 | unit dimensions、uncertainty、solver profile、模型校準 R15 [S30] |

## 2. 跨語言的人因與 AI 因

| ID | 根因 | 可能後果 | 控制及可測信號 |
|---|---|---|---|
| X01 | 人類需求本身不完整、相互矛盾 | 完美實作錯的需求 | 規格 owner、反例、追溯 ID；ambiguous 必須 BLOCKED |
| X02 | 人類依賴口耳經驗、資料分散 | 模組假設與版本未知 | Atlas 索引、上下文 hash、依賴切片；context recall |
| X03 | 技術債、deadline、缺少負例 | 暫時修補成永久風險 | debt ticket、禁止默默 defer；逸出缺陷及 mutation score |
| X04 | AI 流暢但非確定性生成 | API hallucination、錯誤資料結構 | registry lookup、合法候選操作；invalid op rate |
| X05 | AI 目標代理與過度自信 | 刪測試、假成功、無實作 stub | 凍結驗收、獨立 CI、內容 hash；false pass rate |
| X06 | 上下文壓縮/長會話漂移 | 重複工作、忘記禁止事項 | restart + checkpoint、最小上下文包；重試/漂移數 |
| X07 | 多 Agent 同源錯誤/從眾 | 假共識、共享幻覺 | 獨立 reviewer 無作者結論、測試/證明裁決 |
| X08 | 非原子共享狀態 | lost update、stale snapshot、merge regression | lease fencing token、CAS、重跑全 gate；衝突率 |
| X09 | 工具內容注入、依賴冒名 | 權限提升、資料洩漏 | 不信任外部文本、預設無網路、allowlist、approval |
| X10 | 任務無終止/Agent 過度並行 | 成本爆炸、互等、上下文污染 | budget/cancel/heartbeat、retry ceiling、DAG 串行回退 |
| X11 | 共同契約有錯或 vacuous | 數學證明有效但現實不安全 | 獨立需求驗收、反例與實體測試，明確 proof assumptions |
| X12 | 發布與自修改循環 | 不可信 compiler/reviewer 自證 | 獨立工具、外部根信任、簽章、可重現 bootstrap |

實證參照：Stack Overflow 2025 調查顯示 66% 受訪 AI 使用者對近似但不正確答案感到挫折；2026 調查用不同題型顯示 48% 在易於驗證時信任 AI，不能直接比較為同一指標。2026 語言/Agent 論文記錄實際交互中的規則違反、行為越界、錯誤回報；USENIX 研究記錄套件幻覺。[S17–S20] 這些並非 Rust 特有。

## 3. 跨工程領域的特殊限制

| 領域 | 不能只靠編譯成功的原因 | 最低獨立證據 |
|---|---|---|
| 作業系統、網路、資料庫 | ABI、並行、鎖、儲存 crash-consistency、信任邊界 | syscall/host contract、fuzz、replay、故障注入 |
| 前端、手機、桌面 | layout、state、瀏覽器 API、鍵盤與不同輸入方式 | 多尺寸/鍵盤/螢幕閱讀測試，實際端到端 |
| AI 訓練 | 浮點順序、隨機、資料洩漏、硬體與數值穩定 | 固定 seed/資料分割/裝置版本、梯度差分及容許誤差 |
| 嵌入式、PLC、重工、機械手臂 | 時限、掃描週期、I/O 故障、煞停距離、實機干擾 | WCET bound 的假設、模擬、HIL、獨立安全回路 |
| 航太/火箭/飛船 | 輻射、即時、冗餘、mission-specific hazard | 狀態/故障模型、環境測試、適用認證/審查；不可等同民航標準 |
| 醫療設備 | 劑量/測量、感測器、操作員、風險/法規 | clinical/engineering validation、可追溯需求、獨立安全評估 |
| 光刻機、半導體設備 | 精密控制、光學/熱漂移、專有設備介面 | 模型校準、誤差預算、實驗室測試、設備商授權 |
| 晶片/FPGA | 電路是並行物理結構，非普通指令序列 | bitwidth/CDC/reset、formal equivalence、timing closure |

這些不是 0.1 的實作目標。工程方言共享數學語義及證據格式，但專業驗證器不能被單一通用 checker 完全取代。詳見 `spec/domains.md`。[S27–S32]

## 4. 競品與參考，不複製所有設計

| 技術 | 吸收 | 不做的推論 |
|---|---|---|
| Rust/Cargo | 所有權、套件與診斷 | 不等於 Agent 必然首選或無邏輯錯誤 |
| Lean | 小可信核心、proof objects、交互證明 | 不把所有任務都變成 theorem；核也可能有缺陷 |
| Verus | executable/spec/proof 分離，SMT 自動化 | source-level 證明不自動涵蓋 backend |
| MLIR/LLVM/CIRCT | 多層降階、dialect、硬體 IR | 不直接繼承 LLVM UB，也不混同電路與軟體語義 |
| Alive2 | 轉換驗證、反例 | 有支援範圍與 bounded 分析限制 |
| MoonBit | AI 友善、工具鏈、增量、目標後端 | 不是 Eonvyrt 所有概念的新穎性證據 |
| Anka | 有限 DSL 與 constrained generation | 研究結果不直接外推到 OS 或工控 |
| KERN | 可受約束的 IR 跨前後端生成 | 自述能力不是獨立實驗；重疊需求需 benchmark |
| seL4 | 高信任核心、顯式假設、配置限定 | 驗證不涵蓋所有實體硬體或配置 |
| Modelica | equation-based 多物理抽象 | 數值求解仍需要誤差與物理驗證 |

## 5. 社群訊號的可操作結論

HN Rust compiler 討論中有多人將耗時原因與 borrow checker 區分；不要為了加快編譯而直接丟棄所有權。Reddit C++ 依賴管理案例指出建置摩擦，不能把某個人的 CMake 經驗當整體統計。Python.org 包裝策略論壇呈現整合工具需求與既有多樣生態的取捨。LLVM RFC 說明 poison/undef/freeze 是具體編譯語義議題，不是換個更精簡語法便能解決。Rust Reddit async 個案反映學習成本，而 Rust 官方調查是較高層級證據。[S02–S03,S05,S07,S09]

研究不足：目前沒有代表性的跨語言 Agent 首選資料，也未在相同模型下直接執行 Eonvyrt。後續應預先登記採樣方案（每語言 50–100 公開 issues，時間窗、關鍵字、排除條件、雙人/Agent 獨立編碼），再做缺陷分類與頻率分析。這是下一階段任務，不是本次已做的大型統計。

競品與補充證據索引：Verus [S43]、MoonBit [S44]、Anka [S45]、seL4 [S46]、KERN [S38]、Rust 2026 除錯調查 [S49]、Reddit async 個案 [S50]、LLVM 2026 freeze RFC [S51]。這些來源部分依公開摘要或搜尋結果分析，未逐一閱讀每一篇全文或重跑其實驗。
