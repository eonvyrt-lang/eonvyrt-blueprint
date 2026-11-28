# 結構原生與 Engineering Model（規範草案）
## 1. 權威本體與表示
EV0 定義抽象機器語義；EVIR 是有型別 SSA CFG，節點與 block/edge 有明確順序及合法性。Engineering Model 是 artifact reference graph：intent（非權威自然語言）、approved contract、program snapshot、target、resource policy、evidence refs。它不是任意知識圖直接執行。證明與需求修改不一定改變 executable semantic digest，但契約版本與 release manifest 必須更新。可查詢圖、文字 debug view、JSON exchange 與未來 binary 是不同投影；不存在必須供人手寫的 surface syntax。AST/SSA 不是數學真理本身。

## 2. 初代 canonical codec
G1 先採嚴格 UTF-8 JSON 子集：duplicate keys 在 parse 前拒絕、ASCII structural IDs 與 keys、禁止 control chars in IDs、拒絕 invalid Unicode / lone surrogate；metadata text 保留原 Unicode，不自動正規化；整數常數十進位字串，0 唯一寫法，拒絕 +、leading zero、-0；JSON 數字只允許 schema 明示的非負、<=2^53-1 整數（如 index），無浮點。keys 按 ASCII lexicographic（所有 keys ASCII）；陣列依語義順序；輸出 UTF-8、無多餘空白，string escapes 需 RFC 固定並用 golden fixtures 確認；固定深度、nodes、byte budgets。借鑑 JCS [S73]，不直接宣稱兼容 RFC8785。G1 RFC 凍結 exact encoding 與 hash domain-separated bytes；舊 schema 只 inspect 或明示遷移，不默默執行。

## 3. 身份與 hash
logical ID 不等同內容 digest；變更保留節點身份時，仍產生新 digest。artifact SHA-256 為 canonical bytes；semantic digest 只依語義 fields、version、dependency/contract digests；target-specific policy 另進 build manifest。evidence digest 不放入被證明的 artifact 自己，避免自引用。hash 相等可識別內容，不等於任意程式語義等價；alpha-renaming/optimizer 的等價需要獨立驗證。

## 4. 投影與交易
text/debug export 保留 op、type、scope、edge、contract 及 source map，未來可加入 binary codec。parse/project round-trip 以同一 graph digest 與 observable behavior 判定；如果 projection 非可逆，標只讀；不能當權威輸入。Graph edit 是 typed action with precondition；partial draft 允許尚缺 terminator 但不得執行或提交。G1 local staging；G3 CAS/fencing。Projectional editing 已有 MPS [S55,S81]；實驗比較結構工具，不宣稱首創。

## 5. 驗收與拒絕
T103 codec：合法往返、key order/Unicode/duplicate/limit 負例、cross-process determinism；T105 validator：支配/型別/CFG/invariant；T110 Relay：只提供合法候選及完整性標記；T307：版本衝突/transaction/snapshot replay；T406：migration + old artifact replay。二進位或專用 tokenization 僅在 First Thought/First Choice 資料顯示總推理成本與成功率改善後才批准。
