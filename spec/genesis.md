# Genesis — 目標專用執行環境組合
Genesis 不發明任意新 OS；先以受控組件 manifest 產生必要 runtime closure，再由 Forge/既有 linker 生成 target image。借鑑 Unikraft/Library OS、Rust no_std [S60,S69,S82]。G3 只需 startup、stack/sections、minimal trap、virtual UART adapter 與純運算；不用通用排程器、檔案系統、heap、網路或圖形。

Input: approved target digest、program digest、profile、requested capabilities、resource policy、component catalog（版本、digest、provides/requires、conflicts、target predicate、effect set、memory bounds、boot order、license、evidence）。Resolve：由所需能力求最小可滿足 closure；G3 決定性 DFS/toposort，不做全域最優化；候選歧義時以鎖定版本規則或 BLOCKED，不能默認選權限更高者。每項依賴、conflict、cycle、memory overlap、unapproved effect、unsupported target、unknown property 拒絕。生成 manifest + pinned linker recipe + startup plan；沒有 runtime requirement 的功能不包含。boot sequence、memory initialization、stack alignment、entry、trap policy、firmware 假設與 UART I/O 明示。

Output: closure IDs/digests、target/profile digest、program digest、boot recipe、artifact digest（build 後外置 evidence）、map/layout、assumptions、effect/capability list、verification obligations。不要在 image 中嵌入自己的 hash 造成循環。兩次獨立乾淨 build 比較；不一致須解釋或 fail。Fail: E_ENV_MISSING / E_ENV_CYCLE / E_ENV_CONFLICT / E_TARGET_UNKNOWN / E_CAP_DENIED / E_LAYOUT / E_BOOT_UNSUPPORTED。驗收 T311/T313；schema/example 只是格式示意，不是實際 boot image。

遠期可選 memory allocator、network stack、scheduler、driver、RTOS/LibOS；每個 component 附獨立契約及安全證據。不要把自動 runtime composition 當作自動安全性或全域最小解證明。物理部署不在本基線授權。
