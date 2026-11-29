# 結構原生與 Engineering Model（規範草案）
## 1. 權威本體與表示
EV0 定義抽象機器語義；EVIR 是有型別 SSA CFG，節點與 block/edge 有明確順序及合法性。Engineering Model 是 artifact reference graph：intent（非權威自然語言）、approved contract、program snapshot、target、resource policy、evidence refs。它不是任意知識圖直接執行。證明與需求修改不一定改變 executable semantic digest，但契約版本與 release manifest 必須更新。可查詢圖、文字 debug view、JSON exchange 與未來 binary 是不同投影；不存在必須供人手寫的 surface syntax。AST/SSA 不是數學真理本身。

## 2. 初代 canonical codec
G1 先採嚴格 UTF-8 JSON 子集：duplicate keys 在 parse 前拒絕、ASCII structural IDs 與 keys、禁止 control chars in IDs、拒絕 invalid Unicode / lone surrogate；metadata text 保留原 Unicode，不自動正規化；整數常數十進位字串，0 唯一寫法，拒絕 +、leading zero、-0；JSON 數字只允許 schema 明示的非負、<=2^53-1 整數（如 index），無浮點。keys 按 ASCII lexicographic（所有 keys ASCII）；陣列依語義順序；輸出 UTF-8、無多餘空白，string escapes 需 RFC 固定並用 golden fixtures 確認；固定深度、nodes、byte budgets。借鑑 JCS [S73]，不直接宣稱兼容 RFC8785。G1 RFC 凍結 exact encoding 與 hash domain-separated bytes；舊 schema 只 inspect 或明示遷移，不默默執行。

## 3. 身份、digest 與不可混用的邊界

logical ID 是穩定名稱，不等同任何內容 digest。各 digest 使用固定 hash domain/version prefix 和 canonical bytes；同一 digest 僅識別該明定位元組/輸入集合，不自動證明語義等價或可信來源。

| Digest | Included inputs | Excluded inputs / meaning |
|---|---|---|
| Artifact/content digest | canonical serialized bytes under the schema's ordering rules | Object keys are ASCII-sorted before hashing, so input object-key reordering alone does not change the digest. Whitespace is normalized by canonical serialization. Arrays retain schema-defined order: reordering an order-sensitive array changes the digest; set-like arrays must be sorted by their contract before serialization. |
| Interface digest | module name/version; explicit public exports; each export's type, effects, calling convention, visibility and approved contract version/digest | Private implementation bodies, evidence, target profile, compiler build. |
| Implementation digest | canonical module bodies and EV0 semantic version/opcode registry digest; exact imported versions/interface digests only in a later contract that enables imports | Evidence, target profile and proof result. G1 rejects imports and hashes only its single module; a body change changes this digest even if the interface stays compatible. |
| EV0 semantic digest | EV0 semantics version + opcode registry digest + executable program/module closure; imported interface/contract digests only when a later version explicitly enables imports | Target/ABI/runtime profile, compiler/linker, test/evidence record, timestamps and nonsemantic debug metadata. G1 closure is one module with local calls. |
| Profile/target digest | target descriptor, ABI/layout, runtime/host import allowlist, boot chain, resource/time model and capability policy versions | EV0 operation meanings and proof/evidence attachments. |
| Build digest | source commit, compiler/toolchain and linker identities, locked dependencies, flags, builder image/workflow and build inputs | It does not replace semantic/profile digests or identify the output by itself. |
| Evidence digest | claim and scope, exact subject/artifact digest(s), semantic/profile/build digests, repository+commit/task+lease, policy/spec/test/builder/workflow digests, assumptions, verdict, logs and independent attestation | Never included in the subject it evaluates; updating evidence cannot recursively change that subject. |

Changing proof, test or build evidence alone does not change EV0 semantics. Changing target/profile alone does not change EV0 semantics but requires a new build/evidence scope. Changing an import or contract changes the dependent module closure digest and requires revalidation. A matching digest is not proof that the underlying claim is correct.

## 4. 投影與交易
text/debug export 保留 op、type、scope、edge、contract 及 source map，未來可加入 binary codec。parse/project round-trip 以同一 graph digest 與 observable behavior 判定；如果 projection 非可逆，標只讀；不能當權威輸入。Graph edit 是 typed action with precondition；partial draft 允許尚缺 terminator 但不得執行或提交。G1 local staging；G3 CAS/fencing。Projectional editing 已有 MPS [S55,S81]；實驗比較結構工具，不宣稱首創。

## 5. 驗收與拒絕
T103 codec：合法往返、key order/Unicode/duplicate/limit 負例、cross-process determinism；T105 validator：支配/型別/CFG/invariant；T110 Relay：只提供合法候選及完整性標記；T307：版本衝突/transaction/snapshot replay；T406：migration + old artifact replay。二進位或專用 tokenization 僅在 First Thought/First Choice 資料顯示總推理成本與成功率改善後才批准。

## 6. G1 module/import/interface contract

G1 exchange unit is one module object per canonical file. Module ID is a stable ASCII namespace/name plus an explicit three-part semantic version. G1 visibility has only explicit public exports and module-private declarations; there is no package/friend visibility, wildcard export, import, cross-module call, reflection, or implicit re-export. Calls target only a function in the same module or a frozen EV0 intrinsic. Declarations are private by default.

Cross-module imports and their locks are deferred from G1. The acceptance corpus must include a rejected import declaration and rejected cross-module call, so an unimplemented import path cannot silently pass as local behavior. A later RFC may specify static exact-version/interface locks, resolver inputs, compatibility rules and positive/negative fixtures; absent that RFC and frozen fixtures, no imported module is executable.

The interface digest covers only the sorted public export declarations, types, effect sets, visibility, ABI/calling convention and contract refs. For G1, the implementation digest covers the single module's function bodies and semantic registry version; it has no import lock. Any body edit changes implementation/content digest. Project version policy: change to exported type/effect/visibility/ABI/contract requires a MAJOR version; additive public exports require MINOR; body-only changes may use PATCH only when frozen contract obligations and compatibility checks pass. If that compatibility is unknown, treat the change as incompatible and require an explicit version migration. Future importers must pin exact versions and digests only after the deferred contract is adopted.

G1 supports one module and local calls only. Imported modules, multi-module query slices, incremental package registries, cycle/SCC resolution, dynamic linking, plugin loading, package-level visibility and semantic merge are deferred to a later RFC/task; they are not needed for the one-module First Thought pilot. Do not claim the deferred import contract is implemented or covered by G1 acceptance.
