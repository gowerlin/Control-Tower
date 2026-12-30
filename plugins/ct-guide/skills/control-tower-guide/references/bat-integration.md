# BAT 整合協作

本檔是教材中 BAT（Better Agent Terminal）相關內容的**集中處**：BAT 是什麼、CT 與 BAT 怎麼分工、兩座塔台怎麼協作、
一張 Worker 分頁從開到關經過哪些步驟，以及每一步背後的設計理由。其他章節講到 BAT 時只放一兩句概念並連到這裡。

與終端無關的派工概念——auto-session 四階、Worker 無狀態、YOLO 與斷點、Agent 中立、成功判讀、降級鏈——在 `runtime-dispatch.md`。
確切的旗標、環境變數、exit code 與 helper 路徑以 CT 的 `auto-session.md`、`work-order-system.md`、`merge-workorder.md` 為準，速查用 `ct-help`。

---

## BAT 是什麼、CT 為什麼要整合它

CT 的工單流程本身不需要任何終端工具：塔台寫工單，使用者自己開一個新 session 輸入 `/ct-exec T0001`（Codex 是 `$ct-exec T0001`），
Worker 做完顯示 `T0001 完成`，使用者再把這行帶回塔台。v4 時代就是這樣跑的——可行，但每張工單都要人做三件機械事：
**開 session、貼指令、帶回報**。

BAT 是一個能同時開多個 agent 終端分頁的桌面終端（Electron）。它內建一個 RemoteServer，並提供兩支零依賴的 Node.js helper：
`bat-terminal.mjs`（開分頁、回收分頁、宣告分頁、查詢）與 `bat-notify.mjs`（把訊息送到指定分頁）。
CT 整合它之後，那三件機械事都交給機器：

| 人工做法（無 BAT） | BAT 內 |
|------------------|-------|
| 使用者自己開新 session、貼上 `/ct-exec T0001` | 塔台呼叫 helper，BAT 開出 Worker 分頁並帶入指令 |
| Worker 顯示 `T0001 完成`，使用者複製後貼回塔台 | Worker 用 `bat-notify` 把訊息預填到塔台分頁（yolo 時自動送出） |
| 收單後使用者自己關掉 Worker 分頁 | 塔台收單後請 BAT 回收該單的分頁（`worker_auto_close`） |
| 重派同一張工單前，使用者自己關掉舊 Worker 分頁 | 塔台重派前先請 BAT 回收舊分頁（v5.12.0） |

BAT 不可用時，CT 沿降級鏈退回新終端分頁、剪貼簿、文字提示（`runtime-dispatch.md` § 降級鏈）——**BAT 是加速器，不是前提**。

---

## 分工原則：BAT 定介面，CT 照契約呼叫

CT 與 BAT 之間的每一個功能，都照同一個分工：

| | BAT | CT |
|---|---|---|
| 負責 | 提供能力：開／關分頁、注入環境變數、組 `/` 或 `$`、設分頁標題、權限判定、worktree 建立與狀態查詢 | 決定**何時**呼叫、帶什麼參數，以及結果怎麼影響工單流程 |
| 介面 | **定契約**：參數名、值域、exit code 語意、env 名、JSON 欄位、MCP tool 名 | **照契約寫**，不得更改；契約不清楚就回問 BAT，不自行補完 |
| 判斷依據 | — | **只看 exit code**（MCP 只看 `isError`）；stdout、stderr 這類給人看的輸出不參與判斷 |

為什麼只看 exit code：給人看的文字會隨版本改字、改格式，它從來沒有承諾過語意（實例見 `runtime-dispatch.md` § 成功判讀）。
stderr 只在少數地方被用來**挑選提示文字**（例如 `Forbidden`），從不決定流程。

為什麼介面由 BAT 定：分頁、權杖、worktree 都是 BAT 的 runtime 物件，持有它的一方回答最準。CT 若自己記一份
「哪個分頁是誰派的」或「這台 BAT 是哪一版」，就多了一份可能與實際脫節的狀態——這和 `concepts.md` § Worker 無狀態、塔台有狀態
是同一種分工：塔台持有進度與決策，終端是 BAT 的事。

---

## 兩座塔台怎麼協作

BAT 本身也是一個用 CT 管理的專案，有自己的塔台。CT 的 BAT 相關功能，幾乎都是兩座塔台跨專案協作的產物：

```
BAT 塔台：發現 CT 需要配合的新能力 → 寫 CT-T### 委派單（DELEGATE）
    ↓
BMad-Guide 塔台（CT 的家）：受理 → 開本地工單 → Worker 改 CT 規格
    ↓
CT 發版 → 回覆 BAT 塔台：已落地什麼、與規格的差異、疑問
    ↓
BAT 發佈對應版本後 → 另開工單做 runtime 驗收
```

幾條固定的規矩：

- **介面權威在 BAT repo 的 `CLAUDE.md`**（委派單的規格若與 `CLAUDE.md` 不一致，以 `CLAUDE.md` 為準，差異寫進回覆）
- **CT 不寫 BAT repo**：BMad-Guide 塔台只唯讀參考 BAT 的文件與 helper，修改永遠由 BAT 塔台自己做
- **CT 可以先發**：CT 常在 BAT 新版發佈前就發版，因為新功能都設計成「舊 BAT 失敗即降級」（見下方〈版本對照表〉）；
  所以 runtime 驗收要等 BAT 發佈後**另開工單**，不混在 CT 發版工單裡
- 回覆裡可以提出疑問或異議——這正是跨專案協調的「回覆稿異議段落」（`advanced-patterns.md` § 回覆稿的異議段落）

本 repo 的實例：

| BAT 委派單 | 內容 | 本地工單 | CT 版本 | 需要的 BAT |
|-----------|------|---------|--------|-----------|
| CT-T011 | 收單後回收 Worker 分頁（`--close-worker`、`worker_auto_close`） | T0134 | v5.1.0 | `>= 0.6.1-pre.4` |
| CT-T013 | 塔台分頁角色宣告（`--set-role tower`） | T0139 | v5.2.0 | `>= 0.6.1-pre.6` |
| CT-T014 | 每分頁範圍權杖（文件與失敗提示） | T0149 | v5.2.4 | `>= 0.7.0-pre.1` |
| CT-T015 | worktree 隔離派工、BAT MCP 唯讀 tool | T0155 | v5.3.0 | `>= 0.7.0-pre.2` |
| CT-T016 | 合併工單 | T0155 | v5.3.0 | `>= 0.7.0-pre.2` |
| CT-T017 | § 一 `--worktree-status` 分頁關閉後可查（`source`）；§ 二 斷點 D（Worker `blocked`） | T0161（§ 一）、T0163（§ 二） | v5.4.0、v5.5.0 | `>= 0.7.0-pre.4` |
| CT-T018 | Worker 啟動確認（`--wait-started`、exit `8`、MCP `agentStarted`） | T0165 | v5.6.0 | `>= 0.7.0-pre.6` |
| CT-T019 | Worker 問塔台的結構化通道（`--ask`、`bat_wait_question`、`bat_list_questions`、`--answer`、`blockedReason: tower`） | T0169 | v5.7.0 | `>= 0.7.0-pre.7` |
| CT-T020 | codex 分頁的 OSC 7501（斷點 D 接受 `blockedDetection: osc`／`blockedReason: input`、codex 的 `--wait-started`／`agentStarted`） | T0172 | v5.8.0 | `>= 0.7.0-pre.9` |
| CT-T021 | Claude session 識別：跨 session 選收件人、MCP `claudeSessionName`／`claudeSessionId`、`scope: towers`、面板提示 | T0174 | v5.9.0 | `>= 0.7.1-pre.1` |
| CT-T022 | 重派前回收舊 Worker 分頁（BAT BUG-170；沿用 `--close-worker`，BAT 不改程式） | T0184 | v5.12.0 | 不變（`--close-worker` 自 v5.1.0） |

CT-T015 與 CT-T016 由同一張本地工單一起處理，因為兩者是同一個功能的前後兩半：隔離派工產生分支，合併工單把分支收回 `main`。
CT-T017 則反過來，一張委派單拆成兩張本地工單、兩個 CT 版本：§ 一 沒有爭議，先出 v5.4.0；§ 二 的斷點 D，使用者把方向改成
「yolo 下 Worker 有問題先問塔台」，於是和 yolo 提問通道一起出 v5.5.0。CT-T019 的實機驗收由 BAT 端統一跑，驗收找到的提問通道問題在 v5.7.1 補上
（見 `work-order-lifecycle.md` 〈yolo 提問通道〉）。
CT-T021 方向反過來：需求由 CT 塔台先提給 BAT（D067，CT 不向 Claude Code 提需求），BAT 實作後再以委派單請 CT 接上。
跨專案協調的五種類型與流程見 `advanced-patterns.md` § 跨專案協調。

---

## 一張分頁的生命週期

把上面的功能按時間排起來，就是一張 Worker 分頁從開到關的完整路徑：

```
① 塔台分頁宣告角色      塔台啟動時 --set-role tower --mode <m>（模式改了再宣告）
        ↓
② 派工建立 Worker 分頁   --workspace／--cwd／--mode／--[no-]interactive（yolo 一律 --no-interactive）／--agent default
                         --skill ct-exec --workorder <工單 ID>［--isolation worktree］［--wait-started 30000］
                         BAT 注入 BAT_TOWER_TERMINAL_ID、CT_MODE、CT_INTERACTIVE（隔離時另加 CT_HOME 等）
                         helper 等 Worker 的 claude 啟動（v5.6.0）：started 已啟動／unknown 無法判定／exit 8 不重派
        ↓
③ Worker 執行與通知      ct-exec 收尾後 bat-notify：on 預填、yolo 自動送出（--submit）
                         yolo 執行中有問題：送 T#### 提問，在工單裡等塔台答覆（v5.5.0）
                         BAT >= 0.7.0-pre.7：題目照樣寫工單，再以 --ask 問、bat_wait_question 等（v5.7.0）
                         一次多題：前幾題 --ask --no-pty-write、最後一題 --submit，一批只叫醒塔台一次（v5.15.0／v6.0.0-beta.9）
        ↓
④ 收單回收              worker_auto_close: done 時 --close-worker（隔離工單加 --worktree keep）
                         同一張工單要重派時，先 --close-worker … --delay-ms 0 回收舊分頁再回到 ②（v5.12.0）
        ↓
⑤（隔離工單）合併後清理  合併完成後清 worktree（分頁已關：手動 git worktree remove，v6.5.2）、整合 worktree detach；分支保留到使用者同意
```

下面各節依序講每一步的設計理由。圖見 `diagrams.md` § 16。

---

## 兩組環境變數，兩個角色

BAT 會在它開出的每個終端注入環境變數。CT 把它們分成兩組，各自只服務一個方向（D004）：

| 方向 | 誰需要 | 必要變數 |
|------|-------|---------|
| **Tower dispatch**（塔台開 Worker） | 塔台 session | `BAT_SESSION`、`BAT_REMOTE_PORT`、`BAT_REMOTE_TOKEN`、`BAT_TERMINAL_ID`、`BAT_WORKSPACE_ID` |
| **Worker notify**（Worker 回報塔台） | Worker session | `BAT_TOWER_TERMINAL_ID`、`BAT_REMOTE_PORT`、`BAT_REMOTE_TOKEN` |

關鍵在 `BAT_TOWER_TERMINAL_ID`：它不是塔台本來就有的值，而是**派工時才產生**的——
塔台把自己的 `BAT_TERMINAL_ID` 傳給派工 helper，BAT 再把它注入 Worker 的環境，Worker 收尾時就知道要通知哪個終端。

**為什麼要拆開？** 如果把兩組混成一份「BAT 必要變數」清單，塔台會因為自己沒有 `BAT_TOWER_TERMINAL_ID` 而誤判「不是 BAT 環境」，
退回剪貼簿派工。拆開之後，每一方只檢查自己那個方向需要的變數。

v5.2.0 起塔台還會用一次 helper 宣告自己的分頁（見下方〈塔台分頁角色宣告〉）。這次呼叫只需要 `BAT_SESSION`、`BAT_REMOTE_PORT`、`BAT_REMOTE_TOKEN`、`BAT_TERMINAL_ID`，
**不需要** `BAT_WORKSPACE_ID`——它不開新分頁、只設定自己，用不到「分頁要落在哪個 workspace」。道理和上面相同：每一次呼叫只檢查它那個方向真正需要的變數。

兩組表裡都有的 `BAT_REMOTE_TOKEN`，自 BAT `>= 0.7.0-pre.1` 起是**每個分頁專屬**的範圍權杖，不再是一把全權的 server token；
`BAT_TOWER_TERMINAL_ID` 也因此多了一層意義——有它的分頁就是 Worker 分頁。兩者的設計理由見下方〈範圍權杖與分頁角色〉。

另一個相關的假陰性：某些 helper shell（Git Bash、MSYS、壓縮 shell）看不到 BAT 注入的變數。
CT 規定在 Windows 上要用 native PowerShell 再查一次（v5.12.7 起只列變數名稱、不輸出值，`BAT_REMOTE_TOKEN` 只記「已設定」）；PowerShell 看得到就視為 BAT 可用，記為 `shell env visibility mismatch`，不得因此降級。

---

## 塔台分頁角色宣告（v5.2.0）

Worker 分頁是 BAT 開的，BAT 從一開始就知道它是誰：標題是 `<Agent> · Worker · T####`，環境裡有派工時注入的 `CT_MODE`。
塔台不同——它跑在**使用者自己開的分頁**裡，BAT 既不知道這個分頁是塔台，也不知道塔台現在是什麼模式。
v5.2.0 起，塔台啟動時用一次 helper（`--set-role tower`）向 BAT 宣告自己，補上這兩項資訊。宣告之後 BAT 才能：

1. 把分頁標題設成 `<Agent 顯示名> · Tower`，與 Worker 分頁對應（使用者自己改過名就保留，不覆蓋）
2. 知道塔台是不是 `yolo`——BAT 端的用量限制自動繼續只套用在 yolo 分頁；塔台不宣告模式，就落不進這個判斷

**標題由 BAT 組，CT 只負責呼叫。** 這與下方〈誰負責 `/` 還是 `$`〉、`runtime-dispatch.md` § Agent 中立 是同一種分工：
跟終端分頁、agent 有關的呈現由持有它的 BAT 決定，塔台 skill 不必知道標題長什麼樣。

**每次啟動都宣告，模式變了再宣告。** 時機是塔台啟動、狀態面板顯示之前呼叫一次；BAT 端冪等，同一分頁重複啟動也照常呼叫，塔台不必記「宣告過沒有」。
session 中以 `*config auto-session <m>` 改了生效值，就帶新的 `--mode` 再呼叫一次。每次都要帶 `--mode`：不帶時 BAT **不會清除**已記錄的模式，
少帶一次，BAT 就會一直以為塔台還是舊模式。v5.5.0 之前 YOLO 的啟動詢問只問 Worker 互動旗標、不改模式，所以不會觸發再宣告（v5.5.0 起 yolo 已不再有這個詢問）。

**只看 exit code，非 0 一律當「不支援」。** 不重試、不改用其他方式、不影響塔台啟動；狀態面板的 `分頁標題` 欄只記四種結果：
`已設定`／`未設定（宣告失敗）`／`未設定（Worker 分頁）`／`略過（非 BAT）`（6.5.0 起；之前非 0 一律記 `不支援（BAT 太舊）`，但被拒的原因多半不是 BAT 太舊，例如在 Worker 分頁開塔台）。這延續 `runtime-dispatch.md` § 成功判讀 的「信機器語意」，也和下方〈收單後回收 Worker 分頁〉一樣是**可接受的失敗**：
分頁標題是便利，不是塔台運作的前提，沒有理由讓它擋住啟動。

**Worker 不宣告。** `ct-exec` 等 Worker 與工具 skill 不得呼叫——Worker 分頁的標題在 BAT 建立分頁時就已決定；
若在 Worker 分頁誤呼叫，反而會把 Worker 標成 Tower。BAT `>= 0.7.0-pre.1` 起 BAT 端也會拒絕這種呼叫（exit `1`，見下方〈範圍權杖與分頁角色〉）；
Worker skill 本身不變，仍然不呼叫。

**CT 可以先發。** 這個功能需要 BAT `>= 0.6.1-pre.6`（CT v5.2.0 發佈時該版尚未發佈，以實際發佈版號為準）。依 CT 本體規格，舊版 helper 不認得這個參數，
會在建立任何分頁之前就以 exit `1` 結束，正好落進上面「非 0 即不支援」的降級路徑——所以 CT 不必等 BAT 發版，也不必判斷 BAT 版本
（理由同 `runtime-dispatch.md` § 降級鏈 的「先送、失敗才降級」）。

**分頁標題不是 session 名稱（v5.9.0）。** 標題 `Claude CLI · Tower` 是給人在 BAT UI 上看的；Claude Code 的 ListAgents 看的是另一個名字——
BAT `>= 0.7.1-pre.1` 啟動 claude 分頁時用 `--name` 給的名稱（例 `BMad-Guide · Tower`、`BMad-Guide · Worker · T0174`）。
從一般分頁開的塔台，宣告之後標題會變成 `· Tower`，session 名稱卻已在啟動時定為 `<工作區> · <短 ID>`，事後改不了。
所以 v5.9.0 的狀態面板在這種情況多一行提示：改用 BAT「以塔台開啟 Claude」開塔台，別的專案塔台就能直接在 ListAgents 找到你。
這只是提示：不擋啟動、不替使用者改名；舊 BAT、MCP 不可用時直接不顯示。「以塔台開啟 Claude」也**只負責命名**，塔台照樣要靠這裡的 `--set-role tower` 宣告。

> 呼叫條件、指令參數、PowerShell 寫法、exit code 對照與防注入規則以 CT 的 `auto-session.md` § 塔台分頁角色宣告、§ 安全邊界 為準；
> 面板欄位定義見 CT 的 `memory-protocol.md` § 塔台狀態面板。本節只講設計理由。

> **v6.1.0+（BAT ↔ CT 契約 v2）**：同一個宣告另帶 `--bat-contract 2`，先寫狀態檔再宣告、讀輸出的 `bat-contract:`／`hooks:` 兩行，
> 舊 BAT 不認得這個參數時只重送一次；面板多一欄 `BAT 契約`。見本章 § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+）與 `preview-bat-contract-v2.md` § 開工宣告：先寫狀態檔，再告訴 BAT。

### BAT 重開或升級之後，宣告還在嗎（v6.5.2）

> 6.6.0 起另有「換新對話」：`*clear` 清單全過後，BAT `0.8.2-pre.5` 以上（在 BAT 設定打開）可以倒數自動 `/clear` 並重啟塔台，換新後新塔台照常宣告；見 [preview-tower-wrapup-clear.md](preview-tower-wrapup-clear.md) § BAT 自動換新的分工。BAT 回報的門檻設定也用在 context 門檻提醒（同章 § 為什麼門檻以 BAT 為準）。

早期的 BAT 不保存宣告：BAT 一重開，分頁就忘了自己是塔台，所以 6.5.1 以前的 CT 文件寫「角色不持久化，要重新宣告」。
新版 BAT 把宣告（模式、契約）存在自己那邊，接回**同一個塔台程序**時再送回畫面，於是這句話反過來了：

| 情況 | 宣告會怎樣 | 塔台要做什麼 |
|------|-----------|-------------|
| Recovery 選「保留」、Terminal Server 還活著（BAT ≥ 0.8.1-pre.1） | BAT 還原 | 不用做任何事 |
| 升級 BAT 後，PTY holder 自動接回（BAT ≥ 0.8.2-pre.2） | BAT 還原 | 不用做任何事（實機升級驗過） |
| ⏻ 重啟、Recovery「重新開始」、Terminal Server 重建、PTY 已結束 | 分頁裡是新的 agent | `/control-tower` 啟動時本來就會宣告 |
| 更舊的 BAT，或從 0.8.0 升上來的第一次接回（BAT 還沒有存檔） | 不還原 | 待辦分頁說「沒有已宣告的塔台分頁」時，在塔台分頁再執行一次 `/control-tower` |

為什麼 CT 不乾脆每次都重新宣告？因為 CT 只在兩個時間點宣告：`/control-tower` 啟動時、模式改變時。接回的塔台既沒有重新啟動、也沒有改模式，
CT 沒有一個「BAT 剛接回」的訊號可以觸發宣告；讓 BAT 自己還原，比要塔台去猜什麼時候被接回可靠。
接回後 `bat_whoami` 的 `agentKind`、`agentSessionId` 可能是 `null`（BAT 0.8.2-pre.2 實測；`claudeSessionId` 不變）：`null` 只代表 BAT 沒有這個值，
CT 照「`null` 就跳過」的規則處理，不會因此把分頁當成不是塔台，也不會拿它去比對 session id。

> 確切條件以 CT 的 `auto-session.md` § BAT MCP 唯讀 tool（`scope: towers` 那一點）為準。

---

## 派工：建立 Worker 分頁

### `--workspace` 與 `--cwd`：修的是兩件不同的事

派工時兩個參數都要傳，而且不能互相取代：

| 參數 | 決定什麼 | 不傳會怎樣 |
|------|---------|-----------|
| `--cwd` | Worker 在**哪個目錄**執行 | 繼承呼叫端的 cwd；多數時候正確，但塔台 session 的 cwd 可能早已漂移，而且派工當下看不出來 |
| `--workspace` | 終端分頁落在 **BAT 的哪個 workspace** | 新分頁落在使用者**當下正在看**的 workspace——這是 BAT 的刻意設計，不是 bug |

實際發生過的現象是「**cwd 正確，分頁卻落錯 workspace**」：同時開著好幾個專案時，Worker 跑在對的目錄，
卻出現在另一個專案的分頁列裡。這正是只傳 `--cwd`、沒傳 `--workspace` 的結果，而且非常容易漏看。

即使派工參數都對，Worker 開工時仍會跑落點檢查（見 `governance.md`）——派工端與執行端各自防守，不互相假設。

### 誰負責 `/` 還是 `$`

塔台派工時只送一組**與 agent 無關的 payload**：要執行哪個 skill、哪張工單。
Worker 該收到 `/ct-exec T0001`（Claude Code）還是 `$ct-exec T0001`（Codex），由 BAT 依實際啟動的 agent 組出來。
這讓塔台 skill 不必知道對面是哪個 AI 工具。agent 的選擇見 `runtime-dispatch.md` § Agent 中立。
6.5.0 起 Worker 也可以是 Antigravity CLI（`agy`，同樣收 `/ct-exec`，BAT 放在 `-i` 之後；BAT 回傳有 `agentSessionId` 鍵才派），塔台也可以是 agy（`--set-role … --agent antigravity`，開工輸出有 `agent-menu: ok` 才開 agy 的選單），見下方 § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+）與 `preview-antigravity-worker.md`。

**用 plugin 安裝的 Codex 與 BAT 派工（v5.14.0 → v5.14.2；v6 條文自 v6.0.0-beta.6 起相同）。** 5.14.0 時 BAT 組出來的只有 `/ct-exec`、`$ct-exec` 兩種，不帶 plugin 前綴。Claude Code 的 plugin skill 不帶前綴也叫得到，所以 Claude 端不論手動或 plugin 安裝都能接派工；Codex 的 plugin skill 只能用 `$ct:ct-exec` 叫，`$ct-exec` 不會載入它——只裝 plugin 的 Codex Worker 收到指令，卻沒有 CT skill 可用，而且不會報錯。CT 當時寫明 Codex 搭配 BAT 派工用 zip 手動安裝，並把實測結果交給 BAT。

BAT `0.7.2-pre.1` 起由 BAT 這一端解決：派工給 Codex 時，BAT 先看 Codex 那邊 CT 是怎麼裝的——有手動安裝就送 `$ct-exec`，沒有手動安裝而有啟用中的 `ct` plugin 才送 `$ct:ct-exec`，看不出來就照舊送 `$ct-exec`。兩種都裝時送手動那份，和 Codex 自己會載入的一致。CT 5.14.2 把限制改成依 BAT 版本：**BAT `>= 0.7.2-pre.1` 兩種安裝都支援，更舊的 BAT 仍用 zip**。

為什麼由 BAT 判斷，而不是塔台：安裝方式是 Worker 那個 Codex 環境的事實，只有開分頁的 BAT 看得到（遠端分頁要在遠端那台判斷）；塔台照舊只送 `--skill` + `--workorder`，派工命令一個字都不用改——這正是「BAT 定義、CT 呼叫」的分工。還沒實機跑過的是端到端：真的派一張工單給只裝 plugin 的 Codex Worker；BAT 驗證的是四種安裝狀態下的判斷結果與 Codex 一致。

各情況的寫法以 CT `auto-session.md` § 依安裝方式的 skill 呼叫字串為準，最低 BAT 版本列在同檔 § 依賴的 BAT 基礎設施；plugin 是什麼、並存時誰生效見 `governance.md` § plugin marketplace：另一種安裝方式。
v6 的預發行版（beta、rc）不提供 CT plugin（照舊 zip 手動安裝）；6.0.0 起 CT plugin 上架，用 plugin 安裝 v6、或同機另裝了 CT plugin 時就會遇到這段；v6.0.0-beta.5 的條文還是「Codex 搭配 BAT 派工用 zip」，beta.6 才移植 5.14.2 的依 BAT 版本。

> 派工指令的完整參數表以 `auto-session.md` § BAT 內部終端路由為準；SKILL.md 裡的範例是摘要，不能拿來直接派工（見 `governance.md` § 摘要授權規則）。

### worktree 隔離派工（v5.3.0）

工單 frontmatter 有 `isolation: worktree` 時，塔台在派工命令最後加 `--isolation worktree`，BAT 就不讓 Worker 直接在主 checkout 工作，
而是先建一個獨立的 git worktree 與分支 `ct/T####`（base = 主 checkout 當下的 `HEAD`），讓 Worker 在裡面執行。
**沒有這個欄位就不加**——預設不隔離，派工命令與 v5.2.6 逐字相同。為什麼要隔離、Worker 在裡面怎麼工作、之後怎麼合併，
屬於工單流程，見 `work-order-lifecycle.md` § worktree 隔離與合併工單。這裡只講 BAT 這一端：

**BAT 多注入四個變數。** 隔離派出的 Worker 分頁才有：

| 變數 | 內容 | Worker 拿來做什麼 |
|------|------|-----------------|
| `CT_HOME` | 主 checkout 路徑 | **有它就代表在 worktree 裡**；工單一律讀寫 `$CT_HOME/_ct-workorders/` |
| `CT_WORKTREE` | worktree 路徑 | 確認自己的 worktree 收工前已全部 commit |
| `CT_WORKTREE_BRANCH` | `ct/T####` | 回報的 `branch` |
| `CT_WORKTREE_BASE` | base SHA | 回報的 `base_sha` |

這延續〈兩組環境變數，兩個角色〉的做法：**角色由派工時注入的變數決定**，Worker 不必自己推測「我是不是在 worktree 裡」。

**成功仍只看 exit `0`。** 成功時 stdout 多印 `worktree:`／`branch:`／`base:` 三行，塔台只把它們當證據記下（合併時對照），不參與判斷。
「有沒有真的隔離」是另一個問題，依序看：exit `0` → `bat-scripts.log` 該次派工紀錄的 `worktree` 欄位（字串＝已隔離、`null`＝未隔離）→ 讀不到紀錄才看 stdout 那三行。
這個 log 的位置照 BAT helper 的解析順序找：有 `BAT_HELPER_LOG_DIR`（headless 用；須為絕對路徑，相對路徑會被忽略，v5.3.2 補記）就在那裡，否則在 `BAT_USER_DATA` 底下的 `Logs\`；兩個變數都沒有時 CT 不猜位置，當作讀不到 log（v5.3.1，以 CT `auto-session.md` § BAT 派發成功判讀規則 第 2 點為準）。
會判成未隔離的情況是新版 helper 搭配不認得隔離的舊 BAT 主程式：分頁照常建好，但**實際沒有隔離**（正常安裝 helper 與主程式同版出貨，這是防禦性規則；細節見 CT `auto-session.md` § worktree 隔離派工 第 2 點）。
塔台照實告訴使用者「未隔離」，之後把這張單當非隔離工單處理，不假裝它有分支可合併。

**exit `7`（`WORKTREE_FAILED`）：不重試、不建分頁、不自動改成非隔離。** worktree 建不起來（不是 git repo、位置被佔用、分支已在別處 checkout）時，
BAT 不建分頁、以 exit `7` 結束。塔台把原因告訴使用者，由使用者決定排除原因後重派，或明確同意改非隔離派工；yolo 下同樣暫停等人。

**為什麼不自動退回非隔離？** 這和 `runtime-dispatch.md` § 降級鏈 的「環境降級靜默進行」剛好相反，理由是降級的代價不同：
一般工單降級成剪貼簿，Worker 還是在同一個主 checkout 做同一件事，只是多一步人工；隔離工單降級成非隔離，
Worker 會**直接改主 checkout**——使用者選擇隔離，往往正是因為有別的工單同時在跑。這不是「換一條路做同一件事」，而是換了一件事，所以要人決定。
同理，舊 BAT 不認得 `--isolation`（exit `1`）時，隔離工單也**不走**降級鏈（`--prompt` 改送、新終端、剪貼簿都會讓 Worker 落在主 checkout），停下來等使用者。

> 派工命令、stdout 證據行、exit `7` 與舊 BAT 的處理以 CT 的 `auto-session.md` § worktree 隔離派工 為準；
> Worker 端規則以 `ct-exec/SKILL.md` § Worktree Isolation 為準。本節只講設計理由。

### 等 Worker 真的起來：`--wait-started`（v5.6.0）

helper 建好 PTY 就回 exit `0`，啟動指令約半秒後才寫進分頁——所以 exit `0` 只代表「分頁在」，不代表 Worker 起來了（BAT BUG-151）。
BAT `>= 0.7.0-pre.6` 讓 claude 的 `SessionStart` hook 回報「已啟動」，CT v5.6.0 據此在派工命令最後加 `--wait-started 30000`：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR\\bat-terminal.mjs" \
  --notify-id "$BAT_TERMINAL_ID" --workspace "$BAT_WORKSPACE_ID" \
  --cwd "<專案根目錄>" --mode <yolo|ask|off|on> [--interactive|--no-interactive] \
  --agent default --skill ct-exec --workorder <工單 ID> [--isolation worktree] --wait-started 30000
```

（示意；完整參數表與條件以 CT `auto-session.md` 為準，不得照抄派工。`<工單 ID>` 是含前綴的完整 ID，v5.14.1（v6：v6.0.0-beta.6）起塔台端範本也這樣寫，理由見 `work-order-lifecycle.md` § 回報與通知用完整工單 ID。）

- **值固定、不開設定**：`30000` 是 BAT 的建議值，只影響派工那一次 helper 等多久，所以 CT 不為它新增 config。
- **一定帶 `--notify-id`**：BAT 只讓塔台查自己派出的 Worker，`--wait-started` 少了它就是用法錯誤——這和〈範圍權杖與分頁角色〉是同一套最小權限。
- **只用在派工**：`--close-worker`、`--set-role`、`--worktree-status` 不帶；降級成 `--prompt` 派工時也不帶。
- **不帶時完全不變**：BAT 契約保證不帶參數時輸出與 exit code 都和以前一樣，所以舊 BAT 降級後的路徑就是 v5.5.1 的路徑。

四種結果怎麼讀、exit `8` 為什麼不能重派、舊 BAT 怎麼自動退回，見 `runtime-dispatch.md` § Worker 啟動確認。

> 參數、四種結果、`started:` 行解析與舊 BAT 降級以 CT 的 `auto-session.md` § Worker 啟動確認 為唯一權威；
> BAT 端契約以 BAT `docs/agent-guide/worker-launch-confirmation.md` 為準。本節只講設計理由。

### Helper 用哪個 node：`BAT_HELPER_NODE`（v5.2.1）

v5.2.1 起，所有 BAT helper 呼叫（派工、Worker notify、回收分頁、角色宣告）都以 `"${BAT_HELPER_NODE:-node}"` 執行。
本機沒有這個變數就用 `node`，行為與先前相同；遠端分頁（WSL／SSH／Docker）則由 BAT 注入它自帶的 bundle node 路徑——
因為遠端的 login shell 可能重設 PATH、找不到 `node`，helper 還沒開始就失敗。
安全面上，執行檔只能是這個變數的值或字面 `node`，不得換成其他執行檔（規則見 CT 的 `auto-session.md` § 執行方式「Node 解析」、§ 安全邊界）。

---

## 權限與分頁角色

### 範圍權杖與分頁角色（v5.2.4；v5.2.5 補面板與分頁描述）

BAT `>= 0.7.0-pre.1` 把本機分頁的 `BAT_REMOTE_TOKEN` 換成**分頁專屬**的範圍權杖（遠端分頁早就是如此）。變數名、helper 的讀法、CT 的呼叫方式都沒變，
變的是「這把權杖能做什麼」：BAT 依分頁角色決定 helper 權限。CT v5.2.4 只改文件與失敗提示，正常流程不變。

**角色只看一個變數。** 分頁環境裡**有沒有** `BAT_TOWER_TERMINAL_ID` 就決定了它是什麼：

| 分頁 | 判定 | 能做的事 |
|------|------|---------|
| 塔台分頁（含使用者自己開的一般分頁） | 沒有 `BAT_TOWER_TERMINAL_ID` | 派工、`--close-worker`（只關自己派出的）、`--set-role`（只設自己） |
| Worker 分頁 | 有 `BAT_TOWER_TERMINAL_ID` | 只能 `bat-notify` 給綁定的那個塔台 |

這個變數本來就是派工時才注入、只給 Worker 用來知道「要通知誰」（見上方〈兩組環境變數，兩個角色〉），所以它天然就是「這個分頁是被派出來的」的標記。
BAT 拿它做最小權限：Worker 的工作只需要回報自己的塔台，其他能力本來就不該有。CT 的正常流程全在表內——塔台只在自己分頁派工、回收、宣告，
Worker 只回報自己的塔台——所以 CT 不需要改任何呼叫。

**塔台要在一般分頁啟動。** 在 Worker 分頁裡啟動塔台，派工、`--set-role`、`--close-worker` 都會 exit `1`。
塔台不會因為看到這個變數就拒絕啟動，也不預先跳過呼叫——照常呼叫，失敗走既有規則。理由同 `runtime-dispatch.md` § 降級鏈 的「先送、失敗才降級」：
權限是 BAT 的事實，由 BAT 回答最準，塔台不另寫一份可能與 BAT 脫節的判斷。

**`Forbidden`／`RECOVERY_PENDING` 只用來挑提示。** 判斷仍然只看 exit code：派工走降級鏈、`--set-role` 記為未設定、`--close-worker` 照它的 exit code 表；
不重試、不改用其他方式，`RECOVERY_PENDING`（BAT 重開後 Recovery 提示還沒回答時派工被拒，BAT 保證沒有建出分頁）也**不自動重派**。
stderr 含這兩個字時，只是降級訊息**多一句原因提示**，告訴使用者該去哪裡處理（換到一般分頁啟動塔台；先在 BAT 視窗回答 Recovery 提示再派工）。
**6.15.0：回答後重派仍被擋就停。** 使用者回報已回答 Recovery 提示之後，塔台只重派一次；那一次仍是 `RECOVERY_PENDING` 就停下，請使用者再看一次 BAT 視窗——
找不到提示時結束 BAT 再重開後告訴塔台，或自己在 BAT 開 Claude 分頁執行 `/ct-exec <工單 ID>`。理由：使用者說「答了」而 BAT 還是擋，表示問題不在塔台這一端，
一直重派只會重複同一個失敗。BAT 0.8.5-pre.5 起的錯誤訊息會指出提示在第一個 BAT 視窗；「找不到就重開 BAT」對所有版本都適用。
這與 `runtime-dispatch.md` § 成功判讀 的「信機器語意」不衝突：stderr 字串**不參與判斷**，只決定給人看的那一句話；
它也是降級鏈「靜默降級」的例外，道理和「BAT 版本舊必須明示」相同——這是使用者能修的狀況，靜默帶過等於把它藏起來。
不自動重派是因為 Recovery 提示要使用者做選擇，答完之前重派只會再被拒一次；答完之後要不要派，也是使用者的決定。

**權杖的值不外流。** 權杖現在代表的是**某一個分頁**的權限，不是大家共用的 server token，也不能假設它是。所以它的值不得在分頁間複製，
也不得寫進日誌、工單、回報區、剪貼簿或決策日誌；需要記錄時只寫「已設定」。helper 自己從環境變數讀取，CT 從來不需要經手它的值。
Worker 在回報區記錄 BAT 證據時同樣只寫「已設定」；Worker 分頁的權杖本來就只允許 `bat-notify` 給綁定的塔台，
這正是 Worker 收尾唯一需要的能力，所以 `ct-exec`／`ct-done` 的通知呼叫不必改。

**面板與對使用者的稱呼（v5.2.5）。** 在 Worker 分頁啟動的塔台，狀態面板 BAT 欄位直接顯示 `不可派發（Worker 分頁）`；
v5.2.4 的寫法是「可派發」後面加註「無法派工」，字面自相矛盾，v5.2.5 改成單一值。判定一樣只看 env，不為了填欄位另跑掃描。
同一輪也規定：塔台對使用者提到某個分頁時，用使用者在 BAT 上看得到的**分頁標題**（`<Agent 顯示名> · Tower`、`<Agent 顯示名> · Worker · T####`，使用者改過名就以使用者看到的為準），
不用 terminal ID——UUID 是給機器對帳用的（日誌、狀態檔、證據欄位、helper 參數），使用者在畫面上找不到它。

**受限 Worker 與面板「▶ 執行」（v6.5.0，BAT `>= 0.8.1-pre.8`）。** BAT 面板「▶ 執行」開出的 Worker 分頁，從這版 BAT 起和塔台派工相同（hooks、MCP、`agentKind`、Worker 分頁標題）。
工作區只有一個已宣告的塔台時，BAT 把分頁綁定到那個塔台：Worker 會通知、塔台收單時查得到、可以關分頁。沒有塔台或有多個塔台時，BAT 開的是**受限 Worker**：沒有 `BAT_TOWER_TERMINAL_ID`，env 看起來和一般分頁一樣，但寫入類的 helper 都會被拒（`Forbidden`）。
CT 不另外判斷這種分頁（`bat_whoami` 的 `restricted` 只當診斷）：`ct-exec` 少了 `BAT_TOWER_TERMINAL_ID` 就不通知、給手動訊息；在這種分頁開塔台，結果和在 Worker 分頁開一樣。
宣告被拒時面板 `分頁標題` 記 `未設定（宣告失敗）`，stderr 含 `Forbidden` 時記 `未設定（Worker 分頁）`（6.5.0 起；原本寫成 `不支援（BAT 太舊）`，但被拒的原因不是 BAT 太舊）。

**面板派出的 Worker 帶不帶模式（v6.5.2）。** 6.5.0 的 BAT 面板不設 `CT_MODE`，Worker 只能照 `ask` 收尾。聯合驗收時看到一個落差：CT 一處寫「面板 Worker 會通知」，
`ct-exec` 卻只說 `ask` 給手動訊息，Worker 照後者做，塔台輸入框什麼都沒出現。6.5.2 把兩邊對齊，並配合 BAT 的修正：

- BAT `0.8.2-pre.3` 起，綁定唯一已宣告塔台的面板 Worker 會帶那個塔台宣告的模式（yolo 另帶不互動旗標，和塔台派工一樣）。Worker 照一般派工收尾，yolo 塔台會自動收到完成通知。
- 沒有模式時（較舊的 BAT、受限 Worker、塔台沒宣告模式、PTY 已不在而重建的分頁）Worker 照 `ask` 收尾：有通知變數就照常跑通知、不加 `--submit`，
  訊息會預填在塔台輸入框，使用者按 Enter 就送出；通知失敗或根本沒有通知變數（受限 Worker）才給一行手動訊息。

為什麼選「預填」而不是只給手動訊息？手動訊息要使用者自己複製到塔台分頁，預填只要按一下 Enter；而 `ask` 本來就不准自動送出，預填不違反這一點。

**舊 BAT 不受影響。** BAT `< 0.7.0-pre.1` 沒有分頁角色限制，不會出現 `Forbidden` 或 `RECOVERY_PENDING`，行為與 v5.2.3 相同。

> 權杖、角色、`Forbidden` 與 `RECOVERY_PENDING` 的確切規則與提示文字以 CT 的 `auto-session.md` § BAT 內部終端路由 › 範圍權杖與分頁角色 為準；
> 分頁怎麼稱呼見同檔 § 對使用者描述分頁；面板 BAT 欄位見 `memory-protocol.md` § 塔台狀態面板。本節只講設計理由。

---

## Worker 執行與通知

Worker 收尾的順序是**先寫最終狀態與回報區、commit 工單，最後才 notify**（`work-order-lifecycle.md` § Phase 4、§ BAT Notify；v5.7.0 起隔離與非隔離工單同一個順序，`ct-done` 也在 notify 前 commit 工單檔）。
通知走 `bat-notify.mjs`，目標是派工時注入的 `BAT_TOWER_TERMINAL_ID`；訊息是固定格式（`T#### 完成`／`部分完成`／`需要協助`；yolo 另有執行中的 `T#### 提問`，v5.5.0，見 `work-order-lifecycle.md` § yolo 提問通道）。
`CT_MODE=on` 只預填到塔台輸入列，`yolo` 預填並自動送出（`--submit`）；`ask`／`off`（含缺值）不加 `--submit`，顯示要手動帶回塔台的確切訊息。
v6.5.2 起，`ask`（含缺值）而有通知變數時也照常跑通知、只是不加 `--submit`，訊息預填在塔台輸入列，失敗才給手動訊息（理由見上方〈面板派出的 Worker 帶不帶模式〉）；`off` 照舊只給手動訊息。

**訊息與 `--source` 一律用工單完整 ID（v5.13.1／v6.0.0-beta.4）**：上面的 `T####` 是訊息種類的名稱。BAT 用 `--source` 比對 Worker 分頁登記的工單——
塔台派 `--workorder LB-T0184`，分頁登記的就是 `LB-T0184`；Worker 若送 `--source T0184`，BAT 對不上，那個分頁標不了 Done，
使用者一次關掉已完成的 Worker 分頁時也就漏了它。CT 判定這是自己範本的缺陷（範本原本只寫 `T####`），修在 CT 這邊，不請 BAT 另加備援比對。
三層修法（範本、Worker 送出前比對、塔台缺前綴容錯）與塔台容錯為什麼保不住 BAT 標 Done，見 `work-order-lifecycle.md` § 回報與通知用完整工單 ID。

通知只是「叫塔台來讀檔」：回報內容一律在工單檔裡，訊息本身不帶細節。所以 notify 失敗時工單已是最終狀態，
使用者把 Worker 顯示的固定訊息帶回塔台即可收單（`runtime-dispatch.md` § Worker 端的回報降級）。

**塔台在等你時，通知會先排隊（BAT `>= 0.7.3-pre.8`；CT v6.0.0-beta.11 Beta 補註）。** 塔台停在權限對話框、AskUserQuestion 或 elicitation 時，
Worker 通知會延後送進塔台輸入框，塔台分頁縮圖顯示「待送通知 N」，塔台離開等待後才依序送出。更舊的 BAT 會直接送出，
yolo 的 `--submit` 帶的 Enter 就可能替你回答塔台正在問的題目（BAT BUG-196）。CT 的判讀不變：晚到的 `完成` 照常收單、晚到的 `提問` 照提問規則處理。
限制：沒有 BAT hooks 的分頁（`blockedDetection: none`，例如啟動參數帶 `--settings`）判斷不出等待、照舊直接送；每個塔台最多排 8 筆，第 9 筆 helper exit `1`，
走一般的通知失敗備援；遠端分頁要遠端 bat-server 也升級。權威：CT `yolo-mode.md` § Worker 向塔台提問 › 塔台端、§ BAT / Worker 版本相容，`auto-session.md` § Worker 完成自動通知。

---

## 收單後回收 Worker 分頁（v5.1.0；v5.3.0 補隔離工單）

BAT 派工讓開 Worker 不再費力，代價是分頁會一直累積：一個 PLAN 跑完，分頁列上留著一排早已收單的 Worker。
v5.1.0 新增 `worker_auto_close`，讓塔台在收單之後請 BAT 收掉該單的 Worker 分頁。本節只講設計理由；
選項值域見 CT 的 `tower-config.md` § 可用選項，指令、完整 exit code 表與參數防注入規則見 `work-order-system.md` § 回報處理流程、`auto-session.md` § 安全邊界。

**預設關閉。** `worker_auto_close` 預設 `off`，使用者明確設成 `done` 才生效；`off` 時收單流程與 v5.0.9 完全相同。
關分頁會讓裡面的輸出從畫面上消失，這種動作該由使用者選擇開啟，而不是預設替他決定。

**只回收沒有東西要看的單。** 下列條件全部成立才回收：`worker_auto_close: done`、工單 `DONE`、本次不 Renew、`BAT_SESSION=1`。
`PARTIAL`／`BLOCKED`／`FAILED` 一律不回收——這些單的分頁裡還有使用者或塔台要回頭看的東西：錯誤輸出、卡住的位置、Worker 留下的說明。
需要 Renew 的單也不回收，因為還有下一輪要接著做。只有乾淨結束的 `DONE`，分頁才真的用完了。

**收單之後才動手，並留一段延遲。** 回收發生在塔台輸出「已確認完成」**之後**，是收單的附帶動作，不是收單本身。
`worker_close_delay`（`0`–`300` 秒，預設 `10`）讓分頁在消失前多留一段時間。延遲期間 Worker 還在輸出**不會**取消回收——agent 回報之後常再印幾秒收尾，拿輸出當取消條件，回收常會被這段收尾輸出取消掉；只有使用者在那個分頁輸入才取消，因為那代表人還在用它（切換分頁時終端自動送出的回應不算輸入）。延遲到期後 BAT 再等分頁連續安靜 5 秒才關，最多再等 60 秒，仍在輸出就放棄、留下分頁。（v5.12.1 對齊 BAT T0545；定義以 CT 的 `tower-config.md` § 可用選項 為準。）

**歸屬由 BAT 判定。** 「這張單的 Worker 是不是本塔台派的」由 BAT 回答（找不到／不是你的），塔台不追蹤 terminal ID。
這延續 `concepts.md` § Worker 無狀態、塔台有狀態 的分工：塔台持有的是進度與決策，終端分頁是 BAT 的 runtime 物件，
由持有它的一方回答最準確；塔台若自己記一份 terminal ID，就多了一份可能與實際分頁脫節的狀態。

**只看 exit code。** 延續 `runtime-dispatch.md` § 成功判讀 的原則——信機器語意，不信給人看的文字。exit code 只需分成三類：

- **靜默**：回收已排定，或找不到分頁（必要時提示一次手動關閉）
- **一行回報、不重試**：分頁不是本塔台派的、對象不唯一、或分頁正忙
- **BAT 不支援或連線失敗**：一行警告，同一 session 不再重試

🔴 **回收失敗不影響收單。** 不論 exit code 為何，都不回寫工單、不改變下一步的判斷；YOLO 下也不計入斷點 B、不觸發任何斷點。
工單已經 `DONE` 是事實，不會因為一個分頁沒關掉而改變；讓附帶動作的失敗反過來影響收單或 YOLO 的健康判定，就是因果倒置。

**舊版 BAT 是可接受的失敗。** BAT 不支援 `--close-worker` 時，一行警告後照常收單，塔台不預先判斷 BAT 版本。
理由與 `runtime-dispatch.md` § 降級鏈 的「先送、失敗才降級」相同：直接送出、看 exit code，就完全不需要判版。

**隔離工單：分頁先關，worktree 留著（v5.3.0）。** 隔離工單回收時多帶 `--worktree keep`：只關分頁，worktree 與分支 `ct/T####` 留給合併。
等合併完成，才清掉 worktree（不強制刪除；worktree 裡有未提交變更就不刪、告知使用者），分支保留到使用者同意刪除。

**合併後清 worktree，為什麼改成直接手動（v6.5.2）。** 6.5.1 以前的主要寫法是 `--close-worker … --worktree remove`，但標準流程在收單時已經用 `keep` 把分頁關掉了；
`--close-worker` 要找的是「還開著的 Worker 分頁」，分頁不在就回 exit `3`（`NOT_FOUND`），worktree 一點都沒動。聯合驗收時塔台照備援寫法改用手動 remove 才清掉——
也就是說，標準流程裡主要路徑幾乎一定走不通。6.5.2 把兩者對調：分頁已在收單時關掉，就直接 `git -C "<主 checkout>" worktree remove "<worktree 路徑>"`（不加 `--force`）；
只有分頁還開著時，才用 `--close-worker … --worktree remove`。確切寫法以 CT 的 `merge-workorder.md` § 合併完成後清理 為準。
把「關分頁」與「刪 worktree」拆成兩個時間點，是因為兩者的前提不同：分頁在工單 `DONE` 時就用完了，worktree 卻要等成果進了 `main` 才真的沒用。
還有第三個值 `--worktree archive`，會把分支改名為 `ct-archive/T####`——**合併前不得使用**，否則合併要找的分支就不見了。
非隔離工單**不帶** `--worktree`，指令與行為和 v5.2.6 完全相同。

> 隔離工單的回收指令以 CT 的 `work-order-system.md` § 收單後回收 Worker 分頁 為準；合併後清理以 `merge-workorder.md` § 合併完成後清理 為準（v5.3.1 補：ff 之後整合 worktree `switch --detach`，不再佔著 `ct-merge/T####`——分支被某個 worktree checkout 時 `git branch -d` 會被拒，使用者同意刪分支時才刪得掉）。

### 重派前回收舊 Worker 分頁（v5.12.0）

收單回收處理的是「單做完了」；還有一種分頁會留下來：同一張工單**再派一次**的時候。yolo 提問逾時走備援、`BLOCKED`／`FAILED` 之後 Renew、
使用者停掉首派的 Worker 要求重來——這些情況塔台都是派一個**新的** Worker（不對舊分頁送按鍵），舊分頁就還開著。

**問題在收尾才浮現（BAT BUG-170）。** 同一個塔台、同一張工單有兩個 Worker 分頁時，新 Worker `DONE` 後的收單回收找到兩個候選，
BAT 拒絕猜，回 exit `5`（`AMBIGUOUS`）——兩個分頁都得使用者手動關。BAT 的「已回報」標示也以「同塔台、同工單」比對，舊分頁跟著標成 `✓`，看起來像剛完成。
與其在收尾時處理「不知道該關哪個」，不如在源頭就不讓兩個並存：**重派之前先關舊的。**

**用的是同一支 `--close-worker`，BAT 不用改。** 差別只在時機與延遲：派工之前呼叫、`--delay-ms 0`，隔離工單照樣加 `--worktree keep`
（worktree 與分支 `ct/T####` 留給新 Worker 沿用）。不會關錯分頁，是因為 BAT 在**呼叫當下**就鎖定唯一的候選分頁，之後新派的 Worker 分頁不在其中；
`--delay-ms 0` 也不是立刻殺掉——BAT 仍等舊分頁連續安靜 5 秒（最多再等 60 秒），這段時間使用者在舊分頁打字就會取消。

**不論結果都照常派工。** 回收是重派的前置清理，不是重派的前提：

- exit `0`（已排程）、`3`（找不到——使用者已經關了，或 BAT 重開沒還原）→ 直接派工
- exit `5`（對象不唯一）→ 一行提示使用者用分頁標題找到舊分頁手動關，照常派工
- exit `4`／`1`／其他 → 一行提示，照常派工；`1`（BAT 不支援或連線失敗）之後，這個塔台 session 的重派前回收與收單回收都不再嘗試——兩者共用同一個旗標

讓清理失敗擋住重派，就是讓附帶動作反過來決定主流程，和上一節「回收失敗不影響收單」是同一個道理。

**與 `worker_auto_close` 無關。** 設定是 `off` 也照樣回收（D094）。`worker_auto_close` 管的是「單做完要不要收分頁」這個偏好；
重派前回收管的是「同一張單不要同時有兩個 Worker」這個正確性問題，兩件事不能共用一個開關。

**三種情況刻意不回收**，各有理由：

- **`/ct-done` 補救派工**：補救的對象往往就是舊分頁停下來的現場，輸出可能正是要看的東西，所以保留（D094 由使用者決定）。
  代價是收單回收可能回 exit `5`，照收單回收的規則一行提示使用者手動關
- **研究單在原分頁「重讀工單」**：Renew 沒有派新 Worker，原分頁就是要繼續的那個 Worker
- **舊 BAT 不認得 `--wait-started` 時的去參數重派**：前一次根本沒建出分頁

> 適用條件、指令與 exit code 表以 CT 的 `work-order-system.md` § 回報處理流程 › 重派前回收舊 Worker 分頁 為唯一權威；BAT 端的介面以 BAT `CLAUDE.md`「Worker 分頁回收」節為準。

---

## 查詢通道：`--worktree-status` 與 BAT MCP（v5.3.0）

v5.3.0 之前，塔台想知道 Worker 的狀況只有一條路：讀工單回報區（以及事後查 `bat-scripts.log`）。BAT `>= 0.7.0-pre.2` 多了兩條**唯讀**的查詢通道：

| 通道 | 是什麼 | CT 用在哪 |
|------|-------|----------|
| `bat-terminal.mjs --worktree-status <工單 ID>` | helper 指令；回傳隔離 Worker 的 worktree 狀態（一行 JSON：分支、ahead／behind、變更檔、範圍外檔案、預測衝突、髒檔…） | 合併前判斷「塔台能不能直接合併」的資料來源 |
| BAT MCP（`mcp__bat__*`） | BAT 啟動的 claude／codex 分頁裡的一組 MCP tool：自己是誰、列分頁、分頁狀態、讀輸出、等狀態改變、worktree 狀態；BAT `>= 0.7.0-pre.7` 另有 `bat_wait_question`（Worker 等答覆）與 `bat_list_questions`（塔台讀題）（CT v5.7.0） | 選用；目前沒有規則必須用 |

**唯讀是刻意的。** BAT 不 checkout、不 merge、不 commit——它只提供信號，合併由塔台決定、由合併工單執行
（理由見 `work-order-lifecycle.md` § worktree 隔離與合併工單）。

**`--worktree-status` 什麼時候查，看 BAT 版本。** 舊 BAT（`< 0.7.0-pre.4`）只查**執行中**的 Worker 分頁；隔離工單收單時以 `--worktree keep` 關掉分頁之後，BAT 就查不到了，
所以要先查、再回收。BAT `>= 0.7.0-pre.4`（CT v5.4.0+）回收後也查得到，不必搶在回收前查。新版的回傳多一個 `source` 欄位，標明資料從哪裡來：
`live` 是分頁還在執行；`exited` 是分頁已關，BAT 還留著它的結束紀錄（有時間與筆數上限，且只在記憶體裡，BAT 重開就沒了）；
`git` 是連結束紀錄都沒有，BAT 從塔台分頁開啟時所在的 repo 依分支 `ct/T####` 找回來。
塔台照樣不預先判斷 BAT 版本：成功回傳**有** `source` 才當新版，這個 session 還沒看過帶 `source` 的回傳就照舊版處理——先查、再回收。
不管哪一版，查不到（舊 BAT 分頁已關、不是本塔台派的、分支已改名或刪除、BAT 太舊）就改用 git 在主 checkout 直接算同樣的欄位，
**查不到的欄位一律視為該條判準不通過**——資料缺漏時偏向派合併工單，而不是偏向直接合併。
（v5.4.0；查詢時機與 `source` 的規則以 CT `merge-workorder.md` § 合併判準資料來源 › 查詢時機與資料來源 為準。）

**「回收後也查得到」不等於「合併後也查得到」（v5.6.1）。** `source: git` 的 `base` 是分支與 `main` 的 merge-base；
分支一旦合併，merge-base 就是分支自己的 `head`，於是 `ahead 0`、`changedFiles []`——原始派工 base 與變更清單都看不到了（T0166 實測）。
所以五條判準一定要在合併**之前**取；合併後再查，只能確認分支已經併入（CT `merge-workorder.md` § 查詢時機與資料來源）。

**MCP 範圍跟著分頁權杖走。** Worker 只能查自己（另可讀綁定塔台的 metadata，不能讀塔台輸出），塔台可查自己與自己派出的 Worker；
不在範圍內回錯誤，不是空結果。這和〈範圍權杖與分頁角色〉是同一套最小權限。判斷只看 tool 結果的 `isError`，摘要文字不參與——
與 helper 只看 exit code 同一個原則。有些 client（例 Claude Code）只把錯誤文字（例 `NOT_OWNER`）顯示給 agent、看不到 `structuredContent`；
這不影響判斷——看的仍是「是不是錯誤結果」，code 只用來挑給使用者的提示文字（v5.3.1 補記）。
連 code 都取不到（錯誤文字裡也認不出已知的 code）時，改走同功能的 helper CLI，以 helper 的結果為準——真的是範圍或權限錯誤，
helper 也會以非 0 的 exit code 拒絕；同一個 tool 不重試（v5.3.2，以 CT `auto-session.md` § BAT MCP 唯讀 tool 的降級鏈為準）。

**降級鏈：MCP → helper CLI → 檔案。** MCP tool 不存在或回 `UNSUPPORTED`／`CONNECT_FAILED`，就改用同功能的 helper；
沒有對應 helper 的查詢，就回到讀檔案（工單回報區、`bat-scripts.log`）。**目前沒有任何 CT 規則必須用 MCP**——
所有流程都能只靠 helper 與檔案完成，MCP 只是較省事的通道。所以舊 BAT 或在 Settings 關掉 BAT MCP 的使用者，行為與 v5.2.6 相同。
斷點 D（v5.5.0）是唯一只能用 MCP 的項目，但它不是必要流程：MCP 不可用時它不啟用，其他流程照常（見下一節）。

**`agentStarted`（v5.6.0，BAT `>= 0.7.0-pre.6`）。** `bat_get_state`／`bat_wait`／`bat_list_terminals` 的回傳多一個 `agentStarted`：
`true` 是該分頁的 claude 已執行 `SessionStart`（get-state／wait 另回 `agentStartedAt`）；`false` 是 BAT 注入了 hooks、但還沒收到；
`null` 是**無法判定**（codex、自訂 CLI、hooks 被關閉……），**不得當成啟動失敗**。`bat_wait` 也多了 `until: 'agent-started'`。
v5.8.0 起（BAT `>= 0.7.0-pre.9`），codex `>= 0.163.0` 的分頁也有信號：codex 自己送的第一個 OSC 7501 → `true`，之前 `false`；
`null` 只剩較舊或版本確認不到的 codex、自訂 CLI 等（見下一節〈codex 也看得到了〉）。
它是 Worker 啟動確認的選用查詢通道：派工當下的判讀看 helper 的 `--wait-started` 結果，MCP 不可用就不查——
所以「沒有 CT 規則必須用 MCP」仍然成立。

**問答的兩個 tool（v5.7.0，BAT `>= 0.7.0-pre.7`）。** `bat_wait_question` 讓 Worker 長輪詢自己問的題目，不能用時有 helper `--wait-answer`；`bat_list_questions` 讓塔台讀題，不能用時塔台改讀工單 `### 待塔台決策`。問答的**寫入**（提問、取消、答覆）沒有 MCP tool，只走 helper——BAT MCP 全部唯讀的原則不變。所以這兩個 tool 也不是必要條件（`work-order-lifecycle.md` § BAT 結構化通道）。狀態回傳另多一個 `pendingQuestions`（該 Worker 的待答題數），沒有這個欄位就代表 BAT 太舊。

**session 名稱與塔台清單（v5.9.0，BAT `>= 0.7.1-pre.1`）。** `bat_whoami`／`bat_list_terminals`／`bat_get_state` 多兩個鍵：
`claudeSessionName`（ListAgents 上的名稱）與 `claudeSessionId`。兩條讀法要記住：**鍵不存在 = 舊 BAT**，不要當成 `null`；
`claudeSessionId: null` **不代表沒有 session**（可能只是 hook 還沒回報）。這和 `pendingQuestions`「沒有欄位就代表 BAT 太舊」是同一種判讀。
`bat_list_terminals` 的 `scope` 也多了 `towers`：已宣告的塔台可以列出同一個 BAT 裡**所有工作區**的塔台。這是 BAT 特意放寬的範圍，
所以收得很緊——只給已宣告的塔台、每列只有識別用的欄位（工作區名稱、session 名稱、狀態），讀不到對方的輸出或狀態細節（仍是 `NOT_OWNER`）。
它只有一個用途：跨 session 選收件人的第 2 步（`advanced-patterns.md` § 跨 session 通知對方塔台）。舊 BAT 回 `INVALID_ARGS`，跳過即可；
helper 沒有對應的查詢，所以這一步只能用 MCP——它也不是必要流程，找不到就回到「請使用者轉交」，「沒有 CT 規則必須用 MCP」仍然成立。

> tool 清單、錯誤碼與範圍以 CT 的 `auto-session.md` § BAT MCP 唯讀 tool 為準（問答兩個 tool 的參數與欄位在 CT `yolo-mode.md` § Worker 向塔台提問 › BAT 通道）；`--worktree-status` 的指令、exit code 與 JSON 欄位以
> `merge-workorder.md` § 合併判準資料來源 為準。本節只講設計理由。

---

## 斷點 D：塔台看得到 Worker 在等人（v5.5.0；v5.5.1 補 BAT 版號；v5.6.0 更新已知限制；v5.7.0 補 `tower`；v5.8.0 補 codex 的 `input`）

Worker 停在等人回答——權限確認、AskUserQuestion、MCP 表單（elicitation）——從外面看，和「還在工作」或「已經閒置」很難分。
BAT `0.7.0-pre.4` 起用 claude 的 hooks 回報這個狀態：MCP 查到的分頁 `state` 多一個 `blocked`，另帶 `blockedReason`（`permission`／`question`／`elicitation`）
與 `blockedSince`；每個回傳也都帶 `blockedDetection`，說明這個分頁有沒有在回報。CT v5.5.0 用它定義斷點 D。

**它做什麼。** 塔台查到 Worker 分頁 `blocked`，就用分頁標題告訴使用者「`<分頁標題>` 在等你回答（原因：`<blockedReason>`）」，請使用者自己到那個分頁處理。
yolo 下這是**異常偵測**：yolo Worker 有問題應該問塔台（`work-order-lifecycle.md` § yolo 提問通道），停在等使用者，代表它用了提問工具、
碰上 MCP 表單或權限提示；塔台記入 YOLO 歷程，但**不暫停**其他流程。非 yolo 下只是告知。

**它刻意不做什麼。**

- **不代答、不送按鍵**：對 Worker 分頁寫入輸入，等於替使用者回答；答案只能由使用者自己給。
- **不當成失敗**：不重派、不 Renew、不計入斷點 B；同一次等待（同一個 `blockedSince`）只告知一次，不重複催促。
- **不輪詢**：不開背景監看，只在塔台本來就在看這個 Worker 時（使用者問進度、等回報、Renew 或重派前）順手看一眼。
- **只走 MCP**：沒有對應的 helper CLI。MCP 不可用、或回傳沒有 `blockedDetection`（舊 BAT）→ 斷點 D 不啟用，其他流程照常。
  所以它是唯一只能用 MCP 的項目，卻不違反上一節「沒有 CT 規則必須用 MCP」——它不是必要流程。

**`blockedDetection: none` 的意思。** 這個分頁沒有在回報 hook 或 OSC 7501（較舊或版本確認不到的 codex Worker、關閉 BAT MCP、自訂參數已含 `--settings`、raw command 派工等），
永遠不會回 hook 的三種原因（`permission`／`question`／`elicitation`），也不會回 codex 的 `input`。所以它的 `idle` **不能**解讀成「沒有在等人」——只是看不到而已。
v5.6.1 以前這裡寫成「永遠不會回 `blocked`」；BAT `0.7.0-pre.7` 多了下面的 `tower`，它不靠 hook，所以 v5.7.0 改成現在的說法；v5.8.0 再補上 `input`。

**為什麼不能在 BAT 的 Claude 啟動參數放 `--settings`（v6.0.0-beta.10 Beta 條文）。** 帶了它，BAT 就不注入自己的 hooks：
上面說的 blocked 偵測變成 `none`，`--wait-started` 只會回 `started: unknown`，`claudeSessionId` 也一直是 `null`（收單補記 session id 補不到）。
要換 skill 組合，改用專案 `.claude/settings*.json` 的 `skillOverrides`／`enabledPlugins`；同一工作區的塔台與 Worker 共用啟動參數，
所以「塔台、Worker 各帶一份 `--settings`」在 BAT 下不成立（BAT D197）。權威：CT `auto-session.md` § Claude 啟動參數不得放 `--settings`。
v6.0.0-beta.11 Beta 補了第二個理由：BAT `>= 0.7.2-pre.8` 起工作區列表的「等待你回應」⚠️ 用的也是這些 hooks，帶 `--settings` 的分頁不會出現 ⚠️；
BAT `>= 0.7.3-pre.8` 起塔台等使用者時保留 Worker 通知（見 § Worker 執行與通知）也會因此失效。兩項都是 BAT 的畫面與送出時機，不影響 CT 判讀。

**codex 也看得到了（v5.8.0，BAT `>= 0.7.0-pre.9`）。** codex `>= 0.163.0` 會自己在終端送一段 OSC 7501（`state=idle|working|blocked`），
BAT 只讀、不改輸出，據此把分頁記成 `blockedDetection: osc`；`state=blocked` 就回 `blocked`、`blockedReason: input`、`source: 'osc'`。
CT 把 `input` 和 hook 的三種原因並列為「等使用者的原因」，處理完全相同：只以分頁標題告知、不代答、不送按鍵、不暫停流程、同一次等待只告知一次。
三個設計重點：

- **為什麼只有一個 `input`，不分權限或提問**：codex 的 OSC 7501 本身不分種類（核准提示、Plan mode 提問、elicitation 都是 `blocked`）。
  CT 本來就規定原因照原值顯示、不據此斷定是哪一種，所以多一個不分種類的值不必改邏輯。
- **為什麼使用者打字不會清掉 `input`**：hook 的原因是 BAT 從 claude 的事件推出來的，使用者輸入是很好的「已處理」信號；
  codex 則會在處理完後自己送下一個狀態，BAT 以 codex 的說法為準，避免在使用者打字但還沒答完時就誤清。代價是使用者答完、codex 還沒送轉換前，
  塔台可能再讀到同一次 `input`——「同一個 `blockedSince` 只告知一次」剛好吸收這個情況，不會重複催促。
- **優先序**：`exited` > hook 的原因／`input` > `tower` > `working`／`idle`。codex Worker 同時在等使用者和等塔台時，先回 `input`（使用者看得到的才需要告知），
  `input` 清除後塔台才會讀到 `tower`、去讀題答覆。`hook` 分頁不會因為輸出裡出現 OSC 7501 而變成 `osc`，兩種原因不會同時出現。

較舊的 codex、BAT 確認不到版本（例如 Windows 上 PATH 第一個是 npm 的 `codex.cmd`）、或舊 BAT（≤ `0.7.0-pre.8`）→ 仍是 `none`，CT 的行為和 v5.7.2 一模一樣——
這就是 v5.8.0 能在 BAT 發版前先改規則的原因：舊環境的「降級」就是現行行為。

**`blockedReason: tower` 不是斷點 D（v5.7.0，BAT `>= 0.7.0-pre.7`）。** Worker 經 BAT 結構化通道問了塔台、正在等答覆時，BAT 也回 `blocked`，原因是 `tower`。
它等的是**塔台**，不是使用者，所以塔台不告知使用者「在等你回答」，而是直接去讀題、答覆（`work-order-lifecycle.md` § BAT 結構化通道）——
就算漏收了 `提問` 通知，看到 `tower` 也照提問處理。它由 BAT 自己的問答紀錄判斷、和 `blockedDetection` 無關，codex Worker 也會出現。
Worker 同時在等使用者時，BAT 優先回 hook 的原因，那就照斷點 D 處理。使用者在 Worker 分頁打字不會清掉 `tower`；答覆、取消、過期或分頁結束才會。

**為什麼 `blockedReason` 要到 BAT `0.7.0-pre.5` 才準。** claude 對 AskUserQuestion 也會送出權限請求，BAT `0.7.0-pre.4` 因此把原因報成 `permission`，
滑鼠回答後也要等到該回合結束才清除（BAT BUG-150）。`0.7.0-pre.5` 起提問一律回報 `question`，用滑鼠或鍵盤回答後立即清除。
CT 的做法不因版本而變：原因照原值顯示、措辭中性、不據此斷定「是權限還是提問」。v5.5.0 寫規則時 BUG-150 的修正還沒發版，
這樣寫讓修正前後都不必改邏輯；v5.5.1 只補上版號。

**還看不到的情況。** 權限對話框以滑鼠允許或拒絕、elicitation 以滑鼠回答或逾時關閉，`blocked` 會維持到該回合結束；
claude 設定停用 hooks（`disableAllHooks: true`，或 managed 設定的 `allowManagedHooksOnly`）時：BAT `>= 0.7.0-pre.6` 會讀 claude 的 managed 與使用者設定檔，
讀得到就回 `blockedDetection: none`，塔台照 `none` 處理（`idle` 不代表沒有在等人）；專案設定等讀不到的層級，以及 `< 0.7.0-pre.6` 的 BAT，
仍回 `hook` 但沒有事件，等於偵測不到（v5.6.0 依 BAT pre.6 更新）。hook 的原因只支援 claude-cli Worker，codex 走上面的 `input`（v5.8.0）；
codex 卡在啟動前畫面（「Trust this folder?」「Hooks need review」）時不送任何序列，所以看起來是「沒起來」而不是 `blocked`；
BAT 重開或 headless server 重啟後，之前的 `blocked` 狀態會遺失，可能漏報一次（v5.5.1 補記；codex 分頁在 BAT 重開時會由重播內容補回，v5.8.0）。

> 觸發、處理、訊息格式與已知限制以 CT 的 `yolo-mode.md` § 斷點 D 為唯一權威；MCP tool 與回傳欄位見 CT `auto-session.md` § BAT MCP 唯讀 tool；
> BAT 端契約以 BAT `docs/agent-guide/blocked-state.md` 為準（codex 的部分另以 BAT T0621「介面契約」C-1–C-8 為準）。

---

## BAT 塔台面板讀取契約（v5.13.0／v6.0.0-beta.3；v5.13.1／v6.0.0-beta.4 對齊 BAT `0.7.1-pre.9`）

BAT 視窗裡的指揮塔面板（總覽、決策、臭蟲、待辦池、工單各頁）直接讀 CT 寫的檔：`_tower-state.md`、`_decision-log.md`、
`_bug-tracker.md`、`_backlog.md`、每張工單。這是分工原則的另一個方向——前面各節是 CT 呼叫 BAT 的介面，由 BAT 定；
這裡是 BAT 讀 CT 的檔案格式，檔是 CT 寫的，所以契約寫在 CT 這邊，並註明對照的是 BAT 哪一版的解析器。

### 為什麼頁面會空

最常見的原因不是格式錯，是**檔太大**。BAT 讀這些檔共用同一個讀檔函式，上限 512 KiB（524,288 bytes），超過就整檔不讀。
BAT `0.7.1-pre.9` 以前，麻煩在於大部分頁面**不報錯**；pre.9 起改成明說讀不到（v5.13.1／v6.0.0-beta.4 把契約對齊這一版）：

| BAT 頁 | 檔超過上限時：BAT `>= 0.7.1-pre.9` | 更舊的 BAT |
|---|---|---|
| 總覽 | 顯示讀不到塔台狀態檔（File too large） | 同左 |
| 決策、臭蟲、待辦池 | 顯示「無法讀取 <檔名>」，附 KB 數與 512 KB 上限 | 不報錯，清單是空的 |
| 工單 | 那一張仍列在清單，狀態 UNKNOWN | 那一張從清單消失，不提示 |

在更舊的 BAT 上，「沒有決策」和「決策日誌太大」在畫面上長得一樣，所以**頁面空了先量檔案大小**；pre.9 起畫面會直接說是哪個檔。
檔案不存在仍顯示空（那不是錯誤），512 KiB 上限也沒變。append-only 的決策日誌是最容易長大的一個。

### 400 KB 預算：比上限早一步提醒

CT 自己訂的預算是 400 KB（409,600 bytes），比 BAT 的上限低約 100 KB。差的這段是緩衝：塔台提示之後，
到使用者真的去收斂之前，通常還會再跑幾個 session、再寫幾筆決策，不該一提示就已經讀不到。

- **量位元組，不數字元**：中文一個字在 UTF-8 是 3 bytes，用字數估會低估將近三倍。bash `stat -c %s <檔>`；PowerShell `(Get-Item <檔>).Length`
- **何時量**：塔台啟動與 `*sync` 只量大小、不為此讀內容；超過預算印一行 ⚠️，超過上限印一行 🔴，都不阻擋
- **怎麼縮**：決策日誌照 CT `decision-log-system.md` § 收斂（設計理由見 `three-layer-arch.md` § `_decision-log.md`）；
  BUG／PLAN 索引靠 `*archive` 把終態單據移出熱區，下次 `*sync` 重建就變小；單張工單把長篇證據移到另一個檔、工單裡留連結。
  塔台不自動收斂——搬什麼、何時搬由使用者決定

**BAT 會報錯了，預算為什麼還留著（v5.13.1／v6.0.0-beta.4）**：兩個理由。第一，塔台不知道使用者裝的是哪一版 BAT，更舊的 BAT 超過上限仍會靜默變空，
提示不能只靠 BAT 那邊。第二，pre.9 的「無法讀取」只是讓問題**看得見**，那一頁照樣沒有內容；400 KB 預算的用處是在走到那一步之前先提醒。
所以檢查時機與輸出不分 BAT 版本照做，數字也沒動。

> **v6.11.0+**：BAT 在塔台分頁的 `bat_whoami` 回報 `ctReadLimitBytes`（BAT 對 CT 熱檔的讀檔上限，BAT `0.8.4-pre.1` 起放寬到 4 MiB）時，
> 預算改成「上限 × 0.75」（3 MiB）、收斂目標改成預算的一半；沒有回報時就是本節的 400 KB／512 KiB。為什麼、兩級怎麼判斷、已知限制，見 `preview-read-limit-budget.md`。

### 格式：人看起來一樣，解析器不一樣

契約其餘部分是各檔 BAT 依賴的寫法。共同的道理是：BAT 逐列讀 Markdown 表格，一行不是以 `|` 開頭又以 `|` 結尾，表格就在那裡結束；
格子裡的 `|` 會讓欄位錯位。嚴重度與優先級只認含 `High`／`Medium`／`Low` 的字串，只寫 🔴 的格子在 BAT 是 Unknown；`critical` 在 BAT `>= 0.7.1-pre.9` 的任何讀取路徑都算 High，更舊的 BAT 只在讀封存單據的 frontmatter 時這樣做。
`_tower-state.md` 則靠開頭的機器可讀摘要（見 `three-layer-arch.md` § Tower State）。這些寫法對人幾乎沒差，對面板是讀得到與讀不到的差別。

契約也規定 CT **不為了面板改單據的值**：BUG 狀態不新增值（CT 與 BAT 的 BUG 狀態一對一相同），單據 frontmatter 照舊可以寫 `critical`，
只有索引格子寫成 `🔴 High（critical）`。面板要多顯示什麼，是寫法的事，不是改資料的事。

> 大小預算、各頁表現、各檔 BAT 依賴的格式與值域對照，以 CT `memory-protocol.md` § BAT 塔台面板讀取契約 為唯一權威（對照 BAT `0.7.1-pre.9`：解析器仍以 pre.8 對照，pre.9 改的讀檔失敗提示與 `critical` 讀法依 BAT 通知）；
> 各檔的完整格式在該節列出的權威段。BAT 改了解析規則，以 BAT 的通知為準再改 CT。

> **v6.1.0+**：讀取契約升為**契約 v2**——v1 欄位全部保留、`summary_version` 不升，`_tower-state.md` frontmatter 另加 `bat_contract`、
> 待你決定（`U-n`）、待你執行（`A-n`）、提醒，BAT 新增的「待辦」分頁唯讀顯示；大小預算明寫含 frontmatter。見下一節 § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+）。

---

## BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+）

> 6.1.0 起屬正式版（6.1.0-pre.1 預覽時加入，已在 BAT 0.8.0-pre.3 的測試版上實機驗證）。本節是簡述與索引：為什麼這樣設計、怎麼用、實機驗了什麼，
> 詳見 `preview-bat-contract-v2.md`（預覽期間寫的專章，保留作為參考）；確切欄位、上限與訊息字樣以 CT `memory-protocol.md` § 契約 v2 欄位（唯一權威）
> 與 `auto-session.md` § 塔台分頁角色宣告 為準，本節不重抄。

**一句話**：塔台要你做的事，從「終端裡的一段話」變成「檔案裡的一筆資料」——CT 寫進 `_tower-state.md` 的 frontmatter，BAT 的「待辦」分頁唯讀顯示；
不用 BAT 的人也一樣，有東西在等你時，塔台每次回覆的最後一行都會重列一次。

| 概念 | 簡述 | 詳見 `preview-bat-contract-v2.md` |
|------|------|------|
| 為什麼 | yolo 下好幾個 Worker 同時回報時，塔台的提問與總結很快被後面的回合捲走 | § 為什麼：提問被後面的回合淹沒 |
| 寫什麼 | `bat_contract: 2`、`ct_version`、待你決定 `awaiting_user`（`U-n`）、待你執行 `user_actions`（`A-n`）、`reminders`、`next_ids.user`／`action`；工單另有 `waiting_user`。契約 v1 欄位不動、`summary_version` 不升 | § 欄位一覽：記住名字就好，寫法看權威節 |
| 什麼時候寫、什麼時候清 | 斷點 A／B-1／B-2／C／E 暫停、Worker 提問升級、塔台自己要你決定 → `U-n`；收單時的待實機項目 → `A-n`；你回答後由塔台移除並記決策日誌，BAT 從不改檔；依賴等你的工單先不派 | § 生命週期：什麼時候寫、什麼時候清 |
| 怎麼回答 | 一行 `U-3：B`、`U-3：<自由文字>`、`A-2：完成`、`A-2：失敗 <說明>`；待辦分頁送出的是同一行；塔台回一行確認。v6.1.1+：`A-2：失敗` 與塔台複查的實況不符時，塔台不開 BUG，改發一筆 `U-n` 請你裁示（不處理／開 BUG 追查／再發一筆 `A-n` 重驗）；要記回答而決策日誌還不存在時，塔台直接以初始模板建立再記 | § 回答：一行就好 |
| 回覆結尾重列 | 有待決或待執行項目時，塔台每次回覆的最後一行固定重列，任何終端都有 | § 回覆結尾重列：任何終端都有 |
| 開工宣告 | 先寫狀態檔，再 `--set-role tower --bat-contract 2`，讀輸出的 `bat-contract:`／`hooks:` 兩行；面板多 `BAT 契約` 欄（見上方 § 塔台分頁角色宣告） | § 開工宣告：先寫狀態檔，再告訴 BAT |
| 舊 BAT、非 BAT | 需要 BAT ≥ 0.8.0-pre.3；舊 BAT 只重送一次並印降級提示，非 BAT 終端不宣告，兩者都照寫欄位、照樣重列（見下方 § 版本對照表） | § 版本需求：舊 BAT、非 BAT 也能用 |
| 設定與檢查 | `user_inbox: off`、隱私、新欄位時間寫 `+08:00`、筆數上限、`check-frontmatter.py` 的 v2 檢查（`WARN` 層級） | § `user_inbox: off`、隱私、時區、筆數與自檢 |
| 驗了什麼 | 開工宣告與解析、舊 BAT 降級、待決與待執行的寫入／回答／移除、回覆結尾重列、通知保護、回合訊息卡都實機驗過；還沒驗的路徑另列 | § 已知未驗 |

流程圖照 `diagrams.md` § 21（現成 SVG 在專章 § 圖：CT 寫、BAT 讀、你回答）。使用者端怎麼操作，指向 `ct-help` § 與 BAT 協作（Working With BAT, v6.1.0+）。

6.8.0 起，設了 `project-prefix` 的專案，待決、待執行編號在給人看的文字寫成 `XX-U-48`、`XX-A-3`，狀態檔只在頂層多 `id_prefix`、`inbox_features` 多 `prefix`，編號欄位照舊短形；BAT 0.8.2-pre.9 起待辦分頁也顯示長形，更舊的 BAT 顯示短形、照常能回答；見 `preview-pending-ids-prefix.md`。

### 推薦項、放棄與暫停選單（v6.2.0+）

> 6.2.0 起屬正式版（6.2.0-pre.1 預覽時加入、pre.2 依實機驗收修正，已在 BAT 0.8.0-pre.4 的測試版上實機驗證）。本小節是簡述與索引，
> 詳見 `preview-inbox-recommended-dismiss.md`（預覽期間寫的專章，保留作為參考）；確切欄位、寫法與處理以 CT `memory-protocol.md` § 契約 v2 欄位（唯一權威），
> 回覆結尾提醒的頻率以 CT `control-tower/SKILL.md` § Output Style 為準，本小節不重抄。

**一句話**：塔台推薦哪個選項，寫成資料；不想選任何一個，也有一句話可以說。塔台暫停時改開選單，回覆結尾的提醒可以少印一點。

| 概念 | 簡述 | 詳見 `preview-inbox-recommended-dismiss.md` |
|------|------|------|
| 推薦項 | 排第一、說明結尾「（推薦）」、同一筆寫 `recommended`；BAT 0.8.0-pre.4 起顯示標記並預設選取 | § 推薦項：排第一、寫「（推薦）」、再寫一個欄位 |
| 放棄與略過 | `U-n：放棄`、`A-n：略過`（可附一句話）；放棄不套用任何選項、工單維持暫停；略過不是失敗，決策日誌記「未驗（使用者略過）」 | § 放棄與略過 |
| 批次 | `U-1、U-3：放棄 <原因>`；已經不在清單的編號略過、其他照做；不收萬用字元與範圍 | § 批次：一行列好幾個編號 |
| 能力旗標 | 狀態檔每次寫 `inbox_features: ["recommended", "dismiss"]`；契約仍是 2，不加進開工宣告 | § 為什麼不升契約 3：能力旗標 `inbox_features` |
| 暫停改開原生選單 | 沿用 `interactive-prompts`：先寫待決再開選單；1～3 個選項時最後一定有「放棄（停下等新方向）」，4 個時在「其他」打；沒有選項的題目用文字；Esc 是中斷，該筆照留、下一則回覆提醒；Codex 與契約不是 v2 的 BAT 用文字 | § 暫停改用原生選單 |
| 提醒頻率 | `pending_reminder`：`every`（預設，與 6.1.x 相同）或 `on-change`（只在 session 第一則、清單新增項目、你問待決、Esc 後那一則印）；回應 GitHub issue #1 | § 回覆結尾的提醒：`pending_reminder`（pre.2） |
| 新舊版本搭配 | 推薦標記與放棄控制項要 BAT ≥ 0.8.0-pre.4；搭 0.8.0-pre.3 時待辦分頁照常，在塔台的輸入框打 `U-n：放棄` 一樣有效（見下方 § 版本對照表） | § 新舊版本搭配 |
| 驗了什麼 | 推薦項、放棄與略過（含批次）、新舊版本搭配、選單與放棄項、Esc、競態、改用文字、`pending_reminder: on-change` 都實機驗過；Codex 塔台等仍未驗 | § 已知未驗 |

使用者端怎麼操作，指向 `ct-help` § 與 BAT 協作（Working With BAT, v6.1.0+）。

### 放棄只當原因、多選與確認行（v6.3.0+）

> 6.3.0 起屬正式版（6.3.0-pre.1 預覽時加入，pre.2、pre.3 依實機驗收修正確認行，已在 BAT 0.8.0-pre.8 上實機驗證）。本小節是簡述與索引，
> 詳見 `preview-dismiss-reason-multiselect.md`（預覽期間寫的專章，保留作為參考）；確切欄位、寫法與處理以 CT `memory-protocol.md` § 契約 v2 欄位（唯一權威）為準，本小節不重抄。

**一句話**：放棄就是放棄，新方向另外說；選項能同時成立的題目，可以一次選好幾個；塔台怎麼讀你的回答，每一筆都當場告訴你。

| 概念 | 簡述 | 詳見 `preview-dismiss-reason-multiselect.md` |
|------|------|------|
| 放棄附的文字只當原因 | `U-n：放棄 <文字>` 的文字照記、不照做，工單維持暫停；新方向用自由回答 `U-n：<文字>`（待辦分頁與選單的「其他」、在終端打字）。6.2.x 會照文字重新對齊，這是行為改變 | § 為什麼要把「放棄」和「新方向」分開 |
| 多選題 | 塔台或 Worker 的提問、選項可同時成立、至少 2 個選項時寫 `multi: true`；yolo 斷點一律單選 | § 多選：什麼時候會出現 |
| 多選的回答 | `U-n：A、C`（`、`、`,`、`，` 或空白分隔，重複的去掉）；混了別的字、或單選題回多個代號，都當自由回答；多選題可以有多個推薦項 | § 多選怎麼回答 |
| 原生選單的複選 | 可複選、不加放棄項（在「其他」打「放棄」）；勾選＋「其他」分三種結果處理；用文字提問時多一行「可複選」 | § 原生選單的複選 |
| 確認行 | 同一則回覆逐筆各一行、多個代號依選項順序；又要開選單時寫進第一題題目開頭（「剛才的回答：」）；超過 4 筆或自由回答要說明時這一則不開選單 | § pre.2／pre.3 的修正：確認行與代號順序 |
| 能力旗標 | 狀態檔每次寫 `inbox_features: ["recommended", "dismiss", "multi"]`；契約仍是 2 | § 為什麼還是契約 2：能力旗標 `multi` |
| 新舊版本搭配 | 複選畫面與待辦分頁的「其他」要 BAT ≥ 0.8.0-pre.8；舊 BAT 照單選顯示，手打 `U-n：A、C` 有效；新 BAT 搭 6.2.x 塔台時沒有複選（見下方 § 版本對照表） | § 新舊版本搭配 |
| 驗了什麼 | 多選的寫入與解析、多個推薦項、放棄只當原因、選單複選與「其他」、文字範本、新舊版本搭配、確認行寫進題目與 Esc、代號順序都實機驗過；Codex 塔台與不開選單的退路仍未驗 | § 已知未驗 |

使用者端怎麼操作，指向 `ct-help` § 與 BAT 協作（Working With BAT, v6.1.0+）。

### 選單開著時待辦分頁作答（v6.4.0+）

> 6.4.0 起屬正式版（6.4.0-pre.1 預覽時加入，pre.2 依實機驗收補上寫入位置與文字問的題，已在 BAT 0.8.1-pre.4 上實機驗證）。6.5.1～6.10.0 `menu_open` 建議分兩步寫（下方〈為什麼 `menu_open` 分兩步寫〉）；6.10.1 起改回和待決同一筆寫入，選單每題的 `header` 寫題號（下方〈為什麼 6.10.1 改回同一筆寫入〉）。本小節是簡述與索引，
> 詳見 `preview-inbox-menu-handoff.md`（預覽期間寫的專章，保留作為參考）；確切欄位、寫入時機與處理以 CT `memory-protocol.md` § 契約 v2 欄位（唯一權威）為準，本小節不重抄。

**一句話**：選單開著時在待辦分頁回答也算數：BAT 先關掉選單、再把你的回答送給塔台；被關掉的那幾題不會一直重開，你在待辦分頁或終端接著答就好。

| 概念 | 簡述 | 詳見 `preview-inbox-menu-handoff.md` |
|------|------|------|
| `menu_open` | 塔台開原生選單前的最後一次寫入加 `menu_open`（6.10.1 起建議和新增的題同一個 Edit 寫、寫完自檢、下一個動作就開選單；6.5.1～6.10.0 建議先寫 `awaiting_user` 並自檢，再另寫 `menu_open`；`ids`：選單裡的 `U-n`，依題目順序 1～4 筆；`opened_at`：`+08:00` 帶冒號）；只在選單裡有 `U-n` 時寫，需求對齊不寫 | § `menu_open`：為什麼由塔台寫出選單裡的題目 |
| 寫在哪裡 | 緊接 `awaiting_user` 清單；6.10.1 起建議和新增的題一次寫完、寫完自檢（`auto_commit: on` 時 commit 排在這次寫入之前）；6.5.1～6.10.0 建議分兩步（先寫新增的題並自檢、再另寫 `menu_open`，寫完不再自檢）；6.4.0 是和新增的題一次寫完；分幾次寫時最後寫、最先清；讀者不看鍵的位置 | § pre.2：為什麼 `menu_open` 要緊接 `awaiting_user`；兩步寫法與改回一步見下方〈為什麼 `menu_open` 分兩步寫〉〈為什麼 6.10.1 改回同一筆寫入〉 |
| 選單題目的 `header` | 6.10.1 起 Claude Code 選單每題的 `header` 寫該題題號（`U-n`；設了前綴寫 `XX-U-n`），每題一個 `U-n`、不放其他文字；BAT 的選單交接用它辨識選單裡的題；Antigravity CLI 的 `ask_question` 不規定 | 下方〈為什麼 6.10.1 改回同一筆寫入〉 |
| 每次寫入就清 | 只出現在開選單前的最後一次寫入，之後任何一次寫入（含開工、`*pause`）都不寫；塔台當掉或 compact 後下一次寫入就清掉 | § 為什麼「每次寫入就清」 |
| 被關掉的選單 | 不論你按 Esc 還是 BAT 代按：每一題照留、不重開選單，確認行之後提醒一次；新的待決只放新題；說「重問 U-n」才重開 | § 被關掉的選單：為什麼不重開 |
| 選單題與文字題 | 同一則回覆有的題開選單、有的題要用文字問時，文字問的題寫進選單第一題的題目；超過 2 題或寫不下時這一則不開選單；`ids` 只列開進選單的題 | § pre.2：為什麼文字範本的題要寫進題目 |
| 〈競態〉 | BAT 可能代按 Esc 再送回答，塔台當成你按的 Esc；權限與輸入對話框、Worker 通知照舊由 BAT 保留；晚到的同一筆照「編號不存在或已結」；選單開出來之前送出的回答，BAT 0.8.2-pre.1 以上在條件內先保留、等選單開出來再送（6.5.1 寫明；6.10.1 起 `menu_open` 和題目同一筆寫入，題目一出現條件就成立） | § 〈競態〉為什麼要改寫；條件見下方〈為什麼 `menu_open` 分兩步寫〉 |
| 能力旗標 | 狀態檔每次寫 `inbox_features: ["recommended", "dismiss", "multi", "menu"]`；沒有 `menu` 時 BAT 不理會 `menu_open`；契約仍是 2 | § 為什麼還是契約 2：能力旗標 `menu` |
| 新舊版本搭配 | 選單交接要 BAT ≥ 0.8.1-pre.4；舊 BAT 不理會 `menu_open`，在終端的選單作答；新 BAT 搭 6.3.x 塔台時沒答的題可能被重開（見下方 § 版本對照表） | § 新舊版本搭配 |
| 驗了什麼 | 代按 Esc 與 `opened_at`、只在開選單前寫並在下一次寫入清掉、被關選單不重開與「重問 U-n」、需求對齊不寫、舊 BAT 與 CT 6.3.0 的搭配、文字問的題寫進題目、每一份中間存檔都通過自檢都實機驗過；Codex 塔台等 7 項仍未驗 | § 已知未驗 |

6.4.0 起寫入後自檢另擋重複的鍵（`duplicate-key`；BAT 讀到重複的鍵會整份讀不到狀態檔），見 `three-layer-arch.md` § Tower State（`_tower-state.md`）。
使用者端怎麼操作，指向 `ct-help` § 與 BAT 協作（Working With BAT, v6.1.0+）。

#### 為什麼 `menu_open` 分兩步寫（v6.5.1+）

> 📌 **6.10.1 起建議改回一步**（和待決同一筆寫入、寫完自檢），見下一小節〈為什麼 6.10.1 改回同一筆寫入〉；本小節保留 6.5.1～6.10.0 的寫法與當時的理由，BAT 的保留條件（本小節最後的表）不變。
>
> 6.5.1（正式版 PATCH）起的**建議**寫法。確切步驟、自檢的例外與 BAT 的條件以 CT `memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉的 `menu_open` 第 1 點與〈暫停的提問方式〉〈競態〉為準，本小節只講為什麼。

**先看會出什麼事。** `menu_open` 是塔台寫給 BAT 的一張便條：「我要開選單了，裡面是這幾題」。BAT 看到便條，才會把待辦分頁的回答交給選單。
問題在「寫好便條」和「選單真的開出來」之間有一段空窗。實際發生過：塔台寫完 `menu_open` 後又跑了兩次 frontmatter 自檢，19 秒後才開選單；
使用者在這段時間從待辦分頁按了回答，BAT 還沒看到選單，就照一般情況把回答寫進終端，結果變成排隊訊息，選單開出來後使用者還得再選一次。

**兩步寫法怎麼縮短空窗。** 把會花時間的事都排到便條之前：

1. 先寫待決（`awaiting_user`，有工單時連工單的 `waiting_user`），寫完就自檢。
2. 再用另一個 Edit 只加 `menu_open`。
3. 下一個動作就是開選單，中間不讀檔、不跑指令、不自檢。

這樣空窗只剩模型產生選單呼叫的那幾秒。空窗變短了，但不會變成 0，所以 BAT 那邊也要有對策（下一段）。
第 2 步之後不自檢看起來像偷懶，其實不會出事：`menu_open` 撐不過下一次寫入，選單回來後那次寫入會把它清掉，那次照常自檢；就算第 2 步寫壞了，BAT 也只會當成沒有 `menu_open`，把回答留到選單關閉，不會亂按 Esc。

**和 6.4.0 的「一個 Edit 寫完」有什麼不同。** 6.4.0 要求新增的題和 `menu_open` 一起寫，是為了避免 `menu_open` 指到還不存在的題（那種中間狀態不合法）。
兩步寫法先寫題、後寫 `menu_open`，每一份存檔一樣合法，「分幾個 Edit 時 `menu_open` 最後寫、最先清」那條規則照樣成立。改變的只有自檢的位置：從便條之後移到便條之前。

**BAT 0.8.2-pre.1 會幫忙接住空窗裡的回答，但有條件。** 以下都成立時，BAT 先把回答留著，等選單開出來再代按 Esc、送出：

| 條件 | 為什麼要有這個條件 |
|------|------|
| 回答的是 `menu_open.ids` 裡的 `U-n` | 便條上寫的題才知道會出現在選單裡；`A-n`、便條沒列的題、便條本身有問題時照舊直接送出 |
| 塔台這一回合還在進行 | 回合結束都沒開選單，就不會有選單了，留著只會卡住回答；回合中 60 秒完全沒輸出也當成結束 |
| `opened_at` 在 5 分鐘內 | 太舊的便條多半是殘留；超過就照常送出，之後才開的選單 BAT 判定為過期、不代按 Esc |

Claude Code 與 Antigravity CLI 塔台都適用（BAT 對 agy 用 OSC 的 working／idle 判斷回合），塔台不用多做設定。條件不成立、或 BAT 比 0.8.2-pre.1 舊時，回答照舊變成排隊訊息；
塔台收到時當成一般回答處理，使用者已在選單裡答過同一筆就照「晚到的那一行」處理，沒答到的題不重開。

**為什麼只是建議。** 沒照這個順序寫也不會壞事：最糟就是回到 6.5.0 的情況，回答變成排隊訊息，使用者多選一次；新版 BAT 在條件內還會接住。所以 CT 把它寫成建議，不當成違規。

#### 為什麼 6.10.1 改回同一筆寫入、選單 `header` 寫題號（v6.10.1+）

> 6.10.1（正式版 PATCH）起的**建議**寫法與一條新規則。確切步驟以 CT `memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉的 `menu_open` 第 1 點為準，
> `header` 以〈暫停的提問方式〉第 2 點為準，本小節只講為什麼。

**兩步寫法留下的空檔。** 待辦分頁在待決（`awaiting_user`）存檔時就顯示題目，不等 `menu_open`。兩步寫法在第 1 步與第 2 步之間有自檢，6.9.0 起 `auto_commit: on` 時還多一次 commit。
BAT 實際觀察到：使用者在這段空檔從待辦分頁作答，BAT 讀到沒有 `menu_open`，照一般情況把回答直接送進塔台終端；幾秒後選單才開，BAT 手上沒有待送的回答、不會代按 Esc，選單卡住要手動關。
用上一小節的比喻：題目已經貼出來了，便條還沒寫，BAT 不知道選單要開。

**改回一步怎麼補上。** 便條和題目一起貼：

1. `auto_commit: on` 時，先 commit 這次回覆到目前為止寫過的塔台檔（有工單時連工單的 `waiting_user`）。
2. 一個 Edit 同時寫新的待決與緊接在後的 `menu_open`。
3. 自檢（寫壞就修，`menu_open` 留著）。
4. 下一個動作就是開選單。

這樣題目一出現，便條就在，上一小節表裡 BAT 0.8.2-pre.1 的保留條件從那一刻起就成立。含 `menu_open` 的那一版不 commit，選單回來後清掉它的那次寫入照常 commit，和 6.9.0 一樣。

**那 6.5.1 擔心的空窗呢？** 6.5.1 拆兩步，是為了把「寫好便條」到「選單開出來」的時間縮到最短。BAT 會在條件內接住空窗裡的回答之後，`menu_open` 早寫幾秒只讓 `opened_at` 早幾秒，
遠小於 BAT 判斷用的 5 分鐘，所以可以改回一步，也可以放心寫完再自檢。選單最後沒開（回合中改主意）也不會卡：回合結束時 BAT 照常送出保留的回答，下一次寫入照舊清掉 `menu_open`。

**選單題目的 `header` 為什麼要寫題號。** BAT 代按 Esc 之前，要確定選單裡的每一題都已經從待辦分頁答完；它在選單打開時讀每一題的 `header` 辨識是哪一題。
以前題號只是慣例，6.10.1 起寫成規則：Claude Code `AskUserQuestion` 每題的 `header` 寫該題題號（`U-n`；設了前綴寫 `XX-U-n`，`header` 上限 12 字，最長的 `XXXX-U-9999` 是 11 字），
每題一個 `U-n`、不放其他文字；寫進第一題題目的文字範本題不另成一題。Antigravity CLI 的 `ask_question` 本版不規定（agy 題目的欄位還沒查），Codex 塔台沒有原生選單。

**還沒驗的。** 新順序在真實 BAT 上的效果（選單開出來之前從待辦分頁作答，不再卡住選單）還沒實機觀察。照舊的兩步寫法仍不算違規。

### Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+）

> 6.5.0 起屬正式版（6.5.0-pre.1 預覽時加入 Worker、pre.2 加入塔台，已在 BAT 0.8.1-pre.7、agy 1.5.20 上實機驗證，並依驗收補上幾處寫法）。本小節是簡述與索引，
> 詳見 `preview-antigravity-worker.md`（預覽期間寫的專章，保留作為參考）；派工、支援判斷、選單與 session id 的規則以 CT `auto-session.md` § Antigravity CLI Worker、
> § Antigravity CLI 塔台、`memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉、`ct-exec/SKILL.md` § Phase 4 › Session id（唯一權威）為準，本小節不重抄。

**一句話**：agy 可以像 Claude Code、Codex 一樣接 CT 工單，也可以開 `/control-tower` 當塔台；CT 把「兩種 runtime」的規則補成三種，再把 agy 和 Claude Code 行為不同的地方分開寫。

| 概念 | 簡述 | 詳見 `preview-antigravity-worker.md` |
|------|------|------|
| 派工 | 塔台照舊送 `--agent default`；工作區預設 agent 是 agy 時，BAT 組 `agy --settings {"trustedWorkspaces":[…]} … -i "/ct-exec T####"`（只信任這次的工作目錄、不存檔）。派給 agy Worker 時派工摘要寫明這一句；yolo 時再提醒 BAT 不替 agy 加 `--dangerously-skip-permissions`、自訂參數沒加時權限詢問會讓 Worker 停下（6.5.2 起；6.5.0、6.5.1 寫成「權限詢問不會自動通過」，使用者自訂參數已加時這句不對） | § agy 當 Worker 的定位（6.5.0-pre.1） |
| BAT 支不支援 | BAT 的 MCP 回傳有 `agentSessionId` 鍵＝支援；BAT ≥ 0.8.1-pre.7。面板「▶ 執行」一鍵派 agy Worker 要 BAT 0.8.1-pre.8（較早的版本從面板開的分頁沒有 agy 偵測） | § agy 當 Worker 的定位（6.5.0-pre.1） |
| 怎麼開 agy 塔台 | BAT ≥ 0.8.1-pre.7 用新分頁選單「以塔台開啟 Antigravity」（啟動 `agy -i /control-tower`），或手動開 Antigravity CLI 分頁輸入 `/control-tower` | § agy 當塔台的定位（6.5.0-pre.2） |
| 能力行 | `--set-role … --agent antigravity` 的 exit code 不是支援信號；看開工輸出的 `  agent-menu: ok`，有才開 agy 的 `ask_question`，多選題也開（不加放棄項） | § 為什麼看能力行、不看 exit code |
| 只在開工回合判讀 | agy 的 SessionStart 在第一則訊息時才跑；`hooks:` 與 `agentSessionId` 只在開工回合判讀 | § 塔台的 session id 和通知保護 |
| Esc（略過） | agy 選單被關掉時回合不結束（`A1: User Skipped`）；塔台視同 Esc，不重開、不追問，簡短結束回合 | § 為什麼 agy 的 Esc 要結束回合 |
| 塔台之間 | agy 沒有跨 session 訊息、沒有 session 名稱：回覆寫成檔案請使用者轉交 | § 為什麼塔台之間只能請你轉交 |
| 安裝位置 | `~/.gemini/config/skills/`，8 個 skill 同一層；不裝 `~/.agents/skills/` | § 為什麼裝在 `~/.gemini/config/skills/`，不裝 `~/.agents/skills/` |
| session id | 先判定 runtime，只讀該 runtime 的變數；Codex 也寫自己的 id | § 為什麼 session id 要先判定 runtime |
| 使用者層規則 | agy 不讀 `CLAUDE.md`；需要的自己放 `~/.gemini/GEMINI.md`；Windows 建議 pwsh 7 或 Git Bash（5.1 會拆掉信任參數的雙引號，6.5.1 實測：agy 印 `--settings must be a JSON object…` 後立即結束、派工 exit 8；BAT `0.8.2-pre.3` 起修正，6.5.2 聯合驗收以真 agy 在 5.1 分頁實測過，工作目錄含空白也可以） | § 為什麼使用者層的規則對 agy 不生效，怎麼處理 |
| 驗了什麼 | 派工與執行、信任只放命令列、session id 三方相同、Worker 停下等人、agy 塔台開工與能力行、單選與 Esc、多選經待辦分頁作答、塔台之間轉交、舊 BAT 降級都實機驗過，面板派工在 BAT 0.8.1-pre.8 重跑過；9 項仍未驗 | § 已知未驗 |

使用者端怎麼裝、怎麼設定，指向 CT 安裝指南 § 4.1〈Antigravity CLI（agy）端〉與 § 2.74；怎麼問，指向 `ct-help`。

### 工單的產出文件（v6.10.0）

BAT 的「產出文件」視圖讀工單 frontmatter 的選填鍵 `deliverables`（給人看的文件清單：塔台在〈預期產出〉標「（給人看）」，Worker 收尾寫入）；
不看 `inbox_features`、`bat_contract` 不變，需要 BAT `0.8.3-pre.2` 以上（預覽版），舊 BAT 直接忽略。BAT 讀到超長的欄位會截斷、`path` 超長整筆略過。
為什麼、怎麼寫、BAT 怎麼讀，見 `preview-workorder-deliverables.md`（6.10.0-pre.1 預覽起，檔名沿用）。

### 熱檔大小預算與 BAT 讀取上限（v6.11.0+）

BAT 對 CT 熱檔放寬讀檔上限、決策頁改成分批顯示，並在**已宣告的塔台分頁**的 `bat_whoami` 回報 `ctReadLimitBytes`（值由回答該分頁的主機給）。
CT 讀到就用「上限 × 0.75」當預算，讀不到就維持 400 KB；只看欄位、不比版號。BAT 端是 `0.8.4-pre.1` 以上（遠端視窗的 bat-server 也要升到同一版）；
版號只給人看，CT 不比對。「無法讀取」附的上限數字是回答那台主機的上限（新 BAT「上限 4096 KB」，沒升級的 bat-server「上限 512 KB」）。
為什麼、兩級怎麼判斷、收斂目標、已知限制，見 `preview-read-limit-budget.md`（6.11.0-pre.1 預覽起，檔名沿用）。
6.16.0 起 `_tower-state.md`、`_decision-log.md` 另有 CT 自己的塔台讀取預算（200 KB、400 KB），和上面的預算取小——BAT 回報 4 MiB 時，這兩個檔超過塔台讀取預算也會提示收斂；BAT 這邊不必改（同章 § 6.16.0 起：塔台讀取預算）。

---

## 版本對照表

CT 從不預先判斷 BAT 版本：一律先照常呼叫，失敗才依 exit code 降級（`runtime-dispatch.md` § 降級鏈）。
所以下表不是「要先確認的條件」，而是「舊 BAT 上會看到什麼」：

| CT 版本 | 功能 | 需要的 BAT | 舊 BAT 上的行為 |
|--------|------|-----------|---------------|
| v5.0.6 | 帶前綴的工單 ID 走結構化派工（`--workorder CP-T0113`） | `v0.5.9-pre.1`（BAT 的 fork 版） | 單次降級為 `--prompt` 派工，並**明示**「已降級」與原因 |
| v5.1.0 | 收單後回收 Worker 分頁（`--close-worker`） | `>= 0.6.1-pre.4`（pre.3 已有這個指令，但分頁剛有輸出會回 exit `6` BUSY、延遲期間有輸出就取消；等安靜自 pre.4 起；v5.12.3 更正） | exit `1`：一行警告，照常收單；`worker_auto_close` 預設 `off` 不受影響 |
| v5.2.0 | 塔台分頁角色宣告（`--set-role tower`） | `>= 0.6.1-pre.6` | exit `1`：面板記「不支援（BAT 太舊）」，塔台照常啟動 |
| v5.2.4 | 每分頁範圍權杖、分頁角色權限 | `>= 0.7.0-pre.1` | 沒有角色限制，行為與 v5.2.3 相同 |
| v5.3.0 | worktree 隔離派工（`--isolation worktree`、`CT_*` 變數） | `>= 0.7.0-pre.2` | 隔離工單 exit `1`：**停下等使用者**，不自動改非隔離；非隔離工單不受影響 |
| v5.3.0 | 隔離工單回收（`--worktree keep`／`remove`）、`--worktree-status` | `>= 0.7.0-pre.2` | `--worktree-status` 失敗 → 改用 git 算合併判準 |
| v5.3.0 | BAT MCP 唯讀 tool | `>= 0.7.0-pre.2` | 沒有這組 tool → 直接走 helper／檔案 |
| v5.4.0 | 隔離 Worker 分頁回收後仍可查 `--worktree-status`（回傳帶 `source`） | `>= 0.7.0-pre.4` | 成功回傳沒有 `source` → 照舊在回收分頁之前查；回收後查不到（exit `3`）→ 改用 git |
| v5.5.0 | yolo 提問通道（`T#### 提問`、工單往返） | 無新門檻（只用工單檔與 `bat-notify.mjs`） | — |
| v5.5.0 | 斷點 D（MCP 查到 Worker `blocked`） | `>= 0.7.0-pre.4` | 回傳沒有 `blockedDetection` 或 MCP 不可用 → 斷點 D 不啟用，流程照常 |
| v5.5.1 | `blockedReason` 準確（AskUserQuestion 回報 `question`、回答後立即清除） | `>= 0.7.0-pre.5` | `0.7.0-pre.4` 把提問報成 `permission`；CT 照原值顯示、措辭中性，邏輯相同 |
| v5.6.0 | Worker 啟動確認（`--wait-started`、exit `8`、MCP `agentStarted`） | `>= 0.7.0-pre.6` | exit `1` + `Unknown option '--wait-started'`（不建分頁）→ 去掉參數重派一次，本 session 不再帶，之後同 v5.5.1 |
| v5.6.0 | 斷點 D：claude 設定的 `disableAllHooks` → `blockedDetection: none` | `>= 0.7.0-pre.6` | 仍回 `hook` 但沒有事件（偵測不到）；斷點 D 邏輯相同 |
| v5.7.0 | yolo 提問走 BAT 結構化通道（`--ask`、`bat_wait_question`、`bat_list_questions`、`--answer`、`blockedReason: tower`） | `>= 0.7.0-pre.7` | `--ask` 失敗、tool 不存在或沒有 `pendingQuestions` → 回到工單檔往返，行為同 v5.6.1 |
| v5.8.0 | codex 分頁的 OSC 7501：斷點 D 接受 `input`、codex 的 `--wait-started`／`agentStarted`（另需 codex `>= 0.163.0`） | `>= 0.7.0-pre.9` | 舊 BAT（≤ `0.7.0-pre.8`）或較舊 codex → `blockedDetection: none`、`agentStarted: null`、`started: unknown`，行為同 v5.7.2 |
| v5.8.1 | v5.8.0 的 BAT 版本占位字串換成確切版號；yolo 提問「提問時間」取自系統、自檢不改已送出題目、塔台答覆行由 Worker commit 帶入（皆不涉 BAT 介面） | 無新門檻（v5.8.0 功能仍需 `>= 0.7.0-pre.9`） | — |
| v5.9.0 | 跨 session 選收件人（ListAgents `<工作區> · Tower` → `bat_list_terminals scope=towers` → 請使用者轉交）、MCP `claudeSessionName`／`claudeSessionId`、塔台面板 session 名稱提示 | `>= 0.7.1-pre.1` | ListAgents 沒有這些名稱、MCP 沒有這兩個鍵、`scope: towers` 回 `INVALID_ARGS` → 回覆稿請使用者轉交、面板不提示，行為同 v5.8.1 |
| v5.12.0 | 重派前回收舊 Worker 分頁（沿用 `--close-worker`，`--delay-ms 0`） | 無新門檻（與 v5.1.0 相同，`>= 0.6.1-pre.4`） | exit `1`：一行提示，照常派工，本 session 之後不再嘗試（收單回收也是） |
| v5.12.1 | `worker_close_delay` 的取消條件說明對齊 BAT T0545（延遲期間輸出不取消、只有使用者輸入取消、到期後等安靜 5 秒、最多再等 60 秒；不涉 BAT 介面） | 無新門檻 | — |
| v5.12.2 | 收單回收 exit `0` 的提示改成「Worker 分頁約 N 秒後回收」：到期時仍在輸出就等安靜、最多再等 60 秒，仍在輸出就放棄、保留分頁，塔台不會得知，所以不寫成確定時間（不涉 BAT 介面） | 無新門檻 | — |
| v5.12.3 | 文件更正：`--close-worker` 的最低 BAT 改成 `>= 0.6.1-pre.4`（上方 v5.1.0、v5.12.0 兩列；BAT 介面與 CT 行為不變），另收斂幾處文件說法不一 | 無新門檻 | — |
| v5.12.4 | 退役 `control-tower/references/ct-exec.md`（Worker 規則只看 `ct-exec/SKILL.md`）、YOLO 連續 FAILED 計數器位置統一為 `_tower-state.md` 的 `## YOLO 歷程` › `### 計數器`、發行打包調整（不涉 BAT 介面） | 無新門檻 | — |
| v5.12.5 | 退役 `control-tower/references/` 其餘三份 Worker 命令長版說明（`ct-done`、`ct-status`、`ct-evolve`；仍有效的規則補進各自 `SKILL.md` 與 `self-learning-core.md`）、`ct-status` 的 `INTERRUPTED` 歸 Needs Tower judgment（不涉 BAT 介面） | 無新門檻 | — |
| v5.12.6 | 發行內容去識別：範例與由來說明裡可識別的名稱換成中性說法或範例值（只改說明文字，規則與行為不變；不涉 BAT 介面） | 無新門檻 | — |
| v5.12.7 | 環境偵測改成只列變數名稱、不輸出值（BUG-001；`BAT_REMOTE_TOKEN` 只記「已設定」，判讀邏輯不變；不涉 BAT 介面） | 無新門檻 | — |
| v5.12.8 | BMAD 路由與工單規則的 BMad 舊名改成現行名稱、修正「`bmad-create-story` 內建 Review」說法（BUG-002；不涉 BAT 介面） | 無新門檻 | — |
| v5.13.0 | BAT 塔台面板讀取契約（熱檔預算 400 KB、BAT 讀檔上限 512 KiB、各檔 BAT 依賴的格式）、`_tower-state.md` 機器可讀摘要 v1；另有 BUG／工單狀態衛生與 3 個新設定（不涉 BAT 介面） | 無新門檻（格式對照 BAT `0.7.1-pre.8` 的解析器） | — |
| v5.13.1 | Worker 通知與提問用完整工單 ID（`--source` 含前綴，BAT 才對得到 Worker 分頁、標得了 Done）；面板讀取契約改寫成 BAT `0.7.1-pre.9` 的表現（讀不到時顯示「無法讀取」、`critical` 在任何讀取路徑都算 High；400 KB 預算保留） | 無新門檻（BAT 介面不變；「無法讀取」提示與 `critical` 讀法是 BAT `>= 0.7.1-pre.9` 的行為） | 更舊的 BAT：面板讀不到時照舊靜默變空、只寫 `critical` 的索引格子是 Unknown；CT 的寫法與預算不分版本照做 |
| v5.14.0 | plugin marketplace 安裝方式（plugin `ct`、`ct-guide`）；BAT 對 Codex 送 `$ct-exec`，plugin 版在 Codex 只能用 `$ct:ct-exec` 叫，所以 Codex 搭配 BAT 派工用 zip 手動安裝（不涉 BAT 介面） | 無新門檻 | 與 BAT 版本無關：只裝 plugin 的 Codex Worker 叫不到 CT skill；Claude Code 不受影響 |
| v5.14.1 | 塔台端派工與回收範本（`--workorder`、`--close-worker`、`--worktree-status`）改寫 `<工單 ID>`，與 v5.13.1 的 Worker 端相同；另有 Level 2 偵測 plugin 版 bmad-guide（不涉 BAT 介面） | 無新門檻（BAT 介面、參數與順序不變） | — |
| v5.14.2 | Codex 用 plugin 安裝也能接 BAT 派工：BAT 依 Codex 端的安裝方式送 `$ct-exec` 或 `$ct:ct-exec`（CT 派工命令不變；端到端派工未實機驗證） | `>= 0.7.2-pre.1` | 對 Codex 一律送 `$ct-exec`：只裝 plugin 的 Codex Worker 叫不到 CT skill，照 v5.14.0 用 zip 手動安裝；Claude Code 不受影響 |
| v5.14.3 | 「一個塔台、多個巢狀的獨立 repo」配置（文件）：Worker 在上層執行，派工 `--cwd` 與面板一鍵派工的 cwd 都是上層＝BAT workspace 根；這種工單不能 `isolation: worktree`（不涉 BAT 介面；面板一鍵派工未實機驗證） | 無新門檻（BAT 介面、參數與順序不變） | — |
| v5.14.4 | Level 2 找 bmad-guide 依 runtime 分開（本 runtime 手動 → 本 runtime plugin → 另一個 runtime 只當讀檔來源）、Claude plugin 位置只有一處 `${CLAUDE_CODE_PLUGIN_CACHE_DIR:-${CLAUDE_CONFIG_DIR:-~/.claude}/plugins}`（不涉 BAT 介面） | 無新門檻（BAT 介面、參數與順序不變） | — |
| v5.15.0 | yolo 一次問多題只叫醒塔台一次：前 N-1 題 `--ask --no-pty-write`、最後一題 `--ask --submit`；塔台收到重複通知時只做最少的檢查，已升級給使用者的題不重複提醒（CT 端改動；`--no-pty-write` 只做 UI 通知，BAT 已確認是支援的組合，BAT `>= 0.7.2-pre.4` 起列為正式契約（`>= 0.7.0-pre.7` 起就是這個行為））；一併修正：多題等待的租約逐題計算、斷點 A 改看通知字串結尾 | 無新門檻（`--ask` 仍需 `>= 0.7.0-pre.7`） | helper 不認 `--ask` 或 `--no-pty-write` → 該題加標記、改走工單檔往返，一批仍只叫醒一次 |
| v6.0.0-pre.1（預覽，未發布） | `_tower-state.md` 機器可讀摘要（BAT 總覽顯示下一個編號、待辦前 5 則）；方法論轉接本身不涉 BAT 介面 | 總覽改版 `>= 0.7.1-pre.7`（預覽版） | 舊 BAT 不讀摘要，塔台照常寫入、行為不變；見 `preview-methodology.md` § `_tower-state.md` 機器可讀摘要 |
| v6.0.0-beta.1（Beta，與穩定版 5.12.7 並行） | BAT 介面同 v6.0.0-pre.1；BUG／PLAN 預設開啟、啟用即產生空的 `_bug-tracker.md`／`_backlog.md`（BAT 指揮塔面板的「臭蟲」「待辦池」讀這兩檔）；環境偵測只列名稱（同 v5.12.7） | 無新門檻 | 舊 BAT 不讀這兩檔也不受影響；見 `preview-methodology.md` § BUG／PLAN／EXP 預設開啟 |
| v6.0.0-beta.2（Beta，與穩定版 5.12.8 並行） | BAT 介面同 v6.0.0-pre.1；方法論引入的結論版（各家定位、③ 已實測）不涉 BAT 介面；環境偵測的 bash 寫法改 `compgen -e`（只列名稱、不需要放行 `env`），明列例外一個變數一個指令讀 | 無新門檻 | 見 `preview-methodology.md` § 環境偵測只列名稱 |
| v6.0.0-beta.3（Beta，與穩定版 5.13.0 並行） | BAT 介面同 v6.0.0-pre.1；BAT 塔台面板讀取契約與各索引的格式（同批規則穩定版 5.13.0 也有，見上方 v5.13.0 列與 § BAT 塔台面板讀取契約）；`_tower-state.md` 機器可讀摘要仍 v1（v6 自 pre.1 起）；方法論部分不涉 BAT 介面 | 無新門檻（格式對照 BAT `0.7.1-pre.8` 的解析器） | 見 `preview-methodology.md` § beta.3：狀態衛生與 BAT 塔台面板讀取契約 |
| v6.0.0-beta.4（Beta，與穩定版 5.13.1 並行） | BAT 介面同 v6.0.0-pre.1；通知與提問用完整工單 ID、BAT 塔台面板讀取契約對齊 BAT `0.7.1-pre.9`（同批規則穩定版 5.13.1 也有，見上方 v5.13.1 列、§ Worker 執行與通知、§ BAT 塔台面板讀取契約）；方法論部分不涉 BAT 介面 | 無新門檻（讀取契約對照 BAT `0.7.1-pre.9`；解析器仍以 pre.8 對照） | 見 `preview-methodology.md` § beta.4：通知用完整工單 ID 與 BAT 塔台面板讀取契約 |
| v6.0.0-beta.5（Beta，與穩定版 5.14.0 並行） | BAT 介面同 v6.0.0-pre.1；plugin 安裝就緒的條文（同批規則穩定版 5.14.0 也有，見上方 v5.14.0 列與 § 誰負責 `/` 還是 `$`）；beta 不提供 plugin，照舊 zip 手動安裝；方法論部分不涉 BAT 介面 | 無新門檻 | 與 BAT 版本無關；v6 正式版上架 plugin 後，Codex 搭配 BAT 派工同樣用 zip；見 `preview-methodology.md` § beta.5：plugin 安裝就緒 |
| v6.0.0-beta.6（Beta，與穩定版 5.14.2 並行） | BAT 介面同 v6.0.0-pre.1；移植 5.14.1／5.14.2（塔台端範本 `<工單 ID>`、Codex＋BAT 依 BAT 版本；同批規則穩定版 5.14.1／5.14.2 也有，見上方兩列與 § 誰負責 `/` 還是 `$`）；adapter 偵測 plugin 安裝的方法論不涉 BAT 介面；beta 不提供 CT plugin | Codex 用 plugin 又要接 BAT 派工：`>= 0.7.2-pre.1`（beta 本身只有 zip，同機另裝穩定版 CT plugin 時才相關） | 更舊的 BAT 對 Codex 一律送 `$ct-exec`，只裝 plugin 的 Codex Worker 叫不到 CT skill；Claude Code 不受影響；見 `preview-methodology.md` § beta.6：移植 5.14.1／5.14.2、adapter 偵測 plugin |
| v6.0.0-beta.7（Beta，與穩定版 5.14.3 並行） | BAT 介面同 v6.0.0-pre.1；移植 5.14.3 的「一個塔台、多個巢狀的獨立 repo」配置（文件；同一份文件穩定版 5.14.3 也有，見上方 v5.14.3 列）：派工 `--cwd` 與面板一鍵派工的 cwd 都是上層＝BAT workspace 根，這種工單不能 `isolation: worktree`；不涉 BAT 介面；beta 不提供 CT plugin | 無新門檻（BAT 介面、參數與順序不變） | 面板一鍵派工對這個配置未實機驗證；見 `advanced-patterns.md` § 巢狀的獨立 repo、`preview-methodology.md` § beta.7：移植 5.14.3（巢狀的獨立 repo） |
| v6.0.0-beta.8（Beta，與穩定版 5.14.4 並行） | BAT 介面同 v6.0.0-pre.1；移植 5.14.4（方法論 skill 依 runtime 找、Claude plugin 位置只有一處；同批規則穩定版 5.14.4 也有，見上方 v5.14.4 列），adapter 的 probe 加選填 `runtime`；不涉 BAT 介面；beta 不提供 CT plugin | 無新門檻（BAT 介面、參數與順序不變） | 見 `integration.md` § 偵測與降級、`preview-methodology.md` § beta.8：移植 5.14.4、probe 依 runtime |
| v6.0.0-beta.9（Beta，與穩定版 5.15.0 並行） | BAT 介面同 v6.0.0-pre.1；移植 5.15.0（yolo 一次問多題只叫醒塔台一次、重複通知最少檢查、多題等待的租約逐題計算、斷點 A 看通知字串結尾；同批規則穩定版 5.15.0 也有，見上方 v5.15.0 列）；`--ask --no-pty-write` 只做 UI 通知，BAT `>= 0.7.2-pre.4` 起列為正式契約（`>= 0.7.0-pre.7` 起就是這個行為）；方法論部分不涉 BAT 介面；beta 不提供 CT plugin | 無新門檻（`--ask` 仍需 `>= 0.7.0-pre.7`） | helper 不認 `--ask` 或 `--no-pty-write` → 該題加標記、改走工單檔往返，一批仍只叫醒一次；見 `work-order-lifecycle.md`〈一批只叫醒塔台一次〉、`preview-methodology.md` § beta.9：移植 5.15.0（一批提問只叫醒塔台一次） |
| v6.0.0-beta.10（Beta，與穩定版 5.15.0 並行） | BAT 介面同 v6.0.0-pre.1；收單時塔台用 BAT MCP `bat_get_state` 的 `claudeSessionId` 補記 Worker 的 session id（`--close-worker` 之前）；BAT 下 Claude 啟動參數不得放 `--settings`（BAT 會因此不注入 hooks，見上方〈為什麼不能在 BAT 的 Claude 啟動參數放 `--settings`〉）；helper 輸出的 `question:`／`status:` 行有兩個前導空白，解析要容許（CT 端寫明，BAT 行為不變）；方法論與學習部分不涉 BAT 介面；beta 不提供 CT plugin | 無新門檻；收單補記要 `>= 0.7.1-pre.1`（`claudeSessionId`）＋BAT MCP | 沒有就跳過補記，只靠 Worker 寫的 `session_ids`；見 `preview-methodology.md` § beta.10：session 用量統計（PLAN-004 ⑥） |
| v6.0.0-beta.11（Beta，與穩定版 5.15.0 並行） | BAT 介面同 v6.0.0-pre.1；執行中補充工單只靠 Worker 讀工單檔（不要求 BAT 開放寫入 Worker 分頁）；選用的跨 session 提醒用 ListAgents＋`bat_list_terminals scope: mine` 的 `claudeSessionName` 找自己的 Worker；補註 `--settings` 的第二個理由（工作區 ⚠️）與 BAT 塔台等使用者時保留 Worker 通知（見上方〈塔台在等你時，通知會先排隊〉）；方法論部分不涉 BAT 介面；beta 不提供 CT plugin | 無新門檻（通知排隊是 BAT `>= 0.7.3-pre.8` 的行為，不升 BAT 照舊可用） | 跨 session 提醒找不到收件人就不送，靠節點檢查兜底；見 `preview-methodology.md` § beta.11：Worker 執行中接收塔台補充 |
| v6.0.0-beta.12（Beta，與穩定版 5.15.0 並行） | BAT 介面同 v6.0.0-pre.1；本版改動（`*insights tools` 工具清單建議、`*insights sessions` 計數、打包檢查）只讀本機 Claude Code session 紀錄與設定檔，不經 BAT；套用建議時照舊不在 BAT 的 Claude 啟動參數放 `--settings`，改用專案 `.claude/settings*.json`；beta 不提供 CT plugin | 無新門檻 | 見 `preview-methodology.md` § beta.12：工具清單建議 |
| v6.0.0-rc.1（RC，正式版候選，與穩定版 5.15.0 並行） | BAT 介面同 v6.0.0-pre.1；本版只有修正（Worker 塔台補充檢查的寫法、`analysis-rules.md` 的 JSON 欄位清單），都不經 BAT；預發行版（beta、rc）不提供 CT plugin | 無新門檻 | 見 `preview-methodology.md` § rc.1：正式版候選（只修錯） |
| v6.0.0（正式版，取代 5.15.0 成為穩定版） | BAT 介面同 v6.0.0-pre.1；相對 rc.1 沒有功能或規則變更；CT plugin 6.0.0 起上架（Codex 用 plugin 又要接 BAT 派工需 BAT `>= 0.7.2-pre.1`，同 5.14.2） | 無新門檻（最低仍 `>= 0.7.0-pre.7`） | 見 `preview-methodology.md` § 6.0.0：納入正式版 |
| v6.0.1（正式版 PATCH） | BAT 介面同 v6.0.0-pre.1；CT 寫的 YAML frontmatter 字串寫法與寫入後自檢（含反斜線的值用單引號或正斜線），讓 BAT 塔台面板不再因為 `_tower-state.md` 摘要的雙引號字串裡有 Windows 路徑而整份讀不到；面板契約 v1 不變（欄位、型別、`summary_version: 1`） | 無新門檻（最低仍 `>= 0.7.0-pre.7`） | 見 `three-layer-arch.md` § Tower State（`_tower-state.md`） |
| v6.0.2（正式版 PATCH） | BAT 介面同 v6.0.0-pre.1；helper 的參數與「內容只走 stdin」不變，只改 CT 怎麼準備 stdin 的內容：題目 JSON 與答覆先用 Write 寫到 scratchpad 檔，再以 `< 檔案` 送入（不用 heredoc）；面板契約 v1 不變 | 無新門檻（最低仍 `>= 0.7.0-pre.7`） | 見 `work-order-lifecycle.md` § Phase 4：Report And Commit（反序收尾） |
| v6.1.0（正式版 MINOR，取代 6.0.2；6.1.0-pre.1 預覽起） | 待辦分頁（BAT ↔ CT 契約 v2）：塔台把待你決定（`U-n`）、待你執行（`A-n`）、提醒寫進 `_tower-state.md` frontmatter，開工時 `--set-role tower --bat-contract 2` 宣告，BAT 待辦分頁唯讀顯示；契約 v1 欄位與 `summary_version` 不變；已在 BAT 0.8.0-pre.3 的測試版上實機驗證 | BAT ≥ 0.8.0-pre.3（與 CT 6.1.0 同日發佈） | exit `1`＋`Unknown option '--bat-contract'` → 不帶這個參數重送一次、本 session 不再帶，標題與模式照舊；開工面板一行降級提示，沒有待辦分頁，待決事項仍列在每次回覆的結尾（舊 BAT 0.8.0-pre.1 實機驗過）；見上方 § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+） |
| v6.1.1（正式版 PATCH，取代 6.1.0） | BAT 介面與契約 v2 欄位同 v6.1.0；`ct-session-stats.py` 的預設讀取位置跟隨 `CLAUDE_CONFIG_DIR`（收單快照在隔離設定目錄也讀得到）；契約 v2 規格補兩句（決策日誌不存在時直接建立再記、`A-n：失敗` 與複查不符時改發 `U-n`） | 無新門檻（契約 v2 仍 BAT ≥ 0.8.0-pre.3，其餘 `>= 0.7.0-pre.7`） | 同 v6.1.0 |
| v6.2.0-pre.1（預覽，未發布；與穩定版 6.1.1 並行） | 待辦分頁的推薦項與放棄：`awaiting_user[].recommended`、推薦項排第一並標「（推薦）」、回答 `U-n：放棄`／`A-n：略過`（含批次）、狀態檔頂層能力旗標 `inbox_features: ["recommended", "dismiss"]`；`bat_contract` 仍是 2、`--set-role` 與降級提示不變 | 推薦標記與放棄控制項：BAT 0.8.0-pre.4（實作中）；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 舊 BAT（0.8.0-pre.3）略過不認得的鍵，待辦分頁照常；沒有推薦標記與放棄按鈕，但推薦項排第一、有「（推薦）」，在自由回答欄打 `U-n：放棄` 一樣有效；見 `preview-inbox-recommended-dismiss.md` § 新舊版本搭配 |
| v6.2.0-pre.2（預覽，未發布；與穩定版 6.1.1 並行） | 6.2.0-pre.1 實機驗收後的條文修正：暫停選單的放棄項以選項數為準（1～3 項一定加）、自由回答用文字、Esc＝使用者中斷（該筆照留、下一則回覆提醒）；新設定 `pending_reminder`（`every`／`on-change`）；`bat_contract`、`inbox_features` 的值、`--set-role` 與降級提示不變 | 同 v6.2.0-pre.1（BAT 以測試版補驗） |
| v6.2.0（正式版 MINOR，取代 6.1.1；6.2.0-pre.1、pre.2 預覽起） | 待辦分頁的推薦項與放棄（`recommended`、「（推薦）」、`U-n：放棄`／`A-n：略過` 與批次、狀態檔頂層能力旗標 `inbox_features`）、塔台暫停改開原生選單、回覆結尾提醒頻率 `pending_reminder`；`bat_contract` 仍是 2、`--set-role` 與降級提示不變；已在 BAT 0.8.0-pre.4 的測試版上實機驗證 | 推薦標記與放棄控制項：BAT ≥ 0.8.0-pre.4（與 CT 6.2.0 同日發佈）；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 舊 BAT（0.8.0-pre.3）略過不認得的鍵，待辦分頁照常；沒有推薦標記與放棄按鈕，但推薦項排第一、有「（推薦）」，在塔台的輸入框打 `U-n：放棄` 一樣有效（實機驗過）；見上方 § 推薦項、放棄與暫停選單（v6.2.0+） |
| v6.3.0-pre.1（預覽，未發布；與穩定版 6.2.0 並行） | 待辦清單的放棄附文字只當原因（新方向用自由回答）、多選（`awaiting_user[].multi`、回答 `U-n：A、C`、多個推薦項、原生選單複選、狀態檔 `inbox_features` 加 `multi`）；`bat_contract` 仍是 2、`--set-role` 與降級提示不變 | 複選畫面：支援多選的 BAT 版本（BAT 實作中，版號由正式版補上）；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 不支援多選的 BAT 照單選顯示 `multi: true` 的題目，在自由回答欄打 `U-n：A、C` 一樣有效；見 `preview-dismiss-reason-multiselect.md` |
| v6.3.0-pre.2（預覽，未發布；與穩定版 6.2.0 並行） | 6.3.0-pre.1 實機驗收後的條文修正：確認行在同一則回覆逐筆各一行、要開選單時先輸出確認行；多個代號依 `options` 的順序列；補寫多選選單的回傳形式；`bat_contract`、`inbox_features` 的值、資料格式、`--set-role` 與降級提示不變 | 同 v6.3.0-pre.1（BAT 以測試版補驗） | 同 v6.3.0-pre.1；新 BAT 搭配 6.2.x 塔台：6.2.x 塔台可能自己開複選選單，但狀態檔沒有 `multi`、BAT 照單選顯示，複選的回答在 6.2.x 當自由回答 |
| v6.3.0-pre.3（預覽，未發布；與穩定版 6.2.0 並行） | 6.3.0-pre.2 補驗後的條文修正：處理回答又開選單時，確認行寫進選單第一題的題目開頭（「剛才的回答：」加逐筆確認），確認行超過 4 筆或自由回答需要說明時這一則不開選單；`bat_contract`、`inbox_features` 的值、資料格式、`--set-role` 與降級提示不變 | 同 v6.3.0-pre.1（BAT 以測試版補驗；BAT 不用改） | 同 v6.3.0-pre.2 |
| v6.3.0（正式版 MINOR，取代 6.2.0；6.3.0-pre.1～pre.3 預覽起） | 待辦清單的放棄附文字只當原因（新方向用自由回答）、多選（`awaiting_user[].multi`、回答 `U-n：A、C`、多個推薦項、原生選單複選、狀態檔 `inbox_features` 加 `multi`）、確認行逐筆（代號依 `options` 順序；又開選單時寫進第一題題目開頭）；`bat_contract` 仍是 2、`--set-role` 與降級提示不變；已在 BAT 0.8.0-pre.8 上實機驗證 | 複選畫面、待辦分頁的「其他」與放棄備註只寫原因：BAT ≥ 0.8.0-pre.8；推薦標記與放棄控制項仍 BAT ≥ 0.8.0-pre.4；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 舊 BAT（例 0.8.0-pre.4）照單選顯示 `multi: true` 的題目，在塔台的輸入框打 `U-n：A、C` 一樣有效（實機驗過）；新 BAT 搭 6.2.x 塔台沒有複選，複選的回答在 6.2.x 當自由回答；見上方 § 放棄只當原因、多選與確認行（v6.3.0+） |
| v6.4.0-pre.1（預覽，未發布；與穩定版 6.3.0 並行） | 選單開著時待辦分頁也能作答：塔台開暫停選單前在狀態檔寫 `menu_open`（選單裡的 `U-n`，之後每次寫入都不寫）、`inbox_features` 加 `menu`；被 Esc 關掉的選單（含 BAT 代按）不重開，新待決只放新題，「重問 U-n」才重開；`bat_contract` 仍是 2、`--set-role` 與降級提示不變 | 待辦分頁代按 Esc：搭配支援的 BAT 版本（BAT 實作中，版號由正式版補上）；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 舊 BAT 不理會 `menu` 與 `menu_open`，待辦分頁照舊；選單開著時在終端的選單作答；見 `preview-inbox-menu-handoff.md` |
| v6.4.0-pre.2（預覽，未發布；與穩定版 6.3.0 並行） | 6.4.0-pre.1 實機驗收後的修正：同一則回覆混用選單與文字範本時，文字範本的題寫進選單第一題的題目（超過 2 題或寫不下時這一則不開選單）；`menu_open` 寫在 `awaiting_user` 正後方、分幾次寫時最後寫最先清；被關選單的提醒接在確認行之後；回覆不提 `menu_open`；`check-frontmatter.py` 另擋重複的鍵；`bat_contract`、`inbox_features` 的值、`menu_open` 的形狀與語意、`--set-role` 與降級提示不變 | 待辦分頁代按 Esc：BAT ≥ 0.8.1-pre.4（6.4.0-pre.1 已與它實機驗收）；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 同 v6.4.0-pre.1；新 BAT（≥ 0.8.1-pre.4）搭 CT 6.3.x：被關掉的選單裡沒答的題，6.3.x 塔台可能重開成新選單，從待辦分頁逐題回答時每題會多一次代按 Esc；升到 6.4.0 不重開 |
| v6.4.0（正式版 MINOR，取代 6.3.0；6.4.0-pre.1～pre.2 預覽起） | 選單開著時待辦分頁也能作答：塔台開暫停選單前在狀態檔寫 `menu_open`（緊接 `awaiting_user`，之後每次寫入都不寫）、`inbox_features` 加 `menu`；被 Esc 關掉的選單（含 BAT 代按）不重開，新待決只放新題，「重問 U-n」才重開；同一則回覆混用選單與文字問的題時，文字問的題寫進選單第一題的題目；`check-frontmatter.py` 另擋重複的鍵；`bat_contract` 仍是 2、`--set-role` 與降級提示不變；已在 BAT 0.8.1-pre.4 上實機驗證 | 選單交接（待辦分頁代按 Esc）：BAT ≥ 0.8.1-pre.4；複選畫面仍 BAT ≥ 0.8.0-pre.8、推薦標記與放棄控制項仍 BAT ≥ 0.8.0-pre.4；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 舊 BAT（例 0.8.1-pre.3）不理會 `menu` 與 `menu_open`，待辦分頁照舊，選單開著時在終端的選單作答（實機驗過）；新 BAT（≥ 0.8.1-pre.4）搭 CT 6.3.x：被關掉的選單裡沒答的題，6.3.x 塔台可能重開成新選單，從待辦分頁逐題回答時每題會多一次代按 Esc；升到 6.4.0 不重開；見上方 § 選單開著時待辦分頁作答（v6.4.0+） |
| v6.5.0-pre.1（預覽，未發布；與穩定版 6.4.0 並行） | Antigravity CLI（`agy`）當 Worker：派工命令不變（BAT 組 `agy --settings … -i "/ct-exec T####"`）；session id 先判定 runtime、收單補記先讀 `agentSessionId`；Workflow 授權工單派 `--agent claude-cli`。見 `preview-antigravity-worker.md` | 支援 agy 的 BAT 版本（以 `agentSessionId` 鍵判斷；具體版號在 BAT 發佈後補上）；`--agent claude-cli` 所有支援 `--skill` 派工的 BAT 都接受 | 沒有 `agentSessionId` 鍵 = 舊 BAT：塔台不派 agy Worker；收單補記照舊讀 `claudeSessionId`；Claude Code、Codex Worker 不受影響 |
| v6.5.0-pre.2（預覽，未發布；與穩定版 6.4.0 並行） | Antigravity CLI（`agy`）當塔台：`--set-role … --agent antigravity`（exit code 不當支援信號）、agy 的三種 `hooks:` 值、能力行 `agent-menu: ok` 才開 `ask_question`、`A1: User Skipped` 視同 Esc 並結束回合、多選題用文字範本；塔台 session id 先判定 runtime；塔台之間的回覆請使用者轉交；`bat_contract` 仍是 2，Claude Code 塔台不變、Codex 塔台只有 session id 改寫自己的 `CODEX_THREAD_ID`。見 `preview-antigravity-worker.md` | 支援 agy 塔台的 BAT 版本（等待偵測與 `hooks:` 值隨 agy Worker 的版本；`agent-menu: ok` 在更新的版本；具體版號在 BAT 發佈後補上） | 沒有能力行：agy 塔台暫停一律用文字範本；BAT 不支援 agy 塔台：不要在 yolo 下用 agy 當塔台（面板印警語）；Claude Code、Codex 塔台不受影響 |
| v6.5.0（正式版 MINOR，取代 6.4.0；6.5.0-pre.1～pre.2 預覽起） | Antigravity CLI（`agy`）當 Worker 與塔台：派工命令不變（BAT 組 `agy --settings … -i "/ct-exec T####"`，派工摘要寫明 BAT 只信任這次的工作目錄）；agy 塔台以 `--agent antigravity` 宣告、能力行 `agent-menu: ok` 才開 `ask_question`（多選題也開）、`A1: User Skipped` 視同 Esc；`hooks:` 與 `agentSessionId` 只在開工回合判讀；session id 先判定 runtime；塔台之間的回覆請使用者轉交；`bat_contract` 仍是 2；已在 BAT 0.8.1-pre.7、agy 1.5.20 上實機驗證，面板派工在 BAT 0.8.1-pre.8 重跑 | agy Worker 與 agy 塔台：BAT ≥ 0.8.1-pre.7；面板「▶ 執行」一鍵派 agy Worker、面板開的 Worker 分頁與塔台派工一致（綁定唯一塔台或受限 Worker）：BAT 0.8.1-pre.8；選單交接仍 BAT ≥ 0.8.1-pre.4；契約 v2 本身仍 BAT ≥ 0.8.0-pre.3 | 沒有 `agentSessionId` 鍵＝不支援 agy：塔台不派 agy Worker；不要在 yolo 下用 agy 當塔台（面板印警語）；舊 BAT（例 0.8.1-pre.6）搭 agy 塔台：印一行、改用文字範本（實機驗過）；Claude Code、Codex 不受影響；見上方 § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+） |
| v6.5.1（正式版 PATCH，取代 6.5.0） | BAT 介面與契約 v2 欄位同 v6.5.0；`menu_open` 建議分兩步寫（先寫 `awaiting_user` 並自檢，再另寫 `menu_open`，下一個動作就開選單；寫完 `menu_open` 不再自檢；沒照做不算違規）；〈競態〉寫明選單開出來之前送出的回答 | 無新門檻（契約 v2 仍 BAT ≥ 0.8.0-pre.3、選單交接仍 ≥ 0.8.1-pre.4、agy 仍 ≥ 0.8.1-pre.7）；選單開出來之前的回答：BAT ≥ 0.8.2-pre.1（選用） | 舊 BAT 或條件不成立時，選單開出來之前送出的回答變成排隊訊息，塔台照常當成回答；見上方 § 選單開著時待辦分頁作答（v6.4.0+）〈為什麼 `menu_open` 分兩步寫〉 |
| v6.5.2（正式版 PATCH，取代 6.5.1） | BAT 介面與契約 v2 欄位同 v6.5.1；寫入後自檢另擋 `bad-indent`、`plain-key-suspicious`；Codex 塔台照常建決策日誌；BAT 接回同一個塔台時不必重新宣告；面板 Worker 帶塔台的模式；沒有模式的 Worker 照 `ask` 預填完成訊息；合併後清 worktree 改直接手動 | 無新門檻（同 v6.5.1）；接回時還原宣告：Recovery「保留」BAT ≥ 0.8.1-pre.1、升級後自動接回 ≥ 0.8.2-pre.2；面板 Worker 帶模式、PowerShell 5.1 派 agy Worker：BAT `0.8.2-pre.3`（選用） | 舊 BAT：面板 Worker 沒有模式，完成訊息只預填、要按 Enter；PowerShell 5.1 分頁派不了 agy Worker（改 pwsh 7 或 Git Bash）；更舊的 BAT 接回後要再執行一次 `/control-tower`。見上方〈BAT 重開或升級之後，宣告還在嗎〉〈面板派出的 Worker 帶不帶模式〉 |
| v6.6.0-pre.1（預覽，未發布；與穩定版 6.5.2 並行） | 塔台收尾清單 `*clear`（「收工」「收尾」也跑），不需要 BAT；BAT 自動換新：Claude Code 塔台、`--set-role` 成功且契約 v2、BAT 回報支援而且開關打開時，清單全過後交給 BAT 倒數換新（`auto-session.md` § 塔台換新對話（`--new-conversation`）） | 支援自動換新的 BAT（尚未發佈；以 `bat_whoami` 是否回報判斷） | 一律印手動兩行 `/clear`、`/control-tower`，清單照常；契約 v2 欄位與 `--set-role` 不變 |
| v6.6.0-pre.2（預覽，未發布；與穩定版 6.5.2 並行） | 6.6.0-pre.1 的內容不變；選用的 context 門檻提醒（只有 Claude Code 塔台）：BAT 的 `bat_whoami` 回報自動換新設定時，讀其中的門檻百分比當門檻（不看自動換新的開關；`clear_threshold_pct: 0` 仍關閉），沒有才用 CT 的 `clear_threshold_pct`（`auto-session.md` § 塔台換新對話（`--new-conversation`）第 6 點） | 回報門檻設定的 BAT（尚未發佈） | 門檻用 CT 的 `clear_threshold_pct`（預設 25）；提醒本身只要使用者的 status line 寫用量檔，與 BAT 無關 |
| v6.6.0（正式版 MINOR，取代 6.5.2；6.6.0-pre.1～pre.2 預覽起） | 塔台收尾清單 `*clear`（「收工」「收尾」也跑），不需要 BAT；BAT 自動換新：Claude Code 塔台、`--set-role` 成功且契約 v2、`bat_whoami` 回報 `towerAutoNewConversation` 而且開關打開時，清單全過後交給 BAT 倒數換新，BAT 送 `/clear` 前條件不符就取消這次換新；選用的 context 門檻提醒：BAT 回報門檻時以 BAT 為準（不看開關；`clear_threshold_pct: 0` 仍關閉）（`auto-session.md` § 塔台換新對話（`--new-conversation`）） | BAT `0.8.2-pre.5`（自動換新要在 BAT 設定打開；門檻值不看開關） | 一律印手動兩行 `/clear`、`/control-tower`，清單照常；門檻用 CT 的 `clear_threshold_pct`（預設 25）；契約 v2 欄位與 `--set-role` 不變 |
| v6.7.0-pre.1（預覽，未發布；與穩定版 6.6.0 並行） | BAT 介面與契約 v2 欄位同 v6.6.0；本版新增的是 BMAD v7 方法論轉接 `bmad7`（派工命令不變；派給 Antigravity CLI Worker 時派工摘要多一句「bmad7 在 Antigravity CLI 上未驗證」），見 `preview-bmad7.md` |
| v6.7.0-pre.2（預覽，未發布；與穩定版 6.6.0 並行，疊在 6.7.0-pre.1 之上） | BAT 介面與契約 v2 欄位同 v6.6.0；派工命令不變。`bmad7` 依隔離驗收修正：v6→v7 遷移中的 repo 也不帶方法論、塔台回寫前確認 `built`、回寫後只提交那個 plan（塔台在工單 repo 跑 `git commit --only`，不 push），見 `preview-bmad7.md` |
| v6.7.0-pre.3（預覽，未發布；與穩定版 6.6.0 並行，疊在 6.7.0-pre.2 之上） | BAT 介面與契約 v2 欄位同 v6.6.0；派工命令不變。`bmad7` 依真 Worker 的驗收修正：工單 `BLOCKED` 後重派同一張 v7 票前，塔台先清掉 plan 的 blocked 並只提交那個 plan（做不到就不重派）；派工參數寫 `ticket <ref>`；Antigravity CLI 的 planning 層已實測。`--wait-started` exit `8` 補一個常見原因：Claude Code 第一次在某個資料夾啟動時停在「是否信任此資料夾」（不重派、不代按，請使用者在 Worker 分頁選信任）。見 `preview-bmad7.md` |
| v6.7.0（正式版 MINOR，取代 6.6.0；6.7.0-pre.1～pre.4 預覽起） | BAT 介面與契約 v2 欄位同 v6.6.0；派工命令不變。新增的是 BMAD v7 方法論轉接 `bmad7`（塔台收單回寫 `done` 與重派前清掉 blocked 都在工單 repo 跑 `tickets.py` 與 `git commit --only`，不經 BAT；派 execution 或 review 層給 Antigravity CLI Worker 時派工摘要多一句未驗證）；`--wait-started` exit `8` 的常見原因補 Claude Code 的「是否信任此資料夾」；agy Worker 的 `agentSessionId` 看原始 JSON、剛開工是 `null` 屬正常；收尾清單在不是 git repo 的專案改列寫過的塔台檔（不經 BAT）。見 `preview-bmad7.md`、`preview-tower-wrapup-clear.md` | 無新門檻（同 6.6.0：契約 v2 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、自動換新 `0.8.2-pre.5`；agy Worker 依 `0.8.1-pre.7` 起的回傳） | 同 6.6.0 |
| v6.8.0-pre.1（預覽，未發布；與穩定版 6.7.0 並行） | BAT 介面、派工命令與契約 v2 既有欄位同 v6.7.0；`bat_contract` 仍是 2。狀態檔新增選填頂層欄位 `id_prefix`（設了 `project-prefix` 才寫）與 `inbox_features` 的值 `prefix`；設了前綴時塔台給人看的文字寫 `XX-U-48`，編號欄位照舊短形（`preview-pending-ids-prefix.md`） | 待辦分頁顯示長形需要支援這個功能的 BAT 版本（還沒發佈） | 不認得 `id_prefix`／`prefix`：照舊顯示短形 `U-48`、照常能回答，不會略過任何一筆 |
| v6.8.0（正式版 MINOR，取代 6.7.0；6.8.0-pre.1 預覽起） | BAT 介面、派工命令與契約 v2 既有欄位同 v6.7.0；`bat_contract` 仍是 2。狀態檔新增選填頂層欄位 `id_prefix`（設了 `project-prefix` 才寫）與 `inbox_features` 的值 `prefix`；設了前綴時塔台給人看的文字寫 `XX-U-48`，編號欄位照舊短形；已與 BAT 0.8.2-pre.9 與前一版聯合驗收（`preview-pending-ids-prefix.md`） | 待辦分頁顯示長形：BAT ≥ 0.8.2-pre.9 | 不認得 `id_prefix`／`prefix`：照舊顯示短形 `U-48`、照常能回答，不會略過任何一筆 |
| v6.8.1（正式版 PATCH，取代 6.8.0） | BAT 介面、派工命令與契約 v2 欄位同 v6.8.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。只改措辭：設了前綴時，工具呼叫之間的進度文字、收尾或總結句、決策日誌記回答的那一筆也寫長形；Antigravity CLI 塔台的 `ask_question` 長形已由 BAT 自動化實測（`preview-pending-ids-prefix.md`） | 無新門檻（同 v6.8.0；待辦分頁顯示長形：BAT ≥ 0.8.2-pre.9） | 同 v6.8.0 |
| v6.9.0-pre.1（預覽，未發布；與穩定版 6.8.1 並行） | BAT 介面、派工命令與契約 v2 欄位同 v6.8.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。`auto_commit` 也管塔台檔：`on` 時塔台每次回覆結束前 commit 這次寫的塔台檔，開原生選單的回覆在加 `menu_open` 之前 commit（`menu_open` 的寫法與 BAT 讀法不變；`preview-auto-commit-tower-files.md`） | 無新門檻（同 v6.8.1） | 同 v6.8.1 |
| v6.9.0（正式版 MINOR，取代 6.8.1；6.9.0-pre.1 預覽起） | BAT 介面、派工命令與契約 v2 欄位同 v6.8.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。`auto_commit` 也管塔台檔：`on` 時塔台每次回覆結束前 commit 這次寫的塔台檔（與產品小變動分開兩個 commit、產品先），開原生選單的回覆在加 `menu_open` 之前 commit（`menu_open` 的寫法與 BAT 讀法不變）；三種塔台已自動驗收（`preview-auto-commit-tower-files.md`） | 無新門檻（同 v6.8.1） | 同 v6.8.1 |
| v6.10.0-pre.1（預覽，未發布；與穩定版 6.9.0 並行） | BAT 介面、派工命令與契約 v2 欄位同 v6.9.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。工單 frontmatter 新增選填鍵 `deliverables`（產出文件清單，Worker 收尾寫入，不受 `inbox_features` 控制），供 BAT 的產出文件視圖讀取（`preview-workorder-deliverables.md`） | 產出文件視圖要支援這個欄位的 BAT（尚未發布）；其他同 v6.9.0 | 舊 BAT 忽略這個鍵，工單卡片照舊；其他同 v6.9.0 |
| v6.10.0（正式版 MINOR，取代 6.9.0；6.10.0-pre.1 預覽起） | BAT 介面、派工命令與契約 v2 欄位同 v6.9.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。工單 frontmatter 新增選填鍵 `deliverables`（產出文件清單，Worker 收尾寫入，不受 `inbox_features` 控制），供 BAT 的產出文件視圖讀取；BAT 讀到超長的 `summary`／`version`／分類會截斷、`path` 超長整筆略過、`series` 格式不符只丟 `series`；已與 BAT 讀取端（原始碼測試）聯合驗收（`preview-workorder-deliverables.md`） | 產出文件視圖：BAT ≥ 0.8.3-pre.2（預覽版）；其他同 v6.9.0 | 舊 BAT 忽略這個鍵，工單卡片照舊；其他同 v6.9.0 |
| v6.10.1（正式版 PATCH，取代 6.10.0） | BAT 介面、派工命令與契約 v2 欄位同 v6.10.0；`bat_contract` 仍是 2、`inbox_features` 的值與 `menu_open` 的形狀不變。開原生選單前的建議寫入順序改回一步（`auto_commit: on` 時先 commit，再用一個 Edit 同時寫 `awaiting_user` 與 `menu_open`、自檢後開選單）；Claude Code 選單每題的 `header` 寫題號，BAT 的選單交接用它辨識選單裡的題（上方〈為什麼 6.10.1 改回同一筆寫入〉） | 無新門檻（同 v6.10.0）；選單開出來之前的回答由 BAT ≥ 0.8.2-pre.1 在條件內保留 | 同 v6.10.0 |
| v6.11.0-pre.1（預覽，未發布；與穩定版 6.10.1 並行） | BAT 介面、派工命令與契約 v2 欄位同 v6.10.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。熱檔大小預算依塔台分頁 `bat_whoami` 回報的 `ctReadLimitBytes` 分級：有 → 上限 = 該值、預算 = 該值 × 0.75（4 MiB → 3 MiB）；沒有 → 512 KiB／400 KB。只看欄位、不比版號；決策頁分批顯示在 BAT 端（`preview-read-limit-budget.md`） | BAT 0.8.4 預覽版起（實際版號發版後補；尚未發布） | 沒有 `ctReadLimitBytes`：預算與上限照 6.10.1（400 KB／512 KiB），量檔與提示行為相同 |
| v6.11.0（正式版 MINOR，取代 6.10.1；6.11.0-pre.1 預覽起） | BAT 介面、派工命令與契約 v2 欄位同 v6.10.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。熱檔大小預算依塔台分頁 `bat_whoami` 回報的 `ctReadLimitBytes` 分級：有 → 上限 = 該值、預算 = 該值 × 0.75（4 MiB → 3 MiB）；沒有 → 512 KiB／400 KB。只看欄位、不比版號；同一 PTY 接回時宣告還原、欄位仍在；「無法讀取」附的上限數字隨回答的主機；決策頁分批顯示在 BAT 端；已與 BAT 0.8.4-pre.1 聯合驗收（`preview-read-limit-budget.md`） | 3 MiB 預算：BAT ≥ 0.8.4-pre.1（預覽版；遠端視窗的 bat-server 也要同版）；其他同 v6.10.1 | 沒有 `ctReadLimitBytes`：預算與上限照 6.10.1（400 KB／512 KiB），量檔與提示行為相同 |
| v6.12.0-pre.1（預覽，未發布；與穩定版 6.11.0 並行） | BAT 介面、派工命令與契約 v2 欄位同 v6.11.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。API 額度 Worker 第一部分：BAT 以 `claude -p` 執行 Worker 時在分頁設 `CT_RUN_MODE=print`，Worker 不等待、不問人（題目 → `BLOCKED` → `需要協助`）、`CT_INTERACTIVE` 視為 0、不啟動 Workflow 與背景子代理；`*insights sessions` 自動納入 `.bat-worktrees` 的 session。塔台端在下一個預覽版（`preview-api-credit-worker.md`） | 同 v6.11.0；`CT_RUN_MODE` 由 BAT 的 API 額度 Worker 功能注入（BAT 尚未發布） | 沒有 `CT_RUN_MODE`：Worker 行為與 6.11.0 相同 |
| v6.12.0-pre.2（預覽，未發布；與穩定版 6.11.0 並行，疊在 6.12.0-pre.1 之上） | 派工命令與契約 v2 欄位同 v6.12.0-pre.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。API 額度 Worker 第二部分（塔台端）：塔台每次派工前讀 `bat_whoami` 的 `apiCreditWorker`，BAT 開關開著、判斷表成立時以 `--agent claude-cli --credit api --max-budget-usd <n>` 派工；exit `14`（`credit: CREDIT_UNAVAILABLE <原因>`）或 helper 不認 `--credit` 時改派訂閱一次；`credit: api` 工單仍是 `PENDING`／`IN_PROGRESS` 的 `需要協助` 視為 BAT 包裝程式代送，依 `apiCost.reason` 改派訂閱；收單讀 `apiCost`，`final: true` 才寫 `api_cost_usd`（`preview-api-credit-worker.md`） | 支援 `apiCreditWorker`、`--credit api`、包裝程式代送與 `apiCost` 的 BAT（BAT ≥ 0.8.4-pre.6，預覽版） | 沒有 `apiCreditWorker` 鍵：一律派訂閱 Worker，與 6.12.0-pre.1 相同 |
| v6.12.0（正式版 MINOR，取代 6.11.0；6.12.0-pre.1～pre.2 預覽起） | BAT 介面、派工命令與契約 v2 欄位同 v6.11.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。API 額度 Worker：塔台每次派工前讀 `bat_whoami` 的 `apiCreditWorker`，BAT 開關開著、判斷表成立時以 `--agent claude-cli --credit api --max-budget-usd <n>` 派工（軟上限，個別覆寫不低於 USD 1；BAT 派工時不檢查剩餘）；exit `14`（`credit: CREDIT_UNAVAILABLE <原因>`；`auth-token` 只看會傳進 Worker 分頁的 `ANTHROPIC_AUTH_TOKEN`）或 helper 不認 `--credit` 時改派訂閱一次；`credit: api` 工單仍是 `PENDING`／`IN_PROGRESS` 的 `需要協助` 視為 BAT 包裝程式代送，依 `apiCost.reason` 改派訂閱；收單讀 `apiCost`，`final: true` 才寫 `api_cost_usd`；Worker 在 `CT_RUN_MODE=print` 時不等待、不問人；已在 BAT 0.8.4-pre.6 用真 key 實機驗收（`preview-api-credit-worker.md`） | API 額度 Worker：BAT ≥ 0.8.4-pre.6（預覽版）；其他同 v6.11.0 | 沒有 `apiCreditWorker` 鍵：一律派訂閱 Worker；沒有 `CT_RUN_MODE`：Worker 行為與 6.11.0 相同 |
| v6.12.1（正式版 PATCH，取代 6.12.0） | BAT 介面、派工命令與契約 v2 欄位同 v6.12.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。只更新 `*insights sessions` 的價目表（加 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5），API 額度 Worker 的預算表與模型係數不變 | 無新門檻（同 v6.12.0） | 同 v6.12.0 |
| v6.13.0（正式版 MINOR，取代 6.12.1） | BAT 介面、派工命令與契約 v2 欄位同 v6.12.1；`bat_contract` 仍是 2、`inbox_features` 的值不變。`*insights sessions` 列出未計價模型（`source.unpriced_models`）、`tower_usage`／`other_usage` 加 `unpriced_tokens`、Haiku 5.5 長 prompt 分段計價；API 額度 Worker 的模型係數改成 Fable 2、Haiku 0.025、Sonnet 0.5、其他 1（下限 USD 1），預算表依規則重算；`--credit api`、`--max-budget-usd`、`--model` 的用法不變 | 無新門檻（同 v6.12.1） | 同 v6.12.1 |
| v6.14.0-pre.1（預覽，未發布；與穩定版 6.13.0 並行） | BAT 介面、派工命令與契約 v2 欄位同 v6.13.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。`bmad7` 對應 BMAD-METHOD 7.3.0（執行層改 Amelia `bmad-agent-dev`，見 `preview-bmad7.md`）；`control-tower/SKILL.md` 的 `--close-worker`、`--answer` 摘要寫全 `--notify-id "$BAT_TERMINAL_ID"`（指令本身不變）；要知道 BAT 版本讀安裝目錄 `resources/package.json` 的 `version` 或 `bat-terminal.mjs --version` | 無新門檻（同 v6.13.0） | 同 v6.13.0 |
| v6.14.0（正式版 MINOR，取代 6.13.0；6.14.0-pre.1 預覽起） | BAT 介面、派工命令與契約 v2 欄位同 v6.13.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。`bmad7` 對應 BMAD-METHOD 7.3.0（執行層改 Amelia `bmad-agent-dev`，見 `preview-bmad7.md`）；`control-tower/SKILL.md` 的 `--close-worker`、`--answer` 摘要寫全 `--notify-id "$BAT_TERMINAL_ID"`（指令本身不變）；要知道 BAT 版本讀安裝目錄 `resources/package.json` 的 `version` 或 `bat-terminal.mjs --version` | 無新門檻（同 v6.13.0） | 同 v6.13.0 |
| v6.15.0（正式版 MINOR，取代 6.14.0） | BAT 介面、派工命令與契約 v2 欄位同 v6.14.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。熱區數量提醒（`archive_hint_threshold`，塔台開工面板與 `*clear` 各一行，BAT 不另外提醒）；`RECOVERY_PENDING` 在使用者回報已回答後只重派一次、仍被擋就停下（BAT 0.8.5-pre.5 起錯誤訊息會指出提示在第一個 BAT 視窗，選用） | 無新門檻（同 v6.14.0） | 同 v6.14.0 |
| v6.16.0（正式版 MINOR，取代 6.15.0） | BAT 介面、派工命令與契約 v2 欄位同 v6.15.0；`bat_contract` 仍是 2、`inbox_features` 的值不變。`_tower-state.md`、`_decision-log.md` 的塔台讀取預算（200 KB、400 KB，與依 `ctReadLimitBytes` 的預算取小；BAT 的讀法與上限不變）；〈立即待辦〉收工封存（收尾清單 S1）；yolo「需要使用者動手」題型沿用 `--ask` 通道（`options` 空陣列）與 `A-n`，不改 BAT 契約 | 無新門檻（同 v6.15.0） | 同 v6.15.0 |

`BAT_HELPER_NODE`（v5.2.1）沒有版本門檻：本機沒有這個變數就用 `node`，只有遠端分頁會由 BAT 注入。
版號以 CT 的 `version-governance.md` § 歷史版號表 與 `auto-session.md` § 依賴的 BAT 基礎設施 為準；v5.1.0 的 BAT 版本出自 CT `CHANGELOG.md` [5.12.3]：[5.1.0] 原寫 `0.6.1-pre.3`，v5.12.3 依 BAT 塔台回覆更正為 `>= 0.6.1-pre.4`（歷史段落不改）。
