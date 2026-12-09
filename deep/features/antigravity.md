---
title: Antigravity CLI（agy）當 Worker 與塔台
description: 6.5.0 起 Google 的 Antigravity CLI（agy）可以在 BAT 裡當 Worker，也可以當塔台：派工命令不變、agy 端另裝一份 CT、塔台怎麼開、暫停選單與 Esc、塔台之間只能轉交、session id 先判定 runtime，以及需要的 BAT 版本、已驗證與已知未驗；6.5.2 起 Windows PowerShell 5.1 分頁搭 BAT 0.8.2-pre.3 已實機驗過。
---

# Antigravity CLI（agy）當 Worker 與塔台

<p class="ct-lead">一句話：6.5.0 起，Better Agent Terminal（BAT）工作區的預設 agent 設成 Antigravity CLI（指令 <code>agy</code>）時，塔台照原本的派工命令派工，agy Worker 照 <code>ct-exec</code> 執行、回報、通知塔台；在 Antigravity CLI 分頁輸入 <code>/control-tower</code>，agy 就是塔台。agy 和 Claude Code 有幾個地方不一樣，規則分開寫；同一版也修正了三種 runtime 都會遇到的 session id 問題。</p>

CT 原本只寫了 Claude Code 與 Codex 兩種 runtime，6.5.0 補上第三種，CT 內部的名稱是 `antigravity`。這一版由兩個預覽版（6.5.0-pre.1 加入 agy 當 Worker，6.5.0-pre.2 加入 agy 當塔台）定稿，再依 BAT 主導的實機驗收補上幾處寫法；預覽版只打包、沒有發布，所以本站沒有預覽專章，內容直接寫在這一頁。

**契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，agy 塔台寫的狀態檔欄位與值和其他塔台相同。只用 Claude Code、Codex 的人，行為與需要的 BAT 版本都不變。

## 先裝第三份 CT {#install}

agy 讀自己的 skill 目錄，所以要用 agy 就另外裝一份：把 8 個 skill **整組**裝到 `~/.gemini/config/skills/`（同一層；skill 之間以 `../control-tower/…` 互相參照，只裝幾個會找不到其他 skill 的檔）。三端（Claude Code、Codex、agy）是各自獨立的安裝，請分別確認版號。

- **不要裝到 `~/.agents/skills/`**：agy 讀那裡，Codex 也讀那裡；已在 `~/.codex/skills/` 裝了 CT 的話，Codex 會看到兩份同名的 CT skill。
- **agy 沒有 plugin 版的 CT**：6.5.0 的 marketplace 只有 Claude Code 與 Codex 的 plugin，agy 用 zip 手動安裝。
- **agy 不讀 `CLAUDE.md`**：放在使用者層 `CLAUDE.md` 的規則對 agy 不生效，需要的話自己放到 `~/.gemini/GEMINI.md`（CT 不代寫；例如「寫進檔案的時間值取自系統」這類提示）。CT 自己需要的「時間值取自系統」已寫在 `ct-exec` 裡。
- **Windows 的 shell**：BAT `0.8.2-pre.3`（選用，已含在 `0.8.2` 正式版）起，Windows PowerShell 5.1 分頁也能派 agy Worker，**已在 CT 6.5.2 × BAT 0.8.2-pre.3 以真 agy 實機驗過**：工作目錄含空白與不含空白各一次，agy 都正常啟動、沒有信任對話框。更舊的 BAT 在 5.1 下不支援 agy Worker：5.1 會拆掉 BAT 信任參數的雙引號，agy 印出 `--settings must be a JSON object…` 後立即結束、派工 exit `8`（6.5.1 實測），請把那個分頁的 shell 改成 pwsh 7 或 Git Bash（見[已知限制](#limitations)）。

步驟、確認版號的指令與回退見[安裝 › 用 Antigravity CLI（agy）](/install#agy)。

## agy 當 Worker {#worker}

塔台的派工命令不變（`--agent default --skill ct-exec --workorder …`，見[派工 › BAT 派工](./dispatch#bat)）。BAT 看到工作區的預設 agent 是 Antigravity CLI，就依序組成：

```
agy --settings {"trustedWorkspaces":["<工作目錄>"]} <你的自訂參數> -i "/ct-exec T####"
```

| 項目 | 怎麼運作 |
|---|---|
| 信任 | `--settings` 只放在命令列、不存檔，只信任這次的工作目錄。塔台派給 agy Worker 時，派工摘要寫一句「BAT 以 `--settings` 只信任這次的工作目錄（不存檔）」 |
| BAT 支不支援 | 看 BAT 的 MCP 回傳有沒有 `agentSessionId` 鍵：有就支援 agy Worker，沒有就是舊 BAT，塔台不派 agy Worker（舊 BAT 派了會讓 agy 立刻結束）。塔台不比較版號 |
| 自訂參數 | 不要放 `--settings`：agy 只取最後一個，BAT 就不帶信任參數，新資料夾會跳信任對話框，Worker 停下等你 |
| yolo 與權限詢問 | BAT 不自動加 `--dangerously-skip-permissions`，要不要加由你決定（加在 agy 的自訂參數裡）。派 yolo 的 agy Worker 時，派工摘要另提醒一句；6.5.2 起改成看你的設定的條件句：「BAT 不會替 agy 加 `--dangerously-skip-permissions`；自訂參數沒有加時，權限詢問會讓 Worker 停下等你」（6.5.0、6.5.1 一律寫「權限詢問不會自動通過」，你加了的時候這句話就不對） |
| Worker 停下等你 | 塔台照[斷點 D](./yolo) 告訴你是哪個分頁，不代按、不重派 |
| 啟動確認 | agy `>= 1.4.0` 送 OSC 7501，判讀和 Codex 相同 |
| 開工回合 | agy 的 SessionStart 在第一則訊息時才跑；`hooks:` 與 `agentSessionId` 只在開工回合（第一則訊息之後）判讀，之前讀到的 `null`／`none (agy-plugin-missing)` 不算數 |
| worktree 隔離 | 支援 agy 的 BAT 可以派隔離的 agy Worker（見 [worktree 隔離與合併](./worktree-merge)） |
| 向塔台提問 | 和其他 Worker 相同，題目寫在工單、從檔案送出；agy Worker 不用 `ask_question` 問你（見 [Worker 向塔台提問](./worker-questions)） |
| 收單補記 session id | BAT 回傳有 `agentSessionId` 鍵就讀它（`null` 跳過），沒有這個鍵才讀 `claudeSessionId` |
| Workflow 授權工單 | Workflow 只有 Claude Code 有，`default` 可能解析成 Codex 或 agy，所以這種工單派工改送 `--agent claude-cli` |
| 方法論 | 內建 `bmad` 支援 agy（`/{workflow}`、偵測 `~/.gemini/config/skills/bmad-guide/`）；6.7.0 起的 `bmad7` 也支援 agy（偵測 `~/.gemini/config/skills/bmad7-guide/`；planning 層已實測，execution、review 層派給 agy 時派工摘要提示未驗證，見 [BMAD v7](/features#bmad7)）；pstack 不支援，pstack 負責某一層的工單不派給 agy |
| agy 的內建功能 | 工單內不用 agy 的 `/learn`（會改寫 `GEMINI.md`／`AGENTS.md`）、`/swarm`、`run_workflow`；`invoke_subagent` 只能唯讀並記錄 |
| 不在 BAT 裡 | `CT_AGENT_CMD=agy`，寫法 `agy -i "/ct-exec T####"` |

## agy 當塔台 {#tower}

### 怎麼開 {#open-tower}

- **BAT ≥ 0.8.1-pre.7**：用新分頁選單「以塔台開啟 Antigravity」（BAT 啟動 `agy -i /control-tower`）。
- **手動**：開一個 Antigravity CLI 分頁，輸入 `/control-tower`。「以塔台開啟 Claude」只開 Claude，不會開 agy。

「以塔台開啟 Antigravity」開的分頁也是送出那則訊息後才開工，所以 `hooks:` 與能力行一樣只在開工回合判讀。

### 和 Claude Code 塔台的差別 {#tower-diff}

| 項目 | agy 塔台怎麼做 |
|---|---|
| 開工宣告 | `--set-role tower --bat-contract 2 --mode <m> --agent antigravity`；BAT 把分頁標題設成 `Antigravity CLI · Tower` |
| BAT 支不支援 | 看 BAT 的回傳（`bat_whoami` 的 `agentKind`、`agentSessionId` 鍵）與開工輸出；**不看** `--set-role` 的 exit code（BAT 對不認得的 `--agent` 值一律 exit `0`，舊 BAT 也一樣） |
| `hooks:` 行 | 認得 BAT 的三種 agy 值：`ok (plugin, set <n>)`、`ok (plugin, set <n>, plugin-outdated)`、`none (agy-plugin-missing)`；其他值（包括舊 BAT 的 `none (not-launched-by-bat)`）當成 BAT 不支援 agy 的 hooks，印一行、不擋啟動 |
| 暫停時的選單 | agy 的 `ask_question`，**只有**開工輸出有一行 `  agent-menu: ok` 才開，沒有就用文字範本。面板的 `BAT 契約` 後面寫「（選單：可用）」或「（選單：文字範本）」 |
| 多選題 | 有能力行時同樣用 `ask_question` 的多選：不加放棄項，題尾提示在「其他」輸入「放棄」；回傳對不到選項標籤時當自由回答重新對齊。沒有能力行時用文字範本（「可複選：回 `U-n：A、C`」） |
| Esc（略過） | agy 的選單被關掉時回合不會結束，模型收到 `A1: User Skipped`。塔台把它當成 Esc：不做該題的決定、不重開選單、不改用文字追問，簡短結束這一回合；之後在待辦分頁或終端回答即可 |
| 塔台 session id | 和 Worker 同一套（見[下一節](#session-id)），agy 讀 `ANTIGRAVITY_CONVERSATION_ID` |
| 塔台之間的訊息 | agy 沒有跨 session 訊息：回覆寫成 `_reply-*.md` 請你轉交（和 Codex 塔台相同）；Claude Code 塔台要送給 agy 塔台時也找不到收件人，同樣走轉交（見[跨塔台與跨專案協作](./multi-tower)） |
| 辨識塔台 | 以 BAT 塔台清單的分頁 id 與標題；CT 不要求你 `/rename` |
| 啟動面板 | 不印「用 BAT『以塔台開啟 Claude』開塔台」那行提示（agy 分頁沒有 session 名稱，不是你能修的） |
| 通知保護 | 支援 agy 的 BAT 從 agy 的 OSC 知道塔台停在權限詢問或選單，照舊延後 Worker 通知 |
| 不適用 | Workflow（只有 Claude Code）、`*insights sessions`／`*insights tools`（不統計 agy 的塔台與 Worker，`session_ids` 照寫、統計時略過） |

::: danger BAT 不支援 agy 塔台時，不要在 yolo 下用 agy 當塔台
BAT 看不出 agy 在等你回答，Worker 通知送來的 Enter 會答掉 agy 的權限詢問。這種情況下 agy 塔台的啟動面板會印一行警語；塔台不會自己改模式，請改 `*config auto-session ask`，或改用 Claude Code／Codex 當塔台。
:::

選單、待辦分頁與 Esc 的共同規則見[待辦分頁（BAT ↔ CT 契約 v2）](./bat-todo)；agy 塔台多的只有上表這幾點。

## session id 先判定 runtime {#session-id}

Worker 收尾把自己的 session id 寫進工單的 `session_ids`，塔台開工也記自己的 id。6.5.0 起兩邊都先**依手上的工具判定自己是哪個 runtime**，再只讀那個 runtime 的變數：

| runtime | 變數 |
|---|---|
| Claude Code | `CLAUDE_CODE_SESSION_ID` |
| Codex | `CODEX_THREAD_ID` |
| Antigravity CLI | `ANTIGRAVITY_CONVERSATION_ID` |

讀不到就寫 `unavailable`，**不改讀別家的變數**。

**為什麼**：環境變數會從父程序繼承。在 Claude Code 底下啟動的 Codex 或 agy（例如 BAT 本身是從 Claude Code 分頁裡開的，所有分頁都帶著同一組變數）看得到父程序的 `CLAUDE_CODE_SESSION_ID`；舊規則「讀到 UUID 就寫」，Codex 或 agy Worker 就會把 Claude 的 id 寫進工單。「別家的變數存不存在」只說明誰是你的上層程序，不能拿來判斷自己是誰。一般用法（BAT 從桌面啟動）不受影響。

**用 Codex 的人看得到的變化**：工單的 `session_ids` 從 `unavailable` 變成 Codex 自己的 session id；Codex 塔台開工條目的 session id 也從「session id 未知」變成自己的 `CODEX_THREAD_ID`。

## 為什麼這樣設計 {#why}

- **看能力行、不看 exit code**：BAT 的 `--agent` 只是分頁標題的提示，BAT 對不認得的值一律忽略並 exit `0`，舊 BAT 也一樣。所以 exit `0` 不代表 BAT 認得 agy 塔台；BAT 只有真的能把待辦分頁的回答交接給 agy 的選單時，才在開工輸出印 `  agent-menu: ok`。
- **agy 的 Esc 要結束回合**：Claude Code 的選單被 Esc 關掉時回合直接結束；agy 則把 `A1: User Skipped` 交給模型，回合繼續。BAT 從待辦分頁送你的回答時，會先代按 Esc 關掉選單、等回合結束再把回答送進來；塔台這時若重開選單或改用文字追問，回答就會被擋在新選單外面，或答到不相干的問題。
- **塔台之間只能請你轉交**：agy 沒有 Claude Code 的跨 session 訊息，而且不能在啟動時命名，BAT 也沒有 agy 的 session 名稱。所以 agy 塔台送不出去、Claude Code 塔台也找不到 agy 塔台；正式紀錄本來就是檔案，轉交只是少了加速通道。

## 需要的 BAT 版本 {#versions}

CT 不先檢查 BAT 版本：agy 是否可用看 BAT 的回傳（`agentSessionId` 鍵、`agent-menu: ok` 能力行），下表是「BAT 太舊時你會看到什麼」。

| CT | BAT | 看得到什麼 |
|---|---|---|
| 6.5.2 | `0.8.2-pre.3` 以上（選用，含 `0.8.2` 正式版） | 另加：Windows PowerShell 5.1 分頁也能派 agy Worker；面板「▶ 執行」派出、綁定唯一已宣告塔台的 Worker（含 agy）帶塔台宣告的模式（見[派工 › 面板「▶ 執行」與受限 Worker](./dispatch#panel-run)） |
| 6.5.2 | `0.8.1-pre.7` 以上、比 `0.8.2-pre.3` 舊 | 和 6.5.0 相同；5.1 分頁派 agy Worker 會 exit `8`（改用 pwsh 7 或 Git Bash） |
| 6.5.0 | `0.8.1-pre.8` 以上 | 另加：面板「▶ 執行」開的 Worker 分頁（Claude Code、Codex、agy）和塔台派工相同（見[派工 › 面板「▶ 執行」與受限 Worker](./dispatch#panel-run)），從面板一鍵派 agy Worker 也有 agy 偵測 |
| 6.5.0 | `0.8.1-pre.7` 以上 | agy Worker（由塔台派工）與 agy 塔台照上面兩節運作；開工輸出有 `agent-menu: ok` 時暫停開 agy 的選單。從面板「▶ 執行」派 agy Worker 要 `0.8.1-pre.8`：較早的 BAT 從面板開出的 agy 分頁沒有 agy 偵測，塔台看不到 Worker 停在權限詢問，在那之前請讓塔台派工 |
| 6.5.0 | 支援 agy Worker、還沒有選單能力行的版本 | agy 塔台可以用，暫停一律用文字範本；`hooks:` 行是 agy 的三種值之一時通知保護有效 |
| 6.5.0 | 不支援 agy 的舊版 | 不派 agy Worker；不要在 yolo 下用 agy 當塔台（面板會印警語）。舊 BAT `0.8.1-pre.6` 搭 agy 塔台：印一行、改用文字範本（實機驗過）。Claude Code、Codex 照舊 |
| 6.4.x 以前 | 支援 agy 的版本 | CT 不知道 agy 的規則：請不要把工作區預設 agent 設成 Antigravity CLI，也不要用 agy 當塔台；Claude Code、Codex 照舊 |

agy 本身要 `>= 1.4.0`（啟動確認與等你處理的偵測）。契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`。完整的版本表見[相容版本對照](/versions/compatibility)。

## 已實機驗證 {#verified}

在 BAT `0.8.1-pre.7` 與 `0.8.1-pre.8` 的隔離執行環境上，以 agy 1.5.20、隔離的家目錄實機跑過兩輪（`0.8.1-pre.8` 那一輪重跑面板派工；另以舊 BAT `0.8.1-pre.6` 跑 agy 塔台的相容情境）。由 BAT 主導自動化跑完五個情境（agy Worker、Worker 停下等你、面板派工、agy 塔台、舊 BAT 搭 agy 塔台），再由 CT 逐項判定：沒有發現會擋正式版的行為錯誤，唯一不合格是派工紀錄少寫一行信任說明，6.5.0 已改成必寫的一句。

- agy Worker 的派工與執行：塔台照舊送 `--agent default`；Worker 開工、執行、commit、寫回報、先 commit 再通知塔台，通知用完整工單 ID
- 信任只放命令列：沒有跳信任對話框，agy 的設定檔沒有存下工作目錄
- 向塔台提問：題目從檔案送出，塔台把問題轉給你、沒有代決
- session id：agy Worker 與 agy 塔台寫的是自己的 conversation id，和 BAT 回報的值、工單三方相同
- Worker 停下等你：塔台照斷點 D 請你處理，沒有送按鍵、沒有重派
- 方法論：agy 端裝了 bmad-guide 時偵測與降級照條文；方法論不能派給 agy 時，塔台改走自由文字並在派工摘要寫明原因
- agy 塔台開工、單選選單與 Esc、多選經待辦分頁作答、塔台之間的轉交、舊 BAT 的降級
- BAT `0.8.1-pre.8` 重跑面板派工：面板派 agy Worker 時 session id 三方相同；綁定塔台的 Claude Code Worker 通知不帶 `--submit`、塔台收單補記與關分頁正常；受限 Worker 不通知、給手動訊息；在 Worker 分頁開塔台時宣告被拒，但不擋開工、不重試
- 驗收過程中每一份工單與狀態檔都通過 `check-frontmatter.py`

**6.5.2 補驗（v6.5.2+）**：6.5.1 在 BAT `0.8.2-pre.2` 上聯合驗收（隔離的執行環境裡跑 Claude Code、Codex、agy 的塔台與 Worker），之後 6.5.2 在 BAT `0.8.2-pre.3` 上再小範圍聯合驗收。原本列在下方〈已知未驗〉的這幾項因此移出：

- 在 agy 選單裡直接勾選送出的多選：回傳形式和 Claude Code 相同（勾選的標籤以「, 」連接），塔台解析正確
- Windows PowerShell 5.1 當 agy Worker 的 shell：6.5.1 實測症狀是 agy 印 `--settings must be a JSON object…` 後立即結束、派工 exit `8`（不是原本推測的停在信任對話框）；BAT `0.8.2-pre.3` 起修正，6.5.2 以真 agy 在 5.1 分頁實測，工作目錄含空白與不含空白各一次都正常啟動、沒有信任對話框，Worker 照常收尾、塔台自動收單
- Codex Worker（含從 BAT 面板「▶ 執行」派 Codex Worker），以及 Codex 與 agy 在同一個工作區並存：派工、啟動確認、session id、收單補記都正確，兩個 Worker 互不干擾
- worktree 隔離派 agy Worker：派工、SHA 證據、收單保留 worktree、合併後清理都照條文

**6.8.1 補驗（題號前綴）**：6.8.0 列為未驗的「agy 塔台的 `ask_question` 題目寫長形」，已由 BAT 自動化實測兩輪（agy 1.5.25、1.5.26）通過：題目、確認行、選單被關掉之後回的那一句、決策日誌記回答的那一筆都寫長形，狀態檔的機器欄位照舊短形（見[待辦分頁 › 題號前綴 › 已經驗過的](./bat-todo#prefix-verified)）。

**6.9.0 補驗（`auto_commit`）**：6.8.1 記錄的「agy 塔台在 `auto_commit: on` 的專案沒有 commit」，6.9.0 寫清楚 `auto_commit` 也管塔台檔後，以 `agy -p` 自動驗收：`on` 只寫塔台檔、`on` 同一則回覆改 README 又寫塔台檔（兩個 commit，README 先）、`ask`、`off`、不是 git repo 都通過，也沒有夾帶別人的未提交變更（見[塔台收尾清單 › 塔台檔的 commit › 已經驗過的](./tower-wrapup#auto-commit-verified)）。

## 已知未驗 {#unverified}

6.4.0 以前列的項目不變。6.5.0 列的 9 項中，4 項已在上一節移出（agy 選單直接勾選的多選、Windows PowerShell 5.1、Codex Worker 與並存、worktree 派 agy），仍未實機驗證的是：

1. agy Worker 實際跑 BMad workflow（`worker.invoke.antigravity`）：需要在 agy 端裝 BMad-Method，驗收只裝了 bmad-guide
2. 工單有 pstack 負責的層時不派 agy Worker：規則已寫，驗收的情境解析下來沒有任何一層由 pstack 負責，沒有走到
3. agy plugin 版的 CT：沒有提供，用 `agy plugin …` 安裝未驗證
4. Linux、遠端（WSL／SSH）的 agy：只在 Windows 驗過
5. `*insights sessions`／`*insights tools`：不支援 agy（`session_ids` 照寫、統計時略過）

6.8.1 另記錄兩項 agy 塔台的觀察，6.9.0 都有了結果：開工時 agy 的沙箱可能擋下 `bat-terminal.mjs --set-role`，實測改寫成「不帶 `--sandbox` 啟動 agy（BAT 預設就不帶）時 `--set-role` 不受影響，帶 `--sandbox` 時沙箱內連 `node` 都不可用、`--set-role` 必定失敗」，仍列在[待辦分頁 › 題號前綴 › 已知未驗](./bat-todo#prefix-unverified)；在 `auto_commit: on` 的專案沒有 commit：**6.9.0 已釐清**，`auto_commit` 也管塔台檔，agy 塔台已實測照規則 commit（見上一節的 6.9.0 補驗與[塔台收尾清單 › 塔台檔的 commit](./tower-wrapup#auto-commit)）。

## 已知限制 {#limitations}

- OSC 的 payload 上限是 4096 bytes：agy 的 done 序列超過時整個被丟（agy 會先自己截短，實測沒遇到）。
- 用隔離的家目錄試用 agy 時，登入憑證與 `%APPDATA%\antigravity\` 不跟著家目錄走，agy 啟動時會改寫裡面的設定檔。
- Windows PowerShell 5.1 當 agy Worker 的 shell（v6.5.2 記載）：BAT 比 `0.8.2-pre.3` 舊時不支援。5.1 會拆掉 BAT 信任參數的雙引號，agy 立即結束、派工 exit `8`；塔台照 exit `8` 的規則處理（不重派），看到這個錯誤時提示你把那個分頁的 shell 改成 pwsh 7 或 Git Bash。
- BAT 升級後接回的分頁，`bat_whoami` 的 `agentKind`、`agentSessionId` 可能是 `null`（BAT 0.8.2-pre.2 實測）：CT 照 `null` 的規則跳過，影響只是少了一個 session id 交叉確認的來源。

## 延伸閱讀 {#further-reading}

- `control-tower/references/auto-session.md` § Antigravity CLI Worker（agy 當 Worker 的唯一權威）、§ Antigravity CLI 塔台（總覽）、§ 塔台分頁角色宣告、§ 範圍權杖與分頁角色
- `control-tower/references/memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉、〈文字範本的多選提示〉；§ 塔台 session id
- `ct-exec/SKILL.md` § Phase 4 › Session id（session id 先判定 runtime 的唯一權威）
- `control-tower/references/data-layer-architecture.md` § Antigravity CLI 端安裝位置
- `control-tower/references/methodology-adapters.md`（`runtimes` 的 `antigravity`）
- `control-tower-guide/references/bat-integration.md` § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+）；預覽期間的說法保留在 `preview-antigravity-worker.md`
- CT `CHANGELOG.md` `[6.5.0]`（逐項改動在 `[6.5.0-pre.1]`、`[6.5.0-pre.2]`）、`[6.5.2]`（PowerShell 5.1、權限提醒、實機驗證）；CT 安裝與使用指南 § 2.74、§ 2.76、§ 4.1〈Antigravity CLI（agy）端〉

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
