# 核心語言與編譯器設計草案（EV0 / EVIR 0.2 草案）

狀態：規範提案，以下 MUST 是開發要求，不代表已實作。初期目標：最小、可精確形式化的 imperative/functional hybrid IR；高階 UI/tensor 不進入可信核心。階段 G1 只含純整數與控制流；G2 擴展記憶體和效果。任何新增語義需 opcode registry、形式模型、負例和降階規則一同核准。

## 1. 表示層

- Core EV0：明確的操作與 small-step operational semantics，有限 opcode 集；循環允許，非任意總函數。
- EVIR：typed SSA CFG；function、block、block parameter、instruction、terminator、typed result。G1 一個 canonical exchange unit 僅含一個 module；calls 僅限同一 module 的 local functions 與 frozen EV0 intrinsics。G1 拒絕 import 宣告、跨 module calls、registry lookup、dynamic import、re-export、cycle/SCC 和 package/friend visibility；跨 module imports/interface locks 及其 fixture corpus 延至另立 RFC 與 task，不屬 G1 acceptance。
- Atlas：跨模組符號、需求、契約、依賴、來源、版本及證據圖；不把所有 metadata 放進 hot code path。
- Canonical exchange：UTF-8 JSON，對象 key 按 ASCII/Unicode code point 固定排序，無浮點 JSON number（EV0 整數 constant 用十進位字串；schema 明示的非負小整數 index 例外）；拒絕重複 key、非規範 ID、未知欄位及超額深度。G1 正規化演算法 RFC（遵循 representation.md 的具體限制） 必須明確 Unicode normalization（建議 ID ASCII）、整數正規形式、陣列順序、空白處理、hash domain separator；不得以 JSON 字典原始順序為語義。後續二進位格式僅在 round-trip 等價與成本有證據時引入。
- 邏輯 node ID（穩定身份）與artifact/content、interface、implementation、EV0 semantic、profile/target、build、evidence digests分開。EV0 semantic digest納入EV0 semantics/opcode registry version、executable program/module closure及ordered CFG/operands；目前G1不允許imported interface/contract。Profile/target digest單獨納入ABI/runtime/host imports/boot/resources/capability policy；build digest納入source commit/toolchain/linker/flags/dependencies/builder/workflow；evidence引用以上輸入與subject artifact，不能被subject自身hash。詳細規則見representation.md。

## 2. 型別與值

| 型別 | 初代語義 | 備註 |
|---|---|---|
| `bool` | true/false | 禁止 int/bool 隱式轉換 |
| `i8/i16/i32/i64`, `u8/u16/u32/u64` | 固定位寬 bitvector，signed 用二補數解釋 | 禁止隱式 widen/narrow；G1 至少 i32/u32，其他可按 task 擴張 |
| `unit` | 單值 | 無隱含 null |
| `tuple<T...>`, `sum` | 有限產品/標記和 | G2，layout 由 target ABI 定義，tag 顯式 |
| `region<R>`, `owned<R,T>`, `ref<R,T,mode>` | 線性或 affine 資源、region-qualified reference | G2；先非逃逸借用，無隱式共享可變 alias |
| `cap<E,scope>` | runtime 發行的不可偽造能力引用 | G2，metadata tag 本身不等同 capability |
| `result<T,E>` | tagged union | G2；可預期錯誤不以隱式 exception 傳播 |

無 `any`、隱式 null、全域可變引用、反射式任意 cast。泛型、動態 dispatch、GC、trait、浮點、非同步不屬 EV0 G1。位元轉換需要明示；浮點未來須有 rounding、NaN、denormal、FMA、fast-math policy。

## 3. 初始操作與約束

| 操作 | 輸入 → 輸出 | 定義 |
|---|---|---|
| const | attrs:value, type → T | 解析後檢查範圍，非法拒絕 |
| add_checked/sub_checked/mul_checked | T,T → T | 整數精確數學結果在 T 範圍外則 Trap(Overflow) |
| add_wrap/sub_wrap/mul_wrap | T,T → T | modulo 2^w |
| div_checked | T,T → T | 除零 Trap(DivZero)；signed min/-1 Overflow；signed 向零截斷 |
| eq/lt | T,T → bool | 同型別；lt 依 signedness；bool 僅 eq |
| select | bool,T,T → T | SSA operands 已求值；不等同 lazy branch |
| br | args → successor | 必須符合 block parameters |
| cond_br | bool + 兩組 args → successor | 選定 edge、只有該 edge 的值傳入 |
| call | declared args → declared results | G1 static callee，callee effects ⊆ caller declaration |
| ret | declared result | 結束 frame |
| trap | reason → termination | 固定 reason 枚舉，不能隱藏 UB |

G2 擴展 `alloc`, `borrow_read`, `borrow_mut`, `end_borrow`, `load`, `store`, `free`；所有資源轉移以顯式 token/SSA value 表達。對初始實作先用 interpreter region table 與 runtime checks；正式 lowering 若消除檢查，須證明或保留等價檢查。初始 C-like 任意 raw pointer 不在安全 profile。

## 4. 靜態規則與操作語義

狀態 `S = (module, frames, pc, env, memory, caps, fuel, events)`。每個 step 返回 `Next(S') | Return(v,events) | Trap(reason,events)`；外部 I/O 在擴展 profile 允許 `Await(effectRequest)`，但 G1 不產生此狀態。每步 fuel 消耗 1（教學/測試模型，不等同實際 CPU 時間）；fuel 0 → `Trap(FuelExhausted)`。呼叫棧達限制 → `Trap(StackLimit)`。未驗證圖不可執行；解碼/驗證失敗是 tool error 而非合法 program trap。

`Γ ⊢ op : T ! E`：operand 在 scope 中有唯一 SSA 定義且支配 use；型別匹配；`E` 在 caller declared effects 內。每個 block 必須有且僅有一個 terminator；所有可到達 block 的分支參數與目標型別相符；禁止使用不存在或重複定義。初始限制可拒絕 unreachable block（固定策略見 RFC）。所有權判斷 `Γ; Δ ⊢ op ⇒ Δ'`；Δ 為可用線性資源集合，各 incoming edge 的資源集合與型別一致（可經 block arguments 重命名）；不得在 join 靜默複製或遺失線性資源。`free` 需 live owned token、無借用；借用有顯式終止且不能逃離 region；異常退出 interpreter 釋放其管理的記憶體，但不得虛構已完成外部副作用。

### 具體設計例

`add_checked(i32 max, 1)` 必須是 Overflow trap；`add_wrap(i32 max,1)` 回傳 i32 min。LLVM 的 `nsw` 不是 Eonvyrt trap，不能直接以該 flag 實作 checked arithmetic；應使用 overflow intrinsic + branch 或等價方式。任何外部語言不明行為不得自動變成合法核心語義。[S06]

## 5. 資源、權限與記憶體

safe profile 拒絕 pointer-int 任意轉換、違反 provenance、未對齊、越界存取及 data race（G2 尚未引入多執行緒，因此不可宣稱已證明一般 data-race freedom）。區域以 allocation identity、size、alignment、init mask 和 live state 模型化。部分初始化讀取必須拒絕/Trap(Uninitialized)，整數 offset 不得 overflow；one-past 可否形成待 RFC，G2 可簡化成禁止 one-past dereference。禁止未授權回收其他 region。未來並行須獨立規範 happens-before、atomic ordering、transfer/borrow 與取消；G2 不引入 relaxed atomics。

效果 row 如 `alloc(region)`, `read(file,scope)`, `write`, `clock`, `random`, `network`, `ffi`, `device`；G2 只實作 alloc/memory 與受控測試 host，其他宣告可留至後續。cap 為由 host 檢查的不可偽造 handle，scope、quota、expiry、revocation 為執行期檢查。安全層與 privileged profile 分隔；任何 unsafe/FFI 節點須有理由、限制範圍、封裝 contract、獨立審查。G1/G2 禁任意 inline asm；G3 只允許由 Matter/Genesis 核准之 QEMU 虛擬 UART primitive，其他硬體控制屬 G5 以後。

## 6. 模組、ABI 與工具鏈

`ModuleID = namespace/name`；模組版本（explicit MAJOR.MINOR.PATCH）與 interface digest 是分開的欄位。G1 一個exchange unit只有一個module；public export明示、其他宣告module-private；呼叫僅限同module local functions與frozen EV0 intrinsics。G1拒絕 imports、跨module calls、version/interface locks、version range、dynamic import、registry/latest fallback、optional import、implicit re-export、dynamic loader與semantic merge。Interface hash覆蓋本module公開symbol、type、effects、visibility、calling convention和contract digest；implementation digest覆蓋本module bodies及EV0 semantic registry，不含imports（G1 imports一律拒絕）。Body-only edit改implementation digest；改exported type/effect/visibility/ABI/contract須MAJOR，新增export須MINOR；unknown compatibility視為不相容。語義版本與serializer/schema、compiler build、target profile分離。跨module import/lock/interface 相容性及 Atlas dependency slice 必須另立 RFC、task 與正負 fixture 後才能考慮，不是 G1 acceptance。Matter target descriptor 包含 triple、ISA features、endianness、pointer width、ABI、alignment、memory model、OS/host API、runtime version。G2 先 Linux x86_64 及 wasm32-wasi 的純運算/最小 adapter，兩者共用 EV0 算術但不能假定一致物理資源、syscall 或 pointer layout。C ABI 互操作需 explicit `repr_c`/layout/ownership/FFI error contract，後續另立 task；見representation.md。

工具規劃（以下均為未來 CLI 名稱，現在不可執行）：

```
eonvyrt validate module.evy --format json
eonvyrt interpret module.evy --entry main --fuel 10000
eonvyrt build module.evy --target wasm32-wasi --locked
eonvyrt prove module.evy --profile proven-subset
eonvyrt explain --node n42 --snapshot <digest>
eonvyrt test --suite conformance --seed 20261128
```

Rust cargo workspace 初期：`crates/evir-schema`, `evir-validate`, `ev0-interp`, `evir-ownership`, `backend-wasm`, `backend-native`, `runtime`, `relay`, `atlas`, `cli`；Lean `formal/`；oracle `tests/conformance/`、私有 hidden evaluator 外置；`spec/` 只由規格任務寫。rust-toolchain、Cargo.lock、Lean toolchain、backend version 與 container digest 在 G0 記錄，不猜目前最新版。若 LLVM/MLIR 選用，須 pin toolchain；可採直接 Wasm emitter / Cranelift POC 作獨立途徑，須評估維護與驗證，不同 backend 不等於獨立 oracle。

## 7. 降階與相容

`EVIR → validated EV0 → target IR → machine artifact`；每次 pass 有 input/output dialect legality、版本與 pass evidence。若最佳化缺少 refinement 證據，保守關閉或標記 tested-only。G2 優先 -O0；後續將最佳化單獨 benchmark，區分 runtime 性能和 Agent 成本。Stable dialect ID 不可重用，migration 先在舊 artifact 重播、再驗證新版本等價性；未知 schema 只可 inspect，不能執行。Canonical debug export 及源映射不可移除，方便第三方稽核。

## 8. v0.2 工程模型與執行分離
權威程式快照由 EVIR typed SSA + interface/contract digests 構成；Engineering Model 以引用連接 Intent、Contract、Program、Evidence、Target、Resources。意圖自然語言是追溯資料，不是可執行命令；未形式化的 contract 不可宣稱 proven。證據與執行語義 digest 分離，新的證明不應改變程式行為。Atlas 是可重建索引。EV0 不知道 Linux、UART 或實體地址；硬體效果由版本化 adapter/dialect 提供。Forge 消費核准 target profile，不自動啟用設備權限。詳細見 representation、hardware-model、execution-profiles、genesis、target-verification。最小 Relay 在 G1 隨 validator 同時驗收，G3 才引入持久多 writer transaction。
