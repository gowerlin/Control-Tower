# Context 衛生管理

## Session 建議規則

| 觸發條件 | Session 建議 | 原因 |
|----------|-------------|------|
| 全新任務 | 🆕 新 Session | 需要乾淨 Context Window |
| 對話超過 5 輪 | 🆕 新 Session | 累積太多上下文 |
| 改 A 壞 B | 🆕 新 Session | 連鎖錯誤，假設已偏移 |
| 任務切換 | 🆕 新 Session | 從開發切到 review |
| AI 在繞圈 | 🆕 新 Session | 需要重置 |
| 同一問題修 3+ 次 | 🆕 新 Session | 大量 debug 汙染 |
| 審查類工單 | 🆕 新 Session | 避免確認偏誤 |
| 小修補 / 接續 | 🔄 原 Session | 上下文仍相關 |
| 同一工作項後續（例：同一個 story） | 🔄 原 Session | context 有連續性 |

建議開新 session 時提醒：
```
⚠ 建議開新 Session 執行下一張工單
原因：[具體原因]
請先在當前 sub-session 確認：
  1. 工單回報區已填寫完成
  2. 程式碼已 commit（或 stash）
  3. 方法論狀態已回寫（主方法論 tracker，bmad 時為 sprint-status.yaml；沒有就略過）
確認後，回報工單編號即可。
```

### 塔台 session 換新（v6.6.0+）

上表是給 Worker sub-session 的建議。塔台自己的 session 覺得適合換新時（context 太長、主題告一段落），只說一句：

```
適合換新對話，說 *clear 我就收尾
```

🔴 不得說「可以 clear」：能不能換新只由收尾清單判定，規則只寫在 [session-wrapup.md](session-wrapup.md)；使用者說 `*clear`（或「收工」「準備 clear」）時才跑清單。

只有 Claude Code 塔台：讀得到自己的 context 用量（使用者的 status line 寫的 `ctx-bridge/1` 檔）而且超過門檻 `clear_threshold_pct` 時，
塔台在收單後或 `*sync` 結束時用同一句的加長版提醒一次（附用量與門檻），仍然只建議、不換新；讀不到就不提醒。規則只寫在
[session-wrapup.md](session-wrapup.md) § context 門檻提醒。

熱檔大小也影響塔台的 context（v6.16.0+）：塔台每次開工都整份讀 `_tower-state.md`，所以它另有塔台讀取預算（200 KB；`_decision-log.md` 400 KB），
超過就在開工面板提示收斂；〈立即待辦〉只留本 session 的紀錄與過去 session 的一行摘要，逐筆紀錄在收工時封存到 `_archive/tower-state/`。
預算與提示只寫在 [memory-protocol.md](memory-protocol.md) § BAT 塔台面板讀取契約 › 大小預算，段落上限與封存只寫在同檔 § 標準區段結構〈段落上限與收工封存〉。

## 進度追蹤

### 進度表格式

```
## 進度
| 工作項 | 工單 | 狀態 | 卡點 | 下一步 |
|--------|------|------|------|--------|
```

「工作項」是主方法論的進度單位（例：bmad 的 story；沒有方法論時就是工單本身），標題可沿用主方法論的迭代名稱（例：bmad 的 Sprint）。

每次處理工單回報時自動更新。

### 狀態同步

塔台進度表是**記憶狀態**（context window），工單檔案是**事實狀態**（磁碟）。

**觸發同步**：使用者說 `重新同步` / `sync` / `檢查進度` / `進度不對`

**同步流程**：
1. Glob 掃描 `_ct-workorders/T*.md`（v6.16.0+：熱區工單含帶前綴的 `<前綴>-T*.md`、只算工單本體，數法只在 [archive-system.md](archive-system.md) § 熱區數量提醒 › `N` 怎麼數）
2. 讀取每張工單元資料
3. 交叉比對三方（塔台記憶 / 工單檔案 / 主方法論 tracker，bmad 時為 sprint-status.yaml；沒有 tracker 就只比前兩方）
4. 產出差異報告
5. 以工單檔案為 truth 修正

**同步報告格式**：
```
🔄 同步檢查完成

差異發現：
| 工單 | 塔台記憶 | 工單檔案 | tracker | 修正動作 |
|------|----------|----------|------|----------|

已修正 N 項差異。
```
