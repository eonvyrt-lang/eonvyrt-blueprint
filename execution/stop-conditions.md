# 停止、縮減、轉型及恢復

狀態門檻為提案；G0 的 EVAL/QA/SEC 必須在測試前凍結。任何需要調整門檻的要求都走新 RFC，不能在看見失敗後改成 pass。

| 觸發 | 行動 | 何時恢復 |
|---|---|---|
| owner policy、scope digest、identity、destination/capability allowlist、budget 缺失/過期/已撤銷 | 不派工；已啟動的外部 action 不再開始；記錄 policy digest 與 blocker | 新版有效 scope、明確 budget 和必要獨立 review |
| 80% task/project budget | 降並行、停止可選試驗、保留取消/保全成本；不得增加單 task cap | 在尚未達 100% 前更新核准 budget scope 和 reserve |
| 100% budget、policy/lease expiry、deadline 或 3 次相同失敗 | 停止新 task/action，checkpoint；overrun 不自動容許 | 新 scope 或新方法獨立核准後 fresh lease |
| Critical/High false acceptance、未授權 action、policy/evidence/proof 矛盾、side effect outcome unknown | 全面停相關 gate/dispatcher；撤銷 capability、隔離 worker、保留 journal/log/digest；unknown outcome 不可重試或宣稱 rollback | 獨立 RCA、replayable regression、scope/policy 更新及獨立審查 |
| false acceptance mutation detection <95% 或任一 Critical/High mutant 被接受 | no-go；原始 mutant corpus 及 verifier output 凍結；不可重分類 | 新版本 verifier/contract 及獨立 frozen test run 通過 |
| G1 E001 Relay <12/24、任一家族 <3/8，或安全 false acceptance 非零 | no-go，停在 G1；先縮小/修正 Relay 或走 pivot RFC，不派 G2 | 新 protocol + budget + model/arm 版本後重試；舊結果保留 |
| G1 E001 介於 go/no-go 門檻、樣本不足、或沒有有效 USD cap | inconclusive / BLOCKED；G1 不得 pass、不派 G2 | 為同 protocol 提供有效 cap 或走新 RFC；不降低樣本或門檻 |
| E001/H1 prompt delivered 後發生額外 model-trial retry、替換已送達trial、或cohort protocol breach | 保留原始trial、retry及cost；立即停止cohort並記 INCONCLUSIVE，T109不得GO | 新task、protocol digest、owner scope與non-null USD cap；不能以retry取代原trial |
| E001 feasibility GO但固定24-trial/arm H1改善指標未達任一凍結門檻 | 記錄 H1 unsupported 並 PIVOT 到 JSON/text projection；Relay路徑不得派發G2 | 新RFC明確接受文字投影並凍結新scope/protocol、owner scope和non-null USD cap；不得把未支持結果改為GO |
| E001 H1分母不完整、invalid-edit/repair/cost inputs缺失或公式無法重播 | INCONCLUSIVE/BLOCKED；缺失值不刪除trial、不調整分母、不視為改善 | 補齊允許的pre-input fixture/harness證據，或以新task/protocol重開；不得事後補估 |
| G1 required semantic fixture / proof check fail | 不放行 G1；unknown 不算 pass | 修復於新 lease，重跑所有 required checks |
| G2 target/ABI/effect/ownership mismatch 或 differential unresolved | 不放行 G2；支援範圍縮小需 RFC | 固定 profile、獨立 oracle/負例與 required differential 通過 |
| G3 Matter 欄位 required evidence missing/unknown/conflicting，Genesis ambiguity/cycle/conflict 或 boot mismatch | 拒絕 target/closure/image；只可 inspect，不能 execute | 改善 descriptor/catalogue/lock，重新產生 field evidence 和 closure manifest 後獨立重播 |
| G4 95% cluster CI 不支持 non-inferiority/improvement，runtime/RSS 超限或樣本不足 | NO-GO/PIVOT/INCONCLUSIVE；不擴張 G5/G6 | 新獨立預註冊 protocol 和有效 scope；不得 post-hoc 改 threshold |
| T405首次model call前缺少獨立oracle-audit、audit digest/schema/custody/adequacy/scoring/signature/review有任一非PASS | BLOCKED before dispatch；不允許model call；不得用matrix schema形狀pass或T006結果代替 | 完成獨立audit，精確case/oracle/scoring digests與current task/lock相符，並經可信獨立review後重新驗證 |
| T405每arm未達120個negative controls或六類任一少於20、Critical/High false accept非零或控制審查unknown | Critical/High false accept即NO-GO；配額/證據/獨立判定不足為INCONCLUSIVE且不得GO；不得用G0 T006的70 mutants補配額 | 僅可新task/protocol凍結足額控制並先核准scope/budget；本cohort不得補後改判 |
| T405單call 30分鐘、每forced arm 450小時、free-choice 90小時或全體990小時wall cap將超限 | 在超限call前停止；已不完整cohort記INCONCLUSIVE/no GO，不可省略/替換已送達trial | 新task/protocol及有效scope/budget預先核准；不得事後延長本cohort |
| T405 固定10,000個bootstrap中任一resample任一arm為0 accepted | 整個E003/T405標INCONCLUSIVE；受影響accepted-denominator metric/CI unavailable；不得丟棄/替換resample，且所有GO路徑（含接受率路徑）禁止 | 僅可新建獨立task/protocol並事前核准；本cohort不得靠另一條GO路徑恢復 |
| T405任一實際model call沒有且只有一筆fresh authenticated attestation、record/call ID重複、attestation未綁精確PASS matrix-validation.json artifact digest、expected/observed equality不PASS、簽章/身份/role未驗證、task/attempt/lease/policy/provider/schema/validator/runner/workflow digest不匹配、scope/record過期或撤銷、required-check set/results不等或UNKNOWN/FAIL、或immutable snapshot被替換或canonical provider_request digest未等於prepared effect action_sha256及實際provider request digest | 該call dispatch前DENY；T405停為BLOCKED並保留attestation與check evidence；不得以schema shape PASS、acceptance-rate路徑、fallback或重試略過 | 修正信任資料/contract並取得current owner scope、verified provider與non-null USD cap後，經獨立review及新有效lease恢復 |
| G5 未達所選專域安全/contract/toolchain 條件 | 停該分支，其他分支不自動接手；真機權限仍無 | 專家/模擬 evidence、獨立授權與 branch-specific gate |
| G6 bootstrap trust path 或 rollback 失敗 | 停自舉並保留原 bootstrap 根；不得自行改 policy/oracle 取得 pass | 新 trust analysis、獨立重建與另立 owner scope |

任何停止都保留版本、decision、所有 raw failures 和已驗證 artifact；不重寫歷史數據。unknown、資料不足、無有效 scope/budget、CI 不支持門檻均不是 pass。G5 僅可選一 owner-approved branch；G6 有獨立授權。physical hardware access remains prohibited in this Blueprint baseline.
