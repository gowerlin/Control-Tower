---
title: Worker 向塔台提問
description: yolo 下 Worker 不問你，改把題目寫進工單問塔台；BAT 結構化通道和工單通道擇一，一次問多題只叫醒塔台一次，等不到答覆就退回 BLOCKED，由塔台在 Renew 區段答覆後重派。
---

# Worker 向塔台提問

<p class="ct-lead">一句話：yolo 下沒有人在 Worker 分頁旁邊，所以 Worker 的問題改寄給塔台。題目一律先寫進工單並 commit，再從 BAT 通道或工單通道擇一送出；塔台在範圍內代決，範圍外的事轉問你，等不到答覆就退回 BLOCKED 交給 Renew。</p>

## 為什麼要改問塔台 {#why}

yolo 的前提是「人不在旁邊」：Worker 自動送出、塔台自主派下一張。這時 Worker 若用 AskUserQuestion 這類工具問使用者，整條流程就停在一個沒人看的分頁上。v5.5.0 的做法是把問題的收件人從使用者換成塔台：塔台本來就在讀工單檔，也握有決策日誌與 PLAN 的全局視角。

這條規則只適用 `CT_MODE=yolo` 的 `ct-exec` Worker。非 yolo（`on`、`ask`、`off`，或 `CT_MODE` 缺值而降級為 `ask`）完全不適用，研究型工單照常向使用者提問。反過來說，yolo Worker **不得**使用任何向使用者提問的工具，研究型工單、`CT_INTERACTIVE=1` 也一樣；違規時塔台可能經 [斷點 D](./yolo#d) 發現。

<QuestionFlow />

## 什麼值得問 {#what-to-ask}

只問一種事：**工單範圍內、自己定不了、猜錯會返工**的選擇。

- 能依工單、決策日誌或專案慣例（`CLAUDE.md`、`AGENTS.md`、FIELDGUIDE 等）自己決定的，不問：自己決定，在回報區寫下理由。
- 範圍外的事能記成候選、收尾時回報的，就記下來；非得現在決定要不要擴大範圍才能繼續的，才用提問通道問。這屬於「範圍變更」，塔台會轉問你。Worker 不得自行擴大範圍。
- 研究型工單每一輪的題數上限是 `research_max_questions`。
- 要你自己做的事（登入、填金鑰、開裝置、實機實測）不是選擇題，6.16.0 起改用固定題型，見[需要你動手的題](#user-action)。
- 範圍外的檔要不要跟著改，塔台開單時看得出來的會事先寫進工單，Worker 照條件改、不必問（見[工單系統 › 允許的連帶修改](./work-orders#allowed-edits)）。

## 題目寫進工單 {#write}

Worker 在工單 `## 回報區` 最上方新增 `### 待塔台決策`，每題一個 `#### Q-n`，題號在同一張工單內遞增、不重用：

```markdown
### 待塔台決策

#### Q-1：<一句話問題>
- 提問時間：<取自系統時間的輸出>
- 選項：[A] … / [B] … / [C] 其他：________
- Worker 建議：[A]，因為 …
- 影響範圍：<哪些檔案／步驟／驗收條件>
- 阻塞：是（Step N 起要等答覆）/ 否（先做不受影響的步驟）
```

接著有兩個必要步驟，順序不能顛倒：

1. frontmatter 加 `tower_question: open`，表示這張工單有待答問題。不論接下來是原地等，還是設定成不等、直接走備援，都要先加。
2. **先 commit，後通知**。工單（含題目與 `tower_question: open`）要先 commit，依政策要 commit 的產品變更也一樣，然後才通知塔台。塔台收到通知時讀到的工單，必須是已經落地的那一版。

Worker 不得預寫答覆行或任何佔位文字（例如「塔台答覆 Q-1：（待填）」），因為它正是靠答覆行出現與否來判斷答了沒有。「提問時間」也要先執行取系統時間的指令再貼上，不得自行推估或依前一筆遞推。

## 需要你動手的題（6.16.0 起） {#user-action}

有些事只有你能做：在瀏覽器分頁登入、在工具裡填金鑰、打開某台裝置、在實機上實測。這不是要塔台決定什麼，而是要你做事。6.16.0 起 Worker 遇到這種情況，改問一題固定題型：

```markdown
#### Q-2：[需要使用者動手] <一句話：要你做什麼>
- 提問時間：<取自系統時間的輸出>
- 要使用者做什麼：<步驟，一步一行；不寫權杖、金鑰的值>
- 做完怎麼判斷：<看得到的結果，例：分頁顯示已登入；`gh auth status` 顯示 Logged in>
- 影響範圍：<哪些步驟要等這件事>
- 阻塞：是
```

- **怎麼認**：標題緊接題號寫 `[需要使用者動手]`；沒有「選項」「Worker 建議」兩行，一律阻塞。題號和一般題同一個序列。走 BAT 通道時 `question` 同樣以 `Q-n：[需要使用者動手]` 開頭、`options` 是空陣列，BAT 契約不變。
- **塔台怎麼做**：不代決，也不發 `U-n`，改寫一筆「待你執行」的 `A-n`（實機實測是 `verify`，其他是 `manual`），並顯示：

```
⏸ YOLO PAUSED — Worker 需要你動手
  工單：T####（<分頁標題>）Q-n：<要你做什麼，一句>
  怎麼做：<取自題目的步驟>
  做完怎麼判斷：<取自題目>
  待執行編號：A-n
  做完請回覆 A-n：完成；做不到請回 A-n：失敗 <說明>，不做了回 A-n：略過
```

- **你怎麼回**：`A-n：完成`、`A-n：失敗 <說明>` 或 `A-n：略過`，和其他待你執行的事一樣；BAT 待辦分頁的〈待你執行〉也看得到這一筆（見[待辦分頁](./bat-todo#lifecycle)）。塔台移除這一筆、記決策日誌，再答覆 Worker 一句：`使用者已完成（A-n）`、`使用者回報失敗：<說明>（A-n）` 或 `使用者略過，沒有做（A-n）`。這裡的「失敗」不另開 BUG：Worker 還在等，由它決定接下來怎麼做。
- **Worker 收到之後**：完成就照「做完怎麼判斷」自己確認一次再往下做；失敗或略過，能不靠它完成的照常做完，不能的照工單的停止條件回報 `BLOCKED` 或 `PARTIAL`。回報區〈完成狀態〉另外計數：`- **提問**：一般 <N> 題、需要使用者動手 <M> 題`。
- **不是這種題**：Worker 自己做得到的事，或要你做選擇的事（那是一般題，照[塔台代決的邊界](#boundary)轉問你）。
- **還沒驗的**：這個題型沒有在真實 Worker 實跑過；BAT 問答通道送沒有選項的題、塔台轉成 `A-n` 再答覆 Worker 的整段流程都沒有實機跑過。

## 兩個通道，只能擇一 {#channels}

題目寫進工單之後，Worker 從下面兩個通道**擇一**通知塔台，同一題不重複通知：

| 通道 | 條件 | Worker 怎麼送、怎麼等 |
|---|---|---|
| **BAT 結構化通道**（v5.7.0+） | BAT `>= 0.7.0-pre.7`，且 `worker_question_timeout` 不是 `0` | 每題送一次 `bat-notify.mjs --ask`，`--ask` 自己就帶通知 `<工單 ID> 提問`。一次只問一題時帶 `--submit`；一次問好幾題時，只有最後一題帶 `--submit` 叫醒塔台，前面幾題帶 `--no-pty-write`（v5.15.0，見[多題](#edge-cases)）。送完再反覆呼叫 `bat_wait_question` 等答覆 |
| **工單通道** | 任何 BAT 版本都能用 | 送一般的 `<工單 ID> 提問` 通知，然後每 30 秒以上重讀自己的工單檔，直到每題都出現答覆行 |

兩個通道的 `<工單 ID>` 都是工單的完整 ID，等於 frontmatter 的 `id`：設了前綴就含前綴（例 `CP-T0113 提問`），不能截成 `T` 加數字；Worker 送出前會和 `id` 比對一次（v5.13.1 起）。

BAT 通道的題目只存在 BAT 主行程的記憶體裡，不寫檔、日誌也不記內容；所以題目**一律先寫進工單**（雙寫），工單的問答紀錄是唯一留下來的紀錄。這也代表 BAT 通道任何時候失效，都能退回工單通道，不會留下塔台看不到的題目。

BAT 通道有幾條必須遵守的規則：

- 題目、選項、說明與答覆文字**只走 stdin**，不得放進命令列參數。命令列會被原樣寫進 BAT 的 script 日誌，也會出現在程序列表與工具紀錄裡。6.0.2 起內容先用 Write 工具寫成檔（一題一個檔，例 `<scratchpad>/q-1.json`），再用 `< "<題目檔>"` 送入，不用 heredoc 或 PowerShell here-string；PowerShell 用 pwsh 7 的 `Get-Content -Raw <題目檔> | …`（見[長內容先寫檔](/lifecycle#long-content)）。題目是 stdin 上的**一個 JSON 物件**（`question`、`options`、`detail`、`blocking`，格式見下方），寫成 `q-n.json` 再以 `<` 送；寫成 `.txt` 純文字時 helper 回 `ask: INVALID_INPUT`，題目沒有登記（6.11.0 起 `ct-exec` 的摘要也寫明）。指令最後的位置參數 `"<工單 ID> 提問"` 不能少，少了 helper 直接失敗（`no-message`）。
- `question` 以工單題號 `Q-n：` 開頭，內容和工單相同，塔台靠題號把兩邊對起來。
- 等待的租約**每一題各自計算**：每一題從登記起 120 秒內要有第一次等待，之後同一題兩次等待的間隔也不得超過 120 秒；等其中一題不會替別題續約。超過的那一題，BAT 會判為沒人在等而過期。一次等好幾題時怎麼排，見[多題](#edge-cases)。
- 不必事先判斷 BAT 版本：直接送，失敗了照降級表處理。

題目檔用 Write 工具寫，內容是一行 JSON（一個物件，不是純文字；6.11.0 發佈前 Claude Code Worker 已實機照著送出、沒有 `INVALID_INPUT`，Codex Worker 還沒觀察）：

```json
{"question":"Q-n：<一句話問題>","options":["<選項 A>","<選項 B>"],"detail":"Worker 建議：…","blocking":true}
```

一次只問一題，或一批裡的最後一題（帶 `--submit`，叫醒塔台）：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR/bat-notify.mjs" --ask --source "<工單 ID>" --target "$BAT_TOWER_TERMINAL_ID" \
  --submit --expires-min <worker_question_timeout> "<工單 ID> 提問" < "<題目檔>"
```

一次問好幾題時，前面幾題（帶 `--no-pty-write`，只登記、只在塔台分頁顯示提示，不叫醒塔台；v5.15.0 起）：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR/bat-notify.mjs" --ask --source "<工單 ID>" --target "$BAT_TOWER_TERMINAL_ID" \
  --no-pty-write --expires-min <worker_question_timeout> "<工單 ID> 提問" < "<題目檔>"
```

`--submit` 和 `--no-pty-write` 只能擇一，兩個都帶時 helper 直接失敗、題目不登記。`--no-pty-write` 只做畫面上的通知、不寫進塔台的輸入框：BAT `0.7.0-pre.7` 起就是這個行為，`0.7.2-pre.4` 起列為 BAT 的正式契約。

塔台那一側，先讀工單的 `### 待塔台決策`，再用 `bat_list_questions` 對照 BAT 裡的題目狀態，決定每一題要用 BAT 答覆（`bat-terminal.mjs --answer`，答覆文字同樣只走 stdin：6.0.2 起先寫成答覆檔，再以 `< "<答覆檔>"` 送入）還是在工單裡寫答覆行。無論哪一種，**同一題只能有一個生效的答覆**。有幾題一律看 BAT 題目列表和工單，不看通知字串有幾段。

## 多題、晚退回與備援 {#edge-cases}

**多題**：一次問 N 題時，塔台只會被叫醒一次（v5.15.0）。Worker 先把所有題送完，才開始等：

1. 第 1～N-1 題依序送 `--ask --no-pty-write`。題目登記進 BAT，塔台分頁只跳提示，塔台不會因此開始新的一輪。某題 `--ask` 失敗，就在該題最後加一行 `- **通道**：工單`，表示這題改等工單答覆。
2. 有任何一題加了標記，先 commit 工單。
3. 最後送第 N 題 `--ask --submit`，只有這一則會叫醒塔台；塔台醒來時一次就看到整批題目。
4. 第 N 題也送不上時，加標記、commit 工單、送**一則**一般的 `<工單 ID> 提問`。這三件事要緊接著做：前面幾題已經在 BAT 等答覆，塔台卻還沒醒，拖久了會過期。

這個順序保證塔台被叫醒時，每一題不是已經登記在 BAT，就是已經加了標記：工單裡沒有標記、BAT 列表裡也還沒有的題，一定還有後續通知，塔台可以先不答。

**多題的等待**：送完就立刻開始等，而且每一題都要守 120 秒的租約。每次等待的逾時是 `min(45, floor(90 / K))` 秒，K 是還在等的題數（1、2 題 45 秒，3 題 30 秒，4 題 22 秒），每一輪對每一題各等一次；平台做得到就同時等，做不到就依登記順序輪流，輪流期間不做別的事。這樣一輪最多 90 秒，就算一題一題輪，也輪得回第一題。v5.14.4 以前的規格沒寫清楚這點，4 題以上（或呼叫之間的開銷大時）輪流等，先問的題可能還沒等到答覆就過期（v5.15.0 一併修正）。

**塔台收到重複通知**：舊版 Worker（v5.14.4 以前）每題都叫醒塔台一次，塔台忙碌時收到的通知也可能排隊後一則一則送進來。v5.15.0 起，塔台對每一則 `提問` 先只查一次 BAT 題目列表、一次工單的題號、答覆行與標記；沒有新題就回一行結束，不重新判斷、不寫決策日誌，也不重複提醒你。

**晚退回**：`--ask` 成功、等到一半才失效的題（BAT 重開讓題目 `lost`，或被取消），一樣加 `通道` 標記、commit 一次、送一則一般 `提問`，剩下的時間改等工單答覆行。這是工單通道「等待期間對工單只讀不寫」的唯一例外，範圍只限標記行、一次 commit、一則通知。

**備援**：以下任一成立，Worker 就不再等：

- 等到上限 `worker_question_timeout`（預設 30 分鐘；`0` 代表不等）還有題目沒答
- BAT 通道回報題目過期
- 要走工單通道，但平台沒有可用的等待工具
- 提問通知送不出去

這時 Worker 照常完成回報區，題目與 `tower_question: open` 原樣保留，把工單收成 `BLOCKED`，commit 之後才送 `<工單 ID> 需要協助`。塔台在 `## 塔台補充（Renew #N）` 區段逐題寫答覆、把狀態改回 `PENDING`，再派一個新 Worker；在 BAT 內會先回收舊分頁，不對舊分頁送任何按鍵。走到這一步，它就是一次普通的 `BLOCKED` 與 Renew，照常計入斷點 B。

`worker_question_timeout` 是塔台的設定，只存在塔台的記憶裡，Worker 看不到。所以塔台在 yolo 派工前把生效值寫進工單 frontmatter，Worker 先讀工單、再讀專案與全域設定、最後用預設值。值是 `0` 或工單已經 `BLOCKED` 時，塔台不在題目下答，只在 Renew 區段答，避免同一題出現兩個答案。

### API 額度 Worker：不等待（6.12.0 起） {#api-credit}

BAT 以 `claude -p` 執行的 [API 額度 Worker](./api-credit-worker) 沒有人在看、回合結束程序就結束，不能原地等答覆。BAT 在它的分頁設 `CT_RUN_MODE=print`，`ct-exec` 看到就：

- 不管工單寫多少，都當成 `worker_question_timeout = 0`：不用 BAT 通道、不原地等，直接走上面的**備援**（題目寫進 `### 待塔台決策`、`tower_question: open`、收成 `BLOCKED`、commit 後送 `需要協助`）。
- 不論 `CT_MODE`，都不用 AskUserQuestion 與同類工具；本來要問你的事（研究型互動、範圍外的要求、方法論的核准關卡）一樣寫成題目、走備援。

塔台派 API 額度工單時一律在 frontmatter 寫 `worker_question_timeout: 0`，讓不認得 `CT_RUN_MODE` 的舊 `ct-exec` 也不等；改派訂閱時改回一般派工的值。Worker 呼叫過 AskUserQuestion 或留了題目沒答就結束時，BAT 的包裝程式代送 `需要協助`，原因是 `question-pending`：塔台在 Renew 段答題後改派訂閱（見 [API 額度 Worker › 中途沒收尾](./api-credit-worker#wrapper)）。沒有 `CT_RUN_MODE` 的 Worker，提問行為與 6.11.0 相同。

## 答覆只認區段內的答覆行 {#answer-line}

塔台用工單通道答覆時，在該題最後新增**一行**，不改 Worker 寫的任何內容：

```markdown
- **塔台答覆 Q-n**：<決策>——<一句理由>（<時間>；塔台代決 / 使用者決定）
```

Worker 判斷「答了沒有」只認這種行：行首是 `- **塔台答覆 Q-n**`，而且位在 `### 待塔台決策` 或 `## 塔台補充（Renew #N）` 區段內；程式碼區塊裡的同樣字樣也不算。這條限制來自實機驗收：某張工單的執行步驟本身就寫著「塔台答覆 Q-1」幾個字，Worker 搜整份檔案，第一次檢查就誤判已答。工單檔就是通道，通道裡的訊號必須有一眼可辨的固定格式與位置。

`塔台答覆 Q-n` 行也是「回報區只由 Worker 填寫」的唯一例外。塔台寫完不另外 commit，Worker 之後 commit 工單時會一併帶入。

## 塔台代決的邊界 {#boundary}

| 問題的性質 | 誰決定 |
|---|---|
| 工單範圍內的技術或實作選擇 | 塔台代決，記進決策日誌 |
| 範圍變更、刪除或不可逆操作、對外發布、需要你偏好的選擇 | 塔台暫停並問你（`⏸ YOLO PAUSED — 提問需要你決定`），你回答後再答覆 |
| 要你自己做的事（6.16.0 起的「需要使用者動手」題） | 塔台不代決，轉成待你執行的 `A-n`（`⏸ YOLO PAUSED — Worker 需要你動手`），你回 `A-n：完成` 等之後答覆一句（見[需要你動手的題](#user-action)） |

已經請你決定、還在等你回答的題，塔台在 `_tower-state.md` 的 YOLO 歷程記一筆等待條目；之後同一張工單的通知不會再跳 `⏸ YOLO PAUSED`，塔台 context 被壓縮後也一樣（v5.15.0 起）。你回答後，塔台照常答覆，再記一筆結果。

這條線和斷點 C「擴大範圍是人的決定」是同一個道理：塔台能自主的，只有「在既定範圍內怎麼做」。每一題不論怎麼答，都記進決策日誌與 YOLO 歷程。提問本身不是斷點，不算 Renew，也不計入 `yolo_max_retries`。塔台也不背景輪詢題目，只在收到 `T#### 提問`，或查狀態時看到某個 Worker 在等塔台時才去讀。

BAT 這一端的提問介面，見 <BatLink path="control-tower#questions">BAT 站：Worker 問塔台</BatLink>。

::: tip 命令範例
本頁的命令與格式都是摘要，exit code、MCP 欄位與版本降級全表以 reference 為準。
:::

## 延伸閱讀 {#further-reading}

- `control-tower/references/yolo-mode.md` § Worker 向塔台提問（v5.5.0+）（含 § 適用範圍、§ BAT 通道（v5.7.0+）、§ Worker 端、§ 塔台端、§ 計數、§ `worker_question_timeout` 的取值）
- `ct-exec/SKILL.md` § Questions For Tower (`CT_MODE=yolo`, v5.5.0+)（6.11.0 起 BAT 通道摘要寫明 JSON 題目檔與位置參數）、§ Long Content Via Files（v6.0.2+）
- `control-tower-guide/references/work-order-lifecycle.md` § yolo 提問通道：Worker 改問塔台（v5.5.0）
- CT 安裝與使用指南 § 2.33、§ 2.37、§ 2.38、§ 2.60、§ 2.84；CT `CHANGELOG.md` `[6.11.0]`（Fixed）
- `ct-exec/SKILL.md` § Mode And Environment › Run mode（`CT_RUN_MODE`，v6.12.0+）；`control-tower/references/work-order-system.md` § 回報處理流程 › API Worker 未收尾；CT `CHANGELOG.md` `[6.12.0]`；CT 安裝與使用指南 § 2.85

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
