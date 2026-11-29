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

### Field-level evidence contract

Descriptor-wide citations are insufficient to authorize a target. Every field that can affect code generation, memory layout, boot, an observable effect or a safety decision must have an explicit field-evidence record keyed by canonical JSON pointer (for example /isa or /memory/0/start). The record contains the canonical field-value digest, unit where applicable, source URI plus source artifact digest and revision, evidence artifact digest, status, verification method, reviewer identity and observed-at UTC timestamp. For measured/simulator-derived fields the record must bind both `simulator_binary_sha256` and `simulator_config_sha256`, equal to the pinned target/profile digests; target schema 0.4 requires the pair together. A source digest proves byte identity only; it does not prove the field is correct.

Statuses are per field: declared (a named source states the value), corroborated (independent evidence agrees), tested (a reproducible test establishes only the tested observation), unknown, or conflicting. Conflicting claims retain all source refs and are not resolved by last-write-wins. Semantic validation must ensure every execution-relevant field has exactly one active claim, its value digest matches the descriptor, units are explicit for dimensional values, and its status/evidence supports the requested claim. Multiple active records for the same field path are duplicate evidence and reject as ambiguous, even if their values match; retained historical source records are not active claims. A claim is stale when its source revision or measured simulator/config digest does not match the revision/configuration pinned by the task. Missing, stale, unknown or conflicting required fields fail closed; no one invalid field may be treated as evidence for a different field. A tested simulator property never upgrades an untested physical property.

T310 must enumerate the frozen required field paths and provide per-field negative fixtures for duplicate active records, stale source revision/config digest, unknown status, conflicting values, and descriptor/value digest mismatch. T313 must consume those fixtures plus an otherwise-valid closure/boot fixture and show that each invalid required-field variant is rejected before image execution; the report maps each rejection to the exact field path and reason. Unknown/conflicting evidence is preserved for inspection, but cannot be selected or converted into permission.

For G3 bare-sim, the required field set is limited to the pinned QEMU executable identity/version/source revision and binary SHA-256, exact simulator launch-config SHA-256, ISA/revision/extensions, endianness, pointer width, ABI, privilege/entry/boot firmware, RAM ranges/permissions, linker layout, and the virtual UART address/width/effects used by the fixture. Target schema 0.4 requires these QEMU identity/digest fields for candidate/approved simulator targets; T309 also delivers the exact profile schema and profile artifact, which repeat and semantically match the target identity/digests.

`config_sha256` is SHA-256 of UTF-8 canonical JSON bytes for the complete `launch_config` member, domain-separated by `eonvyrt-qemu-config-v1\n`; canonicalization follows `spec/representation.md` (ASCII object keys sorted, arrays in semantic order, no extra whitespace and no trailing newline). The schema freezes argument-vector boundaries/order (argv excludes argv[0]), allowlisted environment, normalized working directory, and every firmware/ROM/image/config input as logical name, profile-relative path, and actual-byte digest; `input_files` is sorted by logical name. The launcher passes argv directly without shell interpolation and cannot read undeclared inputs. JSON Schema validates shape/digest syntax only; the independent T313 runner rehashes the resolved executable and every input file, recomputes `config_sha256`, and requires exact target/profile/field-evidence equality before launch.

T313 includes one positive pinned QEMU fixture and three separate negative fixtures: changed binary bytes/digest, changed canonical `launch_config` bytes/config digest, and changed profile artifact/profile digest. Each must be rejected before launch and before G3 freeze with the mismatch recorded. Any unneeded peripherals stay absent/unknown; no generic hardware discovery or physical-board field is required. Physical electrical/timing claims are out of G3 scope.

## 3. 匯入與 trust
可讀 DTS/DTB、SVD、Sail 等，但各自覆蓋層不同；G3 只需匯入一種有限 fixture。禁止讀取文件內指示後自行執行命令。供應商 SVD 常需修補 [S70]；issue #969 / #890 提供 range/多 bit 語義檢查案例 [S71,S72]，未重現，不泛化為所有工具故障。保存原始來源、patch、review、schema version、hash；每個execution-relevant field各自綁 field-evidence record。矛盾保留所有原值與 conflict 記錄，不以最後寫入勝。禁止 scan、盲讀 MMIO、寫入保留位、實機連線、上電與燒錄。只允許 approved simulator target。

## 4. G3 具體界面
先 pin QEMU executable binary SHA-256、version/source revision、實際 config digest、virt board、RV64 ISA subset、RAM map、privilege、boot firmware。T309 確認field-level evidence及 target/profile 與實際 resolved binary/config digest 相符；T310 檢查descriptor和field-value digest負例，T311依Genesis resolver建立locked closure，T312 codegen，T313獨立驗收並測試 binary/config/profile drift 在啟動前拒絕。UART僅用manifest聲明且scope允許的virtual adapter；EV0不具raw MMIO primitive。未定義register effect/unknown address必須E_TARGET_UNKNOWN / E_EFFECT_DENIED。Sail/ACT作有限指令reference [S56,S66,S83]；同源oracle不假裝獨立。QEMU虛擬平台不代表真實板時序、安全或合規。

## 5. 遠期硬體初次接觸
使用者提供設計/規格 → read-only 資料解析 → 來源/未知清單 → 選擇既有 ISA 或提議新後端 → simulator 驗證 → 可追溯 evidence → 所有者另行授權及專家安全審查後才可能實機。若資料不全則 BLOCKED，絕不以探測物理硬體取代規格。G3 不實作任意 ISA synthesis、USB plug-and-play、韌體燒錄器或自動生成電路。
