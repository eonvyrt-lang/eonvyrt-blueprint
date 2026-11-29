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

Profile 包含 target hash、compiler build、linker/loader、entry ABI、integer/endianness、memory map、host import allowlist、trap strategy、resource/time model、boot chain、capability policy、assurance scope。T309必須交付 `spec/matter/bare-sim-profile.schema.json` 與 `targets/matter/qemu-virt.profile.json`。bare-sim profile必須綁target的exact QEMU `executable`, `version`, `source_revision`, `binary_sha256`及`config_sha256`；profile逐欄複製identity/digests，並以semantic check要求與target descriptor完全相等。

`config_sha256`精確定義為`SHA-256(UTF-8("eonvyrt-qemu-config-v1\n" || canonical_json(launch_config)))`；canonical JSON遵循`spec/representation.md`：ASCII object keys排序、陣列保留語義順序、UTF-8、無多餘空白且沒有尾端換行。`launch_config`是profile schema規定的唯一完整invocation manifest，含argv（排除argv[0]；每個argument邊界和順序完全保留）、allowlisted environment、normalized working directory，以及firmware/ROM/image/config input files的logical name、profile-relative path與actual-byte SHA-256；input_files依logical name ASCII排序。啟動器必須按該argv直接執行，不作shell interpolation，也不得讀取manifest未列的設定或輸入檔。runner重算每個resolved input file與QEMU executable實際bytes，再算manifest config digest並比對target/profile/field-evidence；不得只信宣告值。Schema能驗欄位形狀與digest格式，但無法打開或hash實際檔案；T313必須以獨立runner在啟動前拒絕獨立的binary、config及profile digest-drift fixtures。unsupported target/ABI/profile fail closed；OS/syscall/effect不可由純EV0暗中取得。LLVM poison/undef不等同EV0 trap [S67]。相同純運算要求相同可觀測回傳/trap；對UART、host clock、非確定性則按profile observation relation比較。Fuel只是語義步數，不等同WCET。G3需記錄QEMU default OpenSBI是否使用：若採direct M-mode路徑須鎖定可重現命令；若有firmware亦可稱無通用OS，但不得說無firmware。G0/T309選定並驗證，不預造能執行的命令。
