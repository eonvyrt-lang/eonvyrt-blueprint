# Three firsts — 可證偽實驗
## E001 First Thought (T111, G1)
Question: 未專門訓練的模型是否能在受限介面中成功建構 EV0？3 model families ×4 fresh tasks（integer boundary、branch、loop fuel、contract repair）；每題至少 2 seeds if budget allows，記 actual。對照 A canonical JSON + 同等規格與 compiler feedback、B Relay typed edits + describe/query/legal_ops。相同 model/settings、task/hidden oracle、time/cost cap。主要 endpoint accepted rate；次要 invalid edits、onboarding queries、token/cache/tool bytes、修復輪數。QA 凍結 oracle、評估者不知 arm label where practicable。低成功率或 API 無收益時修介面、縮小語義或停；pilot 非正式 superiority claim。成果：protocol, raw trials, report, failure classification。

## E002 First Contact (T313, G3)
Question: 固定虛擬硬體描述是否足以生成獨立無 OS 執行映像？固定 QEMU virt revision、ISA subset、boot ROM/firmware、RAM、UART 和 time limit。事前凍結一個純運算程式及 expected UART output（由獨立 oracle 生成）；以 EVIR→Forge→Genesis image 執行；Rust no_std 同功能、相同 board/firmware 作對照，量測 image bytes、build time、Agent 改動/驗證成本。先啟動最小純算術，不使用任意 MMIO 或實機。保存 build/linker map、imports、ELF digest、QEMU 命令與 stdout/stderr、timeout/trap、target descriptor/boot digest。至少 20 正負 fixture（算術、錯型別、unknown register、錯 target/ABI、非法 memory range、缺 component、cycle/conflict、禁止實機、timeout）。需要兩個乾淨 build、所有必需 fixture pass、無 OS imports；不宣稱無 ROM/firmware。T314 比較一段有限 instruction trace/Lean proof，清楚分 tested/proven。

## E003 First Choice (T405, G4)
Question: 既有模型能否自主偏好 Eonvyrt，且工程成本真的較低？三組：自由選擇（Rust/Eonvyrt 中性介紹、隨機順序、兩套合理工具；只量選擇率與理由），強制 Rust/Eonvyrt paired arms（主要成效），EVIR JSON vs Relay（工具消融）。若 G0 資源允許增加 MLIR/MPS-like 結構基線，不可聲稱同等完整語言比較。至少 60 core/maintenance 新合成題、3 model families、每題每 arm 5 次作正式目標；資金不足 pilot-only。統計見 benchmark.md；凍結 model versions/seed/hidden oracle，分離自由選擇率、客觀成功率、成本與效能。自由選擇可能受訓練資料與名聲影響，不是普遍偏好證據。

Stop/GO 見 stop-conditions。沒有任何實驗已執行；以上數字是事前提案，由 G0 在看結果前定稿。所有 raw trial 包含失敗、重試、未知與 timeout，不可選擇性刪除。
