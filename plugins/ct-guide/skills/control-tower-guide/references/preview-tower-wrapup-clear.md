# 塔台收尾清單 `*clear` 與 context 門檻提醒（v6.6.0）

> **v6.6.0 正式版**（取代 6.5.2 成為穩定版）。本章寫塔台換新對話或收工前的固定收尾清單 `*clear`、選用的 **context 門檻提醒**（下方〈context 門檻提醒〉），
> 以及 Better Agent Terminal（BAT）`0.8.2-pre.5` 起的自動換新對話。這些內容先在 6.6.0-pre.1（清單）、6.6.0-pre.2（門檻提醒）兩個預覽版出現，
> 正式版規則與 pre.2 相同，檔名保留預覽時的 `preview-` 字首。之後清單（含 BAT 自動換新）與門檻提醒都已在塔台實機跑過（見〈已經驗過的〉）；
> 6.7.0 加了一個例外：專案資料夾不是 git repo 時，C6 改成列出寫過的塔台檔與驗證證據（下方〈不是 git repo 的專案〉）。
> 6.9.0 起：平日塔台檔的 commit 改由 `auto_commit` 管（`on` 每次回覆結束前就 commit，C6 通常只剩收尾那次寫的檔；`ask`、`off` 照舊在 C6 處理），見 `preview-auto-commit-tower-files.md`。
>
> 本章跟其他章一樣是**教科書**：講為什麼這樣設計、實際用起來是什麼樣子。清單的每一項、判定用語、兩種出口、門檻提醒的條件與訊息，
> 以及 BAT 的呼叫條件與結果處理，一律以 CT 權威檔為準；本章只寫檔名與章節名，不重抄規則表。

| 主題 | CT 權威定義（`BMad-Control-Tower-v6.6.0`） |
|------|------------|
| 觸發、C0～C6、W1～W5（W5 是 6.15.0 起的熱區數量提醒，條件只在 `archive-system.md` § 熱區數量提醒）、判定、兩種出口、手動兩行、專案擴充、runtime 差異、不做的事 | `control-tower/references/session-wrapup.md`（**唯一權威**） |
| context 門檻提醒（何時查、條件、頻率、訊息）、用量檔格式 `ctx-bridge/1`、讀取腳本 | `control-tower/references/session-wrapup.md` § context 門檻提醒、§ context 用量來源（`ctx-bridge/1`）（**唯一權威**）；腳本 `control-tower/scripts/context-usage.py` |
| 設定 `clear_threshold_pct` 的有效值與預設 | `control-tower/references/tower-config.md` § 可用選項 |
| BAT 自動換新：使用條件、偵測方式、指令、結束碼與回覆；BAT 門檻值的讀法 | `control-tower/references/auto-session.md` § 塔台換新對話（`--new-conversation`）（**唯一權威**；門檻值是第 6 點） |
| 塔台自己覺得該換新時怎麼說 | `control-tower/references/context-hygiene.md` § 塔台 session 換新 |
| 〈Session 結束前〉這一步（清單的 C5） | `control-tower/references/memory-protocol.md` § 塔台行為 |
| 版本變更與已知未驗 | CT `docs/CHANGELOG.md` [6.6.0]（預覽時的逐項改動在 [6.6.0-pre.1]、[6.6.0-pre.2]）；安裝指南 § 2.77（含〈context 門檻提醒〉） |

## 一句話

**「可以 clear」不再是一句隨口的建議：塔台照固定清單逐項查、補齊、commit，每一項附可以查的證據，擋住的項目全過才說。**

## 為什麼要有清單

換新對話之後，新塔台**只看得到檔案**。只存在對話裡的東西會不見：

- 剛做的決定還沒寫進決策日誌；
- 使用者口頭交代的偏好（「Portal 下週再推」「這類單先別派 Codex」）；
- 背景子代理還沒回來的結果——子代理回報給的是開它的那個對話，換新後就沒人收。

另一個問題是**交接會過時**。起手式、frontmatter 的 `todo`、§ ⏳ 待處理事項 都是從正本（決策日誌、`awaiting_user`、工單狀態）衍生的文字；
塔台照抄上一份交接，就會把早已定案的事繼續寫成「等使用者」。

有使用者回報：他們的長期專案在補上自己的清前檢查之前，同類失誤發生過 4 次，正好對應清單的幾項：

| 發生了什麼 | 現在由哪一項擋住 |
|---|---|
| 背景子代理還沒回報就換新，調查結果收不到，那次白做 | C1 子代理都已回報、結論已落檔 |
| 使用者說「等某張工單回報後再 clear」，塔台在那張單還在跑時就回「可以 clear」 | C0 使用者前置條件（沒滿足只回一行，不往下跑） |
| 只確認沒有子代理、沒有未答提問就說可以 clear，沒寫交接；新塔台照舊交接去啟用一個已停用的排程 | C3 交接回查正本、C4 口頭交代落檔（C5、C6 把它寫進狀態檔並 commit） |
| 交接照抄上一份，把 8 天前已定案的事寫成「等使用者」，新塔台據此給了錯的建議 | C3 交接回查正本 |

共同的原因是「可以 clear」沒有綁在逐項證據上。所以清單的每一項都要寫一行「✅／❌＋證據」，證據是可以查的東西（檔名、`U-n`、決策編號、
commit、工單狀態、子代理名稱）。

## 兩種出口

使用者換新對話和收工，要做的檢查是同一份，差別只在最後：

| 使用者說 | 出口 | 全過之後 |
|---|---|---|
| `*clear`、「準備 clear」「換新對話」 | clear 出口 | 「可以 clear」，下面接換新的寫法（或交給 BAT 自動換新） |
| 「收工」「收尾」 | 收工出口 | 「可以收工」；不印 `/clear` 兩行、不呼叫 BAT；同一句有「push」才在 commit 後 push |

「收工」原本就是很多人的習慣說法：寫一則收工條目、更新狀態、commit 塔台檔，說 push 才 push。那等於清單的「更新狀態檔」「commit」兩步，
少了回查正本與判定。6.6.0 把兩者合成同一份清單，只留兩種出口。

## 擋住與只提示

清單分兩類（項目與做法見 `session-wrapup.md`）：

- **擋住**（C0～C6）：沒過就**不得**說「可以 clear」「可以收工」。其中 C2～C6（決策與待決落檔、交接回查、口頭偏好落檔、更新狀態檔、commit）
  塔台通常當場就能補，補完整份重跑；C0、C1 塔台補不了，只能列出來等。
- **只提示**（W1～W3）：進行中的工單、未答的 Worker 提問與待決、本機領先 origin 的 commit 數。看到就說，但不擋。
  W4 是 context 用量：讀得到就寫「已用 N%」，讀不到寫「沒有用量來源」，同樣不擋。
  W5（6.15.0 起）是熱區數量提醒：熱區工單多、可歸檔的也多時寫一行建議 `*archive`，同樣不擋（見 `advanced-patterns.md` § 歸檔操作）。

**為什麼進行中的 Worker 不擋？** CT 是檔案驅動的：Worker 的回報寫在工單裡，完成通知送到同一個塔台分頁，換新後的塔台讀檔就能照常收單。
如果每張進行中的單都擋住換新，長時間跑的工單會讓塔台一直不能換新。真的想等某張單回來，使用者在那句話裡說「等 T#### 回報」，就由 C0 擋。

**C0 為什麼「連後面都不跑」？** 使用者給了前置條件，表示他現在不要收尾；這時跑完清單、列一堆 ✅，很容易被讀成「可以了」。
所以只回一行「等 <條件> 滿足後再做收尾檢查」，等條件滿足（那張單已回報**而且已收單**）再在同一則回覆接著跑。

### 不是 git repo 的專案（v6.7.0+）

C6 原本要的證據是 commit hash，但有些專案資料夾根本不是 git repo（例：只放文件、由別的工具同步的資料夾），塔台沒有東西可以 commit，
照舊判的話 C6 永遠過不了，清單就永遠說不出「可以 clear」。所以 6.7.0 起：`git rev-parse --is-inside-work-tree` 失敗時，C6 改成
**列出本次寫過的每個塔台檔（路徑＋大小或修改時間），加上驗證證據**（例：C5 跑的 `check-frontmatter.py` exit `0`）。

- 這**不是放寬**：C6 仍是擋住項。列不全、或拿不出驗證證據，一樣不能說「可以 clear」「可以收工」。換新後的塔台只看得到檔案，
  C6 要確認的始終是「該寫的都已經在檔案裡、而且讀得回來」；commit 只是 git repo 裡的證據形式。
- 是 git repo 時照舊 commit，不會因為這個例外改走列檔。
- 不是 git repo 時沒有東西可以 push：W3 寫「不是 git repo」，「收工 push」也不 push，最後照實寫出來。

## 塔台自己覺得該換新時

塔台可能自己發現 context 很長、或一個主題告一段落。這時只說「適合換新對話，說 *clear 我就收尾」，**不說**「可以 clear」：
能不能換新只由清單判定，沒跑清單就說可以，正是上面第 3 個失誤。

## BAT 自動換新的分工

**CT 判斷能不能換，BAT 負責怎麼換。**

- BAT `0.8.2-pre.5` 起提供「倒數後自動 `/clear` 並重啟塔台」（要在 BAT 設定裡打開，預設關）：收到請求後等這一回合結束、倒數（倒數期間在塔台分頁打任何字，或按倒數橫幅的「取消」，都會取消）、
  送 `/clear`、等新 session 起來、再送 `/control-tower`。換新期間送來的 Worker 通知由 BAT 先保留，等新塔台開工宣告後才送出，所以通知不會掉；
  萬一等不到新塔台宣告，BAT 繼續保留並提示，讓使用者按「立即送出」，不會自己送。
- CT 只在 clear 出口、清單全過、Claude Code 塔台、BAT 回報支援而且開關打開時，把換新交給 BAT，當作那則回覆的最後一個動作；
  其他情況（BAT 較舊、開關沒開、BAT 以外的終端）一律印手動兩行（`/clear`、`/control-tower`）。CT 不重試、不改用其他方式。
- 支援與否怎麼判斷、結束碼各代表什麼，寫在 `auto-session.md` 那一節，以 BAT 發佈的版本為準；CT 只分「已排程」「已在排程中」與其他，
  其他一律手動兩行，所以 BAT 多回的結束碼（例如分頁不在執行、各種不符資格的原因）不需要 CT 另外處理。清單本身完全不依賴 BAT。
- 送 `/clear` 之前 BAT 會再看一次：塔台在等你回答或審批、選單開著、輸入框有草稿、這一回合還沒結束……任一成立就**取消**這次換新、不清對話。
  這是寧可不換也不要清掉你正在打的字；CT 不會收到通知，你之後再說一次 `*clear` 就好。
- 取消的提示寫「打任何字，或按倒數橫幅的『取消』」：BAT 以自動化測試確認了這兩種都會取消換新（打一個字，橫幅幾毫秒內就消失）。
  只是 `/clear` 送出之後就來不及了——那時再打字不會取消，只會讓 BAT 晚一點送 `/control-tower`。

## context 門檻提醒

原本的提議還有「context 用量超過某個百分比就提醒換新」。6.6.0-pre.1 沒做，當時的理由是**沒有東西可比**：塔台讀不到自己用了多少 context，
BAT 也不讀 session 紀錄、不接管 status line；就算拿到 token 數，也不知道「生效視窗」有多大。6.6.0-pre.2 補上了，因為後來發現用量其實有現成的來源。

**它做什麼**：塔台讀得到自己的用量、而且已用超過門檻時，在告一段落的時候（收單之後、`*sync` 結束時，或你問用量時）說一行：

```
context 已用 31%（生效視窗 400K；來源 status line），超過門檻 25%（CT 設定）：適合換新對話，說 *clear 我就收尾
```

同一個 session 第一次超過說一次，之後每多 20 個百分點最多再說一次，不會每則回覆都說。讀不到用量就什麼都不說。

### 為什麼 status line 的百分比可以用

Claude Code 每次重畫 status line 都會把一份 JSON 交給它，裡面的 `context_window.used_percentage` 是以**生效中的自動壓縮視窗**為 100% 計算的：
到 100% 就會被自動壓縮。這正是門檻要比的東西——「離被壓縮還有多遠」——而且不必知道視窗多大、模型是哪一個，百分比已經換算好了。

塔台自己拿不到這份 JSON（它只交給 status line），所以要由 status line 順手寫成一個小檔案：作業系統暫存目錄下的 `claude-ctx-<session_id>.json`，
格式叫 `ctx-bridge/1`。塔台知道自己的 session id，所以只讀自己那一份。格式由 CT 定義，**任何** status line 都可以寫，例如使用者自己的 status line；
CT 不提供、也不安裝 status line，沒有這個檔就沒有提醒，其他一切照舊。

### 為什麼括號裡的 1M 不是生效視窗

很多 status line 會在百分比旁邊的括號寫視窗大小，例如 `31% (1M)`。那個 1M 通常是 JSON 裡的 `context_window_size`，也就是**模型上限**，
不是生效視窗。生效視窗可能比它小很多（例如 400K）：同樣 120K tokens，以 1M 算是 12%，以 400K 算是 30%。

所以門檻**只看** `used_percentage`（沒有就 `100 - remaining_percentage`，兩者是同一個基準），不拿 token 數除以模型上限自己算，
也不用某些 status line 另外扣緩衝、放大過的百分比（例如 `used_pct`）。想在提醒裡看到生效視窗多大，status line 可以另寫 `effective_window`
（由 token 數 ÷ 百分比反推），沒寫就顯示「未知」——它只用來顯示，不參與判斷。

### 為什麼門檻以 BAT 為準

BAT 的自動換新功能有自己的門檻設定（同一個百分比、同一個基準：BAT 已確認以生效的自動壓縮視窗為 100%）。如果 CT 與 BAT 各存一個門檻，
使用者改了一邊、另一邊沒改，就會出現「BAT 說還早、塔台說該換了」。所以規則是：**BAT 回報了門檻就用 BAT 的**（不管自動換新的開關有沒有打開），
沒有才用 CT 的 `clear_threshold_pct`。唯一的例外是 `clear_threshold_pct: 0`：那是使用者明確說不要提醒，優先於 BAT。

CT 的預設值訂 25，和 BAT 的預設值相同：BAT 升級到支援這個設定之前與之後，沒改過設定的使用者看到的門檻不會跳動。

### 為什麼只建議、不換新

提醒說的是「適合換新對話，說 *clear 我就收尾」，不是「可以 clear」，也不會自己呼叫 BAT 換新：

- 能不能換新只由收尾清單判定（上方〈塔台自己覺得該換新時〉）；提醒沒跑清單，說「可以 clear」就是第 3 個失誤。
- 清單的 C0（使用者的前置條件）只有使用者在場時才確認得了；塔台不知道你是不是正打算等某張單回來。
- 所以提醒只挑告一段落的時候說（沒有背景子代理在跑、沒有開著的選單、不是收單或派工做到一半），不打斷手上的事。

### 讓 status line 寫這個檔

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

檔案超過 30 分鐘沒更新就當作讀不到（status line 每次重畫都會覆寫，正常使用不會過時）。確認有沒有寫成：問塔台「context 用了多少」。

### 仍然不做的事

塔台自己判斷後**自動**換新不做：清單的 C0 只有使用者在場時才確認得了。BAT 設定裡的閒置分鐘、倒數秒數 CT 也不讀，那是 BAT 自己換新時用的。

## 專案自己的檢查

有些專案已經在本地規則寫了自己的「清前檢查」。6.6.0 讓它們可以改寫成 `_local-rules.md` 的「收尾檢查」條目，只寫專案特有的項目
（例如額外要確認的檔案、專案自訂的待決清單路徑），內建的 C0～C6 不必重抄。本地規則**只能加項目，不能取消或放寬 C0～C6**。

有些專案的本地規則寫的是一整套「收工」流程（例：先跑專案自己的整理步驟、再通知某人）。6.7.0 起寫明：這種流程是**外層**，
塔台照它做，CT 的收尾清單放在它的最後一步執行；判定與出口仍照清單。外層流程一樣不能取消或放寬 C0～C6。

## 三種 runtime

清單與兩種出口在 Claude Code、Codex、Antigravity CLI 塔台都一樣。差別只有：沒有子代理或 Workflow 的 runtime，C1 寫「不適用」；
BAT 自動換新只有 Claude Code 塔台；Codex、Antigravity CLI 塔台的手動寫法是「開新對話後輸入啟動指令」（Codex `$control-tower`，
只裝 plugin 時 `$ct:control-tower`；agy `/control-tower`）——這兩個 CLI 在對話中換新的指令，官方說明與 `--help` 都沒有列出，所以不猜。
context 門檻提醒也只有 Claude Code 塔台：用量檔是 Claude Code status line 的資料，Codex、Antigravity CLI 沒有對應的檔案，W4 寫「沒有用量來源」。

## 新舊版本搭配

| CT | BAT | 換新 | 門檻提醒的門檻 |
|---|---|---|---|
| 6.6.0 | `0.8.2-pre.5` 以上、設定開啟自動換新 | `*clear` 全過後由 BAT 倒數換新 | BAT 的值（不論開關）；`clear_threshold_pct: 0` 仍關閉 |
| 6.6.0 | `0.8.2-pre.5` 以上、自動換新沒開 | `*clear` 全過後印手動兩行 | BAT 的值（同上） |
| 6.6.0 | 較舊的 BAT、BAT 以外的終端 | `*clear` 全過後印手動兩行 | `clear_threshold_pct`（預設 25） |
| 6.5.x 以前 | 任何版本 | 沒有 `*clear`；不會呼叫 BAT 的自動換新 | 沒有門檻提醒 |

契約版本不變：`bat_contract` 仍是 2、`inbox_features` 不加值、`--set-role` 不變；Worker 端完全沒有改。
6.7.0 的換新與門檻提醒和 6.6.0 相同（上表照用），只多了不是 git repo 時的 C6 例外與「專案收工流程是外層」。

## 常見誤解

- **「W1 提示有進行中的工單，所以不能 clear」**：不對。W1 只提示；要等某張單，請在 `*clear` 那句話裡說。
- **「說收工就會換新對話」**：不會。收工出口只做清單與 commit（說 push 才 push），不印 `/clear`、不呼叫 BAT。
- **「用 BAT 就一定會自動換新」**：不一定。要 BAT `0.8.2-pre.5` 以上、在 BAT 設定打開，而且只有 Claude Code 塔台；BAT 換新前發現你正在打字或選單開著，也會取消這一次。
- **「塔台說『適合換新對話』就等於可以 clear」**：不等於。那句話只是建議，要說 `*clear` 跑完清單才算數。門檻提醒那一行也一樣。
- **「status line 顯示 31% (1M)，所以還剩很多」**：括號的 1M 是模型上限；31% 已經是以生效視窗算的，離自動壓縮的距離看百分比就好。
- **「沒有提醒就代表還早」**：不一定。沒有 status line 寫用量檔、檔案過時或是 Codex／agy 塔台時，塔台讀不到用量，什麼都不會說；問它「context 用了多少」就知道讀不讀得到。

## 已經驗過的

BAT 用自動化測試（模擬 API）把 BAT 那一端跑過：倒數期間打字或按「取消」都會取消換新、`/clear` 之後打字不會取消；換新完成後新塔台照常開工；換新期間 Worker 通知會等新塔台宣告才送，等不到時可以按「立即送出」；Worker 分頁不能要求換新；BAT 的門檻值改了，讀到的就是新值。

6.6.0 發佈之後，CT 這一端也在真正的塔台 session 跑過（記在 6.7.0 的 CHANGELOG）：`*clear` 全過後由 BAT 自動換新對話（排程 → `/clear` → `/control-tower` → 新塔台宣告後完成），
以及 context 門檻提醒（用量超過 BAT 的門檻值時出現）。

## 已知未驗

- 不是 git repo 時的 C6 例外（6.7.0）：只有規則文字，還沒在不是 git repo 的專案實機跑過。
- Codex、Antigravity CLI 在對話中換新的指令查不到，所以只寫「開新對話後輸入」啟動指令。
- 你的 status line 有沒有寫用量檔，CT 沒辦法確認；沒寫就不會有提醒（W4 會寫「沒有用量來源」）。
