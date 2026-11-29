# 預覽：Antigravity CLI（agy）當 Worker 與塔台（v6.5.0-pre.1～pre.2）

> 📌 **本章內容已納入正式版 6.5.0，保留作為預覽期間的參考。** CT v6.5.0（2026-11-30）取代 6.4.0 成為穩定版；本章寫的 agy 當 Worker（6.5.0-pre.1）與當塔台（6.5.0-pre.2）6.5.0 起屬於正式版，另依實機驗收補上幾處寫法：BAT 版號、派工摘要寫明 BAT 只信任這次的工作目錄、yolo agy Worker 的權限提醒、`hooks:` 與 `agentSessionId` 只在開工回合判讀、agy 塔台的多選改開 `ask_question`（有能力行時）、Windows 建議 pwsh 7 或 Git Bash、agy 塔台可用 BAT「以塔台開啟 Antigravity」開。
> 下面的「預覽版、尚未發布」「穩定版仍是 6.4.0」「還沒在支援 agy 的 BAT 上實機跑過」「內容可能再改」「多選題先一律用文字範本」等說法是 **6.5.0 以前**的狀態：6.5.0 的下載在 GitHub Release `ct-v6.5.0`（Latest），CT plugin 6.5.0 上架 marketplace（只有 Claude Code、Codex；agy 用 zip）；agy Worker 與 agy 塔台要 BAT 0.8.1-pre.7 以上，已在它上面實機驗證（驗了什麼、還沒驗什麼見〈已知未驗〉）；從 BAT 面板「▶ 執行」派 agy Worker 要 BAT 0.8.1-pre.8。本章的檔名與段落錨點不改。
> **正式章節**：簡述在 `bat-integration.md` § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+）；版本變更見 CT `docs/CHANGELOG.md` `[6.5.0]`、安裝指南 § 2.74（原 § 2.75 已併入）。
>
> ⚠️ **預覽版，尚未發布。** 本章寫的是 CT 6.5.0 的兩個預覽版：6.5.0-pre.1 讓 Google 的 Antigravity CLI（指令 `agy`；CT 內部 runtime 名稱 `antigravity`）可以當 Worker，
> 並修正一個 Claude Code、Codex、agy 都會遇到的 session id 問題；6.5.0-pre.2 在這之上讓 agy 也能當**塔台**。預覽版只打包、不安裝、不建 Release；**穩定版仍是 6.4.0**。
> 6.5.0-pre.1 不單獨驗收：Better Agent Terminal（BAT）發佈支援 agy 塔台的版本後，Worker 與塔台一起做一輪聯合驗收，再往正式版走，內容可能再改。回答時先告訴使用者這一點。
>
> 本章跟其他章一樣是**教科書**：講為什麼這樣設計、實際用起來是什麼樣子。派工參數、支援判斷、安裝位置、選單與 session id 的取值規則一律以 CT 權威檔為準，
> 本章只寫檔名與章節名，不重抄規則表。使用者端怎麼裝、怎麼設定，指向 CT 安裝指南 § 4.1〈Antigravity CLI（agy）端〉、§ 2.74（6.5.0 起 Worker 與塔台併成一節；預覽時 § 2.74 是 Worker、§ 2.75 是塔台）。

| 主題 | CT 權威定義（`BMad-Control-Tower-v6.5.0`） |
|------|------------|
| 派工、BAT 支不支援、自訂參數、啟動確認、worktree 隔離 | `control-tower/references/auto-session.md` § BAT 內部終端路由 › Antigravity CLI Worker（**唯一權威**） |
| agy 當塔台的總覽、通知保護（BAT 不支援時不要 yolo） | `control-tower/references/auto-session.md` § Antigravity CLI 塔台（**唯一權威**） |
| `--set-role --agent antigravity`、agy 的 `hooks:` 值、`agent-menu:` 能力行 | `control-tower/references/auto-session.md` § 塔台分頁角色宣告（第 2、5 點） |
| `ask_question` 何時開、略過結果（Esc）、多選、`menu_open` | `control-tower/references/memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉（**唯一權威**） |
| `agentKind`、`agentSessionId` 兩個鍵 | `control-tower/references/auto-session.md` § BAT MCP 唯讀 tool |
| 安裝位置、為什麼不裝 `~/.agents/skills/`、Layer 1 禁區 | `control-tower/references/data-layer-architecture.md` § Antigravity CLI 端安裝位置、§ 寫入規則 |
| Worker 寫自己的 session id（先判定 runtime） | `ct-exec/SKILL.md` § Phase 4 › Session id（**唯一權威**） |
| 塔台自己的 session id | `control-tower/references/memory-protocol.md` § 塔台 session id（引用上一列） |
| 收單補記 session id | `control-tower/references/work-order-system.md` § 收單補記 session id |
| 塔台之間的訊息、agy 塔台怎麼被辨識 | `control-tower/references/cross-project-coordination.md` § 跨 session 選收件人 |
| 啟動面板（選單能力、名稱提示、yolo 警語） | `control-tower/references/memory-protocol.md` § 塔台狀態面板 |
| 強制派 Claude Worker（Workflow 授權工單） | `control-tower/references/auto-session.md` § 執行方式（`--agent` 值表） |
| 方法論 adapter 的 runtime | `control-tower/references/methodology-adapters.md` § 描述檔格式 › runtime 支援 |
| agy 的內建功能在工單內不用 | `control-tower/references/enhancement-integration.md`（第 5 點）、`ct-exec/SKILL.md` § Workflow And Sub-Agents |
| 版本變更與已知未驗 | CT `docs/CHANGELOG.md` [6.5.0]（預覽版的逐項改動在 [6.5.0-pre.1]、[6.5.0-pre.2]）；安裝指南 § 2.74（原 § 2.75 已併入） |

## 一句話

**agy 可以像 Claude Code、Codex 一樣接 CT 工單，也可以開 `/control-tower` 當塔台；CT 這邊是把「兩種 runtime」的規則補成三種，再把 agy 和 Claude Code 行為不同的三個地方（選單的 Esc、跨 session 訊息、session 名稱）分開寫。**

## agy 當 Worker 的定位（6.5.0-pre.1）

- **塔台不挑 agent。** 塔台派工照舊送 `--agent default`，由 BAT 依工作區設定決定開哪個 agent（`runtime-dispatch.md` § Agent 中立）。
  使用者把 BAT 工作區的預設 agent 設成 Antigravity CLI，Worker 就是 agy。所以 Worker 這部分的工作量大多不在流程，而在把只寫了 Claude Code、Codex 的規則補上第三種：
  安裝位置、呼叫字串、session id、啟動確認、等使用者時的判讀、方法論 adapter 的 runtime。
- **呼叫字串跟 Claude Code 一樣**：`/ct-exec T####`。差別是 agy 要放在 `-i` 之後，位置參數會讓 agy 直接結束；這由 BAT 組，塔台不用管。
- **BAT 支不支援，看一個鍵。** 支援 agy 的 BAT 會在 MCP 回傳多兩個鍵 `agentKind`、`agentSessionId`；有 `agentSessionId` 鍵 = 這版 BAT 的 agy 派工、啟動確認、worktree 隔離都到齊。
  沒有 = 舊 BAT，塔台不派 agy Worker。為什麼不用 `--set-role` 的結束碼判斷，見下方〈為什麼看能力行、不看 exit code〉。
- **哪些 Worker 規則照舊**：工單生命週期、落點檢查、回報格式、commit、yolo 提問、BAT 通知都和 Claude Code Worker 相同。agy 沒有跨 session 訊息，
  所以塔台的「通知自己的 Worker 重讀工單」對 agy 不適用，Worker 靠三個節點檢查讀補充段（同 Codex）。

## agy 當塔台的定位（6.5.0-pre.2）

- **怎麼開**：BAT ≥ 0.8.1-pre.7 用新分頁選單「以塔台開啟 Antigravity」（啟動 `agy -i /control-tower`），或手動開一個 Antigravity CLI 分頁輸入 `/control-tower`。BAT 的「以塔台開啟 Claude」只開 Claude。（6.5.0 起；預覽時只寫了手動開法）
- **開工宣告多一個值**：塔台照舊 `--set-role tower --bat-contract 2 --mode <m>`，`--agent` 寫 `antigravity`（Claude Code 寫 `claude`、Codex 寫 `codex`）。
  分頁標題由 BAT 組（`Antigravity CLI · Tower`），CT 不寫死。
- **大部分規則照舊**：工單、派工、收單、決策日誌、狀態檔的欄位與值（`bat_contract: 2`、`inbox_features`）都和 Claude Code 塔台相同。
  不同的只有下面幾節講的：開不開選單、選單被關掉之後怎麼辦、塔台之間怎麼傳訊、session id 與面板提示。
- **不適用的**：Workflow 只有 Claude Code，agy 塔台不跑、`workflow_integration` 不適用（有 Workflow 授權的工單照樣派給 Claude Code Worker）；`*insights sessions`／`*insights tools` 不統計 agy。

## 為什麼看能力行、不看 exit code

直覺的做法是：「`--set-role --agent antigravity` 成功（exit `0`）就表示 BAT 認得 agy 塔台。」這不成立。
BAT 的 `--agent` 一直只是**分頁標題的提示**：BAT 不認得的值一律忽略、照樣 exit `0`，連還不知道 agy 的舊 BAT 也一樣。exit `0` 什麼都說明不了。

所以 BAT 另外給了兩種信號，CT 只看它們：
- **`agentKind`／`agentSessionId`**（MCP 回傳）：有 `agentSessionId` 鍵 = 這版 BAT 支援 agy（Worker 的派工、塔台的等待偵測）。
- **能力行 `  agent-menu: ok`**（開工宣告那一次的輸出）：BAT 只有在「這個分頁是 agy、收過 agy 的狀態回報、而且 BAT 夠新」時才印這一行，
  意思是「待辦分頁的回答可以交接給 agy 的選單」。有這一行，agy 塔台暫停時才開 `ask_question`；沒有就用文字範本——和「BAT 契約不是 v2 → 文字範本」同一類降級。

`hooks:` 行也一樣只認 BAT 給的值：agy 的三種是 `ok (plugin, set <n>)`、`ok (plugin, set <n>, plugin-outdated)`、`none (agy-plugin-missing)`。
舊 BAT 對 agy 塔台會印 `none (not-launched-by-bat)`——那是給 Claude 用的代號，照字面去修會誤導使用者，所以 agy 塔台把表外的值一律當成「這版 BAT 不支援 agy 的 hooks」，印一行就繼續，不擋啟動。

## 為什麼 agy 的 Esc 要結束回合

Claude Code 的選單被 Esc 關掉時，**回合直接結束**，塔台這一回合不會再輸出；CT 的〈暫停的提問方式〉第 7 點就是照這個寫的：被關掉的題照留、不重開，下一則回覆再處理。

agy 不一樣：選單被關掉時，agy 把 `A1: User Skipped` 交給模型，**回合繼續**。模型自然的反應是「使用者跳過了，那我再問一次」或「改用文字問」——這正好會壞事：
BAT 從待辦分頁送你的回答時，是先代按 Esc 關掉選單，**等回合結束**再把回答以一般訊息送進來（回合還在跑時，文字會排在 agy 的佇列裡）。
塔台若在這段時間重開選單，回答就被擋在新選單外面；若改用文字追問，回答就會答到不相干的問題。

所以 CT 寫明：agy 塔台收到略過結果就**視同 Esc**——不做該題的決定、不重開選單、不改用文字追問、也不另寫檔，**簡短結束這一回合**。之後回答以一般訊息收到，照原本的解析處理。
BAT 的選單交接就是以這一點為前提。

多選題是另一件事：agy 的 `ask_question` 能多選，但參數與回傳格式還沒逐欄實測，所以 agy 塔台的多選題先一律用文字範本（「可複選：回 `U-n：A、C`」），驗收後再開。
6.5.0 依實機驗收放寬：從待辦分頁作答的多選（BAT 代按 Esc 再送 `U-n：A、C`）實測可用，所以有 `agent-menu: ok` 時多選題也開 `ask_question` 的多選（不加放棄項，題尾提示在「其他」輸入「放棄」）；在 agy 選單裡直接勾選的回傳對不到選項標籤時，當自由回答重新對齊，最差是多問一次。沒有能力行時照舊用文字範本。

## 為什麼塔台之間只能請你轉交

Claude Code 塔台可以用 ListAgents／SendMessage 直接通知另一個專案的塔台（`advanced-patterns.md` 講的選收件人順序）。agy 兩個條件都沒有：
- **沒有跨 session 訊息**：agy 沒有對應的工具，送不出去。
- **沒有 session 名稱**：agy 不能在啟動時命名（只有 session 中的 `/rename`，改的是 agy 自己的對話標題，不在 ListAgents 裡），BAT 也沒有 agy 的 session 名稱，`claudeSessionName` 一律 `null`。
  所以反方向也不行：Claude Code 塔台要送給 agy 塔台時，同樣找不到收件人。

結果和 Codex 塔台一樣：回覆寫成 `_reply-*.md`（或 `_handover-*.md`）放在自己的 repo，請你轉交。這不是退步——**正式紀錄本來就是檔案**，跨 session 訊息只是加速通道。
agy 塔台要知道自己或其他塔台是哪個分頁時，看 BAT 塔台清單的分頁 id 與標題；CT 不要求你 `/rename`。也因為名稱不是你能修的，agy 塔台的啟動面板不印「用『以塔台開啟 Claude』開塔台」那行提示。

## 塔台的 session id 和通知保護

- **塔台 session id**：和 Worker 同一套判定（見下方〈為什麼 session id 要先判定 runtime〉）——agy 塔台讀 `ANTIGRAVITY_CONVERSATION_ID`，寫進開工條目（「塔台 session」加反引號包住的 id），寫法不變。
  BAT 可用時，`agentKind` 是 `"antigravity"` 才用 `agentSessionId`。Claude Code 塔台的結果和以前相同；Codex 塔台改寫自己的 `CODEX_THREAD_ID`（以前寫「session id 未知」）。
- **通知保護**：塔台停在權限詢問或選單時，Worker 的完成通知會帶一個 Enter；若直接送進去，Enter 可能替你核准權限或選了選項。支援 agy 的 BAT 從 agy 的狀態回報知道塔台在等你，
  就把通知延後（和 Claude Code 塔台同一套機制）。🔴 **BAT 不支援 agy 塔台時，不要在 yolo 下用 agy 當塔台**：BAT 看不出 agy 在等你，Enter 會答掉 agy 的權限詢問（agy 按 Enter 就是核准）。
  這種情況下啟動面板會印一行警語；塔台不會自己改模式，由你決定改 `ask` 或換塔台。
- **回合訊息卡**：支援 agy 的 BAT 會為 agy 塔台做待辦分頁的回合訊息卡。那是 BAT 的功能，CT 不依賴它。

## 為什麼裝在 `~/.gemini/config/skills/`，不裝 `~/.agents/skills/`

agy 讀好幾個 skill 目錄，其中 `~/.agents/skills/` **Codex 也讀**。已經在 `~/.codex/skills/` 裝了 CT 的人，再把 CT 裝一份到 `~/.agents/skills/`，
Codex 會看到兩份同名的 CT skill——兩份都可能出現在選單，版本不同時可能選到舊的那份，而且不會有錯誤訊息（和 `three-layer-arch.md` 講的「備份被註冊成現役 skill」是同一類靜默問題）。
`~/.gemini/config/skills/` 只有 agy 讀，也是 agy 自己現在的正式位置，所以 CT 選它。代價是三個 runtime 各裝一份、各自升級。agy 當塔台或 Worker 都用同一份。

兩個連帶的事：
- **8 個 skill 要整組裝在同一層**：CT 的 skill 互相以 `../control-tower/…` 參照，只裝其中幾個會找不到其他 skill 的檔。
- **Layer 1 禁區補路徑**：agy 的幾個 skill 目錄加進 Layer 1 寫入禁區，順便補上 `~/.agents/skills/`——它是 Codex 早就在讀的位置，之前的版本漏列了。
  備份照 Claude Code 端的規則放在 `skills/` 的同層兄弟目錄（`~/.gemini/config/skill-backups/`），因為 agy 跟 Claude Code 一樣只掃 `skills/` 下一層。

## 為什麼 session id 要先判定 runtime

Worker 收尾時把自己的 session id 寫進工單，給 `*insights sessions` 歸屬 token 用量。6.4.0 的規則是「讀 `CLAUDE_CODE_SESSION_ID`，是 UUID 就寫」，隱含一個假設：
只有 Claude Code 裡才有這個變數。這個假設不成立——**環境變數會從父程序繼承**。

**例子**：你在 Claude Code 的分頁裡啟動 BAT（例如開發時 `npm run dev`），BAT 開出來的每個分頁都帶著那個 Claude 的 `CLAUDE_CODE_SESSION_ID`。
這時派出的 Codex Worker 照 6.4.0 的規則讀到一個合法的 UUID，就把**父程序那個 Claude session 的 id** 寫進工單；統計時這張工單的用量就被算到別的 session 頭上。
同樣的事在 Claude Code 的 shell 工具裡直接起 `codex` 或 `agy` 也會發生（CT 實測過：Codex 看得到父程序的值，也看得到 `CLAUDECODE` 等其他 Claude 變數名稱）。

所以改成兩步：
1. **先判定自己是哪個 runtime**——看自己手上的工具（Claude Code 有 Bash、Edit、Write、Skill；agy 有 `run_command`、`read_file`；Codex 有自己的 shell 與 patch 工具），
   不看環境：環境變數只說明「祖先程序裡有誰」，不說明「我是誰」。「別家的變數在不在」也不能拿來判斷。
2. **只讀自己那個 runtime 的變數**：Claude Code `CLAUDE_CODE_SESSION_ID`、Codex `CODEX_THREAD_ID`、agy `ANTIGRAVITY_CONVERSATION_ID`；讀不到就寫 `unavailable`，
   不改讀別家的。

順帶的改變：Codex 以前一律寫 `unavailable`，現在寫 Codex 自己的 session id（UUIDv7，同一個驗證式也通過）。BAT 也可以交叉確認：它的 `agentKind` 和自己判定的 runtime 一致，
`agentSessionId` 才可以用；`claudeSessionId` 永遠只是 Claude 的值。塔台收單補記也改成先讀 `agentSessionId`。6.5.0-pre.2 起塔台自己的 session id 也用同一套。
一般用法（BAT 從桌面啟動）本來就不受影響，CT 盤點過既有工單也沒有寫錯的紀錄；這是在特定情境必現的問題，趁加第三個 runtime 一起修。

## 為什麼使用者層的規則對 agy 不生效，怎麼處理

很多人把自己的工作習慣寫在使用者層的 `CLAUDE.md`（例如「時間戳一律取自系統」）。**agy 不讀 `CLAUDE.md`**，它讀 `AGENTS.md`、`GEMINI.md`，所以這些規則對 agy 的 Worker 與塔台都不生效。

CT 的處理分兩層：
- **CT 自己需要的，寫進 `ct-exec`**：6.5.0-pre.1 在 `ct-exec` 加一條不分 runtime 的規則「寫進檔案、commit、回報的時間值一律以指令取得系統時間，不得自行推算」；
  長內容先寫檔、Python 旗標、路徑轉換這些本來就已經在 `ct-exec` 裡。所以 CT 工單內需要的規則，三個 runtime 都看得到。
- **使用者自己的規則，由使用者決定**：安裝指南只提示「需要的使用者層規則請自行放到 `~/.gemini/GEMINI.md`」，CT 不代寫、也不建議具體內容——改使用者層檔是使用者的決定。
  專案層要不要加 `GEMINI.md`／`AGENTS.md`，由各專案自己決定（`AGENTS.md` 也會被 Codex 讀）。

## 自訂參數：兩個常見的坑

- **不要放 `--settings`**：BAT 派 agy 時，用 `--settings` 帶「只信任這次的工作目錄」（只放命令列、不存檔），新資料夾因此不會跳信任對話框。
  agy 重複的 `--settings` 只取最後一個、無法合併，所以使用者的自訂參數已有 `--settings` 時 BAT 就不帶自己的；結果是 Worker 一開工就停在信任對話框。
  （Claude 也有「不要放 `--settings`」的規則，但理由不同：Claude 是因為 BAT 會因此不注入 hooks。）
- **yolo 不會自動跳過權限**：BAT 不替 agy 加 `--dangerously-skip-permissions`，要不要加是使用者對 agy 自訂參數的決定。沒加時，需要核准的指令會讓 Worker 停下等人，
  塔台照斷點 D 告訴使用者是哪個分頁，不代按（agy 的權限詢問按 Enter 就是核准——這也是上面「BAT 不支援 agy 塔台時不要 yolo」的原因）。

## agy 內建的平行化與學習功能

agy 自帶 `/swarm`、`run_workflow`、`/learn`、子代理。它們和 CT 既有的機制重疊（塔台派工、Workflow 授權、三區學習），在 CT 工單內一律不用：
`/swarm`、`run_workflow` 等同未授權的 Workflow（Workflow 授權只限 Claude Code），`/learn` 會改寫 `GEMINI.md`／`AGENTS.md`；子代理只能唯讀並照表記錄。
有 Workflow 授權的工單，塔台改送 `--agent claude-cli`，因為 `default` 可能解析成 Codex 或 agy，授權就會被靜默違反——這個洞在 6.4.0 就有，6.5.0-pre.1 一起補上。

## 方法論

內建的 bmad adapter 支援 agy（`/{workflow}` 叫用、偵測 `~/.gemini/config/skills/bmad-guide/`）；pstack 沒有已知的 agy 版本，不支援。
負責某一層的 adapter 沒列 `antigravity` 時，塔台不把工單派給 agy；萬一派到了，Worker 端那一層退成自由文字。方法論契約版本不變（`runtimes` 多一個值，相加）。

## 新舊版本搭配

| CT | BAT | 看得到什麼 |
|---|---|---|
| 6.5.0-pre.2 | 支援 agy 塔台的版本（開工輸出有 `agent-menu: ok`） | agy 當 Worker 與塔台；agy 塔台暫停時開 `ask_question` |
| 6.5.0-pre.2 | 支援 agy Worker、還沒有選單能力行的版本 | agy 當 Worker 與塔台；agy 塔台暫停一律用文字範本 |
| 6.5.0-pre.1 | 支援 agy 的版本 | 可以派 agy Worker；收單補記讀 `agentSessionId`；塔台規則不知道 agy，不要用 agy 當塔台 |
| 6.5.0-pre.1 以上 | 舊版 | 不派 agy Worker；不要在 yolo 下用 agy 當塔台；Claude Code、Codex 照舊 |
| 6.4.x 以前 | 支援 agy 的版本 | CT 不知道 agy 的規則；不要把工作區預設 agent 設成 Antigravity CLI，也不要用 agy 當塔台 |

## 常見誤解

- **「要用 agy 當 Worker，塔台的派工命令要改成 `--agent antigravity`。」** 不用。塔台照舊 `--agent default`，用哪個 agent 是 BAT 工作區設定的事。
  `--agent antigravity` 只出現在 agy **塔台**宣告自己的那一次 `--set-role`。
- **「`--set-role --agent antigravity` 回 `0`，表示 BAT 支援 agy 塔台。」** 不表示。BAT 對不認得的值也回 `0`；看能力行與 `agentSessionId` 鍵。
- **「agy 的選單被 Esc 關掉，模型還在跑，那就再問一次。」** 正好不行：BAT 在等這一回合結束才送你的回答。收到 `User Skipped` 就簡短結束回合。
- **「裝到 `~/.agents/skills/` 比較省事，agy 和 Codex 都讀得到。」** 正是這樣才不行：Codex 會看到兩份 CT。
- **「看到 `CLAUDE_CODE_SESSION_ID` 就表示我在 Claude Code 裡。」** 不一定，可能是繼承來的。先看自己手上的工具。
- **「agy 塔台可以用跨 session 訊息通知別的塔台。」** 不行，agy 沒有這個工具；回覆寫成檔案請使用者轉交。
- **「agy 還是預覽、還沒在實機跑過。」** 6.5.0 起是正式版，已在 BAT 0.8.1-pre.7 上實機驗證；還沒驗的見下方〈已知未驗〉。

## 已知未驗

6.5.0 正式版的〈已知未驗〉見 CT `docs/CHANGELOG.md` [6.5.0] § Known unverified（預覽時列的項目在 [6.5.0-pre.1]、[6.5.0-pre.2]）。

**已實機驗證**（BAT 0.8.1-pre.7、agy 1.5.20、隔離的家目錄；另以舊 BAT 0.8.1-pre.6 驗 agy 塔台的相容）：派工與執行、信任只放命令列、向塔台提問、session id 三方相同、Worker 停下等你、方法論的偵測與降級、agy 塔台開工與能力行、單選與 Esc（`User Skipped`）、多選經待辦分頁作答、塔台之間的轉交、舊 BAT 的降級；之後在 BAT 0.8.1-pre.8 重跑面板派工：從面板派 agy Worker 時 session id 三方相同，綁定塔台的 Worker 通知不帶 `--submit`、塔台收單補記與關分頁正常，受限 Worker 給手動訊息，在 Worker 分頁開塔台時宣告被拒但不擋開工。預覽時列的 Worker 端疑問（長時間等待轉背景、寫檔改編碼或換行、`/skills` 報錯、`GEMINI.md` 載入）與塔台端疑問（選項上限、`User Skipped` 後結束回合、回合結束後才送回答、權限詢問時的通知保護）都沒有在驗收中出問題。

**仍未驗**（與 CHANGELOG `[6.5.0]` 逐行相同）：

1. 在 agy 選單裡直接勾選送出時，多選的回傳格式：驗收只驗了從待辦分頁作答的路徑；對不到選項標籤時當自由回答重新對齊，最差是多問一次
2. Windows PowerShell 5.1 當 agy Worker 的 shell：驗收全程用 pwsh 7 或 Git Bash；5.1 會拆壞信任參數是依它傳參數的方式推得
3. agy Worker 實際跑 BMad workflow（`worker.invoke.antigravity`）：需要在 agy 端裝 BMad-Method，驗收只裝了 bmad-guide
4. 工單有 pstack 負責的層時不派 agy Worker：規則已寫，驗收的情境解析下來沒有任何一層由 pstack 負責，沒有走到
5. Codex 塔台或 Codex Worker（含從 BAT 面板「▶ 執行」派 Codex Worker），以及 Codex 與 agy 在同一個工作區並存：沒有 Codex 環境
6. worktree 隔離派 agy Worker：依 BAT 的實測（Git Bash、pwsh 7、worktree 派 agy 都正常），CT 端沒有另驗
7. agy plugin 版的 CT：6.5.0 沒有提供，用 `agy plugin …` 安裝未驗證
8. Linux、遠端（WSL／SSH）的 agy：只在 Windows 驗過
9. `*insights sessions`／`*insights tools`：6.5.0 不支援 agy（`session_ids` 照寫、統計時略過）
