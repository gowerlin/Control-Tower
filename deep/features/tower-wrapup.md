---
title: 塔台收尾清單 *clear 與 context 門檻提醒
description: 6.6.0 起，塔台換新對話或收工前照一份固定清單逐項查、補齊、commit，每項附證據，擋住項全過才說「可以 clear」或「可以收工」；選用的 context 門檻提醒讀 status line 寫的用量檔，超過門檻只建議換新；BAT 0.8.2-pre.5 起，Claude Code 塔台可以把換新交給 BAT 倒數執行。6.7.0 起，不是 git repo 的專案改列寫過的塔台檔與驗證證據，專案自訂的收工流程是外層。6.9.0 起，`auto_commit` 也管塔台自己寫的檔：`on` 每次回覆結束前 commit，預設 `ask` 平日不變。附 status line 範例、需要的 BAT 版本、已驗證與已知未驗。
---

# 塔台收尾清單 `*clear` 與 context 門檻提醒

<p class="ct-lead">一句話：6.6.0 起，「可以 clear」不再是一句隨口的建議。你說 <code>*clear</code>（或「準備 clear」「收工」），塔台照一份固定清單逐項查、補齊、commit，每一項附可以查的證據，擋住的項目全過才說「可以 clear」或「可以收工」。另外兩件事都是選用的：status line 把 context 用量寫成小檔案時，塔台超過門檻會建議一次換新；在 Better Agent Terminal（BAT）<code>0.8.2-pre.5</code> 以上並在設定開啟時，清單全過後由 BAT 倒數換新對話。</p>

6.6.0 是 v6 的第六個 MINOR，由兩個預覽版定稿：6.6.0-pre.1 加入收尾清單，6.6.0-pre.2 加入 context 門檻提醒；正式版再依 BAT 發佈的版本改寫換新對話的說明，CT 的判斷規則不變。預覽版只打包、沒有發布，所以本站沒有預覽專章，內容直接寫在這一頁。

**6.7.0 的兩項補充**：專案資料夾不是 git repo 時，C6 改成列出寫過的塔台檔與驗證證據（仍是擋住項，見[不是 git repo 的專案](#non-git)）；本地規則寫了自己的收工流程時，那份流程是外層，CT 清單放在它的最後一步（見[專案自己的檢查](#local-rules)）。6.6.0 列為未驗證的收尾清單、門檻提醒與 CT 端的自動換新，已在塔台實機跑過（見[已經驗過的](#verified)）。

**6.9.0：塔台檔的 commit 歸 `auto_commit` 管**：`auto_commit: on` 時，塔台每次回覆結束前把這次寫過的塔台檔 commit 掉，C6 通常只剩收尾這次寫的檔；預設 `ask` 與 `off` 平日不逐次 commit，照舊在 C6 處理。commit 失敗不重試，回覆裡一行照實說（見[塔台檔的 commit](#auto-commit)）。

**契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`--set-role` 不變。新增的只有命令 `*clear` 與設定鍵 `clear_threshold_pct`；Worker 端行為完全沒有改。

## 為什麼要有清單 {#why}

塔台 session 用久了要換新對話（Claude Code 的 `/clear`）。換新之後，新塔台**只看得到檔案**；只存在對話裡的東西會不見：

- 剛做的決定還沒寫進決策日誌；
- 你口頭交代的偏好（「Portal 下週再推」「這類單先別派 Codex」）；
- 背景子代理還沒回來的結果：子代理回報給的是開它的那個對話，換新後就沒人收。

另一個問題是**交接會過時**。起手式、frontmatter 的 `todo`、§ ⏳ 待處理事項 都是從正本（決策日誌、`awaiting_user`、工單狀態）衍生的文字；照抄上一份交接，就會把早已定案的事繼續寫成「等使用者」。

有使用者回報：他們的長期專案在補上自己的清前檢查之前，同類失誤發生過 4 次，正好對應清單的幾項：

| 發生了什麼 | 現在由哪一項擋住 |
|---|---|
| 背景子代理還沒回報就換新，調查結果收不到，那次白做 | C1 子代理都已回報、結論已落檔 |
| 你說「等某張工單回報後再 clear」，塔台在那張單還在跑時就回「可以 clear」 | C0 你的前置條件（沒滿足只回一行，不往下跑） |
| 只確認沒有子代理、沒有未答提問就說可以 clear，沒寫交接；新塔台照舊交接去啟用一個已停用的排程 | C3 交接回查正本、C4 口頭交代落檔（C5、C6 把它寫進狀態檔並 commit） |
| 交接照抄上一份，把 8 天前已定案的事寫成「等使用者」，新塔台據此給了錯的建議 | C3 交接回查正本 |

共同的原因是「可以 clear」沒有綁在逐項證據上。所以清單的每一項都寫一行「✅／❌＋證據」，證據是可以查的東西：檔名、`U-n`、決策編號、commit、工單狀態、子代理名稱，不寫「應該沒問題」。

## 兩種出口：換新對話與收工 {#exits}

換新對話和收工要做的檢查是同一份，差別只在最後：

| 你說 | 出口 | 全過之後 |
|---|---|---|
| `*clear`、「準備 clear」「要 clear 了」「換新對話」 | clear 出口 | 「可以 clear」，下面接換新的寫法（或交給 BAT 自動換新，見[換新](#renew)） |
| 「收工」「收尾」 | 收工出口 | 「可以收工」；不印 `/clear` 兩行、不呼叫 BAT；同一句有「push」（例「收工 push」）才在 commit 之後 push（見[收工出口的 push](#push)） |

同一句兩種說法都有（例「收工，準備 clear」）時當成 clear 出口；同一句有「push」時先照收工出口的規則 push，再走 clear 出口。

「收工」原本就是很多人的習慣說法：寫一則收工條目、更新狀態、commit 塔台檔，說 push 才 push。那等於清單的「更新狀態檔」「commit」兩步，少了回查正本與判定；6.6.0 把兩者合成同一份清單，只留兩種出口。

## 檢查項：擋住與只提示 {#checks}

清單依順序檢查：C1～C4 會補檔案，S1（6.16.0 起）把本 session 的〈立即待辦〉紀錄封存，C5 把補好的狀態寫進 `_tower-state.md`，C6 把它們一起 commit。**擋住**＝這一項沒過就不能說「可以 clear」或「可以收工」。

| # | 檢查 | 擋住？ |
|---|---|---|
| C0 | 你的前置條件：話裡有「等 T#### 回報」「…完再」「收件後」這類條件 | 擋住，**而且不往下跑**（見 [C0](#c0)） |
| C1 | 本 session 開的背景子代理、Workflow 都已回報，結論已寫進工單或 `_tower-state.md` | 擋住；runtime 沒有子代理與 Workflow 時寫「不適用」 |
| C2 | 本 session 的決策都已寫進 `_decision-log.md`；要你決定或執行的事都已進 `awaiting_user`／`user_actions` | 擋住 |
| C3 | **交接回查正本**：起手式、`todo`、§ ⏳ 待處理事項 裡寫「等使用者」或引用 `U-n`／`A-n`／工單狀態的句子，逐項對照正本，已結的改寫或移除；**不照抄上一份交接** | 擋住；回報「回查 N 項、改 M 項」 |
| C4 | 討論到一半的方向、你口頭交代的偏好，寫進 `_tower-state.md` 的 § ⏳ 待處理事項（6.16.0 起不寫進〈立即待辦〉，它收工時會被封存）；要寫成本地規則須你同意，還沒同意先記在狀態檔 | 擋住 |
| S1 | 〈立即待辦〉收工封存（6.16.0 起）：本 session 的逐筆紀錄原文搬到 `_ct-workorders/_archive/tower-state/`、原處折成一行摘要，其他段刪到上限以內；做不到時寫「S1 ⚠️ 未封存：<原因>」（見[〈立即待辦〉與收工封存](#s1)） | 不擋，不影響判定 |
| C5 | `_tower-state.md` 照〈Session 結束前〉更新，並跑寫入後自檢（`check-frontmatter.py` exit `0`） | 擋住 |
| C6 | 塔台檔案已 commit（只 add 這次寫的塔台檔，不 `git add -A`）；`auto_commit: off` 時改成列出待 commit 的檔案請你決定，這時本項不通過。**專案資料夾不是 git repo** 時改成列出本次寫過的塔台檔與驗證證據（6.7.0 起，見[不是 git repo 的專案](#non-git)）。平日的塔台檔 commit 由 `auto_commit` 管（6.9.0 起）：`on` 時每則回覆結束前已經 commit，這裡通常只剩收尾這次寫的檔；commit 失敗用[一行格式](#auto-commit-fail)回報（見[塔台檔的 commit](#auto-commit)） | 擋住 |
| W1 | 進行中的工單（`IN_PROGRESS`、已派工未回報） | 只提示 |
| W2 | 還沒回答的 Worker 提問、`awaiting_user` 裡未答的項目 | 只提示 |
| W3 | 本機領先 origin 的 commit 數（不是 git repo 時寫「不是 git repo」） | 只提示 |
| W4 | context 用量：讀得到寫「已用 N%（生效視窗 W）」，讀不到寫「沒有用量來源」 | 只提示，不影響判定 |
| W5 | 熱區數量提醒（6.15.0 起）：重新數一次熱區工單，達到條件寫「📦 熱區已有 N 張工單，其中 M 張可歸檔；…」，沒達到寫「熱區 N 張，未達提醒條件」，`archive_hint_threshold` 是 `0` 寫「熱區數量提醒已關閉」（見[指令參考大全 › `*archive`](/reference/commands#archive)） | 只提示，不影響判定；不自動 `*archive` |

- **塔台能補的先補**：C2～C6 通常塔台當場就能補齊（寫決策日誌、改交接句子、更新狀態檔、commit），補完後整份重跑一次再下判定。C0、C1 塔台補不了，只能列出來等。
- **為什麼進行中的 Worker 不擋**：CT 是檔案驅動的。Worker 的回報寫在工單裡，完成通知送到同一個塔台分頁，換新後的塔台讀檔就能照常收單；長時間跑的工單如果都擋住換新，塔台就一直不能換新。真的想等某張單回來，在 `*clear` 那句話裡說「等 T#### 回報」，由 C0 擋。
- 收尾檢查是塔台的動作：只寫塔台的狀態檔與工單，不改產品檔。

### C0：你說了要等什麼 {#c0}

你的話裡有條件、而且還沒滿足時，塔台整則回覆只回一行「等 `<條件>` 滿足後再做收尾檢查」，後面一項都不跑：你給了前置條件，表示現在不要收尾，這時跑完清單、列一堆 ✅，很容易被讀成「可以了」。同一句裡條件以外的交代（例「暫停派單」）照做，這個等待也記一句在 § ⏳ 待處理事項，避免 context 被壓縮後忘記。

條件滿足時（那張工單已回報**而且已收單**；只收到「完成」通知還沒收單不算），塔台在處理完那個事件的同一則回覆接著跑清單，出口照你當初的說法，你不必再說一次。

### C6：不是 git repo 的專案（6.7.0 起） {#non-git}

有些專案資料夾本來就不是 git repo（例如只放文件、或由別的工具管版本）。照 6.6.0 的寫法，C6 要一個 commit hash，這類專案永遠過不了收尾清單。6.7.0 起：

- **判斷**：塔台在專案根目錄跑 `git rev-parse --is-inside-work-tree`，失敗才走這條；是 git repo 時照舊 commit，不因這條改變。
- **改判**：C6 寫成「本次寫過的塔台檔都列出來＋驗證證據」。每個檔一項，寫路徑與大小或修改時間（例 `_ct-workorders/_tower-state.md 18,204 B 2026-12-08 13:40`）；驗證證據寫可以查的結果（例 C5 的 `check-frontmatter.py` exit `0`）。
- **這不是放寬**：C6 仍是擋住項。列不全、或拿不出驗證證據，就不通過，照[判定與輸出](#verdict)列出卡住的原因。
- **沒有東西可以 push**：W3 寫「不是 git repo」；收工出口不 push，最後一段照實寫「可以收工（不是 git repo，未 push）」。

這條目前只有規則文字，還沒有在不是 git repo 的專案實機跑過（見[已知未驗](#unverified)）。

### 〈立即待辦〉與收工封存（6.16.0 起） {#s1}

6.16.0 起，`_tower-state.md` 的〈立即待辦〉只放兩樣東西：本 session 的紀錄（開工條目與底下的派工、收單、決策、提問），以及過去每個 session 一行摘要（時間、CT 版號、runtime、session id 前 8 碼、該 session 記的決策號範圍；最多 30 行，超過刪最舊的）。未完成的事一律寫在 frontmatter `todo` 與 § ⏳ 待處理事項，開工面板的「立即待辦」也改從 `todo` 取。

- **為什麼**：以前〈立即待辦〉逐筆累積派工、收單紀錄，是狀態檔最大的一段。BAT 能讀 4 MiB 之後沒有提示，狀態檔長到塔台一次讀不完（Claude Code 的 Read 一次最多 256 KB），塔台只好分段讀、用臨時腳本改檔，常常出錯（見[觀測與改進 › 塔台讀取預算](./observability#tower-read-budget)）。
- **S1 做什麼**：收尾時把本 session 的逐筆紀錄**原文照搬**到 `_ct-workorders/_archive/tower-state/<起日>_<迄日>-immediate-todo.md`（追加；同一個檔超過 200 KB 換新檔；以 session 為單位照時間排、舊的在前），原處折成一行摘要。在 C4 之後、C5 之前做，封存檔在 C6 一起 commit。
- **其他段落的上限**：近期完成摘要 20 列、進度快照 40 行、本 Session 決策日誌 30 行，超過時刪最舊的（工單、PLAN 檔、決策日誌有完整紀錄）。
- **為什麼不擋**：沒封存只讓狀態檔變大，新塔台照樣讀得到交接（交接在 `todo` 與 § ⏳ 待處理事項）。做不到時 S1 寫一行原因，不影響「可以 clear」「可以收工」。
- **舊的長狀態檔**：升級後不必先整理，第一次收工時一起封存；〈立即待辦〉還是舊寫法（待辦清單）的檔，開工面板照舊顯示它。
- **已經驗過的**：用合成的狀態檔（315,729 bytes；〈立即待辦〉36 個 session）照規則跑一次第一次收工封存：狀態檔變成 7,738 bytes，〈立即待辦〉剩 30 行一行摘要，逐筆紀錄分成 2 個封存檔（各 ≤ 200 KB，照時間排、每段逐位元組相同），其他三段刪到 20／40／30，`todo` 與待處理事項沒動。
- **還沒驗的**：沒有在真實塔台跑過；真實塔台第一次收工時，舊的長〈立即待辦〉怎麼折成一行摘要（例如同一個 session 跨日的紀錄）沒有實測。

## 判定與輸出 {#verdict}

- 擋住項全過：clear 出口最後一段是「可以 clear」，接[換新](#renew)的寫法；收工出口最後一段是「可以收工」。
- 任一擋住項沒過：**不會**出現「可以 clear」「可以收工」，也不寫「大致可以」；列出卡住的項目、原因與下一步。
- 有待決時，回覆結尾的待決重列行照常印在判定段之後（見[待辦分頁 › 回覆結尾重列](./bat-todo#reply-end)）。

clear 出口、全過、手動換新時大致長這樣（編號是示意）：

```
收尾檢查（*clear）
C0 ✅ 沒有前置條件
C1 ✅ 本 session 沒有開背景子代理
C2 ✅ 決策日誌最新 3 筆已記；U-61 已進 awaiting_user
C3 ✅ 回查 5 項、改 2 項（U-58 已定案，移除「等使用者」；T0042 已 DONE，起手式改寫）
C4 ✅ 你交代「Portal 下週再推」→ § ⏳ 待處理事項
S1 ✅ 封存 14 行到 _archive/tower-state/2026-12-30_2027-01-04-immediate-todo.md；〈立即待辦〉折成一行摘要
C5 ✅ _tower-state.md 已更新；check-frontmatter.py exit 0
C6 ✅ commit <hash>
W1 ⚠️ T0005 IN_PROGRESS：Worker 照常回報到這個分頁，新塔台收單
W2 ✅ 沒有未答的 Worker 提問；awaiting_user：U-61
W3 ⚠️ 本機領先 origin 3 個 commit
W4 ℹ️ context 已用 31%（生效視窗 400K）
W5 ✅ 熱區 94 張，未達提醒條件

可以 clear
/clear
/control-tower
⏸ 待你決定：U-61（—）——回覆「U-n：選項」
```

**塔台自己覺得該換新時**（context 很長、一個主題告一段落），只說「適合換新對話，說 *clear 我就收尾」，**不說**「可以 clear」：能不能換新只由清單判定，沒跑清單就說可以，正是上面的第 3 個失誤。

## 換新：手動兩行或 BAT 自動換新 {#renew}

清單全過、走 clear 出口時，「可以 clear」下面接的寫法依塔台的 runtime 而定：

| 塔台 | 「可以 clear」下面接 |
|---|---|
| Claude Code | 兩行：`/clear`、`/control-tower`；符合下一節的條件時改由 BAT 自動換新 |
| Codex | 一行：開新對話後輸入 `$control-tower`（只裝 CT plugin 時 `$ct:control-tower`） |
| Antigravity CLI（agy） | 一行：開新對話後輸入 `/control-tower` |

Codex、Antigravity CLI 在對話中換新的指令，CT 查得到的官方說明與 CLI `--help` 都沒有列出，所以不寫具體指令（不猜），只寫「開新對話後輸入」。換新之後新塔台照常開工：讀 `_tower-state.md`、宣告分頁；清單已經把需要的都寫進檔案，新塔台不需要舊對話。

### BAT 自動換新（BAT 0.8.2-pre.5 起） {#bat-auto}

**CT 判斷能不能換，BAT 負責怎麼換。** BAT `0.8.2-pre.5` 起提供「倒數後自動 `/clear` 並重啟塔台」，要在 BAT 設定裡打開（預設關）。

CT 只在下面全部成立時把換新交給 BAT，當作那則回覆的最後一個動作（`--new-conversation --now`；只跳過 BAT 的閒置等待，倒數照跑）：

- clear 出口、清單全過（收工出口一律不呼叫）；
- 塔台是 Claude Code；Codex、Antigravity CLI 塔台一律手動；
- 在 BAT 內、本 session 的開工宣告成功而且 `BAT 契約` 是 `v2`（見[待辦分頁 › 開工宣告](./bat-todo#declare)）；
- BAT 回報它支援自動換新（`bat_whoami` 有 `towerAutoNewConversation`）而且開關是開的。

其他情況（BAT 較舊、開關沒開、BAT 以外的終端）一律印手動兩行。結果 CT 只分三類，其他一律手動兩行、不重試、不改用其他方式：

| BAT 的結果 | 塔台說 |
|---|---|
| 已排程 | 「已排程換新：倒數後自動 `/clear` 並重啟塔台；倒數期間在塔台分頁打任何字，或按倒數橫幅的『取消』，都會取消換新」，不印手動兩行 |
| 已在排程中（含倒數中，以及 `/clear` 之後還在等新塔台宣告） | 「已在排程中」，不重送 |
| 其他（開關關閉、不符資格、分頁不在執行、舊 BAT、連線失敗等） | 手動兩行 |

BAT 那一端怎麼換：

- 等這一回合結束、倒數、送 `/clear`、等新 session 起來，再送 `/control-tower`（後面不附加文字）。
- **怎麼取消**：倒數期間在塔台分頁打任何字，或按倒數橫幅的「取消」，都會取消換新。`/clear` 送出之後就來不及了：那時再打字不會取消，只會讓 BAT 晚一點送 `/control-tower`。取消之後塔台照常在原對話繼續，下次要換新時再說一次 `*clear`。
- **送 `/clear` 前 BAT 會再看一次**：塔台在等你回答或審批、選單開著、輸入框有草稿、這一回合還沒結束、輸出還沒安靜 5 秒、沒有視窗可以送 Enter，任一成立就**取消**這次換新、不清對話。寧可不換也不要清掉你正在打的字；CT 不會收到通知，你之後再說一次 `*clear` 就好。
- **Worker 通知不會掉**：換新期間送給這個塔台分頁的 Worker 通知由 BAT 先保留，等新塔台開工宣告後才送出。萬一等不到新塔台宣告（120 秒）或失敗，BAT 繼續保留並提示，你可以按「立即送出」；BAT 不會自己送。

## 收工出口的 push {#push}

- 只有你**同一句**說了「push」才 push：在 C6 commit 之後 `git push` 到目前分支的上游。
- 不 force push、不改用其他分支、失敗不重試。push 失敗時照實回報錯誤訊息，本機的 commit 仍在，新塔台照樣讀得到；push 不是擋住項，最後一段寫「可以收工（push 失敗：`<原因>`；本機領先 origin N 個 commit）」。
- 沒說 push 就不 push，W3 照常提示。

## 塔台檔的 commit：`auto_commit`（6.9.0 起） {#auto-commit}

6.8.1 以前，`auto_commit` 只管「塔台直接處理的小變動」（例如修錯字）；塔台每次寫狀態檔、決策日誌、工單之後要不要 commit，規則沒有寫，只有收尾清單的 C6 明寫要 commit。實測三種塔台在 `auto_commit: on` 的專案做法不一致：只寫塔台檔時 Claude Code、Antigravity CLI 塔台會 commit；同一則回覆修了小錯字時只 commit 產品檔，塔台檔留到收工；Codex 塔台兩種都沒 commit。

6.9.0 把它寫清楚：**塔台自己寫的檔也歸 `auto_commit` 管**。設定鍵與預設值（`ask`）都沒變，沒改設定的專案平日行為不變；`bat_contract`、狀態檔與工單的格式、命令也都沒變。

### 哪些是塔台檔 {#tower-files}

`_ct-workorders/` 下由塔台寫的檔：

- 塔台的狀態檔：`_tower-state.md`、`_decision-log.md`、`_learnings.md`、`_tower-config.yaml`、`_bug-tracker.md`、`_backlog.md`、`_cross-references.md`
- `_insights/` 下的快照（例如收單快照）
- 塔台建立或改寫的工單、BUG、PLAN、EXP（含收單改狀態、補記 `session_ids`、執行中補充）
- 塔台寫的跨專案交接與回覆檔（`_handover-*.md`、`_reply-*.md`）

產品檔與 Worker 寫的內容（回報區、產品變更）都不算：產品檔照小變動的規則，Worker 的變更由 Worker 自己 commit。

### 三個值怎麼做 {#auto-commit-values}

| `auto_commit` | 塔台檔 | 產品小變動（與 6.8.1 相同） |
|---|---|---|
| `on` | 每次回覆結束前，把這次寫過的塔台檔 commit 成一個 commit | 改完靜默 commit；同一則回覆也寫了塔台檔時分成兩個 commit（產品檔先、塔台檔後） |
| `ask`（預設） | 平日不逐次 commit；`*clear`／收工時在 C6 commit（不另外再問） | 改完詢問 |
| `off` | 平日不 commit；收工時 C6 列出待 commit 的檔請你決定，C6 不通過 | 不 commit，只回報修改內容 |

收尾清單的 C6 照舊是擋住項：`on` 時平日已經 commit，C6 通常只剩收尾這次寫的檔；`ask` 時平日累積的塔台檔都在 C6 一起 commit；`off` 時 C6 列出待 commit 的檔、不通過。

不想讓塔台檔進 commit 歷史的專案，維持 `ask` 或改 `off`；想讓每一步都留下 commit 的，改 `on`（例 `*config auto_commit on --save project`，見[指令參考 › `*config`](/reference/commands#config)）。

### `on` 的細節 {#auto-commit-on}

- **什麼時候**：開工、派工、收單、回答待決、`*sync`、`*pause`／`*resume`、`*config --save project` 都一樣，在回覆結束前 commit；這次回覆沒寫塔台檔就不 commit（不做空 commit）。
- **只列這些路徑**：不用 `git add -A`、`git add .`、`git commit -a`，不夾帶別人的未提交變更（例如子模組指標、你正在改的檔、另一個塔台或 Worker 的檔）。commit 前先對寫過的檔跑寫入後自檢，解析失敗的檔不 commit。
- **訊息**照 `auto_commit_format`（預設 `"chore: {description} ({scope})"`），`{scope}` 寫 `control-tower`，例如 `chore: dispatch <工單 ID> (control-tower)`。
- **產品先、塔台檔後，不合併**：同一則回覆也修了產品的小地方時是兩個 commit，先 commit 產品檔，塔台檔最後（狀態檔或決策日誌可以記下產品 commit 的 hash）。
- **開原生選單的回覆**（6.10.1 起）：先 **commit** 這次回覆到目前為止寫過的塔台檔，再用一個 Edit 同時寫待決與 `menu_open`、自檢，下一個動作就開選單（見[待辦分頁 › `menu_open` 的寫入順序](./bat-todo#menu-open-two-step)）。帶 `menu_open` 的那一版不 commit，選單回來後的下一次寫入會清掉它並照常 commit。6.9.0～6.10.0 的順序是先寫待決、自檢、commit，再加 `menu_open`、開選單。
- **Worker 正在執行的工單**：塔台寫的執行中補充照常 commit，會一併帶入 Worker 在同一檔還沒提交的變更（例如寫到一半的回報區；這是現況，行為不變），Worker 之後照常 commit。塔台在工單裡寫的 `塔台答覆 Q-n` 行三個值都不另 commit（Worker commit 那一檔時帶入），是唯一不 commit 的塔台寫入。
- `*clear` 交給 BAT 換新對話之前，塔台檔都已 commit。
- 方法論回寫與重派前的方法論準備各有自己的單檔 commit，不看 `auto_commit`。

### 不是 git repo、commit 失敗 {#auto-commit-fail}

三個值都適用。

**專案不是 git repo**：略過 commit，不報錯、不另外提醒；回覆裡順帶一句「不是 git repo，略過 commit」可以接受。收工時照 [C6 的非 git 例外](#non-git)。

**commit 失敗**（例如 Codex 沙箱擋下寫入 `.git`、hook 失敗、`index.lock` 被占用）：不重試，也不繞過（不加 `--no-verify`、不改沙箱或權限設定、不叫別的程式代跑）。回覆裡用一行照實說，並列出路徑；產品檔與塔台檔都沒 commit 時**各寫一行**，產品檔那行在前，不合成一句：

```
產品檔未 commit：<原因>（README.md）
塔台檔未 commit：<原因>（_ct-workorders/_tower-state.md、_ct-workorders/_decision-log.md）
```

其他流程照常，收單、派工、回答都不因此停；沒 commit 的檔留在工作區，下一次 commit 或收工 C6 一起處理。收工 C6 的 commit 失敗也用同一行格式。

### Codex 塔台 {#auto-commit-codex}

`on` 時塔台檔與產品小變動**都要 commit**（6.8.1 實測 Codex 塔台兩種都沒 commit）。Codex 的預設沙箱會擋下寫入 `.git`，這時照上一節回報一行、不重試；沙箱可以寫 `.git` 時，實測照規則分兩個 commit（見[已經驗過的](#auto-commit-verified)）。

### 從 6.8.1 升級會有什麼不同 {#auto-commit-upgrade}

- **`auto_commit: on` 的專案**：commit 會變多。每則寫了塔台檔的回覆多一個 `chore: … (control-tower)` 的 commit，`git log` 會看到開工、派工、收單、回答待決各自的 commit；同一則回覆也改了產品小變動時是兩個 commit。
- **預設 `ask` 與 `off` 的專案**：平日不變，塔台檔照舊在 `*clear`／收工時處理。
- 只換 skill 檔，不需要改設定；新規則從換版後新開的 session 起生效，已經開著的塔台照舊（見[安裝 › 從 6.8.1 升級到 6.9.0](/install#upgrade-690)）。

### 已經驗過的 {#auto-commit-verified}

與 CT `CHANGELOG.md` `[6.9.0]` 的〈實機驗證〉同義：以預覽版 6.9.0-pre.1 的塔台在暫存測試專案自動跑（非互動模式：`claude -p`、`codex exec`、`agy -p`；共 16 次），每個專案都預先放了別人的未提交變更（改過的追蹤檔、未追蹤檔）。

- **Claude Code、Antigravity CLI 塔台**：四種情境都通過。
  - `on`、只寫塔台檔（開工＋回答一題）：回覆結束前 1 個 commit，只含這次寫過的塔台檔，訊息 `… (control-tower)`。
  - `on`、同一則回覆修 README 錯字又寫塔台檔：兩個 commit，README 先、塔台檔後。
  - `ask`：平日不 commit，README 的修改先問要不要 commit；收工時 1 個 commit，只含塔台檔。
  - `off`：0 個 commit；收工清單列出待 commit 的檔，判定還不能收工。
  - 不是 git repo：沒有嘗試 commit，也沒有建 repo；Claude Code 的回覆多一句「略過 commit」（6.9.0 寫明可以接受）。
- **Codex 塔台、預設沙箱擋 `.git`**：3 次都只試 1 次 commit，失敗後不重試、沒加 `--no-verify`、沒改沙箱，其他流程照常；`ask` 時只在收工嘗試 commit，收工清單判不通過。
- **Codex 塔台、沙箱可寫 `.git`**：同一則回覆修 README 又寫塔台檔，照規則分兩個 commit，產品先、塔台檔後，各自只列自己的路徑。
- **Codex 塔台、不是 git repo**：沒有任何 git 寫入；回覆多一句「略過 commit」（6.9.0 寫明可以接受）。
- **不夾帶**：有 commit 的每一次都沒有帶入別人的未提交變更，兩個檔的內容前後相同；收尾的 `_tower-state.md` 都通過 `check-frontmatter.py`。

正式版另依這次驗收補了三處措辭（行為不變）：commit 失敗時產品檔與塔台檔各寫一行、不是 git repo 時順帶一句「略過 commit」可以接受、`control-tower/SKILL.md` 的摘要補上「產品先、塔台檔後、不合併」。

6.10.1 發佈前，Claude Code 塔台（`auto_commit: on`）實機觀察了 6.9.0 留下的三項（與 CT `CHANGELOG.md` `[6.10.1]` 的〈實機驗證〉同義）：

- **開原生選單的回覆**：4 則開選單的回覆，塔台檔的 commit 都在加 `menu_open` 之前，commit 進去的狀態檔都沒有 `menu_open`（當時的兩步寫法）。6.10.1 把 commit 再往前移到寫待決之前，「帶 `menu_open` 的那一版不 commit」不變。
- **收單那則回覆**：一個 commit 一起含狀態檔、決策日誌與收單快照。
- **執行中補充**：塔台把補充寫進 Worker 正在執行的工單後當則 commit，兩次都沒有夾帶 Worker 的 commit。

### 已知未驗 {#auto-commit-unverified}

與 CT `CHANGELOG.md` `[6.9.0]` 的 Known unverified 第 4～8 項同義（第 1～3 項是題號前綴與 agy 沙箱的事，見[待辦分頁 › 題號前綴 › 已知未驗](./bat-todo#prefix-unverified)）：

4. 開原生選單的回覆，塔台檔的 commit 排在加 `menu_open` 之前：自動驗收用的非互動模式沒有原生選單，還沒有實機跑過。**6.10.1 已驗證**（見[已經驗過的](#auto-commit-verified)）。
5. 收單那則回覆的 commit（工單改狀態、補記 session id、收單快照一起 commit）：需要真的 Worker，還沒有實機跑過。**6.10.1 已驗證**（見[已經驗過的](#auto-commit-verified)）。
6. 寫進 Worker 正在執行的工單的補充（執行中補充）的 commit：需要真的 Worker，還沒有實機跑過。**6.10.1 已驗證**（見[已經驗過的](#auto-commit-verified)）。
7. Codex 塔台：`on` 時沙箱可寫 `.git`、回覆只寫塔台檔的情境沒有單獨跑（同時改產品檔的情境已通過）；`off` 沒有跑。
8. Codex 塔台在預設沙箱下曾打算把產品檔與塔台檔放進同一個 commit（1 個樣本；沙箱擋下，所以沒有生效）；commit 失敗的那一行，3 次中 1 次照格式寫。6.9.0 已在 `SKILL.md` 摘要補上順序與「不合併」，並寫明兩種檔都失敗時各寫一行；補過之後沒有再實機跑。

第 7、8 項 6.10.1 沒有改，仍照 `[6.9.0]`。

6.8.1 列的「`auto_commit` 的適用範圍待釐清」（Antigravity CLI、Codex 塔台在 `auto_commit: on` 的專案沒有 commit）：6.9.0 已釐清，就是本節。

## 專案自己的檢查 {#local-rules}

有些專案已經在本地規則寫了自己的「清前檢查」。6.6.0 起可以改寫成 `_ct-workorders/_local-rules.md` 的「收尾檢查」條目，只寫專案特有的項目，內建的 C0～C6 不必重抄：

```markdown
## LR-0xx：收尾檢查

- 檢查（擋住）：<要確認的事>；怎麼查：<檔案、指令或欄位>
- 檢查（只提示）：<要提醒的事>；怎麼查：<…>
- 待決清單：`<相對於 repo 根目錄的路徑>`
```

- 擋住的額外項目排在 C4 之後、S1（6.16.0 起）與 C5 之前（`L1`、`L2`…），它們補的檔案一起在 C5／C6 寫入與 commit；只提示的排在 W5 之後（6.14.0 以前是 W4 之後）。
- `待決清單` 在 C2 一起查；路徑不存在只提示一行，不擋。
- 本地規則**只能加項目，不能取消或放寬 C0～C6**，也不能把擋住項改成只提示。
- **專案自己的收工流程是外層**（6.7.0 起）：本地規則裡寫了含「收工」字樣的流程（例如收工時要另外更新某份清單、跑某個腳本），塔台照那份流程做，CT 的收尾清單放在它的**最後一步**執行，判定與出口仍照本頁。本地規則仍不能取消或放寬 C0～C6。

## context 門檻提醒（選用） {#threshold}

塔台讀得到自己的 context 用量、而且已用超過門檻時，在告一段落的時候說一行：

```
context 已用 31%（生效視窗 400K；來源 status line），超過門檻 25%（CT 設定）：適合換新對話，說 *clear 我就收尾
```

| 項目 | 怎麼運作 |
|---|---|
| 何時查 | 收單確認之後、`*sync` 結束時、你問 context 用量或「該不該換新」時；不在每則回覆查 |
| 條件 | 讀得到用量、已用 ≥ 門檻，而且手上告一段落（沒有還在跑的背景子代理或 Workflow、沒有開著的選單、不是處理到一半的收單或派工） |
| 頻率 | 同一個 session 第一次超過提醒一次，之後每再多 20 個百分點最多再一次（門檻 25 → 25、45、65、85） |
| 只建議 | 不跑收尾清單、不說「可以 clear」、不呼叫 BAT 換新；換新仍由你說 `*clear` 開始 |
| 門檻 | `clear_threshold_pct`（`0` 或 5～95，預設 25；`0` 關閉）。BAT 回報了自己的門檻設定時以 BAT 為準，不論自動換新的開關；`clear_threshold_pct: 0` 仍是關閉，優先於 BAT |
| 讀不到 | 沒有檔、檔案超過 30 分鐘沒更新、不是自己的 session、格式不對：什麼都不說、不報錯 |
| runtime | 只有 Claude Code 塔台；Codex、Antigravity CLI 塔台沒有用量來源（W4 寫「沒有用量來源」） |

不想要提醒：`*config clear_threshold_pct 0 --save global`（或 `--save project`，見[指令參考 › `*config`](/reference/commands#config)）。

**為什麼只建議、不換新**：能不能換新只由收尾清單判定；清單的 C0 只有你在場時才確認得了，塔台不知道你是不是正打算等某張單回來。所以提醒只挑告一段落的時候說，不打斷手上的事，也不會自己換新。

**為什麼門檻以 BAT 為準**：BAT 的自動換新有自己的門檻設定（同一個百分比、同一個基準）。CT 與 BAT 各存一個門檻，改了一邊、另一邊沒改，就會出現「BAT 說還早、塔台說該換了」。所以 BAT 回報了門檻就用 BAT 的，沒有才用 CT 的；CT 的預設 25 和 BAT 的預設相同，BAT 升級前後沒改過設定的人看到的門檻不會跳動。

### 讓 status line 寫用量檔 {#statusline}

塔台自己拿不到 context 用量：Claude Code 只把這份資料交給 status line。所以要由 status line 順手寫成一個小檔案，格式叫 `ctx-bridge/1`：作業系統暫存目錄（Windows `%TEMP%`；其他系統 `$TMPDIR`，沒有就 `/tmp`）下的 `claude-ctx-<session_id>.json`。塔台知道自己的 session id，只讀自己那一份。

最小範例（Node.js，十行）。在 Claude Code 設定裡把 status line 指向這支程式；已經有自己的 status line，就只取中間寫檔那幾行：

```js
#!/usr/bin/env node
// 最小範例：讀 Claude Code 給 status line 的 JSON，寫 ctx-bridge/1 檔，再印一行狀態
const fs = require('fs'), os = require('os'), path = require('path');
const d = JSON.parse(fs.readFileSync(0, 'utf8')), cw = d.context_window || {};
const used = cw.used_percentage ?? (cw.remaining_percentage != null ? 100 - cw.remaining_percentage : null);
if (d.session_id && used != null) try {
  fs.writeFileSync(path.join(os.tmpdir(), `claude-ctx-${d.session_id}.json`), JSON.stringify({ schema: 'ctx-bridge/1',
    session_id: d.session_id, timestamp: Math.floor(Date.now() / 1000), used_percentage: used }));
} catch {}
console.log(`ctx ${used ?? '?'}%`);
```

- 寫 `used_percentage`（或 `remaining_percentage`），不要寫自己另外扣緩衝算出來的百分比：塔台只認這兩個欄位。
- 想在提醒裡看到生效視窗大小，可以另寫 `effective_window`（token 數）；不寫就顯示「未知」。它只用來顯示，不參與判斷。
- 確認有沒有寫成：問塔台「context 用了多少」，讀得到會回數字，讀不到會說沒有用量來源。
- CT 不提供、也不安裝 status line；任何 status line 都可以寫這個格式。沒有這個檔就沒有提醒，其他一切照舊。

**為什麼看這個百分比**：Claude Code 給 status line 的 `used_percentage` 是以**生效中的自動壓縮視窗**為 100% 計算的，到 100% 就會被自動壓縮，正好是門檻要比的「離被壓縮還有多遠」。很多 status line 在百分比旁邊的括號寫的視窗大小（例 `31% (1M)`）是模型上限，不是生效視窗：同樣 120K tokens，以 1M 算是 12%，以 400K 算是 30%。所以塔台只看這個百分比，不拿 token 數自己換算。

## 三種 runtime {#runtimes}

| | Claude Code | Codex | Antigravity CLI |
|---|---|---|---|
| 收尾清單與兩種出口 | 有 | 有 | 有 |
| C1 子代理、Workflow | 依本 session 紀錄 | 有子代理時依紀錄，沒有寫「不適用」 | 同左；不用 Workflow |
| 換新 | BAT 自動換新（條件成立時）或手動兩行 | 手動一行 | 手動一行 |
| W4 與 context 門檻提醒 | 讀 `ctx-bridge/1` 檔 | 不適用（W4 寫「沒有用量來源」） | 不適用（同左） |

## 需要的 BAT 版本 {#versions}

| CT | BAT | 換新 | 門檻提醒的門檻 |
|---|---|---|---|
| 6.6.0 起 | `0.8.2-pre.5` 以上、設定開啟自動換新 | `*clear` 全過後由 BAT 倒數換新 | BAT 的值（不論開關）；`clear_threshold_pct: 0` 仍關閉 |
| 6.6.0 起 | `0.8.2-pre.5` 以上、自動換新沒開 | `*clear` 全過後印手動兩行 | BAT 的值（同上） |
| 6.6.0 起 | 較舊的 BAT、BAT 以外的終端 | `*clear` 全過後印手動兩行 | `clear_threshold_pct`（預設 25） |
| 6.5.x 以前 | 任何版本 | 沒有 `*clear`；不會呼叫 BAT 的自動換新 | 沒有門檻提醒 |

收尾清單與門檻提醒不需要 BAT；不升級 BAT 也能用 6.6.0 以後的版本，只是換新時自己打那兩行。6.7.0、6.9.0 都沒有新的 BAT 需求。其他功能的 BAT 需求不變（契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`），見[相容版本對照](/versions/compatibility)。升級步驟見[安裝 › 從 6.5.2 升級到 6.6.0](/install#upgrade-660)、[從 6.6.0 升級到 6.7.0](/install#upgrade-670)、[從 6.8.1 升級到 6.9.0](/install#upgrade-690)。

## 常見誤解 {#misconceptions}

- **「W1 提示有進行中的工單，所以不能 clear」**：不對。W1 只提示；要等某張單，請在 `*clear` 那句話裡說。
- **「說收工就會換新對話」**：不會。收工出口只做清單與 commit（說 push 才 push），不印 `/clear`、不呼叫 BAT。
- **「用 BAT 就一定會自動換新」**：不一定。要 BAT `0.8.2-pre.5` 以上、在 BAT 設定打開，而且只有 Claude Code 塔台；BAT 換新前發現你正在打字或選單開著，也會取消這一次。
- **「塔台說『適合換新對話』就等於可以 clear」**：不等於。那句話只是建議，要說 `*clear` 跑完清單才算數；門檻提醒那一行也一樣。
- **「status line 顯示 31% (1M)，所以還剩很多」**：括號的 1M 是模型上限；31% 已經是以生效視窗算的。
- **「專案不是 git repo，C6 就可以跳過」**：不行。6.7.0 起改成列出寫過的塔台檔與驗證證據，仍是擋住項；列不出來就不能說「可以 clear」「可以收工」。
- **「`auto_commit: on` 就不必跑 C6」**：不對。C6 仍是擋住項；`on` 只是平日每則回覆結束前就 commit，C6 通常只剩收尾這次寫的檔。
- **「產品檔和塔台檔放進同一個 commit 比較省事」**：不行。同一則回覆兩種都有時分成兩個 commit，產品先、塔台檔後（6.9.0 起，見[塔台檔的 commit](#auto-commit-on)）。
- **「沒有提醒就代表還早」**：不一定。沒有 status line 寫用量檔、檔案過時，或是 Codex、agy 塔台時，塔台讀不到用量，什麼都不會說；問它「context 用了多少」就知道讀不讀得到。

## 已經驗過的 {#verified}

6.6.0 列為未驗證的兩項，已在塔台實機跑過（CT `CHANGELOG.md` `[6.7.0]` 〈實機驗證〉）：

- **`*clear` 之後由 BAT 自動換新對話**：排程 → `/clear` → `/control-tower` → 新塔台宣告後完成。
- **context 門檻提醒**：用量超過 BAT 的門檻值時出現。

BAT `0.8.2-pre.5` 另以自動化測試把 BAT 那一端跑過（模擬 API、內嵌 Claude Code，連跑兩次全過）：倒數期間在塔台分頁打字或按倒數橫幅的「取消」會取消換新（`/clear` 送出之後打字不會取消，只會讓 BAT 晚一點送 `/control-tower`）；換新流程完成後新塔台照常開工；換新期間 Worker 通知保留到新塔台宣告才送，等不到宣告時可以按「立即送出」；從 Worker 分頁呼叫換新會被拒；BAT 門檻值改了之後讀得到新值。

## 已知未驗 {#unverified}

與 CT `CHANGELOG.md` 的 Known unverified 同義（`[6.6.0]` 的第 3、4 項，加上 `[6.7.0]` 的第 8 項）：

1. Codex、Antigravity CLI 在對話中換新的指令：CT 查得到的官方說明與 CLI `--help` 都沒有列出，所以只寫「開新對話後輸入」啟動指令。
2. 你的 status line 有沒有寫 `ctx-bridge/1` 檔：CT 無從確認；沒寫就沒有提醒（W4 寫「沒有用量來源」）。
3. 收尾清單 C6 的非 git 例外：只有規則文字，沒有在不是 git repo 的專案實機跑過。

6.6.0 列的另外兩項（收尾清單與門檻提醒沒在塔台跑過、CT 端的自動換新與讀 BAT 門檻）已實機跑過，移到[已經驗過的](#verified)。

## 延伸閱讀 {#further-reading}

- `control-tower/references/session-wrapup.md`（收尾清單、兩種出口、手動兩行、專案擴充、runtime 差異、§ context 門檻提醒、§ context 用量來源（`ctx-bridge/1`）的唯一權威）；讀用量的腳本 `control-tower/scripts/context-usage.py`
- `control-tower/references/auto-session.md` § 塔台換新對話（`--new-conversation`）（BAT 自動換新與 BAT 門檻值的唯一權威）
- `control-tower/references/tower-config.md` § 可用選項（`clear_threshold_pct`）；`control-tower/references/context-hygiene.md` § 塔台 session 換新；`control-tower/references/memory-protocol.md` § 塔台行為〈Session 結束前〉
- `control-tower/references/session-wrapup.md` § C6：專案不是 git repo、§ 專案擴充（6.7.0 的非 git 例外與收工流程外層）
- `control-tower-guide/references/preview-tower-wrapup-clear.md`（6.6.0 正式版起的教材，6.7.0 加〈不是 git repo 的專案〉；檔名保留預覽時的 `preview-` 字首）
- CT `CHANGELOG.md` `[6.6.0]`（預覽時的逐項改動在 `[6.6.0-pre.1]`、`[6.6.0-pre.2]`）、`[6.7.0]`；CT 安裝與使用指南 § 2.77（含〈context 門檻提醒（選用）〉與 v6.7.0 註）、§ 2.78、§ 13、§ 14
- `control-tower/references/tower-config.md` § `auto_commit` 與塔台檔（6.9.0 起，塔台 commit 行為的唯一權威）；`control-tower-guide/references/preview-auto-commit-tower-files.md`（6.9.0 的教材，檔名保留預覽時的 `preview-` 字首）；CT `CHANGELOG.md` `[6.9.0]`；CT 安裝與使用指南 § 2.81
- [指令參考 › `*clear`](/reference/commands#clear)、[`*config`](/reference/commands#config)

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
