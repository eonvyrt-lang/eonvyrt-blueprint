# 多工程領域方言、編譯後端與擴展計畫

共同核心：型別、契約、效果、版本、來源及證據；方言自有狀態/數學語義與合法降階。每個 dialect manifest 必須包含 namespace、semver、op/type registry、formal model 或明確缺口、target profiles、驗證器、測試及 migration；未知 op 禁執行。不可把晶片描述當作一般 SSA 函式的別名。[S27–S32]

| Dialect / 時點 | 工程抽象 | 目標/互操作 | 試點驗收 | 限制 |
|---|---|---|---|---|
| SYSTEM (G2–4) | region、I/O effects、Result、ABI、資料結構 | Linux x86_64、Wasm；後續 ARM/RISC-V/MCU/C ABI | 純運算 CLI + 受控檔案/host adapter；相同結果及權限測試 | 不承諾 production OS、driver 或 C++ 全 ABI |
| UI (G5 選擇分支) | typed component tree、state machine、layout constraints、events、a11y semantics | HTML/CSS/JS glue 或 Wasm host；後續 native renderer | 表單+清單，鍵盤、錯誤狀態、多 viewport、API payload | 不替換瀏覽器標準；視覺美感需評估，不全可形式化 |
| SERVICE (G5+/後續) | request/response schema、auth capability、transaction、timeout | HTTP/DB host adapter | mock server contract、錯誤處理、未授權拒絕 | distributed consistency/SQL 另立語義 |
| TENSOR (G5 選擇分支) | shape/dtype/device、layout、broadcast、autodiff、precision policy、seed key | CPU reference，MLIR tensor/linalg，CUDA/Triton/PTX 或其他 backend | small matmul/reduction/gradient，與 reference tolerance 比對 | FP reassociation/NaN、device nondeterminism 不自動可證；模型資料風險另處理 |
| REALTIME (G5 選擇分支) | logical tick、deadline、priority、budget、watchdog | 模擬器/RTOS、MCU 研究後端 | deterministic simulated tick、overrun/fault handling、schedule analysis | WCET 需目標、cache/interrupt/OS 假設；未實機證明 |
| PLC/INDUSTRIAL (G5+) | scan cycle、I/O map、interlock、safe-state、fault model | IEC ST 或廠商 adapter，先模擬 | 掃描邊界、失聯、感測錯誤負例 | 禁止未授權真實 PLC/重機控制 |
| ROBOTICS (G5+) | units、frame/transform、motion contract、uncertainty | simulator/ROS adapter | 虛擬運動與安全 envelope，故障注入 | 需要實機校準、物理限制、安全停機回路 |
| PHYSICS (G5+) | dimensions、ODE/DAE、事件、solver、uncertainty | Modelica/FMUs 或 simulator | 已知解析解/誤差、單位 mismatch 負例 | 物理模型不等於現實 |
| HW (G5 選擇分支或更晚) | bitvector、clock/reset、port、cycle semantics、CDC | CIRCT → Verilog/SystemVerilog → FPGA/EDA | 小型 counter/arbiter 模擬、等價檢查、時序報告 | 非任意 ASIC/光刻設備設計；實體工藝另驗證 |
| AEROSPACE/MEDICAL/SEMICONDUCTOR (G5+) | mission/hazard、物理單位、redundancy、traceability | 既有合格 toolchain、設備商 interface | 僅模擬與安全案例 evidence bundle | 嚴禁未獨立核准部署；須 domain specialist、適用標準及認證 |

## UI 統一方式

不是把 CSS/HTML 字串塞進核心；UI graph 中 node type `input`, `button`, `list`, `label`、狀態引用、layout constraint、event transition、effects contract，compile 至標準瀏覽器 API。State transition 為純函式，網路/時間由 effect adapter 回傳 typed message。對不同 viewport 做可見性與鍵盤導航測試；text/ARIA label、對比、focus、screen reader 實測。視覺 golden 測試由獨立 QA 管理；不能只驗證畫面存在。Wasm host adapter 處理 DOM 存取。

## AI 訓練統一方式

PyTorch 是框架、PTX 是 NVIDIA 虛擬 ISA，不能當成同層競品。Tensor 方言保留高階張量運算、shape symbol、dtype/rounding、layout、device、gradient 規則；先用 CPU 參考，再降至 GPU。測試相同資料分割、seed、硬體、版本和 tolerance，報告不可重現的操作。不得以訓練 loss 單一數字宣稱科學正確。新 backend 不必直接操作電晶體；僅使用合法 ISA/工具與設備能力。

## 實體與安全關鍵系統治理

IEC 61131-3:2025 定義 PLC ST/LD/FBD；IEC 61508、ISO 13849、ISO 26262、IEC 62304、DO-178C 等可能涉及不同產品和管轄區。引用的是方向，未完成條文符合性評估。FAA AC 20-115D 是航空軟體 assurance 參考，不自動適用所有火箭/航天器；FDA medical software navigator 是美國參考，台灣/其他市場有另行要求。[S28,S31,S32,S42] 必須於產品立項時確定 applicable standard/version、hazard class、工具資格、責任主體、測試與監管要求。

每個物理控制器契約應包含 SI dimension、座標系、取樣時序、容許誤差、感測失效模式、safe-state、獨立硬體 interlock、不可超越的安全 envelope；停止不必然等於安全（例如生命維持設備）。從 SIL 模擬 → HIL → 限制環境、受控試驗 → 獨立驗證/核准；Agent 沒有直接控制真實設備、更新安全邏輯、重設 interlock 或發布醫療/航太軟體的權限。數學證明只涵蓋其模型；實體故障不能由 compiler 自動消除。

G3 的 Matter/Genesis 虛擬板實驗是 SYSTEM/target adapter，不等於完整 HW 或 REALTIME dialect。G5 僅選 UI、Tensor、Realtime 或 Circuit 一個，未選項保留需求為 deferred。任何工程方言都須比較既有成熟工具，且不得為了統一而破壞物理或領域語義。G6 自舉是另一個獨立授權計畫。
