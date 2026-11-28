# Matter — 硬體語義與 First Contact
## 1. 硬體種類
(1) 自製板但現有 ISA：可重用 ISA/codegen，需板級拓撲、寄存器及 boot；(2) 自訂 CPU/ISA：需形式規格、編碼、ABI、模擬器與新後端；(3) FPGA/RTL：先建立硬體方言及時序語義，不能把任意 bitstream 當 CPU；(4) 純類比/固定邏輯：沒有通用可程式化運算能力，不能直接執行 EVIR。G3 僅虛擬 RV64I 子集，無實體操作。

## 2. Descriptor（示意 schema 見 schemas/target.schema.json）
每份 profile 以 target ID、version、source digests、ISA/revision/extensions、endianness、pointer width、ABI、privilege/boot mode、memory ranges、peripherals/registers、interrupts/timing、policy 與 unknown fields 定義。每個來源有 URI、digest、trust_status、revision、reviewer；證據需綁定實際 simulator config 或裝置 revision，而不是只有品牌/板名。Field status：declared（供應商或設計者聲明）、corroborated（獨立資料/測試支持）、unknown、conflicting。unknown/conflicting 只能 inspect；影響執行的未知必須拒絕。未有物理資料不能推斷電壓、接線或安全運動。

| 類別 | 規格/驗證 |
|---|---|
| ISA | Sail [S56] 等作語義來源；合法指令/feature、trap/privilege，opcode subset 明列 |
| Board topology | Devicetree/bindings [S58]；硬體拓撲不是所有暫存器、物理限制的完整規格 |
| Memory | range start/length/alignment/permissions/kind，整數位址字串，溢位與重疊拒絕；明示 alias 不在 G3 |
| MMIO | register width/access、reserved masks、readAction、write semantics（W1C 等），禁止推測 RMW；讀取也可能有副作用 |
| Boot | reset/entry、firmware ROM/loader、memory init、stack、privilege、linker layout |
| Device | I/O capability scope、allowed operation、quota、interrupt、clock/reset、dependency |
| Physical | electrical limits、units、timing uncertainty、safety envelope，G3 一律非實機，不可用虛擬資訊代替 |

## 3. 匯入與 trust
可讀 DTS/DTB、SVD、Sail 等，但各自覆蓋層不同；G3 只需匯入一種有限 fixture。禁止讀取文件內指示後自行執行命令。供應商 SVD 常需修補 [S70]；issue #969 / #890 提供 range/多 bit 語義檢查案例 [S71,S72]，未重現，不泛化為所有工具故障。保存原始來源、patch、review、schema version、hash；矛盾保留原值與 conflict 記錄，不以最後寫入勝。禁止 scan、盲讀 MMIO、寫入保留位、實機連線、上電與燒錄。只允許 approved simulator target。

## 4. G3 具體界面
先 pin QEMU version、virt board、RV64 ISA subset、RAM map、privilege、boot firmware。T309 確認實際 DT/配置與官方文件，T310 檢查 descriptor 和負例，T311 生成 Genesis closure，T312 codegen，T313 獨立驗收。UART 僅用 manifest 聲明的 virtual adapter；EV0 不具 raw MMIO primitive。未定義 register effect/unknown address 必須 E_TARGET_UNKNOWN / E_EFFECT_DENIED。Sail/ACT 作有限指令 reference [S56,S66,S83]；同源 oracle 不假裝獨立。QEMU 虛擬平台不代表真實板時序、安全或合規。

## 5. 遠期硬體初次接觸
使用者提供設計/規格 → read-only 資料解析 → 來源/未知清單 → 選擇既有 ISA 或提議新後端 → simulator 驗證 → 可追溯 evidence → 所有者另行授權及專家安全審查後才可能實機。若資料不全則 BLOCKED，絕不以探測物理硬體取代規格。G3 不實作任意 ISA synthesis、USB plug-and-play、韌體燒錄器或自動生成電路。
