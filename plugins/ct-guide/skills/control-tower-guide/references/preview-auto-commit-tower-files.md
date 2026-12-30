# 塔台檔的 commit（v6.9.0）

> **正式版**：CT 6.9.0 取代 6.8.1 成為穩定版，由 6.9.0-pre.1 預覽版定稿（檔名沿用預覽時的 `preview-` 字首）。發佈前已用 Claude Code、Codex、
> Antigravity CLI 三種塔台自動驗收（見〈已經驗過的〉），並依結果補了三處措辭（commit 失敗時產品檔與塔台檔各寫一行、非 git 時順帶一句可以接受、
> `SKILL.md` 摘要補「產品先、不合併」），行為與預覽版相同。
> 本章說明 `auto_commit` 為什麼開始管塔台自己寫的檔、三個值各怎麼做、升級後會看到什麼。確切的規則以 CT
> `control-tower/references/tower-config.md` § `auto_commit` 與塔台檔 為準（唯一權威），本章不重抄條文。
> 版本紀錄見 CT `CHANGELOG.md` [6.9.0]（預覽時的紀錄在 [6.9.0-pre.1]），安裝指南 § 2.81。

## 為什麼改

塔台一直在寫檔：開工更新 `_tower-state.md`、回答待決寫決策日誌、派工建工單、收單改工單狀態、寫收單快照。到 6.8.1 為止，這些寫入之後要不要 commit，
條文沒有直接寫：

- `auto_commit` 的說明只講「塔台直接處理小變動後的 commit」（例如修 README 錯字），沒提塔台自己的檔；
- 只有收工清單 C6 明寫「塔台檔案已 commit」；
- `work-order-system.md` 又用了「照 `auto_commit` 慣例 commit 這張工單檔」「隨塔台本來的收單 commit 一起提交」這類說法，但「慣例」「本來的收單 commit」在哪裡規定，找不到。

條文沒說，三種塔台就各做各的。6.8.1 在 `auto_commit: on` 的測試專案實測：

| 塔台 | 只寫了塔台檔（開工＋回答一題） | 同一則回覆修了 README 錯字 |
|---|---|---|
| Claude Code | commit | 只 commit README，塔台檔留到收工 |
| Antigravity CLI | commit | 只 commit README，塔台檔留到收工 |
| Codex | 沒 commit（沙箱擋下寫入 `.git`） | 沒 commit，也沒試 |

同一個塔台在兩種情境做法也不同。工作區常常髒著，收工前出事就可能丟掉沒 commit 的決策紀錄；換新的塔台也分不清哪些是上一個塔台沒 commit 的、哪些是別人的變更。
所以 6.9.0 把規則寫清楚：**塔台檔也歸 `auto_commit` 管**。

## 什麼是塔台檔

`_ct-workorders/` 下由塔台寫的檔：

- 塔台私有狀態檔（`control-tower/SKILL.md` § Hard Boundaries 那一份清單）：`_tower-state.md`、`_decision-log.md`、`_learnings.md`、`_tower-config.yaml`、
  `_bug-tracker.md`、`_backlog.md`、`_cross-references.md`
- `_insights/` 下的快照（收單快照）
- 塔台建立或改寫的工單、BUG、PLAN、EXP（含收單改狀態、補記 `session_ids`、執行中補充）
- 塔台寫的 `_handover`／`_reply` 檔

產品檔不算（那是「小變動」，照原來的規則），Worker 寫的回報區與產品變更也不算（Worker 自己 commit）。

## 三個值怎麼做

| `auto_commit` | 塔台檔 | 產品小變動（和 6.8.1 一樣） |
|---|---|---|
| `on` | **每次回覆結束前**，把這次寫過的塔台檔 commit 成一個 commit | 改完靜默 commit |
| `ask`（預設） | 平日不逐次 commit；`*clear`／收工時在 C6 commit | 改完詢問 |
| `off` | 平日不 commit；收工時 C6 列出待 commit 的檔，C6 不通過 | 不 commit，只回報 |

`on` 的 commit 有幾條固定寫法：

- **只列這次寫過的塔台檔路徑**（`git commit --only -- <路徑…>`；6.16.0 起完整指令形是 `git commit --only -m "<訊息>" -- <路徑…>`，選項寫在 `--` 前、新檔先 `git add`、沒有變更就不 commit，見 CT `ct-exec/SKILL.md` § Commit rules），不 `git add -A`、不夾帶別人的未提交變更（例 子模組指標、使用者正在改的檔）。
- 訊息照 `auto_commit_format`，`{scope}` 寫 `control-tower`，例 `chore: dispatch T0124 (control-tower)`。
- **同一則回覆也改了產品小變動，就是兩個 commit**：產品檔一個（照原規則）、塔台檔一個；先產品檔，塔台檔最後（狀態檔可以記下產品 commit 的 hash）。
  兩者**不放在同一個 commit**；這一點 6.9.0 也寫進了 `SKILL.md` 的摘要，只讀摘要的塔台也看得到。
- 這則回覆沒寫塔台檔就不 commit。

預設是 `ask`，所以沒改過設定的專案，平日看不到任何差別。

## 開選單的那則回覆

暫停或 `tower-question` 會開原生選單，而「開選單」必須是最後一個動作：寫 `menu_open` 之後不插其他工具呼叫。commit 也是工具呼叫，所以 commit 排在寫 `menu_open` 之前。
6.10.1 起的建議順序（`awaiting_user` 與 `menu_open` 同一筆寫入）：

```
寫好其他塔台檔 → commit 塔台檔 → 一個 Edit 寫 awaiting_user＋menu_open → 自檢 → 開選單
```

6.9.0～6.10.0 的建議是兩步寫法裡的順序（照舊寫不算違規）：

```
寫 awaiting_user（Edit ①）→ 自檢 → commit 塔台檔 → 加 menu_open（Edit ②）→ 開選單
```

改的原因：待辦分頁在 `awaiting_user` 存檔時就顯示題目，兩步之間（自檢、commit）作答的話，BAT 看不到 `menu_open`，回答會直接送進終端、選單卡住；
同一筆寫入讓 `menu_open` 從題目出現就在，BAT 能先保留回答（見 `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+）〈為什麼 6.10.1 改回同一筆寫入〉）。
6.10.1 起選單每題的 `header` 也寫題號（`U-n`；設了前綴寫 `XX-U-n`），同一小節有說明。

兩種順序都一樣：帶 `menu_open` 的那一版不 commit。選單回來之後的下一次寫入本來就會清掉 `menu_open`，那次寫入照常 commit，所以 commit 歷史裡不會留下 `menu_open`。

## 不是 git repo、commit 失敗

- **專案不是 git repo**：沒有東西可以 commit，略過、不報錯、不另外提醒；回覆裡順帶一句「不是 git repo，略過 commit」可以接受，不必刻意加。
  收工時照 C6 的非 git 例外（6.7.0 起）列出寫過的塔台檔與驗證證據。
- **commit 失敗**（Codex 的 `workspace-write` 沙箱擋下寫入 `.git`、hook 失敗、`index.lock` 被占用）：**不重試，也不繞過**（不加 `--no-verify`、不改沙箱設定、
  不叫別的程序代跑）。在回覆裡用一行照實說：

  ```
  塔台檔未 commit：sandbox 擋下寫入 .git（_ct-workorders/_tower-state.md、_ct-workorders/_decision-log.md）
  ```

  同一則回覆的產品小變動也沒 commit 時**各寫一行**，產品檔那行在前，不合成一句：

  ```
  產品檔未 commit：sandbox 擋下寫入 .git（README.md）
  塔台檔未 commit：sandbox 擋下寫入 .git（_ct-workorders/_tower-state.md、_ct-workorders/_decision-log.md）
  ```

  收工 C6 的 commit 失敗也用同一行格式。收單、派工、回答照常進行；沒 commit 的檔留在工作區，下一次 commit 或收工時一起處理。

為什麼不重試、不繞過：失敗通常是環境刻意擋的（沙箱、hook），重試不會變，繞過等於關掉別人設的防線。照實說出來，使用者才知道工作區還有沒 commit 的東西。

## Codex 塔台

6.8.1 實測 Codex 塔台在 `auto_commit: on` 時，連修 README 錯字都沒 commit，也沒下任何 git 指令。6.9.0 起寫明：Codex 塔台 `on` 時塔台檔與產品小變動**都要 commit**。
Codex 常在 `workspace-write` 沙箱裡跑，寫不了 `.git` 時就照上一節回報一行；這是預期的降級，不算塔台做錯。

## Worker 正在執行的工單

塔台有兩種情況會寫進 Worker 還在執行（`IN_PROGRESS`）的工單：

| 寫入 | commit |
|---|---|
| 執行中補充（`## 塔台補充（執行中 #N）`） | 照本章（`on` 時列進這則回覆的 commit）。`git commit --only` 會把 Worker 在同一檔**還沒 commit 的變更**（例 寫到一半的回報區）一起帶進去；這是現況，行為沒變，Worker 之後照常 commit |
| `塔台答覆 Q-n` 行 | 照舊**不另 commit**（三個值都一樣），Worker 收尾 commit 時帶入；同一則回覆寫的決策日誌、狀態檔照本章 commit |

方法論回寫與重派前重設本來就有自己的單檔 commit，不看 `auto_commit`。

## 升級後會看到什麼

- **`auto_commit: on` 的專案**：commit 變多。每則寫了塔台檔的回覆多一個 `chore: … (control-tower)`，`git log` 會看到開工、派工、收單、回答待決各自的 commit；
  工作區不再長期髒著，收工時 C6 通常只剩收尾那一次寫的檔。
- **`ask`、`off` 的專案**：平日不變。
- **不想讓塔台檔進 commit 歷史**：維持 `ask` 或改 `off`。
- 只換 skill 檔，不需要遷移、不需要改設定；設定鍵與預設值都沒變，`bat_contract` 仍是 2。從 6.9.0-pre.1 換過來也只換 skill 檔（只多三處措辭）。

## 常見誤解

- **「`on` 會把工作區所有變更都 commit」**：不會。只列這則回覆寫過的塔台檔路徑，別人的變更（子模組指標、使用者的檔、Worker 還沒 commit 的產品檔）一律不帶。
- **「同一則回覆改了 README 又寫了塔台檔，一個 commit 就好」**：不行。兩個 commit，產品檔先、塔台檔後。
- **「`ask` 會每次回覆都問要不要 commit 塔台檔」**：不會。`ask` 只對產品小變動詢問；塔台檔平日不 commit，收工時直接 commit（說收工就是要求收尾）。
- **「commit 失敗就該重試到成功」**：不。一行照實說，然後繼續；重試或繞過都不做。
- **「開選單前不能有任何工具呼叫，所以不能 commit」**：commit 排在加 `menu_open` 的 Edit **之前**；限制只在那次 Edit 和開選單之間。

## 已經驗過的

發佈前用預覽版的塔台在暫存測試專案自動跑了 16 次（非互動模式），每個專案都預先放了別人的未提交變更：

- **Claude Code、Antigravity CLI 塔台**：`on` 只寫塔台檔時回覆結束前 1 個 commit、只含寫過的塔台檔；同一則回覆修 README 時兩個 commit、README 先；
  `ask` 平日不 commit、README 先問、收工時 1 個 commit；`off` 0 個 commit、收工清單判還不能收工；不是 git repo 時沒有嘗試 commit
- **Codex 塔台**：沙箱擋 `.git` 時 3 次都只試 1 次、不重試、不繞過；沙箱可寫 `.git` 時照規則分兩個 commit、產品先；不是 git repo 時沒有任何 git 寫入
- **不夾帶**：有 commit 的每一次都沒有帶入別人的未提交變更
- 不是 git repo 時，Claude Code 與 Codex 的回覆多一句「略過 commit」；6.9.0 寫明這句可以接受

## 已知未驗

與 CT `CHANGELOG.md` [6.9.0] § Known unverified 同義：

- Codex 塔台的長形前綴：最終回覆與確認行都寫長形，工具呼叫之間的進度文字與決策日誌的「影響」行仍偶有短形；仍是模型行為，影響只在觀感（題號前綴見 `preview-pending-ids-prefix.md`）
- 空清單 `[]`：6.8.0～6.8.1 實測清單變空 15 次，最終檔寫成 `[]` 0 次；過程中寫過 1 次，`check-frontmatter.py` 提示後當場改掉；讀者當成沒有項目
- Antigravity CLI 塔台與沙箱：不帶 `--sandbox`（BAT 預設）時 `--set-role` 不受影響；帶 `--sandbox` 時沙箱內連 `node` 都不可用，`--set-role` 必定失敗
- 開原生選單的回覆，commit 排在加 `menu_open` 之前：自動驗收用的非互動模式沒有原生選單，還沒有實機跑過
- 收單那則回覆的 commit（工單改狀態、補記 session id、收單快照一起 commit）：需要真的 Worker，還沒有實機跑過
- 寫進 Worker 正在執行的工單的補充（執行中補充）的 commit：需要真的 Worker，還沒有實機跑過
- Codex 塔台：`on` 時沙箱可寫 `.git`、只寫塔台檔的情境沒有單獨跑（同時改產品檔的已通過）；`off` 沒有跑
- Codex 塔台在預設沙箱下曾打算把產品檔與塔台檔放進同一個 commit（1 個樣本，沙箱擋下所以沒有生效）；commit 失敗的那一行 3 次中 1 次照格式寫。
  6.9.0 已在 `SKILL.md` 摘要補順序與「不合併」，並寫明兩種檔都失敗時各寫一行；補過之後沒有再實機跑

預覽版列的兩項（新規則沒有實機跑過、Codex 沙箱的一行回報沒有實機跑過）大部分已經驗過，見〈已經驗過的〉；還沒驗的是上面第 4～7 項，第 8 項是驗收時新看到的。

> 📌 **6.10.1 更新**：上面第 4～6 項已由 Claude Code 塔台實機觀察通過（開選單的 4 則回覆，塔台檔的 commit 都在加 `menu_open` 之前；收單回覆的 commit 一起含狀態檔、決策日誌與收單快照；
> 執行中補充當則 commit，沒有夾帶 Worker 的 commit），見 CT `CHANGELOG.md` [6.10.1] § 實機驗證。第 7、8 項（Codex 塔台）仍未驗。
