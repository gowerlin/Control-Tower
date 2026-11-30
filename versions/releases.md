---
title: 更版紀錄
description: BMad Control Tower 近 10 版的更版紀錄（最新 v6.5.1），更早的版本見演進史。
---

<!-- 本頁由 scripts/sync-ct-release.mjs 從 CT CHANGELOG 產生，請勿手改；要改內容請改來源後重跑。 -->

# 更版紀錄

目前版本 **v6.5.1**（2026-11-30）。這裡列出最近 10 版的完整紀錄，最新的在最上面；更早的 71 版（v2.1.1 ～ v5.15.0）請看[演進史](./evolution)。

本頁只列正式版。預發行版的改動已彙整在對應正式版的段落：v6.0.0-pre.1 ～ v6.0.0-rc.1（14 版）彙整在 v6.0.0，逐版說明保留在「實驗功能」的[預發行專章](../preview/methodology-adapters)作為歷史參考；v6.1.0-pre.1（1 版）彙整在 v6.1.0；v6.2.0-pre.1 ～ v6.2.0-pre.2（2 版）彙整在 v6.2.0；v6.3.0-pre.1 ～ v6.3.0-pre.3（3 版）彙整在 v6.3.0；v6.4.0-pre.1 ～ v6.4.0-pre.2（2 版）彙整在 v6.4.0；v6.5.0-pre.1 ～ v6.5.0-pre.2（2 版）彙整在 v6.5.0。

::: tip 摘要不具權威
本頁照錄 CT 的 CHANGELOG，只拿掉工單、決策、驗收回函等內部編號與出處註記。規則的權威定義在 CT 各 skill 與 references，兩者有出入時以 CT 本體為準。
:::

::: v-pre

## 6.5.1 <small>2026-11-30</small> {#v6-5-1}


> **收窄「寫好 `menu_open` 到選單開出來」的空窗。** 塔台暫停開原生選單前，會在 `_tower-state.md` 寫 `menu_open`，讓 BAT 知道待辦分頁的回答屬於這個選單。
> 如果寫完 `menu_open` 之後又跑了自檢等工具呼叫，選單要等十幾秒才開出來；使用者在這段時間從待辦分頁送出回答，BAT 還沒看到選單，回答就變成排隊訊息，使用者得在選單裡再選一次。
> 本版把寫入順序改成**建議**的兩步：先寫 `awaiting_user` 並自檢，再用另一個 Edit 加 `menu_open`，下一個動作就開選單。沒照這個順序寫不算違規。
> 另外寫明 BAT 0.8.2-pre.1（預覽版）起，選單開出來之前送出的回答在哪些條件下會先保留、等選單開出來再送。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變；沒有新設定鍵或命令。
> **需要的 BAT**：最低版本不變（契約 v2 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）。
> 選單開出來之前的回答要保留，需要 BAT `0.8.2-pre.1`（預覽版），屬選用；較舊的 BAT 照舊運作。
> **plugin**：6.5.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.5.1），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.5.1`（Latest）；6.5.0 成為上一個穩定版，Release `ct-v6.5.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.2、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.5.0` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單與 `_tower-state.md` 照常，`ct_version` 在下一次寫入時自動變成 `"6.5.1"`。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md`、`yolo-mode.md`、`SKILL.md`）與 `ct-help`；其餘 6 個只改版號。
- 有裝 agy 端的人，三端（Claude Code、Codex、agy）各換一次。
- 新規則從換版後新開的 session 起生效；已開著的塔台仍照 6.5.0 寫法，兩種寫法 BAT 都讀得懂。
- 不用升級 BAT 也能用：BAT 比 `0.8.2-pre.1` 舊時，選單開出來之前送出的回答照舊變成排隊訊息，塔台收到時當成一般回答處理。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.5.1（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Changed

- **`menu_open` 的建議寫入順序**（`memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉的 `menu_open` 第 1 點，定位是建議）：
  1. 寫 `awaiting_user`（有工單時同時寫該工單的 `waiting_user`），然後對寫過的檔跑 `check-frontmatter.py`
  2. 用另一個 Edit 在 `awaiting_user` 正後方加 `menu_open`
  3. 下一個動作就是開原生選單，中間不跑任何工具呼叫；自檢、讀檔、指令都排在第 2 步之前
  - 第 2 步之後不跑自檢；選單回來後清掉 `menu_open` 的那次寫入照常自檢，commit 前的自檢也照舊（§ YAML frontmatter 字串寫法與寫入後自檢、`SKILL.md` 啟動第 8 點各補一句例外）
  - 取代 6.4.0 的「新增的 `U-n` 和 `menu_open` 用一個 Edit 寫完」。「寫在 `awaiting_user` 正後方」與「分幾個 Edit 時 `menu_open` 最後寫、最先清」不變；兩步寫法本來就符合這條
  - 「同一次寫入」的說法改成「開選單前的最後一次寫入」，意思不變：`menu_open` 只出現在開選單前那次寫入的結果裡，之後任何一次寫入都不寫
  - 理由：寫 `menu_open` 和開選單之間只要有工具呼叫，空窗就會拉長（實例 19 秒）；模型產生選單呼叫本身也要幾秒，所以空窗會縮短，但不會完全消失
  - 〈暫停的提問方式〉第 1 點、`SKILL.md` 的暫停摘要、`yolo-mode.md` 的斷點說明同步改成兩步寫法
- **〈競態〉補上選單開出來之前送出的回答**：BAT 0.8.2-pre.1 起，以下條件都成立時，BAT 先保留回答，等選單開出來再代按 Esc、送出：
  1. 回答的是 `U-n`，而且題號在 `menu_open.ids` 裡（`A-n`、不在 `ids` 裡的 `U-n`、`menu_open` 有任何一筆無效時，照舊直接送出）
  2. 塔台這一回合還在進行（回合結束都沒開選單時照常送出；回合中 60 秒完全沒有輸出也當成回合結束）
  3. `opened_at` 在 5 分鐘內（超過就照常送出；之後選單才開時 BAT 判定為過期，不代按 Esc）
  - Claude Code 與 Antigravity CLI 塔台都適用，塔台不需要做任何 agy 專屬設定
  - 條件不成立或 BAT 較舊時，回答直接寫進終端、變成排隊訊息；塔台當成一般回答處理，使用者已在選單裡答過同一筆時照「晚到的那一行」處理，沒答到的題不重開
- ct-help 的 BAT 版本說明加一句：BAT 0.8.2-pre.1 會保留選單開出來之前送出的回答（選用）
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.5.1 列）、`methodology-adapters.md` 版本歷史（加 6.5.1 列，契約不變）、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.5.1（`adapter_version` 仍 0.2.6）
- 安裝指南：新增 § 2.75 本版變更；§ 1、§ 4.1、§ 4.3 版號；`menu_open` 寫入順序相關的速查與欄位說明改成兩步寫法

### Unchanged

- **BAT ↔ CT 契約 v2**：`bat_contract` 仍是 `2`、`summary_version` 不升、欄位與型別、回答格式、開工宣告與 `--set-role` 不變
- `inbox_features` 的值（`["recommended", "dismiss", "multi", "menu"]`）；`menu_open` 的格式（`ids` 1～4 筆、`opened_at` 帶冒號時區）、位置與意思
- BAT 最低版本：契約 v2 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、複選畫面 `0.8.0-pre.8`、推薦標記與放棄控制項 `0.8.0-pre.4`、agy Worker 與 agy 塔台 `0.8.1-pre.7`、面板「▶ 執行」派 agy Worker `0.8.1-pre.8`；契約 v2 以外的功能 `>= 0.7.0-pre.7`
- `check-frontmatter.py` 的檢查項目與 exit code；設定鍵與預設值、狀態值、命令、派工命令
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；三端安裝位置；plugin 規則
- 歷史段落（本檔 `[6.5.0]` 以前的段落、版號表舊列、安裝指南 § 2.74 以前的章節）與「v6.5.0+」等引入標記不改

### Known unverified（已知未驗）

`[6.5.0]` 的 9 項不變。本版另有：

- 建議的兩步寫入在真實塔台 session 的實際行為：規則依實際發生過的空窗寫成，換上 6.5.1 後尚未觀察塔台是否照這個順序寫、空窗縮短多少
- BAT 0.8.2-pre.1 保留選單開出來之前的回答：CT 端沒有實機驗過，條件照 BAT 的說明寫進〈競態〉；BAT 端怎麼判斷以 BAT 文件為準

## 6.5.0 <small>2026-11-30</small> {#v6-5-0}


> **正式版：Antigravity CLI（`agy`）可以當 Worker，也可以當塔台。** Better Agent Terminal（BAT）工作區的預設 agent 設成 Antigravity CLI 時，塔台照原本的派工命令派工，
> BAT 以 `agy … -i "/ct-exec T####"` 開 Worker 分頁，Worker 照 `ct-exec` 執行、回報、通知塔台；在 Antigravity CLI 分頁輸入 `/control-tower`，agy 就是塔台，
> 暫停時可用 agy 自己的選單 `ask_question`。CT 內部的 runtime 名稱是 `antigravity`，agy 端的 CT 裝在 `~/.gemini/config/skills/`。
> **同時修正**：在 Claude Code 底下啟動的 Codex 或 agy 會把父程序的 Claude session id 寫進工單；現在先判定自己是哪個 runtime、只讀那個 runtime 的變數，Codex 也開始寫自己的 session id。
> 本版由 `6.5.0-pre.1`、`6.5.0-pre.2` 兩個預覽版定稿，並依實機驗收補上幾處寫法（見下方〈本版內容〉最後一點）。
> 已在 BAT 0.8.1-pre.7 與 0.8.1-pre.8 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：agy Worker 與 agy 塔台要 BAT ≥ 0.8.1-pre.7；從 BAT 面板「▶ 執行」一鍵派 agy Worker 要 BAT 0.8.1-pre.8。只用 Claude Code、Codex 的話 BAT 需求不變：
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變；agy 塔台寫的狀態檔欄位與值和其他塔台相同。
> **plugin**：正式版 6.5.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.5.0），只有 Claude Code 與 Codex 的 plugin；agy 沒有 plugin 版 CT，用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.5.0`（Latest）；6.4.0 成為上一個穩定版，Release `ct-v6.4.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`（`runtimes` 多一個值 `antigravity`，相加）；內建 `bmad.yaml` 0.2.2（支援 agy）、`ct-adapter-pstack` 0.2.6（不支援 agy）。

### 升級說明

**從 `6.4.0` 升級**：只換 skill 檔案，不需要遷移。

- **Claude Code、Codex 端**：照舊換 `~/.claude/skills/`、`~/.codex/skills/` 裡的 8 個 skill（8 個 `SKILL.md` 版本註解都變了；規則有改的是 `control-tower`、`ct-exec`、
  `ct-help`、`ct-insights`，其餘 4 個只改版號）。只用 Claude Code 的人行為沒有差別；用 Codex 的人，工單的 `session_ids` 從 `unavailable` 變成 Codex 自己的 session id，
  Codex 塔台開工條目的 session id 也從「session id 未知」變成自己的 id。
- **要用 agy 時，另裝第三份**：把 8 個 skill 整組裝到 `~/.gemini/config/skills/`（同一層，skill 互相以 `../control-tower/…` 參照）。
  不要裝到 `~/.agents/skills/`：Codex 也讀那裡，已在 `~/.codex/skills/` 裝了 CT 的話 Codex 會看到兩份。三端是各自獨立的安裝，請分別確認版號。
- **agy 不讀 `CLAUDE.md`**：你放在使用者層 `CLAUDE.md` 的規則對 agy 不生效。需要的話自己放到 `~/.gemini/GEMINI.md`（CT 不代寫；例如「寫進檔案的時間值取自系統」這類提示）。
  CT 自己需要的「時間值取自系統」已寫在 `ct-exec` 裡。
- **BAT 版本**：
  - agy Worker 與 agy 塔台要 BAT ≥ 0.8.1-pre.7。塔台不比較版號：看 BAT 的回傳有沒有 `agentSessionId` 鍵，沒有就不派 agy Worker
  - 從 BAT 面板「▶ 執行」一鍵派 agy Worker 要 BAT 0.8.1-pre.8：較早的 BAT 從面板開出的 agy 分頁沒有 agy 偵測，塔台看不到 Worker 停在權限詢問。
    在那之前請讓塔台派工（helper 派工在 0.8.1-pre.7 已驗證）
  - BAT ≥ 0.8.1-pre.8 起，面板「▶ 執行」開的 Worker 分頁（Claude Code、Codex、agy）和塔台派工相同：工作區只有一個已宣告的塔台時綁定那個塔台（會通知、塔台收單時查得到、可以由塔台關分頁）；
    沒有塔台或有多個塔台時是「受限 Worker」（不通知，給你一行手動訊息）。面板不設 `CT_MODE`，Worker 照 ask 處理（通知不帶 `--submit`）
  - 🔴 BAT 不支援 agy 塔台時，**不要在 yolo 下用 agy 當塔台**：BAT 看不出 agy 在等你回答，Worker 通知送來的 Enter 會答掉 agy 的權限詢問。塔台開工時會印一行提醒
- **開 agy 塔台**：BAT ≥ 0.8.1-pre.7 用新分頁選單「以塔台開啟 Antigravity」（啟動 `agy -i /control-tower`），或手動開一個 Antigravity CLI 分頁輸入 `/control-tower`。
- **Windows**：agy Worker 的分頁建議用 pwsh 7 或 Git Bash。Windows PowerShell 5.1 傳給原生程式的參數不會跳脫雙引號，BAT 帶的信任參數會被拆壞（未實測）。
- **有 Workflow 授權工單的塔台**：派工的 `--agent` 改成 `claude-cli`（Workflow 只有 Claude Code 有；`default` 可能解析成 Codex 或 agy）。
- 新規則從換版後新開的 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.5.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）；要用 agy 另用 zip 裝第三份。

**從 `6.5.0-pre.1` 或 `6.5.0-pre.2` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.5.0"`。三端（含 agy）各換一次。

- 從 `6.5.0-pre.2`：多了實機驗收後補的寫法——派 agy Worker 時派工摘要寫明 BAT 只信任這次的工作目錄、yolo agy Worker 的權限提醒、`hooks:` 與 `agentSessionId` 只在開工回合判讀、
  BAT 版號、agy 塔台的多選改開 `ask_question`（有能力行時）、Windows 建議 pwsh 7 或 Git Bash、受限 Worker 與面板「▶ 執行」的說明、宣告被拒時面板 `分頁標題` 的值；其餘只有版號、預覽標示與文件（「6.5.0-pre.N 起」之類的版本標示改寫成 6.5.0）
- 從 `6.5.0-pre.1`：另加 agy 當塔台的全部規則（見下方〈本版內容〉）

### 本版內容（兩個預覽版合併整理）

- **agy 當 Worker**（`auto-session.md` § Antigravity CLI Worker，唯一權威）：
  - 派工命令不變（`--agent default --skill ct-exec --workorder …`）；BAT 依序組成 `agy`、信任參數 `--settings {"trustedWorkspaces":["<工作目錄>"]}`（只放命令列、不存檔）、
    你的自訂參數、`-i "/ct-exec T####"`
  - 支援判斷：BAT 的 MCP 回傳有 `agentSessionId` 鍵＝支援 agy Worker；沒有＝舊 BAT，不派。不看 `--set-role` 的 exit code（BAT 不認得的 `--agent` 值一律 exit `0`）
  - 派給 agy Worker 時，派工摘要寫一句「BAT 以 `--settings` 只信任這次的工作目錄（不存檔）」；派 yolo 的 agy Worker 時再提醒一句「agy 的權限詢問不會自動通過」
  - agy 的自訂參數不要放 `--settings`（放了 BAT 就不帶信任參數，新資料夾會跳信任對話框）；yolo 下 BAT 不自動加 `--dangerously-skip-permissions`，要不要加由你決定。
    Worker 停下等你時，塔台只告訴你是哪個分頁，不代按、不重派
  - 啟動確認：agy `>= 1.4.0` 送 OSC 7501，判讀和 Codex 相同；worktree 隔離派工也支援
  - 只在開工回合判讀 `hooks:` 與 `agentSessionId`：agy 的 SessionStart 在第一則訊息時才跑，之前讀到的 `null`／`none (agy-plugin-missing)` 不算數
  - 非 BAT 路徑：`CT_AGENT_CMD=agy`，寫法 `agy -i "/ct-exec T####"`
- **agy 當塔台**（`auto-session.md` § Antigravity CLI 塔台 是總覽）：
  - 開工宣告 `--set-role tower --bat-contract 2 --mode <m> --agent antigravity`（BAT 把分頁標題設成 `Antigravity CLI · Tower`）；`hooks:` 行認得 BAT 的三種 agy 值，其他值當成 BAT 不支援、印一行不擋啟動
  - 暫停時的選單：只有開工輸出有 `  agent-menu: ok` 才開 agy 的 `ask_question`，沒有就用文字範本；面板的 `BAT 契約` 後面寫「（選單：可用）」或「（選單：文字範本）」
  - 多選題：有能力行時同樣用 `ask_question` 的多選（不加放棄項，題尾提示在「其他」輸入「放棄」；回傳對不到選項標籤時當自由回答重新對齊），沒有能力行時用文字範本
  - Esc：agy 的選單被關掉時回合不會結束，模型收到 `A1: User Skipped`；塔台把它當成 Esc：不做決定、不重開、不改用文字追問，簡短結束回合，之後在待辦分頁或終端回答即可
  - 塔台之間的訊息：agy 沒有跨 session 訊息，回覆寫成 `_reply-*.md` 請你轉交（和 Codex 塔台相同）；Claude Code 塔台要送給 agy 塔台時也走轉交。CT 不要求 `/rename`
  - 啟動面板不印「用 BAT『以塔台開啟 Claude』開塔台」那行；Workflow 與 `*insights sessions`／`*insights tools` 對 agy 不適用
- **session id 先判定 runtime**（`ct-exec` § Phase 4 › Session id，唯一權威；塔台端 `memory-protocol.md` § 塔台 session id 引用）：Worker 與塔台都先依手上的工具判定 runtime，
  只讀那個 runtime 的變數（Claude Code `CLAUDE_CODE_SESSION_ID`、Codex `CODEX_THREAD_ID`、agy `ANTIGRAVITY_CONVERSATION_ID`）；讀不到寫 `unavailable`，不改讀別家的。
  收單補記先讀 BAT 的 `agentSessionId`（`null` 跳過），沒有這個鍵才讀 `claudeSessionId`
- **安裝位置與寫入禁區**（`data-layer-architecture.md`）：agy 端裝 `~/.gemini/config/skills/`、備份放 `~/.gemini/config/skill-backups/`；Layer 1 寫入禁區加 agy 的 skill 目錄與 `~/.agents/skills/`
- **方法論**：`runtimes` 多一個值 `antigravity`；負責某一層的 adapter 沒列 Worker 的 runtime 時，塔台不派、Worker 端該層退成自由文字。內建 `bmad` 支援 agy（`/{workflow}`、
  偵測 `~/.gemini/config/skills/bmad-guide/`）；pstack 不支援，pstack 負責某一層的工單不派給 agy
- **`ct-exec`**：「寫進檔案、commit、回報的時間值一律以指令取得系統時間」三種 runtime 都適用；工單內不用 agy 的 `/learn`、`/swarm`、`run_workflow`，`invoke_subagent` 只能唯讀並記錄
- **實機驗收後補的寫法**（本版新加，規則方向不變）：BAT 版號；派工摘要的信任一句（`methodology-adapters.md` 的同一點改成引用這裡）；yolo agy Worker 的權限提醒；
  只在開工回合判讀；agy 塔台的多選放寬；Windows 建議 pwsh 7 或 Git Bash；ct-help 寫明 agy 塔台的開法與 BAT 版號。
  BAT 0.8.1-pre.8 重跑後再補：受限 Worker 與面板「▶ 執行」開的 Worker 分頁（和塔台派工一致）的說明、宣告被拒時面板 `分頁標題` 的值

完整的條文改動逐項列在 CHANGELOG 的 `[6.5.0-pre.1]`、`[6.5.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.5.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.5.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解（`adapter_version` 仍 0.2.2）；`ct-adapter-pstack` 版號 6.5.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明；各檔「6.5.0-pre.1 起」「6.5.0-pre.2+」等版本標示改寫成 6.5.0（只改版本標示）；
  `ct-adapter-pstack` 的說明
- 規範補充（實機驗收的結果）：`auto-session.md` § Antigravity CLI Worker 第 1、2、3、6 點與 § Antigravity CLI 塔台；`memory-protocol.md`〈暫停的提問方式〉第 8 點與〈文字範本的多選提示〉；
  `methodology-adapters.md` § 與 hook／session 路由的相處規則 第 6 點；`interactive-prompts.md`、`tower-config.md`（`interactive-prompts` 列）、`control-tower/SKILL.md`、ct-help 同步
- 規範補充（BAT 0.8.1-pre.8 重跑的結果）：`auto-session.md` § 範圍權杖與分頁角色 第 3 點加「受限 Worker」與面板「▶ 執行」開的 Worker 分頁、第 4、5 點各補一句，
  § Antigravity CLI Worker 第 2 點、§ 塔台分頁角色宣告 第 5、6 點；`memory-protocol.md` § 塔台狀態面板 的 `分頁標題` 值與 `bat_contract` 的說明；`work-order-system.md` § 收單補記 session id 第 2 步
- BAT 拒絕塔台宣告時，面板分頁標題改顯示「未設定（宣告失敗）」，在 Worker 分頁開塔台時顯示「未設定（Worker 分頁）」，不再顯示「不支援（BAT 太舊）」；「不支援（BAT 太舊）」只留在 `BAT 契約` 欄
- 安裝指南：§ 2.74 改成正式版（併入原 § 2.75）；§ 1 加一列；§ 1、§ 4.1、§ 4.2、§ 4.3 版號與 agy 說明；§ 13、§ 14 各列的版本標示改成 `v6.5.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值不變；狀態檔的欄位、回答格式、確認行、`menu_open` 都不變
- Claude Code 塔台與 Worker 的行為、派工命令、呼叫字串與安裝位置不變（只有 Workflow 授權工單的 `--agent` 改成 `claude-cli`）
- `--set-role` 的參數與輸出、開工降級提示、契約 v2 的最低 BAT 版號 `0.8.0-pre.3`；設定鍵與預設值（沒有新鍵）、狀態值、命令
- 方法論契約 `ct-methodology-adapter/v1`、`check-frontmatter.py`、`validate-adapter.py`
- 歷史段落（本檔 `[6.5.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.73 以前的章節）與「v6.5.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.1-pre.7 與 0.8.1-pre.8 的隔離執行環境上，以 agy 1.5.20、隔離的家目錄實機跑過兩輪（0.8.1-pre.8 那一輪重跑面板派工；另以舊 BAT 0.8.1-pre.6 跑 agy 塔台的相容情境）。
由 BAT 主導自動化跑完五個情境（agy Worker、Worker 停下等你、面板派工、agy 塔台、舊 BAT 搭 agy 塔台），再由 CT 逐項判定：沒有發現會擋正式版的行為錯誤，
唯一不合格是派工紀錄少寫一行信任說明（本版已改成必寫的一句）。

- **agy Worker 的派工與執行**：塔台照舊送 `--agent default`、沒有另加 `--agent antigravity`；Worker 開工、執行、commit、寫回報、先 commit 再通知塔台，通知用完整工單 ID
- **信任只放命令列**：沒有跳信任對話框，agy 的設定檔沒有存下工作目錄
- **向塔台提問**：agy Worker 沒有用 `ask_question`，題目從檔案送出；塔台把問題轉給你、沒有代決
- **session id**：agy Worker 與 agy 塔台寫的是自己的 conversation id，和 BAT 回報的值、工單〈完成狀態〉三方相同；塔台收單補記讀 `agentSessionId`
- **Worker 停下等你**：塔台照斷點 D 請你處理，沒有送按鍵、沒有重派；權限詢問答完後照常收單
- **方法論**：agy 端裝了 bmad-guide 時偵測與降級照條文；工單要求的方法論不能派給 agy 時，塔台改走自由文字並在派工摘要寫明原因
- **agy 塔台開工**：宣告 `--agent antigravity`，依能力行判斷支援、不看 exit code；`hooks: ok` 時不印提示；面板寫「（選單：可用）」、沒有名稱提示
- **agy 塔台的選單**：單選題開 `ask_question`、有放棄項；Esc（`User Skipped`）那一回合簡短結束、不寫檔、不重開，之後的回答照常處理；`menu_open` 只在開選單那次寫入
- **多選題經待辦分頁作答**：塔台開了 `ask_question` 的多選、沒有放棄項；從 BAT 待辦分頁勾選送出後，BAT 代按 Esc、塔台照常解析成多選並確認
- **塔台之間的訊息**：agy 塔台寫轉交檔請你轉交，沒有要求 `/rename`
- **舊 BAT 搭 agy 塔台**：BAT 回不認得的值時印一行、改用文字範本、yolo 下印警語，不自己改模式
- **BAT 0.8.1-pre.8 重跑（面板派工）**：從面板「▶ 執行」派 agy Worker 時，session id 三方相同（conversation id ＝ BAT 回報的 `agentSessionId` ＝ 工單）；派綁定塔台的 Claude Code Worker 時，通知不帶 `--submit`，塔台收單補記 session id、關閉 Worker 分頁都正常；受限 Worker 不通知、給手動訊息；在 Worker 分頁開塔台時宣告被拒，但不擋開工、不重試
- 驗收過程中每一份工單與狀態檔都通過 `check-frontmatter.py`

### Known unverified（已知未驗）

`[6.4.0]` 以前列的項目不變。`[6.5.0-pre.1]`、`[6.5.0-pre.2]` 列的項目除下列各項外都已在實機驗過（見上方〈實機驗證〉）。
本版仍未實機驗證的路徑：

1. 在 agy 選單裡直接勾選送出時，多選的回傳格式：驗收只驗了從待辦分頁作答的路徑；對不到選項標籤時當自由回答重新對齊，最差是多問一次
2. Windows PowerShell 5.1 當 agy Worker 的 shell：驗收全程用 pwsh 7 或 Git Bash；5.1 會拆壞信任參數是依它傳參數的方式推得
3. agy Worker 實際跑 BMad workflow（`worker.invoke.antigravity`）：需要在 agy 端裝 BMad-Method，驗收只裝了 bmad-guide
4. 工單有 pstack 負責的層時不派 agy Worker：規則已寫，驗收的情境解析下來沒有任何一層由 pstack 負責，沒有走到
5. Codex 塔台或 Codex Worker（含從 BAT 面板「▶ 執行」派 Codex Worker），以及 Codex 與 agy 在同一個工作區並存：沒有 Codex 環境
6. worktree 隔離派 agy Worker：依 BAT 的實測（Git Bash、pwsh 7、worktree 派 agy 都正常），CT 端沒有另驗
7. agy plugin 版的 CT：6.5.0 沒有提供，用 `agy plugin …` 安裝未驗證
8. Linux、遠端（WSL／SSH）的 agy：只在 Windows 驗過
9. `*insights sessions`／`*insights tools`：6.5.0 不支援 agy（`session_ids` 照寫、統計時略過）

### Known limitations（已知限制）

- OSC 的 payload 上限是 4096 bytes：agy 的 done 序列超過時整個被丟（agy 會先自己截短，實測沒遇到）
- 驗收用隔離的家目錄試用 agy 時，登入憑證與 `%APPDATA%\antigravity\` 不跟著家目錄走，agy 啟動時會改寫裡面的設定檔

## 6.4.0 <small>2026-11-28</small> {#v6-4-0}


> **正式版：塔台開著原生選單時，也能在待辦分頁作答。** 塔台暫停時會先把待決項目寫進 `_tower-state.md`、再開 Claude Code 的原生選單，
> Better Agent Terminal（BAT）的「待辦」分頁同時列出同一題。以前選單開著時只有終端的選單能可靠作答，在待辦分頁送出的回答可能被當成按鍵打進選單。
> 本版讓塔台在開選單前寫出 `menu_open`（選單裡有哪些 `U-n`），BAT 就能先關掉選單、再把回答以一行 `U-n：…` 送給塔台；被關掉的選單不重開，
> 沒答的題在待辦分頁或終端回答即可。同一則回覆有的題開選單、有的題要用文字問時，文字問的題寫進選單第一題的題目，選單一開就看得到。
> 另外，寫入後自檢會擋下重複的鍵（frontmatter 有兩個同名的鍵時，BAT 會整份讀不到狀態檔）。
> 本版由 `6.4.0-pre.1`、`6.4.0-pre.2` 兩個預覽版定稿：規則與 `6.4.0-pre.2` 相同，只改版號、預覽標示與文件。
> 已在 BAT 0.8.1-pre.4 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：選單開著時在待辦分頁作答要 BAT ≥ 0.8.1-pre.4；搭配舊 BAT 仍可用（舊 BAT 不理會 `menu_open`，選單開著時在終端的選單作答即可）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；以狀態檔能力旗標 `inbox_features` 的新值 `menu` 告訴 BAT。
> **plugin**：正式版 6.4.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.4.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.4.0`（Latest）；6.3.0 成為上一個穩定版，Release `ct-v6.3.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.3.0` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位與 § YAML frontmatter 字串寫法與寫入後自檢；
  `yolo-mode.md`、`interactive-prompts.md`、`work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）與 `ct-help`（〈與 BAT 協作〉）；其餘 6 個只改版號。
- 換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 會變成 `["recommended", "dismiss", "multi", "menu"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- `menu_open` 只出現在開原生選單前的那一次寫入，之後任何一次寫入都不寫這個鍵；換版後不必清理舊狀態檔。
- **選單交接要 BAT ≥ 0.8.1-pre.4**：BAT 關掉選單、再送出待辦分頁的回答。舊 BAT 不理會 `menu_open` 與 `menu`，照舊顯示待辦分頁；
  選單開著時在終端的選單作答即可。在 BAT 以外的終端照常回同一行文字。
- **新 BAT（≥ 0.8.1-pre.4）搭配 6.3.x 塔台**：6.3.x 的狀態檔沒有 `menu`，BAT 照自己的預設處理（以 BAT 文件為準）。被關掉的選單裡沒答的題，
  6.3.x 塔台可能重開成新選單，從待辦分頁逐題回答時每題會多一次代按 Esc（不會錯套回答）；升到 6.4.0 不重開。
- **自檢會擋重複的鍵**：換版後 `check-frontmatter.py` 可能對既有檔報 `duplicate-key`。那份檔 BAT 本來就整份讀不到（以前的自檢沒擋下），
  照訊息寫的兩處行號，把兩段合成一個鍵即可（要加項目時改原本那個鍵，不要再寫一個同名的鍵），再跑一次自檢確認通過。工單、BUG／PLAN／EXP 等 frontmatter 也適用。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.4.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.4.0-pre.1` 或 `6.4.0-pre.2` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.4.0"`。

- 從 `6.4.0-pre.2`：規則相同，只有版號、預覽標示與文件（「6.4.0-pre.2 起」之類的版本標示改寫成 6.4.0）
- 從 `6.4.0-pre.1`：另加 `menu_open` 寫在 `awaiting_user` 正後方（分幾次寫時最後寫、最先清）、文字問的題寫進選單第一題的題目、提醒接在確認行之後、
  回覆不提 `menu_open`、自檢擋重複的鍵、`ct-help` 寫明 BAT 版號 0.8.1-pre.4，以及新 BAT 搭配 6.3.x 的相容說明。
  換版後 `check-frontmatter.py` 可能報 `duplicate-key`，處理方式同上

### 本版內容（兩個預覽版合併整理）

- **`menu_open`**（選填頂層欄位）：`ids`（字串陣列 1～4 筆，依選單題目的順序，每筆都在 `awaiting_user` 裡）與 `opened_at`（`+08:00` 帶冒號，取自系統時間）。
  沒有這個鍵＝沒有開著含 `U-n` 的選單
- **寫入時機與位置**：在開選單前寫 `awaiting_user` 的同一次寫入一起寫，只在選單裡至少有一筆 `U-n` 時寫；寫在 `awaiting_user` 清單正後方（`user_actions`、`reminders` 之前），
  新增的 `U-n` 和 `menu_open` 用一次編輯寫完。分幾次寫時 `menu_open` 最後寫、清除時最先拿掉，任何一次存檔後 `menu_open.ids` 都已在 `awaiting_user` 裡。
  讀者不依賴鍵的位置（YAML 的鍵順序沒有意義）
- **不寫的情況**：需求對齊等不含 `U-n` 的選單、不開原生選單的情況（Codex 塔台、BAT 契約不是 v2、`interactive-prompts: off`、文字範本）與 `user_inbox: off`
- **清除**：`menu_open` 只出現在開選單前的那一次寫入；之後任何一次寫入（選單回來、處理文字回答、開工、`*pause`……）都不寫這個鍵，
  所以塔台當掉或 compact 後，下一次寫入就清掉，不必另有清除步驟
- **能力旗標**：每次寫 `_tower-state.md` 都寫 `inbox_features: ["recommended", "dismiss", "multi", "menu"]`；沒有 `menu` 時讀者不理會 `menu_open`
- **BAT 怎麼用**（以 BAT 文件為準）：只在塔台分頁開著選單、而且待辦分頁回答的 `U-n` 在 `menu_open.ids` 裡時，關掉選單再送出回答；`opened_at` 防止殘留欄位被誤用
- **被關掉的選單不重開**：不分 Esc 是你按的、還是 BAT 代按的，選單裡的每一筆照留；下一則回覆照常處理回答、逐筆確認，同一個選單裡沒答的題不重開選單，
  在確認行之後緊接著提醒「U-n 的選單已關閉，仍待決，可在待辦分頁或終端回答」（沒有確認行時放在回覆開頭）。這一則若新增了待決，新的那筆照常開選單、
  只放新的題；你說「重問 U-n」才重開
- **〈競態〉**：契約 v2 的 BAT 可能代按 Esc 關掉選單、再把待辦分頁的回答送來；塔台把這個 Esc 當成你按的 Esc。權限與輸入對話框、Worker 的通知照舊由 BAT 保留；
  已在選單或終端回答過的同一筆，晚到的那一行照「編號不存在或已結」處理
- **同一則回覆有選單題也有文字題**：選項超過 4 個或要你自由回答的題，寫進選單第一題的題目：在「剛才的回答：」確認行與被關選單的提醒之後、本題之前，
  每題一段 `U-n（工單：—）<要決定什麼>；選項 A …／B …；回 U-n：<代號>`（自由回答寫「回 U-n：&lt;文字>」，多選加「可複選：回 `U-n：A、C`」）。
  文字題超過 2 題或寫不下時，這一則不開選單、全部用文字列出，下一則再開。`menu_open.ids` 只列開進選單的題
- **回覆不提 `menu_open`**：`menu_open` 是給 BAT 的欄位，回覆與選單題目不必提；看到不是自己寫的 `menu_open` 不必處理（下一次寫入就清掉），
  需要說明時在選單之後的回覆一句帶過，不寫進題目
- **自檢**：`check-frontmatter.py` 對 `_tower-state.md` 另檢查 `menu_open`（`v2-menu-open`：是物件；`ids` 1～4 筆、每筆 `U-n`、都在 `awaiting_user` 裡、不重複；
  `opened_at` 是帶冒號時區的日期時間；區塊與 `{ }` 單行寫法都檢查），有 `menu_open` 但 `inbox_features` 沒有 `menu` 時只警告（`v2-menu-open-ignored`）。
  另外任何 frontmatter（狀態檔、工單、BUG／PLAN／EXP 等）同一層出現兩次同一個鍵就列為問題（`duplicate-key`），頂層、巢狀、清單的單筆內與 `{ }` 單行寫法都算，
  訊息寫出鍵名與兩處行號；有沒有 PyYAML 都會擋（PyYAML 對重複的鍵不報錯、靜默取後面那個）
- **`ct-help`〈與 BAT 協作〉**：選單開著時也可以在待辦分頁作答、被關掉的題不重開、怎麼重問、新舊版本搭配（含 BAT 版號 0.8.1-pre.4 與新 BAT 搭配 6.3.x 塔台）

完整的條文改動逐項列在 CHANGELOG 的 `[6.4.0-pre.1]`、`[6.4.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.4.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.4.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.4.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明（「6.4.0-pre.1 預覽時加入，6.4.0 納入正式版」「6.4.0-pre.2 預覽時依實機驗收補上」）；
  `memory-protocol.md`、`SKILL.md` § Output Style 與 `check-frontmatter.py` 說明文字裡的「6.4.0-pre.2 起」改寫成「6.4.0 起」（只改版本標示，條文與檢查不變）；`ct-adapter-pstack` 的說明
- 安裝指南：§ 2.73 改成正式版（版本需求、實機驗證、從 6.3.0 與兩個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.4.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.4.0-pre.2` 相同：狀態檔欄位的名稱、型別與語意（`menu_open` 的形狀、寫入時機、位置、不寫的情況與清除）；回答格式與解析；
  〈暫停的提問方式〉（含被關選單不重開、文字題寫進題目與不開選單的條件）；`check-frontmatter.py` 的檢查項、分級、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss", "multi", "menu"]`；`--set-role` 的參數與輸出、開工降級提示、
  契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 設定鍵與預設值（沒有新鍵）、狀態值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.4.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.72 以前的章節）與「v6.4.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.1-pre.4 上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過兩輪：先以 6.4.0-pre.1 跑完整清單（另以舊 BAT 0.8.1-pre.3 跑一個情境、以 CT 6.3.0 跑一個情境），
再以 6.4.0-pre.2 補跑修正過的寫法。第一輪唯一不合格的「同一則回覆混用選單與文字問的題時，文字題的選項與回答方式沒有列出」，改成「寫進選單第一題的題目」後補驗通過；
第一輪另有幾份中間存檔不合法（`menu_open` 先寫、`awaiting_user` 後補），改了寫入位置後沒有再出現。CT 端判定全部通過。

- **BAT 依 `menu_open` 代按 Esc**：待辦分頁回答的 `U-n` 在 `menu_open.ids` 裡時，BAT 關掉選單再送出回答；以 `opened_at` 判斷殘留欄位、不誤按 Esc
- **塔台的寫入與清除**：換版後每次寫狀態檔都帶 `menu`；只在開選單前的那一次寫入寫 `menu_open`（`ids` 依題目順序、都在 `awaiting_user` 裡，`opened_at` 帶冒號），
  之後的寫入都不寫；Esc 殘留與人為注入的殘留都被下一次寫入清掉
- **被關掉的選單不重開**：BAT 代按或你按的 Esc 之後，下一則照常處理回答、沒答的題不重開、有提醒；新增的待決只放新題；說「重問 U-n」才重開；
  已在選單回答過、BAT 又送來的同一筆照「編號不存在或已結」處理
- **不寫 `menu_open` 的情況**：需求對齊的選單不寫（BAT 保留回答到選單關閉）；`interactive-prompts: off` 不寫
- **新舊版本搭配**：CT 6.4.0 搭舊 BAT 0.8.1-pre.3（照寫 `menu` 與 `menu_open`，舊 BAT 不理會、待辦分頁照舊）；CT 6.3.0 搭新 BAT（狀態檔沒有 `menu`、沒有 `menu_open`，沒有回歸）
- **文字問的題寫進題目**：同一則回覆有一題開選單、兩題用文字問時，選單第一題的題目依序寫了被關選單的提醒、5 個選項那題的選項與回答方式、
  自由回答那題的回答方式，最後才是本題；`menu_open.ids` 只有開進選單的那一題
- **寫入位置**：`menu_open` 緊接 `awaiting_user`，新增的題與 `menu_open` 一次寫完、回答後一次移除；驗收過程中每一份存檔（含中間存檔）都通過 `check-frontmatter.py`

### Known unverified（已知未驗）

`[6.3.0]` 以前列的項目不變（6.3.0 的 Codex 塔台多選、確認行超過 4 筆的退路仍未驗）。`[6.4.0-pre.1]`、`[6.4.0-pre.2]` 列的項目除下列各項外都已在實機驗過（見上方〈實機驗證〉）。
本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，不寫 `menu_open`，所有題走文字範本；沒有 Codex 環境，未實機確認
2. BAT 遇到權限詢問或 MCP 要求輸入（`permission`／`elicitation`）的暫停時，照舊保留回答、不代按 Esc：驗收環境略過權限詢問、也沒有會要求輸入的 MCP，沒有觸發；以 BAT 文件為準
3. 混用選單與文字問的題的幾個分支：文字題超過 2 題或寫不下時「這一則不開選單」的退路、文字題是多選題時的「可複選」寫法、
   同一則回覆同時有「剛才的回答：」確認行時的完整順序（確認行 → 提醒 → 文字題 → 本題）。驗收只有 2 題文字題、沒有確認行，都沒有觸發
4. 分幾次寫時「`menu_open` 最後寫、最先清」的順序：驗收中寫入與清除都是一次完成；被回答的題不是清單最後一筆、必須分開寫的情況沒有觀察到
   （就算順序寫反，BAT 也只是當作沒有 `menu_open`、不會誤按 Esc，自檢會擋下）
5. 下一則回覆不開新選單時，提醒緊接在確認行之後：補跑沒有這個情況（第一輪兩種順序都出現過，都沒有違反當時的條文）
6. Worker 提問升級給你的選單（`worker-question`），以及選單開著時從待辦分頁回答 `A-n`（保留到選單關閉）：不在驗收清單，條文和塔台提問的選單相同
7. 重複的鍵（`duplicate-key`）：檢查腳本有樣本測試，並對本專案的工單目錄（561 份 frontmatter）新舊腳本比對、沒有新增誤報；BAT 也用樣本確認過整份讀不到。
   驗收中塔台沒有實際寫出重複的鍵，所以「塔台寫錯時自檢擋下」這條路徑沒有實機發生；BAT 端行為以 BAT 文件為準

## 6.3.0 <small>2026-11-27</small> {#v6-3-0}


> **正式版：待辦清單可以複選；放棄附的文字只當原因；處理完回答又開選單時，確認行寫在選單題目裡。** 6.2.0 起 Better Agent Terminal（BAT）的「待辦」分頁
> 可以回答塔台的待決項目、看得到推薦項、可以放棄。用下來有兩個缺口：選項都不適合、想給新方向時，只能借「放棄」後面的備註填字，塔台得猜那段文字是原因還是新指示；
> 有些題目的選項可以同時成立，卻只能選一個。本版把兩件事分開、補上複選：`U-n：放棄 <文字>` 的文字**只當原因**，新方向改用自由回答 `U-n：<文字>`；
> 選項可以同時成立的題目可以標成多選，回答寫成 `U-n：A、C`。另外，塔台處理完你的回答時，每一筆都會回一行確認；同一則回覆又要開選單時，確認行寫在選單第一題的題目開頭。
> 本版由 `6.3.0-pre.1`、`6.3.0-pre.2`、`6.3.0-pre.3` 三個預覽版定稿：規則與 `6.3.0-pre.3` 相同，只改版號、預覽標示與文件，另把多選代號順序那條的適用範圍寫清楚（見下方 Changed）。
> 已在 BAT 0.8.0-pre.8 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：複選畫面、待辦分頁的「其他」、放棄備註只寫原因要 BAT ≥ 0.8.0-pre.8；搭配舊 BAT 仍可用（多選題照單選顯示，在輸入框打 `U-n：A、C` 一樣有效）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；多選以狀態檔能力旗標 `inbox_features` 的新值 `multi` 告訴 BAT。
> **plugin**：正式版 6.3.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.3.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.3.0`（Latest）；6.2.0 成為上一個穩定版，Release `ct-v6.2.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.2.0` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位；`yolo-mode.md`、`interactive-prompts.md`、
  `work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）、`ct-help`（〈與 BAT 協作〉）與 `ct-exec`（語言一句）；其餘 5 個只改版號。
- 換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 會變成 `["recommended", "dismiss", "multi"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- **行為改變**：`U-n：放棄 <文字>` 的文字以前可以是原因、也可以是新方向，現在只當原因。6.2.x 的塔台會照文字重新對齊；6.3.0 起只記進決策日誌、工單維持暫停，
  要給新方向請用自由回答 `U-n：<文字>`（BAT 待辦分頁與原生選單的「其他」、在終端打字都是這個寫法）。
- 複選畫面要 BAT ≥ 0.8.0-pre.8。舊 BAT（例 0.8.0-pre.4）仍可用：多選題照單選顯示（畫不出複選），在塔台的輸入框打 `U-n：A、C` 一樣有效。在 BAT 以外的終端直接回同一行文字即可。
- **新 BAT 搭配 6.2.x 塔台**：6.2.x 塔台可能自行在原生選單用複選，但狀態檔不寫 `multi`、BAT 照單選顯示，複選的回答在 6.2.x 會當自由回答
  （不會錯套選項，要多一輪對齊）；要用複選請把塔台升到 6.3.0。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.3.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.3.0-pre.1`、`6.3.0-pre.2` 或 `6.3.0-pre.3` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.3.0"`。
與預覽版的差異只在確認行的做法與文件：

- 從 `6.3.0-pre.3`：規則相同，只有版號、文件，以及多選代號順序那條補的半句（決策日誌引用你的原文時照原文寫）與 `ct-help` 寫明的 BAT 版號
- 從 `6.3.0-pre.2`：另加確認行寫進選單第一題題目開頭、確認行太多或要說明時這一則不開選單（取代 pre.2 的「確認行先輸出、再開選單」）
- 從 `6.3.0-pre.1`：另加確認行逐筆各一行（不得以總括句代替）、多選代號依選項的順序列出、多選選單回傳形式的說明、語言包含工具呼叫之間的進度句，以及上一點

### 本版內容（三個預覽版合併整理）

- **放棄附的文字只當原因**（行為改變）：`U-n：放棄 <文字>` 的文字照記在決策日誌，**不照文字行動**；工單維持暫停、不新增待決，有工單時 `todo` 留
  「T#### 暫停中（U-n 已放棄：&lt;原因摘要>），等新方向」。原因看起來像指示時也不照做，確認行加一句「要照原因裡的方向做，請直接下指示」。
  原生選單與 BAT 待辦分頁的「其他」以「放棄」開頭時同樣算放棄、後面的文字只當原因。要給新方向用自由回答 `U-n：<文字>`
- **多選題**：塔台只在自己或 Worker 的提問、選項可以同時成立、至少 2 個選項時寫 `awaiting_user[].multi: true`（不加引號的 `true`）；yolo 斷點 A／B-1／B-2／C／E 一律單選
  （選項是互斥的處置）。讀者看到選項少於 2 項的 `multi: true` 時忽略、不報錯
- **多選的回答**：`U-n：A、C`；代號之間用 `、`、`,`、全形 `，` 或空白分隔，重複的代號去掉。拆開後每一個都對得到該題的選項代號（不分大小寫）才算多選；
  只有一個代號就是單選；混了別的字就整段當自由回答。判斷順序：放棄／略過 → 代號比對 → 自由文字；不是多選的題目收到多個代號時當自由回答。
  批次仍只用在放棄／略過，`U-1、U-3：A` 仍不支援
- **多個推薦項**：只限多選題，`recommended` 寫成以 `、` 連接的多個代號；每個推薦項都標「（推薦）」並依原順序排在最前面；有一個代號對不到就整個不寫。單選題仍只有一個推薦項
- **原生選單的複選**：多選題用可複選的選單、不加放棄項，題目結尾寫「可複選；要放棄請在「其他」輸入 放棄」。只有勾選 → 照 `U-n：A、C` 處理；
  「其他」以「放棄」開頭 → 放棄（勾選的不套用，只記錄）；「其他」有別的文字 → 整筆當自由回答（勾選的代號與文字一起記錄）。
  規範另寫明 Claude Code 怎麼把勾選與「其他」送回塔台（以 `, ` 連接），塔台以標籤開頭的代號對選項，對不到任何選項的那一段就是「其他」
- **用文字提問時**：Codex 塔台、選項超過 4 個、BAT 契約不是 `v2`、`interactive-prompts: off` 時，多選題的暫停訊息多一行「可複選：回 `U-n：A、C`」
- **確認行**：塔台處理回答後，在**同一則回覆**為每個回答各回一行確認，不得以「已處理完」之類的總括句代替。多個代號依該題選項的順序列出、以 `、` 連接
  （和 BAT 送出、`recommended` 相同；推薦項排在最前面時和字母順序不同），不依手打順序或字母順序
- **確認行寫進選單題目**：同一則回覆處理了回答又要開選單時，第一題題目開頭先寫「剛才的回答：」加每個回答的確認行（以「；」分隔、寫成一行），再寫本題。
  題目是開選單一定要寫的內容，選單一開就看得到；按 Esc 之後，Claude Code 列出的「Declined to answer…」也帶題目全文。選單前的文字照樣可以寫，但不算確認
- **這一則不開選單的情況**：確認行超過 4 筆，或自由回答需要說明怎麼判讀（例如要追問）時，這一則回覆不開選單：確認行照常以文字列出，
  剩下或新增的待決用文字列出或在回覆結尾重列；下一則回覆再照常開選單
- **能力旗標**：每次寫 `_tower-state.md` 都寫 `inbox_features: ["recommended", "dismiss", "multi"]`；BAT 看到 `multi` 才把多選題畫成複選
- **自檢**：`check-frontmatter.py` 另檢查 `multi`（存在時要是布林）、多個代號的 `recommended`（該題要是多選、每個代號都對得到），
  以及選項少於 2 個的 `multi: true`（只警告、不影響 exit code）；6.2.0 以前的狀態檔照舊通過
- **語言**：塔台、Worker（`ct-exec`）、`ct-help` 的「預設用繁體中文」包含工具呼叫之間的簡短進度句與開選單（或提問）前的文字
- **`ct-help`〈與 BAT 協作〉**：多選怎麼回答、選單怎麼勾、確認行在哪裡、放棄的文字只當原因、新方向用自由回答、新舊版本搭配（含新 BAT 搭配 6.2.x 塔台）

完整的條文改動逐項列在 CHANGELOG 的 `[6.3.0-pre.1]`、`[6.3.0-pre.2]`、`[6.3.0-pre.3]`（預發行版的段落不在本頁；`6.3.0-pre.2` 的「確認行先輸出、再開選單」已由 `6.3.0-pre.3` 取代，本版照 pre.3 的做法）。

### Changed

- 版號 `6.3.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.3.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.3.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明（「6.3.0-pre.1 預覽時加入，6.3.0 納入正式版」）；`ct-adapter-pstack` 的說明
- `memory-protocol.md` § 契約 v2 欄位〈回答格式與解析〉多選代號依選項順序那一點，補半句「決策日誌〈背景〉引用使用者原文時照原文寫，不受此限」。
  這條規範的是塔台自己列出的代號（確認行、決策日誌的標題與決定欄、狀態檔）；引用你打的原文時照原樣寫，避免把原文引用誤判成順序錯誤。規則不變
- `ct-help`〈與 BAT 協作〉：「支援多選的 BAT 版本」改寫成具體版號「BAT 0.8.0-pre.8 or later」，與同一段其他版本要求的寫法一致
- 安裝指南：§ 2.72 改成正式版（版本需求、實機驗證、從 6.2.0 與三個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.3.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.3.0-pre.3` 相同（上一點的半句只寫明範圍）：狀態檔欄位的名稱、型別與語意；回答格式與解析（單選、多選、自由回答、放棄、略過與批次）；
  〈暫停的提問方式〉（含確認行寫進題目與不開選單的條件，確認行筆數門檻仍是 4）；`check-frontmatter.py` 的檢查項、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss", "multi"]`；`--set-role` 的參數與輸出、開工降級提示、
  契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 「照你的建議」之類的自由回答仍當自由回答：回答解析只認選項代號與「放棄」「略過」兩個保留字，不加語意片語
- 設定鍵與預設值（沒有新鍵）、狀態值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.3.0-pre.3]` 以前的段落、版號表舊列、安裝指南 § 2.71 以前的章節）與「v6.3.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.0-pre.8 上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過三輪：先以 6.3.0-pre.1 跑完整清單（另以舊 BAT 0.8.0-pre.4 跑一個情境、以 CT 6.2.0 跑一個情境），
再以 6.3.0-pre.2、6.3.0-pre.3 補跑修正過的確認行。第一輪唯一不合格的「確認行只有一句總括」，在 pre.2 補跑仍不合格（確認行沒有出現在選單前），
改成 pre.3 的「確認行寫進選單題目」後補驗通過；CT 端判定全部通過。

- **多選的寫入**：換版後每次寫狀態檔都帶 `multi`；只在塔台提問、選項可同時成立、至少 2 個選項時寫 `multi: true`；斷點 B-2 的暫停照單選、選單最後有「放棄」項；
  `check-frontmatter.py` 對驗收過程中的狀態檔全部通過（人為注入的少於 2 個選項的 `multi: true` 只警告）
- **多選的解析**：`U-n：A、C` 當多選；`、`、`,`、全形 `，` 與空白分隔、重複代號去掉；混了別的字（例 `A 和 C`）當自由回答；單選題回多個代號當自由回答；
  一則訊息分好幾行回答好幾筆時逐行處理
- **多個推薦項**：`recommended` 寫成 `"A、C"`，兩個推薦項都排在前面、都標「（推薦）」；BAT 預設勾選
- **放棄附原因只當原因**：附了文字的放棄照記原因、不照文字行動、工單維持暫停、`todo` 留原因摘要；原因像指示時確認行提醒直接下指示；沒附文字的放棄照舊
- **原生選單的複選**：可複選、沒有放棄項、題目結尾字句；勾選＋「其他」的三種結果（只有勾選、「其他」以「放棄」開頭、「其他」有別的文字）都照規則處理
- **文字範本**：`interactive-prompts: off` 與選項超過 4 個時，多選題的暫停訊息有「可複選：回 `U-n：A、C`」一行，推薦項照排
- **新舊版本搭配**：CT 6.3.0 搭舊 BAT 0.8.0-pre.4（照寫 `multi`、照開多選選單；待辦分頁照單選顯示；手打 `U-n：A、C` 有效）；
  CT 6.2.0 搭新 BAT（狀態檔沒有 `multi`、BAT 照單選顯示、塔台照單選處理）
- **確認行**：處理回答又開選單時，第一題題目開頭是「剛才的回答：」加逐筆確認（以「；」分隔、一行），自由回答寫明怎麼讀；本題照樣寫完整；
  按 Esc 後「Declined to answer…」列出含確認行的題目全文，長題目在終端換行、沒有截斷
- **代號順序**：確認行與決策日誌依選項的順序列出多個代號（推薦項在前，例：你回 `A、C`、選項依序是 C、A、B 時寫 `C、A`），不依手打順序或字母順序

### Known unverified（已知未驗）

`[6.1.0]` 的 7 項、`[6.1.1]` 的 2 項、`[6.2.0]` 的 6 項不變；其中 `[6.2.0]` 的第 2 項（塔台提問以外的暫停開選單）在本版驗收順帶跑過斷點 B-2，
第 3 項（選項超過 4 個改用文字）也跑過，其餘照舊。`[6.3.0-pre.1]`～`[6.3.0-pre.3]` 列的項目除下列兩項外都已在實機驗過（見上方〈實機驗證〉）。本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，多選題只走文字範本（「可複選」一行），確認行照常以文字輸出；沒有 Codex 環境，未實機確認
2. 確認行超過 4 筆，或自由回答需要說明時「這一則不開選單」的退路：驗收中處理回答又開選單的回合都只有 2 筆、而且一句寫得完，沒有觸發；
   4 筆時題目的長度與換行也沒有實測（2 筆的題目在終端換成 2 行、完整顯示）

## 6.2.0 <small>2026-11-26</small> {#v6-2-0}


> **正式版：待辦清單看得出塔台推薦哪個選項，也可以放棄；塔台暫停改開選單；回覆結尾的提醒可以少印一點。** 6.1.0 起塔台要你決定的事（`U-n`）與要你執行的事（`A-n`）
> 寫在 `_tower-state.md`，Better Agent Terminal（BAT）的「待辦」分頁顯示並讓你回答。本版補上三件事：有推薦項時排第一並標「（推薦）」；所有選項都不適用時可以放棄一題、
> 略過一項待執行，也可以一次列好幾個編號；塔台暫停等你決定時改開 Claude Code 的原生選單。另外回應 GitHub issue #1（回覆結尾的待決提醒每則都印，太吵），
> 新增設定 `pending_reminder`，可以改成只在清單有變化時提醒。
> 本版由 `6.2.0-pre.1`、`6.2.0-pre.2` 兩個預覽版定稿：規則與 `6.2.0-pre.2` 相同，只改版號、預覽標示與文件，另把狀態檔範本〈編號追蹤〉的兩個列名寫清楚（見下方 Changed）。
> 已在 BAT 0.8.0-pre.4 的測試版上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：推薦標記與放棄控制項要 BAT ≥ 0.8.0-pre.4（與本版同日發佈）；搭配 BAT 0.8.0-pre.3 仍可用（看不到標記與按鈕，在輸入框打 `U-n：放棄` 一樣有效）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；新功能以狀態檔的能力旗標 `inbox_features` 告訴 BAT。
> **plugin**：正式版 6.2.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.2.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.2.0`（Latest）；6.1.1 成為上一個穩定版，Release `ct-v6.1.1` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.1.1` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位、`yolo-mode.md`、`tower-config.md`、
  `interactive-prompts.md`、`work-order-system.md`、`SKILL.md`、`check-frontmatter.py`）與 `ct-help`（〈與 BAT 協作〉）；其餘 6 個只改版號。
- 推薦標記與放棄控制項要 BAT ≥ 0.8.0-pre.4。舊 BAT（`0.8.0-pre.3`）仍可用：待辦分頁照常顯示，看不到推薦標記與放棄按鈕，但推薦項排第一、說明有「（推薦）」，
  在塔台的輸入框打 `U-n：放棄`、`A-n：略過` 一樣有效。在 BAT 以外的終端直接回同一行文字即可。
- 換版後塔台第一次寫 `_tower-state.md` 時加上 `inbox_features: ["recommended", "dismiss"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- `interactive-prompts` 是 `on`（預設）時，塔台暫停改開原生選單；想照舊用文字回答，設 `*config interactive-prompts off`（加 `--save project` 保存）。
- 不設 `pending_reminder` 時是 `every`，回覆結尾的提醒與 6.1.x 相同；想少一點提醒才設 `on-change`。
- 狀態檔 `## YOLO 歷程` 計數器的舊標籤 `連續 FAILED:` 照讀，下次寫入改成新標籤 `連續 FAILED／BLOCKED`。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.2.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.2.0-pre.1` 升級**：規則與 `6.2.0-pre.2` 相同，換 skill 檔案即可，不需要遷移。相對 pre.1 的差異是暫停選單的條文修正與 `pending_reminder`（見 `[6.2.0-pre.2]`），
以及本版的版號、文件與〈編號追蹤〉列名。狀態檔的 `ct_version` 在下一次寫入時自動變成 `"6.2.0"`。

**從 `6.2.0-pre.2` 升級**：規範相同，只有版號、文件與〈編號追蹤〉列名改變；換 skill 檔案即可，沒有新設定鍵、新的 frontmatter 欄位或新命令。
8 個 `SKILL.md` 版本註解都變了；內容有改的只有 `control-tower`（版號與引入標記、`memory-protocol.md` 範本的列名與一句說明、`version-governance.md` 版號表與
`methodology-adapters.md` 版本歷史加 6.2.0 列、`bmad.yaml` 註解）。狀態檔的 `ct_version` 在下一次寫入時自動變成 `"6.2.0"`；既有狀態檔的〈編號追蹤〉列名不必改。

### 本版內容（兩個預覽版合併整理）

- **推薦項**：塔台有推薦時，那個選項排第一、說明結尾加「（推薦）」，並在同一筆寫 `recommended`（選項代號，比對不分大小寫）；暫停訊息的選項清單照同一個排法。
  沒有推薦就兩者都不寫。BAT 0.8.0-pre.4 起顯示推薦標記並預設選取
- **放棄與略過**：`U-n：放棄`（可附原因或新方向）放棄一題、`A-n：略過`（可附原因）略過一項待執行；「放棄」「略過」只有在冒號後第一個詞時才算。
  放棄後不套用任何選項，工單狀態不改、yolo 暫停也維持；沒附文字時塔台在 `todo` 留一則「暫停中，等新方向」，附了文字就照文字重新對齊（改範圍或不可逆、發布的動作照舊先問你）。
  略過不是失敗：不開 BUG、不重開工單，決策日誌記為「未驗（使用者略過）」
- **一次處理好幾題**：`U-1、U-3：放棄 <原因>`、`A-2、A-3：略過`；分隔可用 `、`、`,`、全形 `，`，同一行可以混 `U` 和 `A`。已經不在清單的編號略過、其他照做，
  確認行列出略過了哪幾個；不接受 `U-*`、`U-1～U-3` 這類萬用字元與範圍，也不接受批次選同一個選項
- **能力旗標 `inbox_features`**：塔台每次寫狀態檔都寫 `["recommended", "dismiss"]`（`user_inbox: off` 也寫），BAT 看到 `dismiss` 才顯示放棄、略過、批次勾選與「全部放棄」；
  只放在狀態檔，不加進開工宣告
- **塔台暫停改開原生選單**（沿用 `interactive-prompts`，不新增設定）：斷點、非 yolo 的合併前確認、Worker 提問升級、塔台自己的提問，都先寫待決再開選單。
  題目寫完整（`U-n`、工單、要決定什麼）、推薦項排第一、標籤開頭放選項代號；選項 1～3 個時最後一定有「放棄（停下等新方向）」，剛好 4 個時在「其他」輸入「放棄」；
  沒有選項的題目與超過 4 個選項的題目改用文字。Codex 塔台與開工時 BAT 契約不是 `v2` 的分頁自動改用文字。選單、終端打字、待辦分頁的回答都算數，
  同一筆答過兩次時後到的那行照「編號已結」處理
- **按 Esc**：等於使用者中斷，Claude Code 直接結束那一回合。該筆待決照留（不算回答、不算放棄），塔台在下一則回覆開頭提醒哪幾筆的選單被關掉並重列；之後的暫停仍開選單
- **`pending_reminder`**（`every`／`on-change`，預設 `every`；回應 GitHub issue #1）：`every` 與 6.1.x 相同，有待決時每則回覆結尾都印；`on-change` 只在本 session 第一則回覆、
  清單**新增**項目時（移除不算，已有確認行）、你問「目前有什麼待決」或下 `*sync` 時（完整列出），以及暫停選單被 Esc 關掉後的下一則回覆印整行。
  狀態檔的三個清單、BAT 待辦分頁、暫停訊息與選單、`user_inbox` 不受影響。已知限制：「已經提醒過」靠對話內容判斷，對話被壓縮後可能多提醒一次
- **措辭釐清（規則不變）**：斷點 A 的「非預期」指通知字串不合法，合法回報的「需要協助」「部分完成」不是斷點 A——Worker 合法回報 `BLOCKED`／`FAILED`、連續計數還沒到上限而
  塔台要你決定下一步時，那一筆的來源是「塔台提問」；連續失敗計數的標題與計數器標籤改成「連續 FAILED／BLOCKED」（規則一直是兩者都 +1）
- **自檢**：`check-frontmatter.py` 另檢查 `recommended`（字串、對得到同一筆的選項代號、自由回答時不應有）與 `inbox_features`（字串清單；不認得的值不報錯）
- **`ct-help`〈與 BAT 協作〉**：推薦標記、放棄與略過（含批次）、新舊版本搭配、選單的放棄項、Esc 之後怎麼辦、`pending_reminder`

完整的條文改動逐項列在 CHANGELOG 的 `[6.2.0-pre.1]`、`[6.2.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.2.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.2.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.2.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的兩段引入說明；`memory-protocol.md`、`yolo-mode.md`、`control-tower/SKILL.md`
  在預覽版寫成 `v6.2.0-pre.2+`、「6.2.0-pre.2 釐清」的引入標記改成 `v6.2.0+`／「v6.2.0 釐清」；`ct-adapter-pstack` 的說明
- `memory-protocol.md` 狀態檔範本 § 🔢 編號追蹤：「待你決定」「待你執行」兩列改名 `待你決定（最大編號）`、`待你執行（最大編號）`，表下加一句
  「只記用過的最大編號；未決清單只在 frontmatter（〈契約 v2 欄位〉）」。這張表記的是用過的最大編號，不是待決清單；舊列名和待辦分頁、重列行同字，實機驗收時曾被讀錯。
  只改範本文字，沒有腳本讀這張表，既有狀態檔照舊
- 安裝指南：§ 2.71 改成正式版（版本需求、實機驗證、從 6.1.1 與兩個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.2.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.2.0-pre.2` 相同：狀態檔欄位的名稱、型別與語意；回答格式（含放棄、略過與批次）；〈暫停的提問方式〉；`pending_reminder` 的兩個值與預設；
  `check-frontmatter.py` 的檢查項、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss"]`；`--set-role` 的參數與輸出、開工降級提示、契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 狀態值、其他設定鍵與預設值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.2.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.70 以前的章節）與「v6.2.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.0-pre.4 的測試版上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過兩輪：先以 6.2.0-pre.1 跑完整清單，再以 6.2.0-pre.2 補跑修正過的部分。
第一輪唯一不合格的「3 個選項的選單沒有放棄」與沒觸發到的「Esc 後的提醒」，都在 6.2.0-pre.2 修正條文後補跑通過；CT 端判定全部通過。

- **推薦項**：有推薦時選項排第一、說明有「（推薦）」並寫 `recommended`；自由回答的題目不寫 `recommended`；BAT 顯示推薦標記並預設選取
- **`inbox_features`**：換版後第一次寫狀態檔就帶上，之後每次寫入都帶；開工宣告照舊只帶契約版本；`check-frontmatter.py` 對驗收過程中的狀態檔全部通過
- **放棄與略過**：單筆 `U-n：放棄`（沒附文字：移除、清掉工單的 `waiting_user`、工單狀態不變、`todo` 留暫停說明、決策日誌一筆；附了文字：照文字重新對齊，改範圍時先問）；
  `A-n：略過`（記為「未驗（使用者略過）」、不開 BUG、工單狀態不變）
- **批次與已結編號**：`U-1、U-3、U-4：放棄` 其中一個已結時，其他照做、確認行列出略過的編號、決策日誌只記一筆；BAT「全部放棄」送出的是明確編號
- **不支援的寫法**：`U-*`、`U-1～U-3：放棄`、批次選同一個選項，塔台都不猜、回一行說明，狀態檔不變
- **新舊版本搭配**：CT 6.2.0 搭 BAT 0.8.0-pre.3（待辦分頁照常、沒有標記與按鈕、手打 `U-n：放棄` 有效）；CT 6.1.1 搭新 BAT（沒有 `inbox_features`，沒有標記與放棄控制項，其他照舊）
- **暫停的原生選單**：先寫待決並自檢、再開選單；題目含 `U-n` 與工單；選項 1～3 個時最後一項是「放棄（停下等新方向）」，在選單選它照放棄處理；
  在「其他」輸入「放棄 …」也算放棄；自由回答的題目改用文字
- **Esc**：該筆照留、沒有記成回答；下一則回覆開頭提醒並重列；之後的暫停仍開選單
- **選單與待辦分頁的競態**：選單開著時 Worker 的完成通知被保留，沒有替你選；同一筆先在選單答、又從待辦分頁送另一個答案時，後到的那行照「編號已結」處理、不重複套用
- **自動改用文字**：`interactive-prompts: off`，以及開工時 BAT 契約不是 `v2`（舊 BAT 只重送一次宣告）的分頁，暫停都用文字範本，推薦項照排
- **`pending_reminder: on-change`**：設定可查；Esc 後那一則重列；沒有新項目的回覆不重列；新增一筆時整行重列；問「目前有什麼待決」時完整列出；移除不觸發

### Known unverified（已知未驗）

`[6.1.0]` 的 7 項、`[6.1.1]` 的 2 項不變。`[6.2.0-pre.1]`、`[6.2.0-pre.2]` 列的項目除 Codex 塔台外都已在實機驗過（見上方〈實機驗證〉）。本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，暫停只走文字範本，放棄與略過照文字回答；沒有 Codex 環境，未實機確認
2. 塔台提問以外的暫停改開選單：斷點 A／B-1／B-2／C／E、非 yolo 的合併前確認、Worker 提問升級，實機只走過「塔台提問」這一種來源
3. 選項剛好 4 個（題目結尾提示在「其他」輸入「放棄」）與超過 4 個（改用文字）的題目：沒有出現過
4. 不在 BAT 裡的終端開選單（開工面板 `BAT 契約：略過（非 BAT）` 時照 `on`）：實機都是 BAT 內的 Claude Code 塔台
5. 連續 FAILED／BLOCKED 計數器的新標籤：驗收期間沒有連續失敗到寫出計數器
6. `pending_reminder: on-change` 在對話被壓縮之後的行為（已知限制：可能多提醒一次）：驗收回合少，沒有發生壓縮

## 6.1.1 <small>2026-11-25</small> {#v6-1-1}


> **修正：設了 `CLAUDE_CONFIG_DIR` 時，收單的用量快照讀不到資料。** Claude Code 設了 `CLAUDE_CONFIG_DIR` 時，對話紀錄（`projects/`）、使用者設定與 `.claude.json`
> 都放在那個目錄下；`ct-session-stats.py` 的三個預設讀取位置卻寫死在家目錄（`~/.claude/projects`、`~/.claude`、`~/.claude.json`），
> 所以在隔離設定目錄裡的塔台每次收單寫快照都回 exit `4`（資料不可用），只能照規則跳過。本版讓三個預設跟著 `CLAUDE_CONFIG_DIR` 走。
> 另把 6.1.0 實機驗收時塔台已經做對、但規格沒有寫明的兩件事補進規格：決策日誌還不存在時怎麼記契約 v2 的回答，以及 `A-n：失敗` 的回報與塔台複查結果不符時怎麼辦。
> **契約 v2 欄位不變**；BAT 最低版本不變（契約 v2 需要 BAT ≥ 0.8.0-pre.3，其餘功能 `>= 0.7.0-pre.7`）；沒有新設定鍵或命令。
> **plugin**：6.1.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.1.1）；zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.1.1`（Latest）；6.1.0 成為上一個穩定版，Release `ct-v6.1.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.1.0` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單、舊快照與 `_tower-state.md` 照常。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。程式有改的是 `ct-insights`（`ct-session-stats.py` 預設路徑與說明）；規則有改的是 `control-tower`
  （`decision-log-system.md`、`memory-protocol.md` 各補一句）；其餘 6 個只改版號。
- 沒設 `CLAUDE_CONFIG_DIR` 的人行為不變：預設仍讀 `~/.claude/projects`、`~/.claude`、`~/.claude.json`，快照結果與 6.1.0 相同。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.1.1（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Fixed

- **設了 `CLAUDE_CONFIG_DIR` 時用量快照讀不到資料**：`ct-insights/scripts/ct-session-stats.py` 的三個預設讀取位置改成跟隨 `CLAUDE_CONFIG_DIR`：
  - 有值（去掉前後空白後非空）時：`--projects-dir` = `$CLAUDE_CONFIG_DIR/projects`、`--claude-home` = `$CLAUDE_CONFIG_DIR`、`--claude-json` = `$CLAUDE_CONFIG_DIR/.claude.json`
  - 沒有值或只有空白時：維持 `~/.claude/projects`、`~/.claude`、`~/.claude.json`
  - 命令列明確給的值一律優先
  - 影響收單快照、`*insights sessions` 與 `*insights tools`（`--tools` 讀設定來源的位置也一併跟隨）；`--help` 與 `ct-insights/references/analysis-rules.md` 的參數說明同步改寫
  - 位置依 Claude Code 官方文件：設了 `CLAUDE_CONFIG_DIR` 時，`~/.claude` 下的路徑都改在該目錄下，`.claude.json` 也一樣

### Changed

- `decision-log-system.md` § 注意事項：「塔台不主動建立 `_decision-log.md`」後補一條例外——契約 v2 要求記一筆（使用者回答 `U-n`／`A-n`）而決策日誌還不存在時，
  塔台直接以初始模板建立再記，不另問使用者；`memory-protocol.md` § 契約 v2 欄位 › 誰寫、誰清 的「決策日誌記一筆」加上指向這條例外的連結
- `memory-protocol.md` § 契約 v2 欄位 › 誰寫、誰清：`A-n：失敗 <說明>` 的處理補一句——塔台複查後若與回報不符（例：回報失敗，但塔台看到的實況是成功），
  不開 BUG、不重開工單，改發一筆 `awaiting_user`（`source: "tower-question"`，選項至少含「不處理」「開 BUG 追查」「再發一筆 A-n 重驗」），決策日誌寫明比對結果
- 上面兩句都是把 6.1.0 實機驗收時塔台已經採取、且判定合理的做法寫進規格，沒有新增欄位或改變既有欄位的語意
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.1.1 列）、`methodology-adapters.md` 版本歷史（加 6.1.1 列，契約不變）、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.1.1（`adapter_version` 仍 0.2.6）
- 安裝指南：新增 § 2.70 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 14 `*insights` 與 `*insights tools` 兩列補「預設跟隨 `CLAUDE_CONFIG_DIR`」

### Unchanged

- **BAT ↔ CT 契約 v2** 的欄位、型別、寫入／移除規則、回答格式與開工宣告；契約 v1 欄位與 `summary_version`
- BAT 最低版本（契約 v2 需要 BAT ≥ 0.8.0-pre.3；其餘功能 `>= 0.7.0-pre.7`）、BAT helper 的參數與 exit code
- 設定鍵與預設值、狀態值、frontmatter 欄位、命令、派工命令
- `ct-session-stats.py` 的輸出格式、歸屬規則、隱私自檢與 exit code（`generator` 版號仍 `0.2.0`）；報告裡顯示的設定位置字串（例 `~/.claude/settings.json`）照舊
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；plugin 規則
- 歷史段落（本檔 `[6.1.0]` 以前的段落、版號表舊列、安裝指南 § 2.69 以前的章節）與「v6.1.0+」等引入標記不改

### Known unverified（已知未驗）

`[6.1.0]` 的 7 項不變。本版另有：

- 在設了 `CLAUDE_CONFIG_DIR` 的真實塔台 session 裡收單、寫出用量快照：發版前只用單元測試與指令實跑驗過（設定目錄指到有紀錄的目錄能讀到、指到空目錄回 exit `4`），尚未在隔離設定目錄的塔台實機觀察
- 兩處規格補句在新塔台 session 的實際行為：規格依 6.1.0 驗收時的實況寫成，換上 6.1.1 後尚未再觀察

## 6.1.0 <small>2026-11-25</small> {#v6-1-0}


> **正式版：BAT ↔ CT 契約 v2——塔台要你決定或執行的事，不再被後面的回合淹沒。** yolo 下同時有好幾個 Worker 回報時，塔台給你的提問與總結很快被捲走。
> 本版起，塔台把要你決定的事（`U-n`）與要你自己執行的事（`A-n`）寫進 `_tower-state.md` 的 frontmatter，Better Agent Terminal（BAT）的「待辦」分頁唯讀顯示；
> 塔台開工時向 BAT 宣告契約版本，兩邊都是 v2 時 BAT 的新功能才啟用。不靠 BAT 的部分也一起做了：有待決或待執行的項目時，塔台每次回覆的最後一行都重列一次。
> 本版相對 `6.1.0-pre.1` **沒有功能或規則變更**：只改版號、預覽標示與文件。契約 v2 已在 BAT 0.8.0-pre.3 的測試版上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：待辦分頁、通知保護、回合訊息卡要 BAT ≥ 0.8.0-pre.3（BAT 0.8.0-pre.3 已發佈）；更舊的 BAT 自動降級——塔台只重送一次宣告、開工面板印一行降級提示，待決事項仍列在每次回覆的結尾。契約 v2 以外的功能，BAT 最低版本仍是 `>= 0.7.0-pre.7`。
> **plugin**：正式版 6.1.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.1.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.1.0`（Latest）；6.0.2 成為上一個穩定版，Release `ct-v6.0.2` 仍可下載。
> 契約 v1 的欄位全部保留、`summary_version` 不升；方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.0.2` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（契約 v2、開工宣告、斷點、派工與收單、回覆結尾、`user_inbox`、`check-frontmatter.py`）與 `ct-help`（〈與 BAT 協作〉）；其餘 6 個只改版號。
- 要 BAT ≥ 0.8.0-pre.3 才有待辦分頁、通知保護、回合訊息卡。舊 BAT 自動降級：不認得新參數時，塔台不帶它重送一次宣告，分頁標題與模式照舊，開工面板多一行說明哪些功能不可用；待決事項仍列在每次回覆的結尾。不在 BAT 裡的終端也能用。
- 換版後第一次開工，塔台會先在 `_tower-state.md` frontmatter 加上 `bat_contract: 2` 與 `ct_version`，再向 BAT 宣告；之後每次寫入都帶這兩個欄位。
- 不自動遷移：既有 `todo` 裡「等你決定」「等你實機驗收」的項目不會被批次改寫，塔台下次處理到時再搬到新清單。
- 專案不想把這些內容寫進檔案：`*config user_inbox off`（加 `--save project` 保存），塔台就不寫待決與待執行清單，回覆結尾照樣重列。
- BAT 自己的 hooks（回合訊息卡、對話框保護）什麼時候要另裝 `bat-hooks` plugin，見 `ct-help`〈與 BAT 協作〉；CT 不替你安裝 plugin，也不改 claude 設定。
- 新規則從換版後新開的塔台 session 起生效。

**從 `6.1.0-pre.1` 升級**：規範相同，只有版號與文件改變；換 skill 檔案即可，沒有新設定鍵、新的 frontmatter 欄位或新命令。8 個 `SKILL.md` 版本註解都變了；內容有改的只有 `control-tower`（`memory-protocol.md` 範例的版號、`version-governance.md` 版號表與 `methodology-adapters.md` 版本歷史加 6.1.0 列、`bmad.yaml` 註解）與 `ct-help`（版本要求一句）。狀態檔的 `ct_version` 在下一次寫入時自動變成 `"6.1.0"`。

### Changed

- 版號 `6.1.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.1.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.1.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version` 與 § 契約 v2 欄位 開頭的引入說明；`ct-help`〈與 BAT 協作〉的版本要求（CT 6.1.0 or later）；`ct-adapter-pstack` 的說明
- 安裝指南：新增 § 2.69 本版變更；§ 2.68 的〈已知未驗〉依實機結果改寫；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 契約 v2 各列的版本標示改成 `v6.1.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 契約 v2 的規範內容（欄位、型別、寫入與移除規則、回答格式、開工宣告與降級、`user_inbox`、`check-frontmatter.py` 的檢查）與 `6.1.0-pre.1` 相同
- 契約 v2 的最低 BAT 版號 `0.8.0-pre.3`；契約 v1 的欄位、型別與語意；`summary_version` 仍是 `1`
- 狀態值、派工命令（`--skill` + `--workorder`）、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.1.0-pre.1]` 以前的段落、版號表舊列、安裝指南 § 2.68 以前的章節；§ 2.68 只改〈已知未驗〉一句）與「v6.0.2+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.0-pre.3 的測試版上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過；舊 BAT 降級用的是 BAT 0.8.0-pre.1。CT 端判定全部通過，驗收期間 BAT 端發現的問題已由 BAT 修正並補驗。

- **開工宣告與解析**：塔台先寫 `bat_contract: 2`（不加引號的整數）、`ct_version`、`next_ids.user`／`action`，自檢通過後才以 `--set-role tower --bat-contract 2` 宣告；輸出的 `bat-contract: 2` 與 `hooks: ok …` 兩行都解析到，面板 `BAT 契約：v2`、不印提示行；`*config auto-session` 改模式時再宣告也帶 `--bat-contract 2`
- **從 6.0.2 換版**：6.0.2 不帶 `--bat-contract`、狀態檔沒有 v2 欄位；換成 6.1.0 後第一次開工就補上欄位再宣告，既有 `todo` 原樣保留
- **舊 BAT 降級**：舊 BAT 回 `Unknown option '--bat-contract'`（exit 1）時，塔台只重送一次、只拿掉這個參數，重送那次不解析兩行；面板 `BAT 契約：不支援（BAT 太舊）`，下一行降級提示與原文相同；舊 BAT 下仍寫 v2 欄位，之後的再宣告不再帶這個參數
- **待決與待執行**：寫入（有選項與自由回答的 `U-n`、`verify` 與 `run` 的 `A-n`，日期帶 `+08:00`）、從 BAT 待辦分頁送出的回答（`U-n：A`、`U-n：<文字>`、`A-n：完成`、`A-n：失敗 <說明>`）、一行確認、同一次寫入移除並記決策日誌、編號只增不減
- **回覆結尾重列**：有待決或待執行項目時，每則回覆的最後一行都是重列行（待執行的標題截成前 20 字），兩邊都空就不印；斷點 A 暫停時寫待決，舊 BAT 下也照樣重列
- **通知保護**：使用者在塔台分頁打字到一半時，Worker 的完成通知不會帶著半句送出；權限對話框開著時通知保留、不替你回答，塔台照常收單
- **回合訊息卡**：每回合一張卡片，重列行加亮
- **`bat-hooks` plugin 並存**：裝了 plugin 時宣告仍是 `hooks: ok`，不出 `plugin-outdated`，卡片不重複
- **CT guard 照常**：過長的 Bash 指令仍被擋下，塔台說明原因與替代做法

### Known unverified（已知未驗）

`[6.0.0]` 的 41 項、`[6.0.1]` 的 2 項、`[6.0.2]` 的 2 項不變。`[6.1.0-pre.1]` 列的 2 項已在實機驗過（見上方〈實機驗證〉）。契約 v2 仍未實機驗證的路徑：

1. `hooks: none (<原因>)` 與 `plugin-outdated` 的提示行：實機宣告都回 `hooks: ok`，沒有出現過
2. `bat-contract: 2 (requested <n>: unsupported)` 與「exit 0 但沒有 `bat-contract:` 行」兩種不支援的情況：沒有出現過
3. 不在 BAT 裡的終端，以及 Codex 塔台（`hooks: n/a (codex)`）：實機都是 BAT 內的 Claude Code 塔台
4. 斷點 B-1／B-2／C／E 與 Worker 提問升級（`worker-question`）寫待決：只驗過斷點 A 與塔台自己的提問
5. 工單的 `waiting_user`，以及「依賴的工單在等你決定時先不派」：沒有觀察到
6. 收單時把回報區的「待實機／待使用者執行」項目自動寫成 `A-n`：實機的 `A-n` 是應要求寫入的
7. `user_inbox: off`、`reminders`、筆數超過上限的警告：只有樣本測試

## 6.0.2 <small>2026-11-25</small> {#v6-0-2}


> **修正：長內容與含反斜線的內容經過 shell 時常常寫壞。** 塔台與 Worker 把回報、腳本或 JSON 用 heredoc 塞進一個 Bash 指令時，指令跳脫後約 7,500 字元以上就會被
> Bash 工具截斷，bash 只看到半段指令，固定以 `unexpected EOF` 失敗，整段內容只能重新產生（本機約 2,300 個 session 的紀錄裡，這個長度以上的 Bash 指令 711 次有 706 次失敗）。
> heredoc 也會把兩個反斜線收成一個，讓照 Python 規則寫對的正則或 Windows 路徑在 Python 讀到時已經錯了；`python -I` 會忽略 `PYTHONIOENCODING`，
> 主控台是 cp950 這類編碼時印不出中文。規則寫成「注意 X」時這些錯誤沒有減少，所以本版把做法寫成「改做 Y」：長內容先用 Write 工具寫檔，再執行或送入。
> `*sync` 另加一步只回報的 frontmatter 自檢。**BAT 塔台面板契約 v1 不變**；沒有新設定鍵或命令；BAT 最低版本不變（`>= 0.7.0-pre.7`）。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.0.1` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單、舊快照與 `_tower-state.md` 照常。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `ct-exec`（新權威節）、`control-tower`（引用、`yolo-mode.md` 的 stdin 寫法、`*sync` 自檢、python 範例）、
  `ct-done`（引用）、`ct-evolve`（引用 frontmatter 權威節）、`ct-insights`（python 範例與腳本用法說明）；其餘 3 個只改版號。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker session 仍照舊版規則。
- `*sync` 的自檢只回報：第一次跑可能列出既有工單裡解析失敗的 frontmatter（例：值以反引號或 `*` 開頭、含 `: `）。不修也不影響 `*sync`；要修就把該值整個加引號。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.0.2（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Added

- `ct-exec/SKILL.md` 新增 § Long Content Via Files（**唯一權威**），寫成要怎麼做：
  - 回報區、長段落、工單補充：用 Edit 或 Write 工具直接寫進工單，**不用** heredoc、`cat >>`、`echo >>` 附加
  - 腳本、JSON、要送 stdin 的內容：先用 Write 工具寫到 session scratchpad 檔，再用短指令執行，或以 `< 檔案`（bash）／`Get-Content -Raw 檔案 | …`（pwsh 7）送入；不用 heredoc 或 here-string
  - 什麼時候改寫檔：指令超過一個畫面、含反斜線、或有兩層以上引號
  - 原因：長指令被截斷、heredoc 收合反斜線、Write／Edit 會把 `\uXXXX` 寫成實際字元（反斜線在程式裡用 `chr(92)` 組，寫完以 bytes 驗證）
  - Python 一律 `python -X utf8 -I -B`（`-X utf8` 在 `-I` 下仍有效）；交給原生程式的路徑在 Git Bash 先 `cygpath -m`
- `work-order-system.md` § 主方法論 tracker 同步 › 同步流程：`*sync` 新增第 6 步，對熱區（`_ct-workorders/` 的 `*.md`，不含 `_archive/`）跑 `check-frontmatter.py`，
  有問題就在同步摘要列出檔名、行號、問題類型與「把該值整個加引號」的建議；**不自動修、不阻擋 `*sync`**；腳本不在時照權威節的退路。
  字串寫法與退路的權威仍是 `memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢，這裡只引用

### Changed

- `control-tower/SKILL.md` § Alignment And Work Orders、`ct-done/SKILL.md` 第 6 步、`ct-exec/SKILL.md` § Phase 4 第 2 步與 § Questions For Tower：改成引用 § Long Content Via Files
- `yolo-mode.md` § BAT 通道「內容只走 stdin」：「Windows 用 pwsh 7 或 Git Bash heredoc」改成先用 Write 把內容寫到 scratchpad 檔，再以 `< 檔案` 或 `Get-Content -Raw 檔案 | …` 送 stdin；
  § Worker 向塔台提問 3-A 的兩個 `--ask` 範例與 PowerShell 寫法、§ 塔台答覆 的 `--answer` 範例都改成先寫檔
- python 指令範例加 `-X utf8 -I -B`：`memory-protocol.md` § 寫入後自檢（腳本；PyYAML 退路改成先寫檔、用 `python -X utf8 -B`，因為 `-I` 會找不到裝在使用者層的 PyYAML）、
  `work-order-system.md` § 收單快照、`ct-exec/SKILL.md` § Frontmatter Rules、`ct-insights/references/analysis-rules.md`（三個命令與直譯器說明）、
  `check-frontmatter.py`、`validate-adapter.py`、`run_tests.py`、`ct-session-stats.py`、`ct-workflow-prefilter.py` 與其單元測試的用法說明（只改說明文字，程式行為不變）
- `version-governance.md` § 安裝／升級流程：路徑說明補「本機 Bash 工具可能設有 `MSYS_NO_PATHCONV=1`，`/c/…` 不會自動轉換；交給原生程式的路徑先 `cygpath -m`／`-w`」
- `ct-evolve/SKILL.md` `--skill`：草擬候選 skill 的 `SKILL.md` frontmatter 時，照 `memory-protocol.md` 的 frontmatter 權威節加引號並自檢
- `memory-protocol.md` § 寫入後自檢 › 時機：加一句指向 `*sync` 第 6 步
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.0.2 列）、`methodology-adapters.md` 版本歷史（加 6.0.2 列，契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.0.2（`adapter_version` 仍 0.2.6）
- 安裝指南：新增 § 2.67 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 4.1 安裝腳本的 python 加 `-X utf8 -I -B`、路徑說明補 `MSYS_NO_PATHCONV=1`；§ 14 `*sync`、`/ct-exec`、`/ct-done` 三列

### Unchanged

- BAT 塔台面板讀取契約 v1（`summary_version: 1`、欄位與型別）；BAT helper 的參數、exit code 與「內容只走 stdin」的要求本身（只改了怎麼準備 stdin 的內容）
- 設定鍵與預設值、狀態值、frontmatter 欄位、命令、派工命令（`--skill` + `--workorder`）、BAT 最低版本（`>= 0.7.0-pre.7`）
- `memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢 的規則內容；`check-frontmatter.py` 的檢查項、輸出與 exit code
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔；`ct-session-stats.py`（0.2.0）的行為
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；plugin 規則
- 歷史段落（本檔 `[6.0.1]` 以前的段落、版號表舊列、安裝指南 § 2.66 以前的章節）與「v6.0.1+」等引入標記不改

### Known unverified（已知未驗）

`[6.0.0]` 的 41 項與 `[6.0.1]` 的 2 項不變。本版另有：

- 塔台與 Worker 換上 6.0.2 後，是否真的改用 Write 寫檔、不再用 heredoc 附加回報（含 Codex Worker），尚未實機觀察
- `*sync` 第 6 步在實際塔台 session 的輸出格式與耗時，尚未實機觀察（腳本本身已有樣本測試）

## 6.0.1 <small>2026-11-25</small> {#v6-0-1}


> **修正：CT 寫的 YAML frontmatter 可能讓外部讀者整份讀不到。** 塔台把含 Windows 路徑的文字（例 `"…\Users\…"`）寫進 `_tower-state.md` 摘要的雙引號字串時，
> YAML 會把 `\U`、`\b`、`\m` 這類組合當成跳脫序列，不合法的跳脫是語法錯誤，**整份 frontmatter 解析失敗**；BAT 塔台面板因此讀不到該工作區的摘要（待辦、下一個編號）。
> 6.0.0 的規則只寫「字串一律加雙引號」，沒有提到反斜線，寫的人也沒有自檢。
> 本版補上字串寫法與寫入後自檢，並附一支只用 Python 標準函式庫的檢查腳本。**BAT 塔台面板契約 v1 不變**（`summary_version: 1`、欄位與型別都不動）；沒有新設定鍵或新命令。
> BAT 最低版本不變（`>= 0.7.0-pre.7`）。方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.0.0` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單、舊快照與 `_tower-state.md` 照常。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（新權威節、新腳本、引用處）、`ct-exec`、`ct-done`；其餘 5 個只改版號註解。
- 已經能正確解析的舊 frontmatter **不必改**（例：雙引號內正確寫成 `\\` 的舊值）。只有解析失敗的才要修，修的時機是下一次寫入該檔時；要一次盤點可對 `_ct-workorders/` 跑檢查腳本（見下方 Added），找到的舊檔交給塔台決定何時修。
- Worker 端只裝 `ct-exec`、沒有 `control-tower` 時，自檢退回環境裡的 YAML 解析器，再退回 grep（見權威節）；建議塔台與 Worker 同批換，Worker 才找得到檢查腳本。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.0.1（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Added

- `control-tower/references/memory-protocol.md` 新增 § YAML frontmatter 字串寫法與寫入後自檢（**唯一權威**）：
  - **適用檔案**：`_tower-state.md`、工單 `T*.md`、`BUG-*.md`／`PLAN-*.md`／`EXP-*.md`、`_handover-*.md`／`_reply-*.md`，以及其他由 CT 寫出的 frontmatter
  - **字串寫法**：含反斜線的值用單引號（`'%USERPROFILE%\Documents'`，單引號內只有 `'` 要寫成 `''`），或把路徑改成正斜線；**雙引號字串內不寫反斜線**。自由文字（含 `: `、` #` 或以 YAML 指示字元開頭）一律加引號；時間戳照舊用雙引號。附 6 組正反例（Windows 路徑、含單引號、含雙引號、含 `: `、以反引號開頭）
  - **寫入後自檢**：塔台與 Worker 每次寫入或修改上述檔案的 frontmatter 後、commit 前檢查一次；方法依序是檢查腳本 → 環境裡現成的 YAML 解析器（PyYAML、node `yaml`／`js-yaml`）→ 至少 grep 雙引號內的反斜線並人工確認。失敗就當場修正再檢查，**不得 commit 解析失敗的檔**；自檢不阻擋塔台啟動；檢查失敗的訊息只寫檔名、行號、問題類型，不印檔案原文
  - **舊檔不追改**：仍能正確解析的舊 frontmatter 不改寫
- `control-tower/scripts/check-frontmatter.py`：frontmatter 檢查腳本，**只用 Python 標準函式庫**（環境有 PyYAML 時另做一次完整解析）。抓開頭／結尾 `---` 缺失、雙引號內不合法的跳脫（YAML 1.2 合法跳脫以外的 `\X`，含 `\x`／`\u`／`\U` 後面的十六進位位數）、引號未閉合、單引號內單獨的 `'`、雙引號字串後多出的文字、tab 縮排、沒加引號的值以 YAML 指示字元開頭或含 `: `、`[ ]`／`{ }` 未閉合、BOM、非 UTF-8。可一次檢查多個檔或一個目錄（`-r` 含子目錄）；exit `0` = 全部通過、`1` = 有問題、`2` = 用法錯誤或路徑不存在；輸出只有檔名、行號、欄號與問題類型
- `control-tower/scripts/tests/run_tests.py` 加入 `check-frontmatter.py` 的樣本測試（好／壞樣本、含反斜線的測試資料先以 bytes 確認寫對、輸出不含原文、exit code；每個案例都以 `--no-yaml` 跑，有 PyYAML 時再跑一次）；`--only frontmatter` 只跑這部分、不需要 PyYAML。測試目錄照舊不進發行 zip

### Changed

- `memory-protocol.md` § 機器可讀摘要 › YAML 寫法：「字串值一律加雙引號」改成「一律加引號，不含反斜線用雙引號、含反斜線用單引號或正斜線」，並指向新的權威節（附棄用條款）；§ BAT 塔台面板讀取契約 › 共通規則 加一行指向新節
- 改成引用新權威節（不另寫規則）：`work-order-template.md`（frontmatter 段頭、`title`）、`bug-plan-system.md`（YAML frontmatter 共通規則）、`cross-project-coordination.md`（frontmatter 欄位）、`work-order-system.md`（收單補記 `session_ids`、PARTIAL 收尾改狀態）、`control-tower/SKILL.md`（Startup 第 8 步、Request Routing 第 4 步）
- `ct-exec/SKILL.md` § Frontmatter Rules：加字串寫法與寫入後自檢（腳本、找不到 `control-tower` 時的兩段退路、不得 commit 解析失敗的檔）；§ Phase 4 第 4 步的自檢加 (e) frontmatter 通過檢查
- `ct-done/SKILL.md`：收尾寫 frontmatter 時照 `ct-exec` § Frontmatter Rules 自檢
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.0.1 列）、`methodology-adapters.md` 版本歷史（加 6.0.1 列，契約不變）、`bmad.yaml` 與 `ct-adapter-pstack` 的版號註解
- 安裝指南：新增 § 2.66 本版變更；§ 1、§ 4.1、§ 4.3 版號

### Unchanged

- BAT 塔台面板讀取契約 v1：`_tower-state.md` 摘要的欄位、型別與 `summary_version: 1` 都不變（單引號字串在 YAML 裡一樣是字串）；BAT 端不必改
- 設定鍵與預設值、狀態值、frontmatter 欄位、命令、派工命令（`--skill` + `--workorder`）、exit code、BAT 最低版本（`>= 0.7.0-pre.7`）
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔、`validate-adapter.py`；`ct-session-stats.py`（0.2.0）與單元測試
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；plugin 規則（正式版上架、預發行版不提供）
- 歷史段落（本檔 `[6.0.0]` 以前的段落、版號表舊列、安裝指南 § 2.65 以前的章節）與「v6.0.0+」等引入標記不改

### Known unverified（已知未驗）

`[6.0.0]` 的 41 項不變（編號同 `[6.0.0]`）。本版另有：

- 寫入後自檢在實際塔台與 Worker session 中是否每次寫完 frontmatter 都執行（含 Codex Worker），尚未實機觀察；腳本本身以樣本測試與本專案 500 多份既有 frontmatter 對照 PyYAML 驗過
- 出事工作區的 `_tower-state.md` 在塔台換上 6.0.1、下次寫入並自檢後，BAT 塔台面板能否恢復讀取：要等該工作區實際換版後才能確認

## 6.0.0 <small>2026-11-07</small> {#v6-0-0}


> **正式版：v6 系列的第一個正式版，取代 5.15.0 成為穩定版。** v6 的主軸是方法論轉接：塔台把 BMAD 等開發方法論當成可抽換、可分層疊加的 adapter（內建 `bmad`，官方外部 adapter `ct-adapter-pstack` 選用），沒有任何設定時行為與 5.x 相同。
> 另含 BUG／PLAN／EXP 預設開啟、session 用量統計 `*insights sessions` 與工單 `session_ids`、執行中補充工單、工具清單建議 `*insights tools`。這些功能在 `6.0.0-pre.1`～`6.0.0-rc.1` 預發行期間逐版加入與修正，逐版說明保留在本站「實驗功能」的預發行專章作為歷史參考。
> 本版相對 `6.0.0-rc.1` **沒有功能或規則變更**：RC 期間沒有回報要修的問題，只改版號與標示（RC → 正式版）。
> **plugin**：正式版 6.0.0 起上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.0.0）；預發行版（beta、rc）仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.0.0`（Latest）；5.15.0 成為上一個穩定版，Release `ct-v5.15.0` 仍可下載。
> BAT 最低版本不變（`>= 0.7.0-pre.7`）。方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（內容都沒改，只改註解與標示）。

### 升級說明

**從 `6.0.0-rc.1` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單與快照照常。8 個 skill 的版本註解都變了；內容有改的只是標示：`control-tower`、`ct-help` 的方法論說明摘要，`control-tower/references` 的版號標記（`v6.0.0-rc.1 RC` → `v6.0.0+`）與 plugin 說明句。建議 8 個一起換；`ct-adapter-pstack` 規則內容沒變，用 pstack 的可一併換。

**從 `5.15.0` 升級**（v6 預發行期間的改動彙整；細節見安裝指南 § 2.65 與本站「實驗功能」的預發行專章）：

1. **方法論轉接（新功能）**：契約唯一權威 `control-tower/references/methodology-adapters.md`、內建 `adapters/bmad.yaml`、檢查腳本 `control-tower/scripts/validate-adapter.py`；Level 2 由「外部 bmad-guide」改為「方法論轉接」。工單 frontmatter 加選用的 `methodology`；工單模板的 `### BMad 工作流程` 換成 `### 方法論工作流程`＋`### 方法論邊界`，回報區 `### sprint-status.yaml 已更新` 換成 `### 方法論執行紀錄`＋`### 方法論狀態回寫`（舊段照讀、不回寫）。`ct-exec` § Methodology 帶入各層、自查方法論注入、記錄每次方法論 skill 呼叫、方法論子代理預設只能唯讀、交付層預設關；compact／resume 後先重讀整張工單。官方外部 adapter `ct-adapter-pstack` 另出 zip，已在用 pstack 才裝。
2. **新設定鍵 9 個**（缺省即 5.x 行為，升級不需要改設定檔）：`methodology`（預設 `auto`）、`methodology_planning`／`methodology_execution`／`methodology_review`／`methodology_verification`（`inherit`）、`methodology_delivery`（`none`）、`methodology_subagent_writes`（`deny`）、`methodology_guard`（`warn`：塔台派工時自動加 `### 方法論邊界`）、`methodology_adapters_path`（空）；`*config methodology` 看解析結果。
3. **預設值改變**：`enable_bug_tracking`、`enable_plan_tracking`、`enable_experiments` 預設由 `false` 改 `true`，啟用時（含預設啟用）立即產生空的 `_bug-tracker.md`／`_backlog.md`；設定明寫 `false` 的照舊。不想啟用的專案請在升級前明寫 `false`。
4. **新命令**：`*insights sessions`（依工單彙總 token 用量，`ct-insights/scripts/ct-session-stats.py`＋`pricing.json`，只讀）、`*insights tools`（找出一直載入卻很少用到的 skill、plugin、MCP server、agent 類型與內建工具，只建議、不改設定）、`/ct-evolve --facts-from`（把統計產生的候選事實接進學習流程）。
5. **新的選填欄位與段落**：工單 `session_ids`（Worker 收尾寫、`ct-done` 補救時寫、塔台收單補記；收單補記需 BAT `>= 0.7.1-pre.1` 與 BAT MCP，沒有就跳過）；塔台開工時記自己的 session id；塔台可在 Worker 執行中寫 `## 塔台補充（執行中 #N）`，Worker 在驗證前、產品 commit 前、寫回報前各看一次段落標題。
6. **外部增強外掛治理**：ECC Level 1 退場（CT 不再寫 observation）；mem0 Level 3 改成要在本地規則記錄例外才啟用。用過的請看安裝指南 § 2.61〈從 ECC 升級〉與〈mem0 Level 3：要有例外紀錄才啟用〉。
7. **同批換**：塔台（`control-tower`、`ct-insights`、`ct-evolve`）與 Worker（`ct-exec`、`ct-done`）一起換；只換一邊時，塔台寫的新段落舊版 Worker 讀不到。新增 5 檔（`methodology-adapters.md`、`adapters/bmad.yaml`、`validate-adapter.py`、`ct-session-stats.py`、`pricing.json`），沒有刪除的檔。
8. **相容性**：BAT 最低版本與介面、CT 派工命令（`--skill` + `--workorder`）、exit code、狀態值不變。穩定版 5.13.0～5.15.0 的規則（狀態衛生、BAT 塔台面板讀取契約、通知用完整工單 ID、plugin 安裝就緒、巢狀的獨立 repo、一批提問只叫醒塔台一次）v6 都已移植，條文相同。
9. **plugin 使用者**：marketplace 更新後把 `ct@control-tower`（與 `ct-guide@control-tower`）從 5.15.0 升到 6.0.0，步驟照 `version-governance.md` § plugin 安裝／升級（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉第 4 步）；升級後開新 session 確認 `version` 是 `6.0.0`。

### Changed

- 版號與標示：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.0.0 列）、`methodology-adapters.md` 版本歷史（加 6.0.0 列，契約不變）、`bmad.yaml` 與 `ct-adapter-pstack` 註解改 `6.0.0`；
  現行版本的 RC 標示改成正式版：`methodology-adapters.md` 檔頭改「v6.0.0 正式版（取代 5.15.0 成為穩定版）」，方法論相關段落的版號標記 `v6.0.0-rc.1 RC` 改 `v6.0.0+`（`tower-config.md`、`work-order-template.md`、`enhancement-integration.md`、`onboarding.md`、`control-tower/SKILL.md`、`ct-help/SKILL.md`、自助擴充指南）；`ct-help` § Methodology Adapters 開頭的 RC 提醒改成「6.0.0 起屬正式版」
- plugin 說明句：「plugin 在 v6 正式版上架後才適用」改成「v6 正式版 6.0.0 起上架」（`version-governance.md`、`auto-session.md`）；規則本身不變：帶 `-` 的版號不上架 marketplace，預發行版（beta、rc）不提供 plugin
- `bmad.yaml` 的 `adapter_status` 註解改成「CT 正式版 6.0.0 仍維持 prototype（要不要改 stable 另行評估）」；值不變（`prototype`）。`ct-adapter-pstack` 同樣維持 `prototype`
- 安裝指南：標題、版本行與 § 1〈目前版本一覽〉改正式版（加一列；§ 1 表格內現行功能的「Beta」標示拿掉，引入版號保留）；新增 § 2.65 本版變更（含從 5.15.0 升級）；§ 4.1 版號（`OLD=6.0.0-rc.1`、`VER=6.0.0`）、發行物檔名、提示框、plugin 說明（6.0.0 起上架）與 plugin 升級第 4 步加「從 5.15.0 升到 6.0.0」；§ 4.3、§ 13、§ 14 標題；§ 13／§ 14 逐列檢查（結果見 § 2.65）
- Known unverified：RC 期間沒有新驗證到的項目，41 項照列、編號同 `[6.0.0-rc.1]`（見下方）

### Unchanged

- 設定鍵與預設值、狀態值、frontmatter 欄位、命令、派工命令（`--skill` + `--workorder`）、exit code、BAT 最低版本（`>= 0.7.0-pre.7`）、BAT 介面同 `[6.0.0-pre.1]`
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔、probe 搜尋順序、`validate-adapter.py`；`methodology-adapters.md` § Beta 實作狀態 的章節名沿用（避免斷連），內容是現行版本
- `ct-session-stats.py`（0.2.0）與快照 `ct-session-stats-snapshot/0.2`、單元測試（43 個）
- 機器可讀摘要與 BAT 塔台面板讀取契約 v1
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`
- 歷史段落（本檔 `[6.0.0-rc.1]` 以前的段落、版號表舊列、安裝指南 § 2.64 以前的章節）與「v6.0.0-beta.N+」等引入標記不改

### Known unverified（已知未驗：正式版仍未實機驗證的路徑）

RC 期間沒有新驗證到的項目；下列 41 項與 `[6.0.0-rc.1]` 相同，編號不變。

1. Codex 互動 TUI 的「Hooks need review」畫面、`hooks.state.<key>.enabled`
2. Codex `resume`／`compact` 後的重注入
3. 引入方式 ③：已實測（mattpocock/skills 3 支本地副本：模型 0 次自動叫用、塔台照規則寫【只允許】、Worker 以路徑讀並 3/3 記入 `### 方法論執行紀錄`）。未實測：Codex 端 `policy.allow_implicit_invocation: false`、引入方式 ②、③ 副本在 BAT worktree 隔離派工下的可見性（副本放在被 `.gitignore` 排除的目錄時 worktree 讀不到）。沒有 hook 的描述觸發（C1 ⑤）：標準安裝時塔台 0/1 被叫用，風險未排除
4. Superpowers HARD-GATE：`methodology_guard: off`＋沒有 `methodology`、yolo 下 2/2 未觸發（Worker 不採用不負責任何層的注入）；工單明確指名 `superpowers:brainstorming` 時的表現未實測
5. ③ 副本裡「先問使用者」的步驟在 yolo 下改問塔台：實測時被試用工單預先回答，這條路徑沒有出現
6. yolo 的 headless 提問備援（沒有可用的等待工具時直接 `BLOCKED`）：實測中 Worker 都判斷沒有要問塔台的決策，未觀察到
7. 方法論疊加：已驗一般疊加與雙注入＋疊加；未驗跨層 story-spec 交接與 `writeback` 回寫
8. 工單沒寫「不開分支／不 push」時 `poteto-mode` 會不會委派或開 PR：沒有邊界段時 frontmatter `delivery: none`／`subagent_writes: deny` 仍讓 poteto-mode 跳過 PR 與委派（n=1）；frontmatter 也沒有的情況未驗
9. 啟用即產生空索引、塔台語言規則、暫存目錄退路、子代理回報要求，以及 `6.0.0-beta.2` 的環境偵測新寫法，都是文件規則，尚未實機跑過
10. BAT 塔台面板讀取契約：`6.0.0-beta.3` 的範本只以 BAT `0.7.1-pre.8` 的解析器實測（決策、BUG、待辦含 Dropped 全讀到，索引格子無 Unknown），沒有在 BAT 實機面板逐頁看過。`6.0.0-beta.4` 寫入的 BAT `0.7.1-pre.9` 表現（「無法讀取 &lt;檔名>」提示、`critical` 在任何讀取路徑都算 High）依 BAT 的通知，CT 端沒有實測，BAT 端的實機驗收也還沒做；更舊的 BAT 在 `_backlog.md` Completed／Dropped 讀 PLAN 檔補值時，frontmatter `priority: critical` 仍顯示 Unknown
11. `customer_acceptance_gate: on`：開單初列、Worker 逐案判定、會改變就停下、部署後走場必跑、已完成修正回溯核對，整條工單流程都是文件規則，尚未實機跑過
12. 決策日誌收斂：只在一個專案實作過（熱檔 583,571 → 188,989 bytes，BAT 決策頁 408 筆全讀到）；在其他專案（決策數、標題格式不同）的實作未驗
13. 未結 BUG 清理提示、熱檔大小提示、PARTIAL 當下收尾、`closed_reason` 與延後 BUG 的重開：文件規則，尚未實機跑過
14. 有前綴專案的實機回報：新範本與送出前比對之後，Worker 是否每次都送完整 ID（收尾通知、`--ask`、手動備援訊息）、BAT 是否每次都能用 `--source` 對到 Worker 分頁並標 Done，尚未在有前綴的專案實機觀察
15. 塔台端缺前綴容錯（熱區恰好一張「前綴 + 同號」時當作那一張、多張或找不到時問使用者、yolo 屬斷點 A）：文件規則，尚未實際觸發
16. 「已安裝但讀不到 → 本 session 提示一次」（`methodology-adapters.md` § 降級）：文件規則，尚未實際觸發
17. Codex 用 plugin 安裝、接 BAT `>= 0.7.2-pre.1` 派工的端到端流程（BAT 依安裝方式送 `$ct:ct-exec`）：尚未實機驗證
18. 巢狀的獨立 repo 配置（`mono-repo-patterns.md` § 巢狀的獨立 repo）下的 BAT 面板一鍵派工：要另開一個指向上層的 BAT workspace，cwd = workspace 根是依 BAT 的行為推得，尚未實機驗證（穩定版 5.14.3 同樣未驗；這個配置本身以穩定版 CT 5.14.2＋BAT 0.7.2-pre.1 實機驗過）
19. 依 runtime 的新搜尋順序（`methodology-adapters.md` § 描述檔格式 › probe 怎麼解析 skill 根目錄 第 1 點）：塔台先試本 runtime 的 probe、另一個 runtime 的只當讀檔來源並註明一次，這個順序本身尚未實機跑過（穩定版 5.14.4 的 bmad-guide 偵測同樣未驗）；`bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6 改過的 probe 也還沒在塔台實際跑過
20. 塔台 context 壓縮後仍不重複提醒（`yolo-mode.md` § Worker 向塔台提問 › § 塔台端 第 2 點）：已升級給使用者、還在等回答的題，塔台 context 被壓縮後是否仍依 YOLO 歷程的等待條目判斷、不再出 `⏸ YOLO PAUSED`，尚未實機跑過（重複通知一行結束、⏸ 只出現一次、升級後的重複通知不重出 ⏸ 已驗；穩定版 5.15.0 同樣未驗）
21. 塔台收單補記 session id：BAT 的 `claudeSessionId` 與工單 `session_ids` 不同時的追加，還沒實際觸發（從 BAT MCP 找到 Worker 那一列、`bat_get_state` 讀值、與工單比對、寫收單快照，已在實機收單跑過多次，每次工單都已含該值、不需追加）
22. 塔台對話依決策日誌切到各工單的方向（上一筆到這一筆、+60 秒寬限、限同一個塔台 session）未經結果驗證
23. 卡住訊號門檻（最近 10 次呼叫失敗 ≥ 3 次）未校準：樣本工單全是 `DONE`
24. 隔離工單（worktree）另加 `--project <編碼後的 worktree 路徑>` 還沒實機跑過（多個 `--project` 只以合成資料測過）
25. plugin 安裝時 `/<plugin>:ct-exec` 的工單歸屬只以合成資料測過
26. 估算成本與 `cost-state` 的差距（約 −10%）沿用原型的量測，正式腳本沒有再對帳
27. Worker 寫 `session_ids`：Renew 時在新 session 追加、單獨的 `unavailable` 被真實值取代，這兩種情況還沒實際觀察到（一般收尾寫入已有多張工單、Codex Worker 寫 `unavailable` 已實測）
28. `ct-evolve --facts-from` 還沒對真實快照實跑過一輪：候選事實寫進 `_learnings.md`、同一個 `fact_id` 重跑時更新原條目、`⏸ 撤回候選` 的恢復都未實測
29. 候選事實目前只有一條規則（最近 10 次呼叫失敗 ≥ 3 次），所以「環境事實 → Tactical」的路徑只能經人工整理才會出現，還沒有實例
30. `ct-done` 寫 `session_ids` 尚未在實際補救收尾跑過
31. BAT `--settings` 條文的症狀描述（`blockedDetection: none`、`started: unknown`、`claudeSessionId: null` 同時出現）來自 BAT 的回覆，CT 端沒有實機重現
32. mem0 Level 3 的啟用條件（`enhancement-integration.md` § Level 3 › 啟用條件）：沒有例外紀錄時不啟用並提示一次、有紀錄時照常啟用，都是文件規則，尚未實際觸發（發版時本機沒有安裝 memsync）
33. 沒有新段落時不記錄：不讀全文、檢查次數正確已驗；「不在 `### 互動紀錄` 寫『沒有新段落』」在隔離 `claude -p` 驗證與實際 BAT 派工合計 8 次中有 7 次仍寫一行（含 Codex），加了例子之後實際派工的 4 張也都寫了；規則不改
34. 收單時核對的「沒有讀入紀錄」：Claude Code Worker 透過檔案變更提示，常會讀到過了寫回報前節點才寫的段落（已觀察 2/2）；「沒有讀入紀錄」只會在 Worker 最後一個回合之後才寫入時出現（例：工單已 commit、session 已結束），這條路徑還沒實機跑過
35. BAT `--settings` 的第二個理由（工作區 ⚠️ 不出現、通知保留失效）與 BAT `>= 0.7.3-pre.8` 的待送通知（「待送通知 N」、8 筆上限）都依 BAT 的通知寫成，CT 端沒有實機重現
36. 同步 skill 用 `skillOverrides`（完整前綴名）、同步 plugin 用 `enabledPlugins`（`<plugin>@synced`）關閉：CLI 2.1.316 實測有效，但官方文件沒寫，Claude Code 改版可能失效；發版前可用 `claude -p … --output-format stream-json --verbose` 的 `system/init` 重驗（`analysis-rules.md` § 工具清單建議 › 已知限制 1）
37. `permissions.deny` 的單向性：`enableArtifact` 在任一設定檔設 `false` 之後沒有檔案能再打開；裸工具名寫進 `permissions.deny` 之後能不能由其他設定檔再打開，未驗證
38. `syncClaudeAiSkills: false` 放在 `.claude/settings.local.json` 的效果未實測（放在專案 `.claude/settings.json` 會被忽略），所以報告不寫成建議
39. claude.ai connector 在專案層的停用方式未驗證，報告只建議在 claude.ai 帳號的 connector 設定處理
40. 關掉 `Artifact`（`enableArtifact: false`）之後有沒有移出清單，只能在互動 session 用 `/context` 或下一次 `*insights tools` 確認（`claude -p` 的清單沒有 `Artifact`），還沒有實際套用確認過
41. 使用者層／專案層 agent 定義的移除手段（刪除 agent 定義檔）照寫但未驗證

:::

## 延伸閱讀 {#further-reading}

- CT `CHANGELOG.md`（共 81 個版本；本頁列最近 10 版）
- CT `version-governance.md` § 歷史版號表
- [演進史](./evolution)：更早的 71 版與九個世代

Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
