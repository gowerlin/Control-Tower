---
title: 觀測與改進：status／insights／fieldguide
description: ct-status 從檔案讀狀態並抓出 drift；決策日誌是 append-only 的選項分析；ct-insights 用工單紀錄算健康度與原則衝突；FIELDGUIDE 與 DESIGN.md 把反覆出現的做法沉澱成規範；Debug 三層防線與品質閘門擋住重蹈覆轍。
---

# 觀測與改進：status／insights／fieldguide

<p class="ct-lead">一句話：既然所有事都寫在檔案裡，檔案本身就是儀表板；CT 提供一組只讀或「讀了再開工單」的工具，從工單、決策日誌與學習紀錄看出現在的狀態、過去的模式，以及值得沉澱成規範的做法。</p>

這一篇的工具有一個共同點：**看的人不動手改**。`ct-status` 預設不改任何檔案；`ct-insights` 只讀紀錄、產出報告；塔台的 `*fieldguide` 只做讀取和分析，需要改檔時一律開工單交給 Worker。觀測與改進是兩件事，分開才不會讓「看一眼」變成「順手改掉」。

## `ct-status` 與 drift 偵測 {#status}

`ct-status` 可以在任何 session 執行，從檔案回報工單狀態：

| 參數 | 行為 |
|---|---|
| `T####` 或路徑 | 顯示一張工單的狀態與主要元資料 |
| 空白或 `all` | 彙整熱區工單 |
| `sync` | 比對工單檔與 `sprint-status.yaml` |
| `active` | 強調還需要塔台或 Worker 處理的項目 |

讀取順序有兩條關鍵規則。第一，**frontmatter 優先**，只有沒有 frontmatter 的舊工單才退回讀正文的元資料表；兩者不一致時回報 `metadata_drift` 並以 frontmatter 為準，不默默修掉。第二，**未知的狀態就是 `UNKNOWN`**，絕不硬轉成 `PENDING`，否則一張狀態寫錯的工單會看起來像還沒開始。

狀態分成三桶：進行中（`PENDING`、`IN_PROGRESS`、`PAUSED`、`URGENT`）、需要塔台判斷（未解決的 `PARTIAL`、`BLOCKED`、`FAILED`、`INTERRUPTED`、`UNKNOWN`）、已結束（`DONE`、`CLOSED`、`WONTFIX` 等）。`INTERRUPTED` 是 session 中斷後塔台已另開接續工單或重派的原工單，塔台確認接續工單接手後就可以結掉；在那之前 `ct-status` 把它列在這一桶，工單有寫接續工單時一併列出編號。`PARTIAL` 只是某個時間點的未完成；卡點已被後續工單或範圍決策解除時，`ct-status` 會把它列為「可補正的已解決 PARTIAL」，建議塔台改成 `DONE`。

`ct-status` 是唯讀的，所以它跑[落點檢查](./landing-check)時從不停下來，而是把 C-0 到 C-3 的結果和狀態一起報告。在錯的 repo 讀到的狀態若看起來一切正常，比報錯更危險，所以結果要攤開來給你看。輸出保持精簡：編號、標題、狀態、時間、必要時的範圍或 commit、卡點或下一步，以及 drift 或同步不一致的警告；大型專案先給摘要，只列出進行中與不一致的項目。

## 決策日誌：append-only 的選項分析 {#decision-log}

`_decision-log.md` 記下每一個值得留下來的決策。格式固定：上方是倒序的索引表（`ID`、日期、決策、相關工單），下方是倒序的詳細紀錄，每條一個 `### D### 日期 — 標題` 區段（編號是 `D` 加三位以上數字：從 001 起，超過 999 照常往上、不補到固定位數，6.7.0 寫明），必填五個欄位：

- **背景**：當時的情境
- **選項**：至少兩個，以 `[A]`、`[B]` 標記並附簡短說明
- **決定**：選哪一個，以及理由
- **影響**：會動到哪些範圍
- **相關工單**

觸發方式有兩種：你主動說「記錄一個決策」或「我們決定了……」，或塔台在討論中認出重要的架構決策，主動問你要不要記。塔台會先以選項分析的格式整理出預覽，**你確認後才寫入**，同時更新索引與 `_tower-state.md` 的編號追蹤。決策日誌是 **append-only**：塔台不刪除也不修改已有的紀錄。塔台也不會主動建立這個檔，只在環境偵測時提示可以建立。

決策日誌也是其他機制的依據：yolo 下塔台代決 Worker 的提問要記進決策日誌，Workflow 授權要引用你同意的那條決策，`*sync` 會驗證索引與詳細紀錄的數量一致。

v5.13.0 起格式寫得更嚴，因為 BAT 指揮塔的決策頁也讀這個檔：索引表頭是 `ID`（舊寫法是 `#`）、每一列都以 `|` 開頭和結尾、格子裡不放 `|`、熱檔裡的每一筆決策都要有索引列、詳細紀錄的標題固定是 `### D### YYYY-MM-DD — 標題`。人看起來一樣的表格，解析器不一定一樣：少一個列尾的 `|`，BAT 就從那一列截斷，後面的決策全部看不到。`*sync` 的格式驗證會指出要改的地方，但不會自動改。

append-only 的檔總會越長越大。超過大小預算時塔台會提示**收斂**，何時做由你決定：較舊的詳細紀錄**原文**搬到 `_archive/decisions/` 的封存檔，熱檔保留涵蓋全部決策的索引表，標了 🔴 的危害規則整段留在熱檔。搬的是位置、不是內容，所以和 append-only 不衝突。

6.11.0 起，收斂的目標是讓熱檔回到**生效預算的一半以下**；6.16.0 起決策日誌的生效預算另與塔台讀取預算 400 KB 取小，所以目標一律約 **200 KB**（6.11.0～6.15.0 在 BAT 回報上限 4 MiB 時約 1.5 MiB，見下一節的[兩級預算](#budget-tiers)與[塔台讀取預算](#tower-read-budget)）；索引表照舊保留全部決策，不刪也不縮短索引列。索引表本身已經超過一半時（6.16.0 起不分級別；之前只在 BAT 沒有回報上限的 400 KB 級），詳細紀錄盡量搬，範圍可以延伸到最新的決策；搬到只剩 🔴 危害規則仍然超過就停，記下現況並提示「這個檔在沒有回報上限的 BAT 上可能讀不到，升級 BAT 後即可」。封存檔名寫整段範圍（`_decision-log-D<起>-D<迄>.md`），範圍內因 🔴 留在熱檔的紀錄不影響檔名；收斂紀錄多記當時的級別。

## BAT 塔台面板為什麼會空 {#bat-panel}

BAT 視窗裡的指揮塔面板（總覽、決策、臭蟲、待辦池、工單）直接讀 CT 寫的檔。v5.13.0 把 BAT 依賴的部分寫成一份讀取契約（v5.13.1 對照到 BAT `0.7.1-pre.9`），最常碰到的是檔案大小：

- **BAT 的讀檔上限**：沒有回報上限的 BAT 是 524,288 bytes（512 KiB）。6.11.0 起，BAT `0.8.4-pre.1` 以上在塔台分頁回報 `ctReadLimitBytes`（目前 4 MiB），指揮塔面板讀 CT 熱檔的上限就是這個值（見下方[兩級預算](#budget-tiers)）。超過上限就整檔不讀。各頁的表現看 BAT 版本：
  - BAT `0.7.1-pre.9`（預覽版，已含在 0.8.0 以後的正式版）起，決策、臭蟲、待辦池、Epics、Sprint 頁讀不到時顯示「無法讀取」和檔名，太大時附上 KB 數；太大的工單仍列在清單裡，狀態是 UNKNOWN。「無法讀取」附的上限數字是回答讀檔那台主機實際用的上限：有回報上限的 BAT 顯示該值（例「上限 4096 KB」），遠端視窗連到沒升級的 bat-server 仍顯示「上限 512 KB」。
  - 有回報上限的 BAT，決策頁讀得到超過 512 KiB 的決策日誌、分批顯示；同一個檔在 BAT 的檔案頁籤、Markdown 預覽仍受 512 KiB 限制、打不開，這是預期。
  - 更舊的 BAT 多數頁**不報錯**：決策頁顯示「沒有找到決策」，臭蟲與待辦池是空清單，太大的工單直接從清單消失。
  - 總覽在兩種版本都會說檔案太大；有回報上限的 BAT 讀 `_tower-state.md`、`_tower-config.yaml` 太大時也附 KB 數與上限。檔案不存在時各頁照舊是空的，不算錯誤。

  所以面板空了或說無法讀取，都先量檔案大小。
- **CT 的預算比上限低一截**：BAT 回報上限時是上限 × 0.75（4 MiB → 3 MiB），沒有回報時是 400 KB（409,600 bytes），留空間給「已經提示、還沒收斂」的那幾個 session。BAT 會報錯之後，沒有回報上限的這一級仍然保留 400 KB：這時塔台不知道讀檔的 BAT 是哪一版、上限多少，舊版超過上限照樣靜默變空；而且「無法讀取」只讓問題看得見，那一頁照樣沒有內容。
- **量位元組，不數字元**：中文一個字佔 3 bytes。bash 用 `stat -c %s <檔>`，PowerShell 用 `(Get-Item <檔>).Length`。塔台啟動和 `*sync` 會量 `_tower-state.md`、`_decision-log.md`、`_bug-tracker.md`、`_backlog.md` 等熱檔（`*sync` 另量熱區單據），超過時印一行提示並指出收斂方式（6.11.0 起提示行帶出是哪一級，例「超過預算 3 MiB（BAT 回報上限 4 MiB）」「超過預算 400 KB（BAT 未回報上限）」）：決策日誌照上一節收斂，BUG 與待辦索引靠 `*archive` 歸檔後重建，單張工單把長篇證據移到另一個檔。提示不阻擋，塔台也不自動收斂。

大小之外，契約也列出各檔 BAT 依賴的格式。例如 BUG 索引的狀態只看那一列所在的區段標題；嚴重度格子要寫 `🔴 High`，只寫 emoji 時 BAT 顯示 Unknown，按等級篩選就會漏掉。BAT `0.7.1-pre.9` 起只寫 `critical` 也算 High，但更舊的 BAT 會顯示 Unknown，所以 critical 的 BUG 在索引裡照舊寫 `🔴 High（critical）`。CT 不為了面板去改單據本身的值，只照契約寫索引。

**字串寫法與寫入後自檢（v6.0.1+）**：檔案不大、面板還是少了下一個編號與待辦，再看 `_tower-state.md` 檔頭的機器可讀摘要能不能解析。摘要是 YAML frontmatter，只要一個值寫壞，整份都讀不到，BAT 照相容規則當成沒有摘要。最常見的是把含 Windows 路徑的文字放進雙引號字串（`\U`、`\b` 這類組合會被當成跳脫）。6.0.1 起 CT 寫 frontmatter 時，含反斜線的值用單引號或正斜線、自由文字一律加引號，寫完先跑 `check-frontmatter.py` 自檢、解析失敗不 commit（6.4.0 起另擋同一層重複的鍵 `duplicate-key`：重複的鍵一樣會讓面板整份讀不到，處理方式是合成一個鍵）；能解析的舊檔不追改（見[檔案即真相來源 › 字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)，6.16.0 起同一節有可以照抄的自檢指令）。契約 v1（`summary_version: 1`）的欄位與型別都沒變，BAT 端不必改；已經寫壞的檔，在那個工作區的塔台換上 6.0.1、下次寫入並自檢時修好。

### 兩級預算（6.11.0 起） {#budget-tiers}

6.11.0 起，熱檔的大小預算依 BAT 回報的讀檔上限分兩級。決策日誌的索引表保留全部決策、只會越來越大，長期在用的專案光是索引就快超過 400 KB，收斂再也壓不回去；BAT 實測讀幾 MB 的檔不是瓶頸，於是對 CT 熱檔放寬讀檔上限，並在塔台分頁的 `bat_whoami` 回報 `ctReadLimitBytes`。

| 級別 | 什麼時候 | 生效上限 | 生效預算 |
|---|---|---|---|
| BAT 回報上限 | 塔台開工時讀到的 `ctReadLimitBytes` 是正整數、且不小於 524,288 | 該值（目前 4,194,304 = 4 MiB） | 該值 × 0.75（3,145,728 = 3 MiB） |
| BAT 未回報上限 | 其他情況：舊 BAT、舊 bat-server、不在 BAT 裡、Codex 或 Antigravity CLI 塔台沒有 BAT MCP、呼叫失敗、值不合格 | 524,288（512 KiB） | 409,600（400 KB） |

- **怎麼取**：塔台開工時呼叫 `bat_whoami` 的那一次一併讀，不另呼叫；`*sync` 與之後的量檔沿用開工時的級別，換新對話或重新 `/control-tower` 才重取。BAT 的 helper CLI 沒有對應的查詢，所以 BAT MCP 不可用時就是讀不到。
- **只看欄位在不在，不比 BAT 版號**：上限由回答塔台分頁的那台主機決定（本機是 BAT 主程式、遠端視窗是 bat-server），版號看不出遠端 bat-server 的上限。值不合格（`0`、負數、字串、小於 524,288）當成沒有欄位，上限不會比 512 KiB 低。
- **需要的 BAT**：`0.8.4-pre.1` 以上（預覽版）；遠端視窗的 bat-server 也要升到同一版，那個視窗才回報上限。舊 BAT 不必升級，也不會出錯，塔台照 400 KB 級（見[相容版本對照](/versions/compatibility)）。
- **宣告還原**：BAT 重開後同一個 PTY 程序接回時，塔台宣告會還原、欄位仍在；⏻ 重啟、recovery 重建、新 PTY、Recovery「重新開始」不還原，要重新宣告。塔台每次開工都宣告，所以照常取得。
- **只對指揮塔面板有效**：BAT 的檔案頁籤、Markdown 預覽仍是 512 KiB，超過的熱檔在那裡打不開是預期，不是錯誤。
- **已知限制**：值只代表回答這個塔台分頁的主機；同一個專案若另從舊 bat-server 的遠端視窗看，超過 512 KiB 的檔在那裡仍讀不到。
- **沒有回報時與 6.10.1 完全相同**：門檻、量檔、提示與收斂都照舊，提示行只多標明「BAT 未回報上限」。契約版本不變（`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 不變），狀態檔不加預算欄位，設定鍵與命令也都不變。

### 已經驗過的（6.11.0） {#budget-verified}

6.11.0 發佈前，塔台與 Worker 以預覽版在暫存測試專案自動跑（非互動模式），BAT MCP 由回應形狀與實機相同的模擬 server 提供，可以設定帶不帶這個欄位、帶什麼值；欄位的實機回報與決策頁畫面另在 BAT `0.8.4-pre.1` 上確認（與 CT `CHANGELOG.md` `[6.11.0]` 的〈實機驗證〉同義）：

- **BAT 實機回報**：BAT `0.8.4-pre.1` 的塔台分頁，`bat_whoami` 實際帶 `ctReadLimitBytes: 4194304`；BAT 重開、同一個 PTY 接回後仍帶。
- **兩級門檻與提示行**（Claude Code 塔台）：回報 4 MiB 時，356,565 bytes 的決策日誌不提示、3,200,000 bytes 印 ⚠️「超過預算 3 MiB（BAT 回報上限 4 MiB）」、4,300,000 bytes 印 🔴「超過 BAT 回報上限 4 MiB」；不帶欄位時，450,000 bytes 印 ⚠️「超過預算 400 KB（BAT 未回報上限）」、600,000 bytes 印 🔴「超過 512 KiB（BAT 未回報上限）」，門檻與 6.10.1 相同。
- **`*sync` 沿用**：同一個 session 開工後再跑 `*sync`，整個 session 只呼叫一次 `bat_whoami`，`*sync` 的提示行與開工相同。
- **防呆與 MCP 不可用**：回報值 100000（小於 524,288）當成沒有欄位、照 400 KB 級；沒有 BAT MCP 時照 400 KB 級，不報錯、不重試、不改用其他查詢。
- **Codex、Antigravity CLI 塔台**：取得欄位後同樣用 3 MiB 級、只呼叫一次，提示行與 Claude Code 相同。
- **收斂兩個案例**：3 MiB 級、3,200,000 bytes 的決策日誌收斂後 1,572,254 bytes（不超過 1.5 MiB），索引列全留；400 KB 級、索引表 220,550 bytes 時，詳細紀錄搬到只剩 🔴 仍超過就停（900,000 → 241,222 bytes），記下現況與升級 BAT 的提示，索引列不刪、不縮短；熱檔與封存檔同一個 commit。
- **BAT 決策頁**（在 BAT `0.8.4-pre.1` 實機看）：600,000 bytes 的決策日誌在決策頁讀得到、分批顯示；同一個檔在檔案頁籤顯示太大（預期）；4,300,000 bytes 的決策頁顯示「無法讀取」並附上限 4096 KB。

同一版 Worker 提問題目寫成 JSON 的驗證見 [Worker 向塔台提問](./worker-questions#channels)。

### 已知未驗（6.11.0） {#budget-unverified}

與 CT `CHANGELOG.md` `[6.11.0]` 的 Known unverified 同義：

1. 遠端視窗連到沒升級的 bat-server：依 BAT 的程式與測試，那台主機不回報欄位（塔台照 400 KB 級），超過 512 KiB 的檔顯示「無法讀取」並附上限 512 KB；還沒有實機觀察。
2. 真實 BAT 的 Codex、Antigravity CLI 塔台分頁會不會帶這個欄位：CT 拿到欄位後的行為已驗證（見[已經驗過的](#budget-verified)），但 BAT 注入的 MCP（Codex）與 BAT 的 agy plugin（Antigravity CLI）在實機塔台分頁帶不帶這個鍵，目前只有 BAT 原始碼確認。
3. Codex Worker 照新的提問摘要送出題目：還沒有觀察（Claude Code Worker 已驗證）。
4. 真實 BAT 塔台分頁加上超過 3 MiB 的熱檔、同一次執行的端對端：還沒跑（欄位的實機回報與門檻行為分別驗過）。

預覽版 6.11.0-pre.1 的四項：塔台讀到欄位、用 3 MiB 預算量檔已驗證（同一次執行的端對端是上方 4）；遠端舊 bat-server 是上方 1；Codex、Antigravity CLI 塔台取值在 CT 端已驗證，BAT 實機分頁帶不帶欄位是上方 2；Worker 照新摘要送出 Claude Code 已驗證，Codex 是上方 3。

### 塔台讀取預算（6.16.0 起） {#tower-read-budget}

兩級預算回答的是「BAT 讀不讀得到」。塔台自己讀檔另有上限：Claude Code 的 Read 一次最多讀 256 KB，單次輸出也有上限。BAT 回報 4 MiB 之後，狀態檔長到三百多 KB 也不會被提示，塔台開工時讀不完，只好分段讀、用臨時腳本改檔，或在大檔裡憑記憶寫比對字串，常常讀錯行、改錯地方。所以 6.16.0 起，兩個熱檔另有**塔台讀取預算**，開工與 `*sync` 量檔時和兩級的生效預算**取小**：

| 檔 | 塔台讀取預算 | 為什麼是這個數 |
|---|---|---|
| `_tower-state.md` | 204,800 bytes（200 KB） | 塔台每次開工都整份讀它；比 256 KB 留約 50 KB，給提示後到收斂前的幾個 session |
| `_decision-log.md` | 409,600 bytes（400 KB） | 塔台分段讀（索引表與最新幾筆），可以比狀態檔大；沿用「BAT 未回報上限」一級的 400 KB，讓 BAT 回報 4 MiB 時收斂也照常發生 |

- **實際上一律是這兩個數**：BAT 回報上限一級的生效預算（3 MiB）比上表大，所以 ⚠️ 門檻是上表的值；BAT 未回報上限一級的決策日誌兩者都是 400 KB。提示行例：`⚠️ _decision-log.md 711,376 bytes，超過塔台讀取預算 400 KB，建議收斂（decision-log-system.md § 收斂）`。
- **🔴 不變**：BAT 讀不到的門檻仍是所在級別的生效上限；同時超過時照常印 🔴 那一行，一檔只印一行。
- **其他熱檔不受影響**：`_bug-tracker.md`、`_backlog.md`、`_tower-config.yaml`、熱區單據照舊只看兩級。
- **不分 runtime**：Codex、Antigravity CLI 塔台的讀檔工具上限不同，預算照同一組數字；同一個專案換 runtime 的塔台，提示也一樣。
- **這是 CT 自己的預算**：BAT 的讀法、上限、`ctReadLimitBytes` 的取法都不變，也沒有新設定鍵。
- **怎麼變小**：狀態檔收工一次就好——〈立即待辦〉只留本 session 的紀錄與過去 session 的一行摘要，逐筆紀錄由收尾清單 S1 封存（見[塔台收尾清單 › 〈立即待辦〉與收工封存](./tower-wrapup#s1)）；決策日誌照上方的收斂，目標約 200 KB。
- **已經驗過的**：用合成狀態檔（315,729 bytes）照規則跑一次第一次收工封存，封存前量檔會印塔台讀取預算的提示，封存後（7,738 bytes）不印。
- **還沒驗的**：提示沒有在真實塔台開工時印過；只量了一個專案的兩個熱檔大小（狀態檔低於 200 KB、決策日誌超過 400 KB）。

## `ct-insights`：從紀錄看健康度 {#insights}

`ct-insights` 分析 CT 的使用狀況，有三個作用域：

| 作用域 | 誰執行 | 看什麼 |
|---|---|---|
| `/ct-insights`（專案層） | 獨立 skill，任何 session | 本專案 `_ct-workorders/` 的工單、塔台狀態、決策日誌、學習紀錄、`sprint-status.yaml` |
| `/ct-insights global`（全局層） | 獨立 skill，任何 session | 全局層加上專案索引登記的每個專案，比較跨專案模式、全局學習品質、Playbook 使用率與成長曲線 |
| `*insights`（session 層） | 塔台內建指令 | 只看這一輪塔台 session：派了幾張、被糾正幾次、有沒有越權、context 還剩多少 |

專案與全局報告以數據面板開頭（分析期間、工單總數、完成率、平均耗時），接著是**工單健康度**五項指標：

| 指標 | 計算 | 健康基準 |
|---|---|---|
| 完成率 | DONE ÷ 總數 | ≥ 80% |
| 熔斷率 | BLOCKED ÷ 總數 | ≤ 20% |
| 估時偏差 | \|實際 − 預估\| ÷ 預估 | ≤ 50% |
| 首次完成率 | 從未 PARTIAL 或 FAILED 的 DONE ÷ 總數 | ≥ 60% |
| 回報品質 | 回報區有結構化內容的比例 | ≥ 80% |

再往下是「做得好的地方」「需要改善的地方」「原則衝突」「趨勢分析」「改善建議」與「學習記憶庫健康度」。好的模式例如排除法驅動的除錯、跨專案引用契約、結構化回報、遇到洋蔥問題時拆層；壞的模式例如同時追好幾條線、回報區只寫「完成」兩個字、單張工單拖超過一小時、審查發現問題卻沒有修正工單。原則衝突則對照 CT 的核心原則，例如塔台出現分析程式碼的痕跡、工單檔與 `sprint-status.yaml` 不一致、審查有 CRITICAL 卻沒有後續修正。

報告規則刻意保守：**先給發現並附上工單編號或檔案證據**、觀察到的事實和推論分開寫、不從不完整的紀錄過度推論。工單少於三張時，只給局部觀察，不談趨勢。v5.11.0 起還有 `*insights workflow [T#### …]`，用預篩腳本判斷哪些工單**不適合** Workflow，並給出附證據位置的提示；它不會自動標記或修改工單（見 [自我學習、Playbook 與 Workflow](./learning-playbook-workflow#three-way)）。

6.0.0 起另有兩個只讀的子命令，都讀 Claude Code 留在本機的 session 紀錄：

- **`*insights sessions`**：依工單彙總 token 用量與估算成本，回答「這張工單、這次塔台對話用了多少」。Worker 收尾時把自己的 session id 寫進工單的 `session_ids`，塔台收單時補記，所以原始紀錄清掉之後仍對得上工單。統計出的候選事實可以用 `/ct-evolve --facts-from` 接進學習流程。只支援 Claude Code。6.12.0 起，沒給 `--project` 時自動加上 BAT 隔離派工的 worktree 專案目錄：BAT 把隔離工單的 worktree 放在 `<上層>/.bat-worktrees/<目錄名>/<T####>`，它的 Claude Code 紀錄在另一個專案目錄，以前只讀目前目錄那一個，所以漏算隔離工單的 session；現在只用整串比對收進這些目錄（名稱開頭相同的別的 repo 不會被收進來），stderr 印納入的目錄數。給了 `--project` 時行為不變，同一個 session id 只算一次。[API 額度 Worker](./api-credit-worker) 的花費另由塔台收單時寫進工單的 `api_cost_usd`。估算用的價目表在 `ct-insights/scripts/pricing.json`：6.12.1 起含 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5。session 紀錄裡的模型要與價目表的 id 完全相同才計價，不在表上的（例如剛上市、價目表還沒更新的模型）計入 `unpriced_tokens`、不計價，整段都未計價時估算花費是 0；新模型要等價目表更新才計價。6.13.0 起，報告另外列出未計價的模型（`source.unpriced_models`：模型 id 與各自的 token 數，多的在前），塔台與其他 session 的合計（`tower_usage`、`other_usage`）也帶 `unpriced_tokens`，文字輸出有未計價時多一行提示，不會只看到估算花費 0；Claude Haiku 5.5 依 prompt 長度分段計價：prompt（input＋快取讀取＋快取寫入）超過 100,000 token 的 request 全部用較高的長 prompt 價，逐 request 判定。
- **`*insights tools`**：找出每一輪 context 都載入、卻很少或從來沒用到的 skill、plugin、MCP server、agent 類型與內建工具，依工單類型分組，寫明在哪一層（專案、使用者、claude.ai 帳號）用哪個設定關掉。**只建議、不改設定**，要不要套用由你決定，改完開新 session 才生效。

**讀哪個目錄（v6.1.1 起）。** 這兩個子命令與塔台收單時寫的用量快照，都由 `ct-insights` 附帶的 `ct-session-stats.py` 讀 Claude Code 的紀錄。預設位置跟著 `CLAUDE_CONFIG_DIR` 走：設了（去掉前後空白後不是空的）就讀 `$CLAUDE_CONFIG_DIR/projects`（session 紀錄）、`$CLAUDE_CONFIG_DIR`（使用者設定）與 `$CLAUDE_CONFIG_DIR/.claude.json`；沒設時讀 `~/.claude/projects`、`~/.claude`、`~/.claude.json`；命令列明確給的 `--projects-dir`、`--claude-home`、`--claude-json` 一律優先。6.1.0 以前三個位置寫死在家目錄，在隔離設定目錄裡跑的塔台收單時讀不到紀錄，快照只能跳過；沒設 `CLAUDE_CONFIG_DIR` 的人行為不變。

## FIELDGUIDE：把做法沉澱成規範 {#fieldguide}

FIELDGUIDE 是專案的 coding 教戰手冊，分三層：L1 設計哲學、L2 決策樹、L3 本專案的具體快照。塔台的 `*fieldguide` 指令只做讀取和分析，所有寫入都開工單交給 `/ct-fieldguide` 在 Worker session 執行：

| 指令 | 時機 | 塔台做什麼 |
|---|---|---|
| `scan [N]` | 事後 | 讀最近 N 張已完成工單的回報區，找出新的 coding 標準候選 |
| `add [topic]` | 日常 | 互動式整理一個主題，草擬三層內容 |
| `audit [module]` | 主動 | 比對 FIELDGUIDE 與實際程式碼，找出過時或不一致 |
| `init` | 新專案 | 偵測技術棧與既有慣例，產生初版 |
| `debt [topic]` | 技術債 | 找出同一議題的多種做法，建議統一方案 |
| `design` | 視覺規範 | 檢查 DESIGN.md 狀態，必要時產生擷取工單 |

`scan` 有兩種提取方式：有 `[FG]`、`[FG-DEBT]`、`[FG-PROMOTE]` 標記的內容直接提取；沒有標記時，從「遭遇問題」和「互動紀錄」裡的技術決策推斷，這類候選會標「（語義推斷）」提醒你多確認。`*evolve` 也會把學習紀錄裡的 `[FG-CANDIDATE]` 橋接過來。`audit` 和 `debt` 的差別在於比對對象：`audit` 看 FIELDGUIDE 和程式碼一不一致，`debt` 看程式碼內部同一件事有沒有好幾種做法。

專案規則要晉升為全局規範，必須在多個專案重複出現（或你明確要求）、觸發條件和做法夠通用、專案專屬的名稱已經拿掉，並且檢查過和既有全局規範有沒有衝突。

## DESIGN.md：視覺規範擷取 {#design}

視覺規範不寫進 FIELDGUIDE，而是另外放在 DESIGN.md，兩者互相連結、不重複。`/ct-fieldguide design` 從程式碼或網址擷取：design token 與 CSS 變數、字體與間距尺度、顏色用法與寫死的顏色、元件狀態與版面規則、斷點、無障礙限制，以及框架的 UI 慣例。原則是**不從零星的數值推斷出一套品牌系統**，要有證據。`*fieldguide design check` 可以快速比對 DESIGN.md 和程式碼是否一致。

## Debug 三層防線與品質閘門 {#debug}

Worker 遇到問題時，塔台依序建議三層：

1. **TDD／ATDD（預防）**：問題出在缺少測試，就先寫測試定義預期行為，讓開發目標變成「紅轉綠」。
2. **診斷腳本（自動化偵測）**：錯誤難重現或 log 量大時，派一張診斷工單讓 Worker 寫 log parser、狀態檢查這類腳本，由你執行後把結果寫回工單，目標是把一萬行 log 濃縮成二十行結論。
3. **結構化 log 分析（最後手段）**：提供 grep、jq、awk 指令讓你先過濾，過濾後不超過五十行。**絕對不把原始 log 直接貼進任何 AI session**。

品質閘門有兩條。一是「審查 → 修正 → 交付」：審查工單回報有 CRITICAL 或 HIGH 發現時，**強制**先派修正工單，不可直接進下一階段；原始 CRITICAL 很多時，修正後再派覆核。二是交叉驗證：產出文件的 session 和審查它的 session 必須分開，避免確認偏誤。這兩條也是 `ct-insights` 檢查原則衝突時會看的地方。

::: tip 命令範例
本頁的指令與指標都是摘要，完整參數以 reference 為準。
:::

## 延伸閱讀 {#further-reading}

- `ct-status/SKILL.md`（§ Modes、§ Read Order、§ Landing Zone Check、§ Status Buckets、§ Output）
- `control-tower/references/decision-log-system.md` § 格式規格、§ 塔台操作流程、§ 與 `*sync` 的關係、§ 收斂（6.11.0 起切點目標是生效預算的一半以下）
- `control-tower/references/memory-protocol.md` § BAT 塔台面板讀取契約（§ 大小預算（6.11.0 起依 `ctReadLimitBytes` 分兩級，兩級預算的唯一權威；收斂的切點目標見 `decision-log-system.md` § 收斂）、§ 各檔要求、§ 值域對照（嚴重度／優先級））、§ YAML frontmatter 字串寫法與寫入後自檢（v6.0.1+）
- `ct-insights/references/analysis-rules.md` § Session 用量統計（`*insights sessions`）、§ 工具清單建議（`*insights tools`）（v6.1.1 起預設路徑跟隨 `CLAUDE_CONFIG_DIR`）；`ct-evolve/SKILL.md` § Session Evidence
- `ct-insights/SKILL.md`（§ Scope、§ Analysis Flow、§ Report Rules）、`ct-insights/references/report-template.md` § 工單健康度（5 項指標）、§ 完整報告結構（Project / Global）
- `spec/CT設計規格-ct-insights使用模式分析.md` § 三、分析維度、§ 四、三個作用域的詳細行為
- `control-tower/references/fieldguide-commands.md`（§ 命令總覽）、`ct-fieldguide/SKILL.md`
- `control-tower/references/debug-strategies.md` § Debug 三層防線、§ 品質閘門
- `control-tower-guide/references/preview-read-limit-budget.md`（熱檔大小預算與 BAT 讀取上限，6.11.0）、`control-tower-guide/references/bat-integration.md` § 熱檔大小預算與 BAT 讀取上限（v6.11.0+）
- CT `CHANGELOG.md` `[6.11.0]`；CT 安裝與使用指南 § 2.84
- CT `CHANGELOG.md` `[6.12.0]`（Fixed：`*insights sessions` 納入 worktree）；CT 安裝與使用指南 § 2.85
- CT `CHANGELOG.md` `[6.12.1]`（價目表補 4 個模型）；CT 安裝與使用指南 § 2.86
- CT `CHANGELOG.md` `[6.13.0]`（未計價模型清單、Haiku 5.5 長 prompt 分段計價）；CT 安裝與使用指南 § 2.87

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
