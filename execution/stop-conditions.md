# 停止、縮減、轉型及恢復
| 觸發 | 行動 | 何時恢復 |
|---|---|---|
| 無 owner scope/budget/identity | 不派工 | 明確配置與 G0 核准 |
| 80% budget | 降並行、核對 reserve | owner 核准調度；100% 不派工 |
| 100% / deadline / 3 次同錯誤 | 停止新任務、保存 evidence | 新預算或方法獨立批准 |
| unauthorized action、critical/high security issue、oracle/proof 矛盾 | suspend、revoke、isolate、保存、rollback/補償 | RCA、負例、獨立審查與 owner |
| G1 冷啟動差、結構 API 無效益 | 降低 op/介面複雜度，文字投影對照 | 新 pilot 支持繼續；否則 pivot / stop |
| G2 無法保證 target 差分或記憶體約束 | 不放行 G2，縮小 supported subset 需 RFC | required tests 通過，scope 明示 |
| G3 unknown hardware / boot mismatch | 拒絕 target，僅研究模型 | 已核准 descriptor 與重播驗收 |
| G4 主終點不足或 CI 跨門檻 | inconclusive，不能宣稱 superior 或自動 G5 | 事前批准補樣本/新獨立實驗 |
| G4 結構收益但 native 無效益 | pivot 為 Agent IR/工具平台研究 | owner 修改使命/計畫，保存負結果 |
| G5 未達專域安全 / toolchain 條件 | stop 該分支，不切換真機 | 專家、模擬、獨立授權 |
| G6 獨立信任路徑失敗 | 停自舉、保留 bootstrap | 證據重現與批准 |

任何停止保留版本、決策、完整失敗紀錄與已驗證 artifact。Pivot 不得假稱原計畫達成。縮小 scope 的 RFC 必須說明撤銷哪些功能/claims，不允許移除 hidden test 或改寫原 benchmark 使既有成績勝出。G5 單一分支由 T501 approval record 決定，未選標 deferred/cancelled 並保留需求；G6 有獨立授權。計畫文件不賦予任何外部權限。
