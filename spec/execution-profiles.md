# OS independence / execution profiles
EV0 只定義語義；Forge host 可以在 Linux 開發機執行，即使輸出不依賴 Linux。Freestanding 是沒有預設完整 hosted 環境的編譯/連結約束；bare-metal 是沒有通用 OS 的執行模式，不等於無 firmware 或 boot ROM。Wasm sandbox 仍需宿主。

| profile | 依賴與保證 | stage |
|---|---|---|
| interpreter | Rust host process、fuel、無外部 effects；reference | G1 |
| hosted-linux | x86-64 ABI、loader、核准 host calls；OS 依賴顯式 | G2 |
| wasm | wasm32-wasi 或 minimal host adapter；imports/limits 顯式；不把 Wasm runtime 當裸機 | G2 |
| freestanding | target ABI、無 OS imports；未必可自行 boot | G2 profile contract / G3 image |
| bare-sim | QEMU virt RV64I 限定子集、明示 ROM/firmware、stack、linker、trap、virtual UART | G3 |
| realtime/circuit | logical time 或 clock/reset 等專域語義；另行驗證 | G5 selected only |
| physical-bare | 真實硬體需独立安全、環境與授權 | G5 之後另立計畫 |

Profile 包含 target hash、compiler build、linker/loader、entry ABI、integer/endianness、memory map、host import allowlist、trap strategy、resource/time model、boot chain、capability policy、assurance scope。bare-sim profile 必須綁 target 的 exact QEMU `executable`, `version`, `source_revision`, `binary_sha256` 與 `config_sha256`；profile 逐欄複製 identity/digests，並以 semantic check 要求與 `schemas/target.schema.json` 的 target descriptor 完全相等。Schema 能驗證欄位形狀與 SHA-256 格式，但無法打開或 hash 執行檔；獨立 runner 必須在 T313 前對實際 resolved executable/config bytes 重算 digest，對任何 binary/config/profile digest drift 在啟動前拒絕。unsupported target/ABI/profile fail closed；OS/syscall/effect 不可由純 EV0 暗中取得。LLVM poison/undef 不等同 EV0 trap [S67]。相同純運算要求相同可觀測回傳/trap；對 UART、host clock、非確定性則按 profile observation relation 比較。Fuel 只是語義步數，不等同 WCET。G3 需記錄 QEMU default OpenSBI 是否使用：若採 direct M-mode 路徑須鎖定可重現命令；若有 firmware 亦可稱無通用 OS，但不得說無 firmware。G0/T309 選定並驗證，不預造能執行的命令。
