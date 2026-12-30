# 塔台收尾清單 `*clear`（v6.6.0+）

> 本檔是塔台收尾清單（`*clear`，以及「收工」「收尾」「準備 clear」）的**唯一權威定義**：觸發、各檢查項、判定、輸出、兩種出口的差異、
> 專案擴充點、runtime 差異。其他檔只放一句摘要並引用這裡：`SKILL.md` § Built-In Commands、[memory-protocol.md](memory-protocol.md)
> § 塔台行為／§ 自動更新時機／§ 機器可讀摘要 › 維護時機、[context-hygiene.md](context-hygiene.md) § 塔台 session 換新、
> [tower-config.md](tower-config.md) 的命令清單。
> BAT 自動換新（`bat-terminal.mjs --new-conversation`）的條件、指令、偵測鍵與 exit code 只寫在 [auto-session.md](auto-session.md)
> § 塔台換新對話（`--new-conversation`），本檔只引用。
> 本檔也是 **context 門檻提醒**（§ context 門檻提醒）與用量來源檔格式 **`ctx-bridge/1`**（§ context 用量來源（`ctx-bridge/1`））
> 的唯一權威。設定鍵 `clear_threshold_pct` 的有效值與預設只寫在 [tower-config.md](tower-config.md) § 可用選項；BAT 門檻值的讀法只寫在
> [auto-session.md](auto-session.md) § 塔台換新對話（`--new-conversation`）；本檔只引用。

## 為什麼要有清單

塔台 session 用久了要換新對話（Claude Code `/clear`）。換新之後，新塔台只看得到檔案；只存在對話裡的東西會不見：剛做的決定、
使用者口頭交代的偏好、背景子代理還沒回來的結果。交接文字（起手式、`todo`、§ ⏳ 待處理事項）又是從正本衍生的，照抄上一份就會過時。

所以「可以 clear」「可以收工」不是隨口的建議：只有本檔的清單逐項有證據、擋住項全部通過時才能說。

## 觸發與兩種出口

| 使用者說 | 出口 | 全過之後 |
|---|---|---|
| `*clear`、「準備 clear」「要 clear 了」「換新對話」等同義說法 | **clear 出口** | 回覆最後一段是「可以 clear」，接下方 § 換新 |
| 「收工」「收尾」等同義說法 | **收工出口** | 回覆最後一段是「可以收工」；**不印** `/clear` 那兩行、不呼叫 BAT。同一句有「push」（例「收工 push」）才在 C6 commit 之後 `git push`，見下方 § 收工出口的 push |

- 兩個出口跑的是**同一份清單**，差別只在全過之後做什麼。
- 同一句同時有兩種說法（例「收工，準備 clear」）→ 當成 clear 出口；同一句有「push」時照收工出口的規則 push，再走 clear 出口。
- 塔台自己覺得適合換新時（context 太長、主題告一段落）只說「適合換新對話，說 *clear 我就收尾」，**不跑清單、不說「可以 clear」**
  （[context-hygiene.md](context-hygiene.md) § 塔台 session 換新）。🔴 沒跑本清單時，塔台**不得**說「可以 clear」或「可以收工」。

## 檢查項

依下表順序檢查。每一項在回覆裡寫一行「✅／❌＋證據」（只提示的項目沒事寫 ✅、有事寫 ⚠️；W4、W5 的寫法見該列）。證據是可以查的東西：檔名、`U-n`／`A-n`、`D###`、
commit hash、工單編號與狀態、子代理名稱，不寫「應該沒問題」這類說法（v6.8.0+ 設了 `project-prefix` 時 `U-n`／`A-n` 寫長形 `XX-U-61`，`D###` 照舊，
[memory-protocol.md](memory-protocol.md) § 契約 v2 欄位〈專案前綴〉；下方範例是沒設前綴的寫法）。**擋住** ＝ 這一項沒過就不能說「可以 clear」或「可以收工」。

| # | 檢查 | 擋住？ | 怎麼查 |
|---|---|---|---|
| C0 | 使用者前置條件：使用者的話裡有「等 T#### 回報」「…完再」「收件後」這類條件 | 擋住（**而且不往下跑**） | 見下方 § C0 |
| C1 | 本 session 開的背景子代理、Workflow 都已回報，結論已寫進工單或 `_tower-state.md` | 擋住 | 依本 session 自己的紀錄（開了哪些、哪些回報了、結論寫到哪個檔）；runtime 沒有子代理與 Workflow 時寫「不適用」 |
| C2 | 本 session 的決策都已寫進 `_decision-log.md`；要使用者決定或執行的事都已進 `awaiting_user`／`user_actions`（以及本地規則指定的待決清單，見 § 專案擴充） | 擋住 | 對照本 session 的對話與決策日誌最新幾筆；缺的先補（照 [decision-log-system.md](decision-log-system.md) 與 [memory-protocol.md](memory-protocol.md) § 契約 v2 欄位） |
| C3 | **交接回查正本**：§ 🌅 起手式（含本 session 的條目）、frontmatter `todo`、§ ⏳ 待處理事項 裡寫「等使用者」、或引用 `U-n`／`A-n`／工單狀態的句子，逐項對照正本（`awaiting_user`、`user_actions`、`_decision-log.md`、工單 frontmatter `status`）；已結的改寫或移除。**不照抄上一份交接** | 擋住 | 回報寫「回查 N 項、改 M 項」，改了的列出編號與正本（例「U-12 已於 D1030 定案，移除『等使用者』」） |
| C4 | 討論到一半的方向、使用者口頭交代的偏好，寫進 `_tower-state.md`（§ ⏳ 待處理事項；v6.16.0+ 不寫進〈立即待辦〉，它收工時會被封存）。要寫成本地規則必須使用者同意；還沒同意先記在 `_tower-state.md` | 擋住 | 寫在哪一節、哪幾句；沒有就寫「本 session 沒有」 |
| S1 | 〈立即待辦〉收工封存（v6.16.0+）：本 session 的逐筆紀錄原文搬到 `_archive/tower-state/`、原處折成一行摘要，其他段刪到上限以內 | 不擋（做不到時一行說明，不影響判定） | 規則只在 [memory-protocol.md](memory-protocol.md) § 標準區段結構〈段落上限與收工封存〉。寫「S1 ✅ 封存 <N> 行到 `<封存檔>`；〈立即待辦〉折成一行摘要」；做不到寫「S1 ⚠️ 未封存：<原因>」。在 C4（與本地規則的 L 項）之後、C5 之前做，封存檔在 C6 一起 commit |
| C5 | `_tower-state.md` 已照 [memory-protocol.md](memory-protocol.md) § 塔台行為〈Session 結束前〉更新（本 session 條目、進度快照、frontmatter 摘要同步），並跑寫入後自檢 | 擋住 | `scripts/check-frontmatter.py` exit `0`（[memory-protocol.md](memory-protocol.md) § YAML frontmatter 字串寫法與寫入後自檢） |
| C6 | 塔台檔案已 commit（只 add 這次寫的塔台檔路徑，不 `git add -A`）。**專案資料夾不是 git repo** 時改判「本次寫過的塔台檔都列出來、有驗證證據」（v6.7.0+，見下方 § C6：專案不是 git repo） | 擋住 | commit hash。`auto_commit` 照設定：`on`、`ask` → commit（使用者說 `*clear`／收工 就是要求收尾，`ask` 不另外再問）；`off` → 改成列出待 commit 的檔案、請使用者決定，這時本項**不通過**。不是 git repo → 每個塔台檔的路徑＋大小或修改時間，加驗證證據；列不出來就**不通過**。v6.9.0+：塔台檔的範圍、平日的 commit（`on` 每則回覆結束前就 commit，這裡通常只剩收尾這次寫的檔；`ask`、`off` 平日不逐次 commit，都在這裡處理）與 commit 失敗的寫法只在 [tower-config.md](tower-config.md) § `auto_commit` 與塔台檔 |
| W1 | 進行中的工單（`IN_PROGRESS`、已派工未回報） | 只提示 | 列工單編號與狀態。CT 是檔案驅動：Worker 照常回報到同一個塔台分頁，新塔台照常收單，所以不擋；但使用者在 C0 說要等它時改由 C0 擋 |
| W2 | 還沒回答的 Worker 提問（BAT MCP 可用時呼叫 `bat_list_questions` **一次**；不可用就只看工單的 `### 待塔台決策`）、`awaiting_user` 裡未答的項目 | 只提示 | 列 `Q-n`／`U-n`。留在檔案與 BAT 裡，新塔台看得到 |
| W3 | 本機領先 origin 的 commit 數（`git rev-list --count @{u}..HEAD`；沒有上游就寫「沒有上游分支」） | 只提示 | 收工出口且使用者說 push 時才 push；其他情況只提示 |
| W4 | context 用量（v6.6.0+） | 只提示（不影響判定） | 照 § context 用量來源（`ctx-bridge/1`）讀一次：讀得到寫「W4 ℹ️ context 已用 N%（生效視窗 W）」；讀不到（含 Codex、Antigravity CLI 塔台）寫「W4 — 沒有用量來源」。與 `clear_threshold_pct` 無關，`0` 時也照寫 |
| W5 | 熱區數量提醒（v6.15.0+） | 只提示（不影響判定） | 重新數一次（不沿用開工的數字）；條件、數法與寫法只在 [archive-system.md](archive-system.md) § 熱區數量提醒。成立寫「W5 ⚠️ 📦 熱區已有 N 張工單，其中 M 張可歸檔；…」，不成立寫「W5 ✅ 熱區 N 張，未達提醒條件」，`archive_hint_threshold` 是 `0` 寫「W5 — 熱區數量提醒已關閉」。不自動 `*archive`、不寫待辦清單 |

- 順序的理由：C1～C4 會補檔案，S1（v6.16.0+）把本 session 的〈立即待辦〉紀錄封存，C5 把補好的狀態寫進 `_tower-state.md`，C6 把它們一起 commit。
  S1 是 C 系列中唯一不擋的項：沒封存只讓狀態檔變大，新塔台照樣讀得到交接（交接在 `todo` 與 § ⏳ 待處理事項）。
- **塔台能自己補的先補**：C2～C6 通常塔台當場就能補齊（寫決策日誌、改交接句子、更新狀態檔、commit）。補完後從 C1 起整份重跑一次再下判定；
  C0、C1 塔台補不了（要等條件或子代理），只能列出來等。
- 這是 Tower 的動作：只寫 Tower 私有狀態檔與工單（`SKILL.md` § Hard Boundaries），不改產品檔。

### C0

- 使用者的話裡有條件、而且**還沒滿足**：整則回覆只回一行「等 <條件> 滿足後再做收尾檢查」，**不跑**後面任何一項
  （待決重列行仍照 `SKILL.md` § Output Style 印）。同一句裡條件以外的交代（例「暫停派單」）照做。
- 把這個等待記在 `_tower-state.md` § ⏳ 待處理事項 一句（例「等 T0622 回報、收單後做收尾檢查（使用者 18:40 交代）」），
  避免 context 被壓縮後忘記。
- 條件滿足時（例：那張工單已回報**而且已收單**；只收到 `完成` 通知還沒收單不算），在處理完那個事件的同一則回覆接著跑清單，
  出口照使用者當初的說法；使用者不必再說一次。
- 🔴 W1 看到的進行中工單不是 C0：使用者沒說要等，就只提示、不擋。

### C6：專案不是 git repo（v6.7.0+）

- 判斷：在專案根目錄跑 `git rev-parse --is-inside-work-tree`，失敗（不是 git repo）才走本節；是 git repo 時照上表 commit，不因本節改變。
- 改判：C6 寫成「列出本次寫過的塔台檔＋驗證證據」。每個檔一項，寫路徑與大小或修改時間（例 `_ct-workorders/_tower-state.md 18,204 B 2026-12-08 13:40`）；
  驗證證據寫可以查的結果（例 C5 的 `check-frontmatter.py` exit `0`、檔案讀回的行數）。
- 🔴 這**不是放寬**：C6 仍是擋住項。本次寫過的塔台檔列不全、或拿不出驗證證據 → 不通過，照 § 判定與輸出 列出卡住的原因。
- 不是 git repo 時沒有可以 push 的東西：W3 寫「不是 git repo」；收工出口的 push 不做，最後一段照實寫「可以收工（不是 git repo，未 push）」。

## 判定與輸出

- 全部擋住項（C0～C6，加上本地規則的擋住項）都通過：
  - clear 出口 → 回覆最後一段是「可以 clear」，接下方 § 換新。
  - 收工出口 → 回覆最後一段是「可以收工」（有 push 時加上 push 結果，見下方）。
- 任一擋住項沒過：**不得**出現「可以 clear」「可以收工」字樣（也不寫「大致可以」之類的說法）。列出卡住的項目、原因與下一步；
  塔台能自己補的先補再重跑（上方），補不了的（C0、C1、`auto_commit: off` 的 C6）寫清楚在等什麼。
- 待決重列行（`SKILL.md` § Output Style）照常印：它仍是整則回覆的最後一行，接在判定段之後；判定段之前的內容不變。

範例（clear 出口、全過、手動兩行）：

```
收尾檢查（*clear）
C0 ✅ 沒有前置條件
C1 ✅ 本 session 沒有開背景子代理
C2 ✅ D1042～D1044 已記；U-61 已進 awaiting_user
C3 ✅ 回查 5 項、改 2 項（U-58 已於 D1043 定案，移除「等使用者」；T0619 已 DONE，起手式改寫）
C4 ✅ 使用者交代「Portal 下週再推」→ § ⏳ 待處理事項
S1 ✅ 封存 14 行到 _archive/tower-state/2026-12-30_2027-01-04-immediate-todo.md；〈立即待辦〉折成一行摘要
C5 ✅ _tower-state.md 已更新；check-frontmatter.py exit 0
C6 ✅ commit 1a2b3c4
W1 ⚠️ T0622 IN_PROGRESS：Worker 照常回報到這個分頁，新塔台收單
W2 ✅ 沒有未答的 Worker 提問；awaiting_user：U-61
W3 ⚠️ 本機領先 origin 3 個 commit
W4 ℹ️ context 已用 31%（生效視窗 400K）
W5 ✅ 熱區 123 張，未達提醒條件

可以 clear
/clear
/control-tower
⏸ 待你決定：U-61（—）——回覆「U-n：選項」
```

## 換新（clear 出口，清單全過才做）

1. **BAT 自動換新**：條件全部成立時才用——Claude Code 塔台；在 BAT 內，本 session 的 `--set-role` 已成功、`BAT 契約` 是 `v2`；
   BAT 回報它支援自動換新而且開關是開的。條件、偵測方式、指令與每個 exit code 的回覆只寫在 [auto-session.md](auto-session.md)
   § 塔台換新對話（`--new-conversation`）。呼叫是**這則回覆的最後一個動作**；結果是「退路」時改印下面的手動兩行。不重試、不改用其他方式。
2. **手動兩行**（其他所有情況，含 BAT 以外的終端、舊 BAT、開關關閉、呼叫結果是退路）：「可以 clear」下面接換新與重啟塔台的寫法：

   | 塔台的 runtime | 「可以 clear」下面接 |
   |---|---|
   | Claude Code | 兩行：`/clear`、`/control-tower` |
   | Codex | 一行：開新對話後輸入 `$control-tower`（只裝 CT plugin 時 `$ct:control-tower`，寫法依 [auto-session.md](auto-session.md) § 依安裝方式的 skill 呼叫字串） |
   | Antigravity CLI | 一行：開新對話後輸入 `/control-tower` |

   - Codex、Antigravity CLI 在對話中換新的指令，CT 查得到的官方說明與 CLI `--help` 都沒有列出，所以不寫具體指令（不猜），只寫「開新對話後輸入」。
     確認後再補（下一版）。
3. 換新之後新塔台照 `SKILL.md` § Startup Protocol 開工（讀 `_tower-state.md`、宣告分頁）；清單已經把需要的都寫進檔案，新塔台不需要舊對話。

### 收工出口的 push

- 只有使用者**同一句**有「push」才 push；在 C6 commit 之後執行 `git push`（推到目前分支的上游），push 照專案既有的授權。
- 🔴 不 force push、不改用其他分支、失敗不重試。push 失敗照實回報（錯誤訊息原文），本機的 commit 仍在，新塔台照樣讀得到：
  判定不受影響（push 不是擋住項），最後一段寫「可以收工（push 失敗：<原因>；本機領先 origin N 個 commit）」。
- push 成功：最後一段寫「可以收工（已 push <commit 範圍或 hash>）」。
- 使用者沒說 push：不 push，W3 照常提示。

## 專案擴充（`_local-rules.md`）

專案可以在 `_ct-workorders/_local-rules.md` 加一條「收尾檢查」規則，只能**加**項目，**不能取消或放寬 C0～C6**（也不能把擋住項改成只提示）。
規則標題含「收尾檢查」四個字，內容是兩種條目：

```markdown
## LR-0xx：收尾檢查

- 檢查（擋住）：<要確認的事>；怎麼查：<檔案、指令或欄位>
- 檢查（只提示）：<要提醒的事>；怎麼查：<…>
- 待決清單：`<相對於 repo 根目錄的路徑>`
```

- 擋住的額外項目排在 C4 之後、S1（v6.16.0+）與 C5 之前，依規則裡的順序編號 `L1`、`L2`…；它們補的檔案一起在 C5／C6 寫入與 commit。只提示的排在 W5 之後，同樣編號。
- `待決清單` 的路徑在 C2 一起查（裡面要使用者決定的事，也要在 `awaiting_user` 或那份清單裡）；路徑不存在 → C2 寫一行提示，不因此擋住。
- 本地規則沒有寫「收尾檢查」條目 → 只跑 C0～C6、S1、W1～W5。
- 專案自訂的收工流程（本地規則裡含「收工」字樣的流程，v6.7.0+）是**外層**：照那份流程做，本清單放在它的最後一步執行，判定與出口仍照本檔。
  本地規則仍不得取消或放寬 C0～C6。

## runtime 差異

| | Claude Code | Codex | Antigravity CLI |
|---|---|---|---|
| C1 子代理、Workflow | 依本 session 紀錄 | 有子代理時依本 session 紀錄，沒有就「不適用」 | 有 `invoke_subagent` 時依本 session 紀錄，沒有就「不適用」；不用 Workflow |
| W2 `bat_list_questions` | BAT MCP 可用時一次 | 同左 | 只有裝了 BAT 的 agy plugin 才有 BAT MCP；沒有就只看工單 |
| 換新 | BAT 自動換新（條件成立時）或手動兩行 | 手動一行 | 手動一行 |
| W4、context 門檻提醒（v6.6.0+） | 讀 `ctx-bridge/1` 檔（下方兩節） | 不適用：W4 寫「沒有用量來源」，不提醒 | 不適用：同左 |

清單本身與兩種出口在三個 runtime 都一樣；BAT 自動換新與 context 門檻提醒只有 Claude Code 塔台（`ctx-bridge/1` 是 Claude Code status line
的資料，Codex、Antigravity CLI 沒有對應的檔案契約）。

## context 門檻提醒（v6.6.0+）

選用的提醒：塔台讀得到自己的 context 用量、而且超過門檻時，在告一段落的時候建議一次換新。它**只建議**：不跑收尾清單、不說「可以 clear」、
不呼叫 `--new-conversation`；換新仍由使用者說 `*clear`（或同義說法）開始。讀不到用量就不提醒。

**何時查**（只在這三個時機各查一次，不在每則回覆查）：

1. 收單確認之後：[work-order-system.md](work-order-system.md) § 回報處理流程 的最後（確認區塊、收單補記 session id、收單快照、回收 Worker 分頁都做完之後）。
2. `*sync` 結束時（同步結果摘要之後）。
3. 使用者問 context 用量，或問「該不該換新」「要不要 clear」。

**查法**：

1. 門檻是否關閉：`clear_threshold_pct`（三層設定的生效值；有效值與預設見 [tower-config.md](tower-config.md) § 可用選項）是 `0` → 時機 1、2 **不查**
   （使用者明確關掉，優先於 BAT 的值）。時機 3 仍照下方讀用量、照實回答數字，只是不附提醒。
2. 門檻值 M：BAT 有門檻值時用 BAT 的（來源寫「BAT 設定」），否則用 `clear_threshold_pct` 的生效值（來源寫「CT 設定」）。BAT 的值怎麼取、
   什麼值算有效，只寫在 [auto-session.md](auto-session.md) § 塔台換新對話（`--new-conversation`）；本 session 已經呼叫過 `bat_whoami` 而且結果還在對話裡，
   就用那次的結果，不重查。不在 BAT 內、BAT MCP 不可用、或 BAT 沒有有效的值 → CT 設定。
3. 用量：照下方 § context 用量來源（`ctx-bridge/1`）跑 `scripts/context-usage.py --session <自己的 session id> --threshold <M>`。

**提醒條件**（全部成立才提醒）：

- 腳本輸出 `available: true` 而且 `over: true`（已用 ≥ M）。
- 手上告一段落：本 session 沒有還在跑的背景子代理或 Workflow；沒有開著的原生選單（`menu_open`）；這則回覆不是在處理到一半的收單或派工
  （例：還在等 Worker 回應的派工、還沒寫完的收單）。進行中的 Worker 不算（與 W1 一致：它們照常回報到同一個分頁）。
  不成立 → 這次先不提醒，也不算提醒過；下一個時機再查。

**頻率**：同一個 session 第一次超過門檻時提醒一次；之後每再多 **20 個百分點**最多再提醒一次。也就是在 M、M+20、M+40… 這幾個級距各最多一次
（例：門檻 25 → 25、45、65、85）：已用 27% 提醒過之後，40% 不再提醒，46% 再提醒一次。是否已經提醒過，以本 session 的對話判斷；
context 被壓縮（compact）之後可能再提醒一次，屬已知限制（同 `pending_reminder: on-change` 的限制）。

**訊息**（一行，接在這則回覆的正文之後、待決重列行之前）：

```
context 已用 <N>%（生效視窗 <W>；來源 status line），超過門檻 <M>%（<BAT 設定｜CT 設定>）：適合換新對話，說 *clear 我就收尾
```

- `<N>`：腳本的 `used_percentage`，四捨五入到整數。`<W>`：`effective_window` 寫成 `K`／`M`（例 `400K`、`1M`）；是 `null` 就寫「未知」。
- 🔴 不說「可以 clear」、不跑收尾清單、不呼叫 `--new-conversation`。使用者接著說 `*clear` 才照本檔上方的清單做。
- 時機 3 而且沒超過門檻（或門檻關閉）：照實回答數字即可（例「context 已用 18%（生效視窗 1M；來源 status line）」）；讀不到就說
  「讀不到 context 用量（沒有用量來源）」。不附提醒句。超過門檻而且這個級距還沒提醒過 → 回答裡帶上面那一行，算提醒過。
- 讀不到（腳本 `available: false`，任何 `reason`）：時機 1、2 **不提示、不報錯**，什麼都不寫。

## context 用量來源（`ctx-bridge/1`，v6.6.0+）

**為什麼 status line 的百分比可以用**：Claude Code 送給 status line 的 `context_window.used_percentage`（與 `remaining_percentage`）是以
**生效中的自動壓縮（auto-compact）視窗**為 100% 計算；`context_window_size` 是模型上限，不是生效視窗。所以這個百分比與「多久會被壓縮」
同一個基準，可以直接和門檻比。CT 與 BAT 自己都拿不到這個值，只能由 status line 寫成檔案交給 CT。

本節定義這個檔案的格式。**任何** status line 都可以寫（例如使用者自己的 status line）；CT 不依賴某一個特定的 status line，也不提供或安裝 status line。
讓 status line 寫這個檔的最小範例放在 Guide 收尾清單專章（`preview-tower-wrapup-clear.md`）與安裝指南，不放在規則檔。

**路徑**：作業系統暫存目錄下的 `claude-ctx-<session_id>.json`。暫存目錄：Windows 是 `%TEMP%`；其他系統是 `$TMPDIR`，沒有就 `/tmp`
（與 Node `os.tmpdir()`、Python `tempfile.gettempdir()` 相同）。`<session_id>` 是塔台自己的 session id，取法照
[memory-protocol.md](memory-protocol.md) § 塔台 session id（只有 Claude Code 塔台；拿不到就當作讀不到）。

**欄位**（一個 JSON 物件）：

| 鍵 | 必填 | 型別 | 用途 |
|---|---|---|---|
| `session_id` | 必填 | 字串 | 必須等於自己的 session id；不符 → 讀不到 |
| `timestamp` | 必填 | 數字，epoch 秒 | 寫入時間；判斷過時 |
| `used_percentage` | 與下一列二選一 | 數字 0～100 | 已用百分比（以生效視窗為 100%）。有就用它 |
| `remaining_percentage` | 與上一列二選一 | 數字 0～100 | 沒有 `used_percentage` 時，用量 ＝ `100 - remaining_percentage`（同樣以生效視窗為 100%） |
| `schema` | 選填 | 字串 | 新版檔寫 `"ctx-bridge/1"`；存在但不是這個值 → 讀不到（未來版本由 CT 再定） |
| `effective_window` | 選填，只用來顯示 | 正整數 | 生效視窗的 token 數（訊息的 `<W>`） |
| `context_window_size` | 選填，只用來顯示 | 正整數 | 模型上限 |
| `tokens`、`model_id` | 選填，只用來顯示 | 整數、字串 | CT 不用來判斷 |

- 🔴 **不得**用 `used_pct` 或其他自訂的百分比判斷：有些 status line 另外扣了緩衝再放大，和生效視窗不是同一個基準。檔裡只有 `used_pct`、
  沒有 `used_percentage` 與 `remaining_percentage` → 讀不到。
- **舊版檔**（沒有 `schema`，只有 `session_id`、`remaining_percentage`、`used_pct`、`timestamp` 四個鍵）照樣可用：用量取
  `100 - remaining_percentage`，生效視窗顯示「未知」。
- **讀不到**（一律不提示、不報錯）：檔案不存在、JSON 壞掉或不是物件、`schema` 不認得、`session_id` 不符、沒有 `timestamp`、
  **過時**（`now - timestamp > 1800` 秒）、時間在未來太遠（超過 300 秒，時鐘錯亂的檔不會過時）、沒有用量欄位、數值不是數字或超出 0～100。
- 選填欄位不是正整數 → 當作沒有（顯示「未知」），不影響可不可用。

**讀法**：只用 `scripts/context-usage.py`（唯讀、只用標準函式庫）：

```bash
python -X utf8 -I -B "<control-tower>/scripts/context-usage.py" --session <自己的 session id> --threshold <M>
```

- `<control-tower>` 是已安裝的 `control-tower` skill 目錄（與 `check-frontmatter.py` 同一個 `scripts/`）；Windows Git Bash 交給 Python 的路徑寫成
  `C:/…`（`cygpath -m`）；找不到 `python` 時用 `python3` 或 `py -3`。其他參數：`--max-age`（預設 `1800`）、`--dir`（測試用；預設暫存目錄）。
- 輸出一行 JSON：`{"available":bool,"used_percentage":n|null,"effective_window":n|null,"context_window_size":n|null,"age_s":n|null,"over":bool|null,"reason":"…"}`；
  `over` 只在 `available` 而且門檻大於 0 時有值。**exit 一律 `0`**：判斷只看 `available`，`reason` 只用來除錯（例 `no_file`、`stale`、`session_mismatch`）。
- 腳本不寫任何檔、不讀別的 session 的檔（`--session` 只接受 UUID）、不讀環境變數；塔台也不把 session id 以外的值寫進任何檔。
- 腳本不在或執行失敗 → 當作讀不到。

## 不做的事與原因

- **由門檻自動換新**：不做。context 門檻提醒（上方）**只建議、不換新**：超過門檻時只說「適合換新對話，說 *clear 我就收尾」，
  不跑清單、不說「可以 clear」、不呼叫 `--new-conversation`。讀不到用量就不提醒（不猜、不用 token 數自己換算：Claude Code 的自動壓縮視窗
  會隨版本與模型變，同樣的 token 數換算成百分比可以差好幾倍）。BAT 設定裡的閒置分鐘、倒數秒數 CT 仍然不讀。
- **塔台自己判斷後呼叫換新**（不帶 `--now` 的排程、沒有使用者要求就換新）：不做。C0 的使用者前置條件只有使用者在場時才確認得了；
  換新一律由使用者說 `*clear`（或同義說法）開始。
- **進行中的 Worker 擋住換新**：不做（W1 只提示）。Worker 回報寫在檔案，通知送到同一個塔台分頁，新塔台照樣收單；
  BAT 自動換新期間的通知由 BAT 保留到新塔台宣告完成（[auto-session.md](auto-session.md) § 塔台換新對話（`--new-conversation`））。
