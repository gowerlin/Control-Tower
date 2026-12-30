---
title: 指令參考大全
description: CT 指令的唯一完整清單：8 個 skill 與 CT Guide 的 slash／$ 指令、塔台的 16 個 * 內建命令（含子命令、旗標與 *config 全部設定鍵），以及 yolo 中斷詞、Renew 觸發詞等對話慣用語。
---

<script setup>
const twoCliRows = [
  ['啟動塔台', '/control-tower', '$control-tower'],
  ['執行一張工單', '/ct-exec T0001', '$ct-exec T0001'],
  ['補救收尾', '/ct-done T0001 PARTIAL', '$ct-done T0001 PARTIAL'],
  ['查狀態', '/ct-status', '$ct-status'],
  ['萃取經驗', '/ct-evolve --status', '$ct-evolve --status'],
  ['使用模式分析', '/ct-insights', '$ct-insights'],
  ['FIELDGUIDE', '/ct-fieldguide audit', '$ct-fieldguide audit'],
  ['使用說明', '/ct-help', '$ct-help'],
  ['塔台內建命令', '*sync（不分 CLI，只在塔台 session 裡）', '*sync']
]
const towerRows = [
  ['*rescan', '完整掃描，刷新塔台狀態檔的環境快照', '—', 'v4.0.1'],
  ['*config', '檢視或修改塔台設定', '[選項] [值] [--save project|global]、reset [選項]、methodology', 'v3.2.0（methodology：6.0.0；user_inbox：6.1.0；pending_reminder：6.2.0；clear_threshold_pct：6.6.0；methodology 可寫 bmad7：6.7.0；project-prefix 也用在題號：6.8.0；archive_hint_threshold：6.15.0）'],
  ['*help', '不離開塔台查使用說明', '[主題]：commands、workflow、config、workorder、status、tips、methodology', 'v3.2.0（methodology：6.0.0）'],
  ['*sync', '以工單檔為事實來源，校準塔台記憶、工單與 sprint-status.yaml', '—', 'v3.2.0'],
  ['*clear', '換新對話或收工前的收尾清單，逐項附證據，全過才說可以 clear／可以收工', '也可以說「準備 clear」「收工」「收尾」；「收工 push」', 'v6.6.0（不是 git repo 的專案、收工流程外層：6.7.0；S1 收工封存：6.16.0）'],
  ['*pause', '凍結進行中的工單，處理緊急任務', '[原因]', 'v3.2.0'],
  ['*resume', '恢復被暫停的工單', '[工單編號]', 'v3.2.0'],
  ['*bug', '登記 BUG 單（6.0.0 起預設啟用）', '[標題]', 'v4.0.0'],
  ['*plan', '登記 PLAN 單（6.0.0 起預設啟用）', '[標題]', 'v4.0.0'],
  ['*exp', '登記 EXP 實驗單（6.0.0 起預設啟用）', '[描述]', 'v4.0.0'],
  ['*archive', '把最終態的單據從熱區移到冷區；6.15.0 起熱區工單太多時，開工與 *clear 會提醒執行', '--dry-run、T####、--search <關鍵字>、--restore T####', 'v4.0.0（熱區數量提醒：6.15.0）'],
  ['*evolve', '在塔台裡萃取學習', '[主題]、--playbook [名稱]、--skill [名稱]、--status、--workflow [名稱]', 'v3.2.0（--workflow：v5.11.0）'],
  ['*insights', '在塔台裡做使用模式分析', 'workflow [T#### …]、sessions [T#### …]、tools', 'v3.4.0（workflow：v5.11.0；sessions、tools：6.0.0）'],
  ['*fieldguide', 'FIELDGUIDE 與 DESIGN.md 管理（只讀與分析，寫入一律開工單）', 'scan [N]、add [主題]、audit [模組]、init、debt [主題]、design [generate|check]', 'v3.5.0（design：v3.6.0）'],
  ['*import', '安全匯入規則、Playbook 或其他專案的設定', 'rule、playbook、--from <檔案>、--check、--fix', 'v4.0.0'],
  ['*onboard', '互動式探索你的工作習慣，產出個人化的本地規則', '—', 'v4.0.0']
]
</script>

# 指令參考大全

這是 CT 指令的唯一完整清單；CT 由什麼組成、每個功能在哪篇講，見[功能總覽](/features)。這一頁列出 CT 的每一個指令：語法、參數與旗標、在哪種 session 用、做什麼、權威出處與起始版本。**Portal 是摘要，不具權威**；旗標的確切拼法與完整行為，以各列標出的 reference 為準，兩者有出入時以 reference 為準。 {.ct-lead}

**目錄**

- [三軌前綴](#prefixes)
- **skill 指令**：[`/control-tower`](#control-tower)、[`/ct-exec`](#ct-exec)、[`/ct-done`](#ct-done)、[`/ct-status`](#ct-status)、[`/ct-evolve`](#ct-evolve)、[`/ct-insights`](#ct-insights)、[`/ct-fieldguide`](#ct-fieldguide)、[`/ct-help`](#ct-help)、[CT Guide](#control-tower-guide)
- **塔台內建命令**：[`*rescan`](#rescan)、[`*config`](#config)、[`*help`](#help)、[`*sync`](#sync)、[`*clear`](#clear)、[`*pause`](#pause)、[`*resume`](#resume)、[`*bug`](#bug)、[`*plan`](#plan)、[`*exp`](#exp)、[`*archive`](#archive)、[`*evolve`](#evolve)、[`*insights`](#insights)、[`*fieldguide`](#fieldguide)、[`*import`](#import)、[`*onboard`](#onboard)
- **對話慣用語**：[yolo 中斷詞](#yolo-stop)、[Renew 觸發詞](#renew)、[回報字串](#report-strings)、[回答待決與待執行（`U-n`／`A-n`）](#user-answers)
- [不要找：不存在或已刪除的指令](#not-commands)

## 三軌前綴 {#prefixes}

| 前綴 | 是什麼 | 在哪用 | 角色切換 |
|---|---|---|---|
| `/` | Claude Code 載入一個獨立 skill | 任何 Claude Code session | 載入該 skill 的角色 |
| `$` | Codex 載入一個獨立 skill | 任何 Codex session | 同 `/` |
| `*` | 塔台內建命令 | **只在**進行中的塔台 session 裡 | 不切換，處理完繼續塔台流程 |

`/` 與 `$` 是**同一個 skill 的兩個入口**，差別只在宿主工具。在 BAT 裡由 BAT 依 Worker 用的 Agent 決定送哪一種，塔台不寫死。以下各節都用 `/` 示範，Codex 一律把 `/` 換成 `$`；Antigravity CLI（agy，v6.5.0+）和 Claude Code 一樣用 `/`，BAT 派工時由 BAT 放在 `-i` 之後（見 [Antigravity CLI（agy）](/deep/features/antigravity)）：

<CardTable caption="同一個 skill 在兩種 CLI 的寫法" :columns="['用途', 'Claude Code', 'Codex']" :rows="twoCliRows" />

上表是 zip 手動安裝的寫法。用 plugin marketplace 安裝時（v5.14.0 起；v6 系列 6.0.0 起適用，預發行版不提供 plugin）：Claude Code 照常用上表的寫法，要確定叫到 plugin 版用完整寫法 `/ct:ct-exec T0001`；Codex 一律帶前綴，例如 `$ct:ct-exec T0001`、`$ct:control-tower`，不帶前綴的 `$ct-exec` 叫不到。接 BAT 派工時，BAT `>= 0.7.2-pre.1` 依 Codex 端的安裝方式送 `$ct-exec` 或 `$ct:ct-exec`，zip 和 plugin 都能用（v5.14.2 起）；更舊的 BAT 一律送 `$ct-exec`，接它派工的 Codex 用 zip 手動安裝。安裝方式見[安裝 › 用 plugin marketplace 安裝](/install#plugin)。

`*` 命令和同名的獨立 skill（例如 `*evolve` 與 `/ct-evolve`）的差別在**在哪個角色裡執行**，不在功能多寡。

出處：CT Guide `references/ecosystem.md` § 三軌前綴：`*`、`/`、`$`；CT 安裝與使用指南 § 4.2 Agent CLI 選擇；`control-tower/references/auto-session.md` § 依安裝方式的 skill 呼叫字串。

## skill 指令 {#skills}

每個 skill 屬於塔台、Worker 還是輔助，以及為什麼拆成 8 個，見[功能總覽 › CT 由什麼組成](/features#skills)。

### `/control-tower` {#control-tower}

- **語法**：`/control-tower [一句話需求或情境]`（Codex：`$control-tower`）
- **參數**：可選的自由文字，例如 `/control-tower 接手這個專案，前手只留了 README`。
- **在哪用**：塔台 session。在 BAT 裡要從你自己開的一般分頁啟動；在被派出來的 Worker 分頁裡，派工類操作會被 BAT 拒絕。
- **做什麼**：啟動或恢復塔台。依序讀專案規則（`AGENTS.md`、`_ct-workorders/_local-rules.md`、`CLAUDE.md`）→ 讀 `_tower-state.md`，有新鮮的環境快照就走快速恢復 → 讀設定（session > 專案 > 全域 > 預設）→ 計算熱區工單數 → 在 BAT 裡宣告這個分頁是塔台 → 顯示狀態面板。只有狀態檔不存在、快照空白或超過 7 天、或你輸入 `*rescan` 時，才做完整掃描。之後跟你對齊需求、開單、派工、收單；硬邊界是不實作產品程式碼、不讀原始碼與原始 log、不用背景 agent 取代工單、不寫已安裝的 skill、未經授權不 push。6.0.1 起，塔台每次寫完 frontmatter（`_tower-state.md`、工單、BUG／PLAN／EXP 等）都用附帶的腳本 `control-tower/scripts/check-frontmatter.py` 自檢，解析失敗不 commit；它是腳本，不是命令（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。v6.1.0+：開工時先確認 `_tower-state.md` 有 `bat_contract: 2`（沒有就先寫入），在 BAT 內以 `--set-role tower --bat-contract 2` 宣告，狀態面板多一欄 `BAT 契約`；舊 BAT 不認得這個參數時不帶它重送一次並印一行降級提示；BAT 回 `hooks: none` 時印原因與怎麼修。有待決或待執行項目時，每次回覆的最後一行重列（見[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo)）。v6.5.0+：在 Antigravity CLI 分頁也能開塔台（BAT ≥ 0.8.1-pre.7 用新分頁選單「以塔台開啟 Antigravity」，或手動輸入 `/control-tower`）：宣告帶 `--agent antigravity`、認 BAT 的三種 agy `hooks:` 值、開工輸出有 `agent-menu: ok` 才開 agy 的選單，面板 `BAT 契約` 後註明選單能力；BAT 不支援 agy 塔台時不要在 yolo 下用 agy 當塔台（見 [Antigravity CLI（agy）](/deep/features/antigravity)）。宣告失敗時面板 `分頁標題` 記 `未設定（宣告失敗）`，在 Worker 分頁開塔台時記 `未設定（Worker 分頁）`（見[待辦分頁 › 開工宣告](/deep/features/bat-todo#declare)）。v6.5.2+：BAT 升級或「保留」接回同一個塔台後不必重跑；更舊的 BAT 或第一次接回時，待辦分頁說沒有已宣告的塔台才再執行一次（見[待辦分頁 › BAT 重開或升級之後](/deep/features/bat-todo#redeclare)）。v6.11.0+：開工量熱檔時，預算依同一次 `bat_whoami` 回報的 `ctReadLimitBytes` 分級（有：上限 = 該值、預算 = 該值 × 0.75，例 4 MiB／3 MiB；沒有：400 KB／512 KiB，與 6.10.1 相同）；這個欄位由 BAT `0.8.4-pre.1` 以上回報，CT 只看欄位、不比版號（見[觀測與改進 › 兩級預算](/deep/features/observability#budget-tiers)）。v6.12.0+：派工前判斷要不要派 API 額度 Worker：BAT 設定的開關開著、key 已存、還有額度，而且工單適合（合併、docs，或 `sizing: S` 的 implementation／bugfix）時，以 `--agent claude-cli --credit api --max-budget-usd <預算>` 派，BAT 用 `claude -p` 執行、扣 API 附送額度；BAT 拒絕（exit `14`）或沒收尾時自動改派訂閱一次；`bat_whoami` 沒有 `apiCreditWorker` 鍵時與 6.11.0 相同。BAT 回報這個鍵時，狀態面板可多一行「API 額度：可用（估計剩 USD x）／BAT 未開啟／不支援／不可用（原因）」，只用同一次 `bat_whoami`（見[API 額度 Worker](/deep/features/api-credit-worker)）。
- **起始版本**：CT 本體。現行的「塔台與 Worker 分成獨立 skill」自 v3.1.0（BAT ↔ CT 契約 v2 開工宣告：6.1.0；Antigravity CLI 塔台：6.5.0；接回後不必重新宣告：6.5.2；熱檔預算依 BAT 回報的上限分級：6.11.0；API 額度 Worker：6.12.0）。
- **權威出處**：`control-tower/SKILL.md` § Startup Protocol、§ Hard Boundaries、§ Request Routing；6.0.1 起 `control-tower/references/memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢；6.1.0 起 `control-tower/references/auto-session.md` § 塔台分頁角色宣告、`memory-protocol.md` § 契約 v2 欄位；6.5.0 起 `auto-session.md` § Antigravity CLI 塔台；6.11.0 起 `memory-protocol.md` § BAT 塔台面板讀取契約 › 大小預算；6.12.0 起 `auto-session.md` § API 額度 Worker、`work-order-system.md` § 回報處理流程 › API Worker 未收尾與 § 收單補記 API 花費、`memory-protocol.md` § 塔台狀態面板
- **相關**：[為什麼需要 CT](/why)、[塔台不讀程式碼](/deep/principles/tower-and-workers)、[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo)、[Antigravity CLI（agy）](/deep/features/antigravity)、[API 額度 Worker](/deep/features/api-credit-worker)

### `/ct-exec T####` {#ct-exec}

- **語法**：`/ct-exec T####`，或工單檔路徑（Antigravity CLI 同 Claude Code，v6.5.0+；Codex：`$ct-exec T####`；用 plugin 安裝時 Claude Code 也可寫完整的 `/ct:ct-exec T####`，Codex 一律 `$ct:ct-exec T####`）
- **參數**：一個工單編號或路徑。同一個編號在 `_ct-workorders/` 下找到多張時，Worker 停下來請你指定。
- **執行環境**：由塔台派工時傳入，Worker 不讀設定檔決定模式。`CT_MODE`：`yolo`／`ask`／`off`／`on`（沒有或不合法時當成 `ask`）；`CT_INTERACTIVE`：`1` 允許研究型互動、`0` 禁止；`CT_HOME`：在 BAT 的 worktree 隔離分頁裡才有，指向主 checkout。`CT_RUN_MODE`（6.12.0 起）：BAT 以 `claude -p` 執行 Worker 時設 `print`；沒有或空字串時與 6.11.0 相同。
- **在哪用**：Worker session（一張工單一個新的 session）。
- **做什麼**：執行一張工單的完整生命週期——讀專案規則與整張工單 → **落點檢查**（任何寫入之前；`repo` 不符就停）→ 標 `IN_PROGRESS` → 只在範圍內執行 → 跑驗收、證據分道記錄 → **反序收尾**（產品 commit → 回報區 → 最終狀態 → 工單 commit）→ 通知塔台。通知與提問用收到的**完整工單 ID**：`/ct-exec CP-T0113` 回的是 `CP-T0113 完成`，不會截成 `T0113`；送出前先和工單 frontmatter 的 `id` 比對，不一致就改用 `id`（v5.13.1 起）。工單原本就是 `IN_PROGRESS` 時記成接續執行。`CT_MODE=yolo` 時不問你，有問題寫進工單問塔台；一次問多題時只有最後一題叫醒塔台（v5.15.0 起）。6.0.0 起：收尾時把自己的 session id 寫進 frontmatter `session_ids`；在跑驗收前、產品 commit 前、寫回報前各看一次有沒有新的〈塔台補充（執行中 #N）〉段並照做（見[執行中補充](/deep/features/recovery#addenda)）；工單有 frontmatter `methodology` 時帶入方法論，呼叫方法論 skill 都記進回報；被 compact 或 resume 後先重讀整張工單。v6.0.1+：寫完 frontmatter 自檢——每次寫完 frontmatter、commit 前用 `control-tower/scripts/check-frontmatter.py` 檢查，解析失敗不得 commit（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。v6.0.2+：長內容先寫檔——回報與長段落用 Edit／Write 工具直接寫進工單，腳本、JSON、要送 stdin 的內容先寫到 scratchpad 檔再執行或以 `<` 送入，Python 用 `python -X utf8 -I -B`（見[長內容先寫檔](/lifecycle#long-content)）。v6.4.0+：自檢另擋重複的鍵（`duplicate-key`，鍵名與兩處行號），有沒有 PyYAML 都擋（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。v6.5.0+：Antigravity CLI 也用 `/ct-exec`；`session_ids` 依 Worker 的 runtime 讀自己的變數（Claude Code `CLAUDE_CODE_SESSION_ID`、Codex `CODEX_THREAD_ID`、agy `ANTIGRAVITY_CONVERSATION_ID`），讀不到寫 `unavailable`、不改讀別家的（見 [session id 先判定 runtime](/deep/features/antigravity#session-id)）；寫進工單、commit、回報的時間值一律以指令取得系統時間，三種 runtime 都適用。v6.5.2+：自檢另擋 `bad-indent`、`plain-key-suspicious`（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）；沒有 `CT_MODE`（照 `ask`）而有通知變數時，收尾照常跑通知（不帶 `--submit`），把訊息預填到塔台輸入框，失敗才給手動訊息（見[派工 › 面板「▶ 執行」與受限 Worker](/deep/features/dispatch#panel-run)）；`bat_whoami` 的 `agentKind` 是 `null` 時不做 session id 交叉確認。v6.7.0+：BMAD v7（`bmad7`）的 build 停在 `built`，Worker **不寫 `done`**，回報區只寫「由塔台收單回寫」與票證 ref；塔台收單後先確認是 `built` 再回寫、只提交那個 plan；工單 `BLOCKED` 後要重派同一張 v7 票時，塔台重派前先清掉 plan 的 blocked（見[功能總覽 › BMAD v7](/features#bmad7)）。v6.10.0+：收尾時與 `session_ids` 同一步，把〈預期產出〉標「（給人看）」、收尾時存在的文件寫進 frontmatter `deliverables`（`series`、分類、版次照抄、沒給就不自己加，每筆一句 `summary`；沒有標記就不寫；見[工單系統 › 工單的產出文件](/deep/features/work-orders#deliverables)）。v6.11.0+：BAT 通道提問的題目是 stdin 上的一個 JSON 物件（`question`、`options`、`detail`、`blocking`），寫成 `q-n.json` 再以 `<` 送，指令最後要帶位置參數 `"<工單 ID> 提問"`（見[Worker 向塔台提問](/deep/features/worker-questions#channels)）。v6.12.0+：環境變數 `CT_RUN_MODE=print`（BAT 以 `claude -p` 執行 API 額度 Worker）時不等待、不問人：要問的事寫進 `### 待塔台決策` → `BLOCKED` → `需要協助`，`CT_INTERACTIVE` 視為 `0`、不啟動 Workflow 與背景子代理、開工時已是終態的工單只送 `需要協助`；沒有這個變數時不變（見 [API 額度 Worker › Worker 這一邊](/deep/features/api-credit-worker#worker)）。
- **起始版本**：v2.1.1（獨立 skill：v3.1.0；`$` 入口：v5.0.3；落點檢查：v5.0.4；yolo 向塔台提問：v5.5.0；完整工單 ID 通知：v5.13.1；一批提問只叫醒塔台一次：v5.15.0；session id、執行中補充、方法論：6.0.0；寫完 frontmatter 自檢：6.0.1；長內容先寫檔：6.0.2；自檢擋重複的鍵：6.4.0；Antigravity CLI、session id 先判定 runtime：6.5.0；自檢擋縮排錯誤、沒有模式時預填通知：6.5.2；`bmad7` 的 `built` 不寫 `done`：6.7.0；寫產出文件 `deliverables`：6.10.0；提問題目寫明是 JSON：6.11.0；`CT_RUN_MODE=print`：6.12.0）
- **權威出處**：`ct-exec/SKILL.md`（§ Startup、§ Mode And Environment、§ Landing Zone Check、§ Phase 1～4、§ Questions For Tower (`CT_MODE=yolo`, v5.5.0+)、§ BAT Notify And Fallback；6.0.0 起另有 § Tower Addenda Check、§ Methodology、§ Phase 4 › Session id；6.0.1 起 § Frontmatter Rules 加字串寫法與寫入後自檢；6.0.2 起 § Long Content Via Files；6.7.0 起 § Methodology › Status and writeback 的 `tower-closeout`；6.10.0 起 § Phase 4 第 4 步與 § Frontmatter Rules 的 `deliverables`；6.11.0 起 § Questions For Tower 的 BAT 通道摘要寫明 JSON 題目檔，權威是 `control-tower/references/yolo-mode.md` § Worker 端 3-A；6.12.0 起 § Mode And Environment › Run mode（`CT_RUN_MODE` 的唯一權威））；`control-tower/references/work-order-system.md` § 回報與通知用的工單 ID；6.10.0 起 `control-tower/references/work-order-template.md` § `deliverables`
- **相關**：[一張工單的一生](/lifecycle#worker)、[落點檢查](/deep/features/landing-check)、[Worker 向塔台提問](/deep/features/worker-questions)、[API 額度 Worker](/deep/features/api-credit-worker)

### `/ct-done T#### [狀態]` {#ct-done}

- **語法**：`/ct-done T#### [DONE|FIXED|PARTIAL|BLOCKED|FAILED]`（Codex：`$ct-done …`）
- **參數**：工單編號或路徑；可選的最終狀態。沒給狀態時，依回報區的證據判斷，判斷不了就問你。`ABANDONED` 這類退役狀態只在範圍決定要退役這張工單時使用。
- **在哪用**：Worker session（補救用）。
- **做什麼**：只做收尾的修補，**不做新的產品工作**——落點檢查 → 收集現況證據（`git status`、變更檔、最近的 commit）→ 先補齊回報區缺的欄位 → 再更新狀態 → commit 工單檔本身 → 通知塔台（和 `/ct-exec` 一樣用完整工單 ID）。產品改動不替你 commit，只告訴你哪些看起來還沒 commit。遇到原本是 `PARTIAL`、但卡點已經解除的工單，補一段事後註記並改成 `DONE`。不會送 `T#### 提問`。6.0.0 起寫回報前同樣檢查新的執行中補充段，並寫執行 `ct-done` 那個 session 的 id。v6.0.1+：寫完 frontmatter 自檢（同 `/ct-exec`）。v6.0.2+：補回報同樣用 Edit／Write 寫入，不用 heredoc 附加（同 `/ct-exec`）。v6.4.0+：自檢另擋重複的鍵（同 `/ct-exec`）。v6.5.0+：session id 同 `/ct-exec`，依執行 `ct-done` 那個 session 的 runtime 讀。v6.10.0+：回報區有給人看的文件而 frontmatter `deliverables` 漏寫時補上（同 `/ct-exec`）。v6.12.0+：`CT_RUN_MODE=print` 時不執行，直接通知 `需要協助`（補救收尾一律由一般 Worker 做）。
- **起始版本**：v2.1.1（獨立 skill：v3.1.0；session id、執行中補充檢查：6.0.0；寫完 frontmatter 自檢：6.0.1；長內容先寫檔：6.0.2；自檢擋重複的鍵：6.4.0；session id 先判定 runtime：6.5.0；補寫 `deliverables`：6.10.0；`CT_RUN_MODE=print` 時不執行：6.12.0）
- **權威出處**：`ct-done/SKILL.md` § Workflow、§ Status Selection、§ Commit Check、§ BAT Notify（寫完 frontmatter 自檢照 `ct-exec/SKILL.md` § Frontmatter Rules；長內容先寫檔照 § Long Content Via Files）；`control-tower/references/work-order-system.md` § 回報與通知用的工單 ID
- **相關**：[常見問題 › 卡在 IN_PROGRESS](/faq#in-progress)、[中斷、Renew 與補救收尾](/deep/features/recovery)

### `/ct-status [參數]` {#ct-status}

- **語法**：`/ct-status`、`/ct-status T####`、`/ct-status all`、`/ct-status sync`、`/ct-status active`（Codex：`$ct-status …`）
- **參數**：

  | 參數 | 行為 |
  |---|---|
  | `T####` 或路徑 | 單張工單的狀態與重要 metadata |
  | 空白或 `all` | 熱區工單摘要 |
  | `sync` | 比對工單檔與 `sprint-status.yaml`（在 repo 根目錄、`_bmad-output/`、`docs/` 找） |
  | `active` | 只強調還需要塔台或 Worker 動作的項目 |

- **在哪用**：任何 session。
- **做什麼**：從檔案讀狀態，**不改任何檔案**（除非你明確要求修復）。優先讀 frontmatter，frontmatter 與 body 不一致時報 `metadata_drift` 並以 frontmatter 為準；無法辨識的狀態維持 `UNKNOWN`，不會被當成 `PENDING`。分桶時，未解決的 `PARTIAL`、`BLOCKED`、`FAILED`，以及已有接續工單或重派的 `INTERRUPTED`（v5.12.5 起），都歸「需要塔台判斷」。`sync` 比對有落差時，最後一句會請你交給塔台處理（`*sync`，或跟塔台說「重新同步」），`ct-status` 本身維持唯讀。也會跑落點檢查，但只報告結果、不會停下來。
- **起始版本**：v2.1.1（獨立 skill：v3.1.0）
- **權威出處**：`ct-status/SKILL.md` § Modes、§ Read Order、§ Status Buckets、§ Output
- **相關**：[狀態機與分桶](/lifecycle#states)、[觀測與改進](/deep/features/observability)

### `/ct-evolve [模式]` {#ct-evolve}

- **語法與模式**：

  | 參數 | 模式 | 行為 |
  |---|---|---|
  | 空白或主題 | 學習萃取 | 掃描紀錄，提出萃取過的模式 |
  | `--playbook [名稱]` | Playbook 晉升 | 把驗證過的模式晉升成可重用的 Playbook |
  | `--skill [名稱]` | skill 候選 | 只產出 skill brief；真的要寫成已安裝的 skill，另外用 `skill-creator` |
  | `--workflow [名稱]` | Workflow brief（v5.10.0+） | 只產出 Workflow brief，寫成 🔵 知識卡；不寫 `.claude/workflows/`、不寫腳本、不執行 Workflow |
  | `--status` | 管線狀態 | 各成熟度的數量、過時或重複的經驗、建議的下一步 |
  | `--facts-from <快照或事實檔>` | 接入 session 統計（6.0.0+） | 把 `*insights sessions` 產生的候選事實讀進學習流程 |

- **在哪用**：任何 session。
- **做什麼**：讀 `_learnings.md`、決策日誌、塔台狀態與已完成的工單，找出候選的模式、反模式與重複出現的序列。每個候選都要回答「發生了什麼、為什麼、什麼條件下會再發生、代表什麼通則、以後該怎麼做」才寫入；分成 Tactical、Strategic、Episodic 三區，不確定時寧可放 Tactical 或 Episodic。專案與全域的範圍不清楚時什麼都不寫、先問你。涉及程式碼慣例或視覺規範的候選會加 `[FG-CANDIDATE]` 標記，交給 `ct-fieldguide`。
- **起始版本**：v3.0.0（獨立 skill：v3.1.0；`--playbook`／`--skill`／`--status`：v4.0.0；`--workflow`：v5.10.0；`--facts-from`：6.0.0）
- **權威出處**：`ct-evolve/SKILL.md` § Modes、§ Distillation Gate、§ Promotion Modes、§ Session Evidence
- **相關**：[`*evolve`](#evolve)、[自我學習、Playbook 與 Workflow](/deep/features/learning-playbook-workflow)

### `/ct-insights [global]` {#ct-insights}

- **語法**：`/ct-insights`（本專案）、`/ct-insights global`（跨專案；Codex：`$ct-insights …`）
- **參數**：空白 = 本專案的 `_ct-workorders/`、塔台狀態、決策、學習與 `sprint-status.yaml`；`global` = 全域的專案登記簿與各專案摘要。
- **在哪用**：任何 session。
- **做什麼**：計算狀態分布、週期時間、`BLOCKED`／`PARTIAL` 比例、重試與三振訊號、停滯的工作，偵測好模式、壞模式與原則衝突，依影響與成本排出建議。觀察到的事實與推論分開寫；工單少於三張時說明樣本太小，只給局部觀察。問到「哪些工作適合 Claude Code Workflow」時，只輸出候選，不寫 brief、不執行 Workflow。
- **起始版本**：v3.4.0
- **權威出處**：`ct-insights/SKILL.md` § Scope、§ Analysis Flow、§ Report Rules
- **相關**：[`*insights`](#insights)、[觀測與改進](/deep/features/observability)

### `/ct-fieldguide <子命令>` {#ct-fieldguide}

- **語法與子命令**：

  | 子命令 | 做什麼 |
  |---|---|
  | `init` | 從 `CLAUDE.md`、repo 慣例與代表性的程式碼建立第一版 FIELDGUIDE |
  | `update` | 依最近的工單證據或明確的發現，修補 FIELDGUIDE 的特定章節 |
  | `audit` | 比對 FIELDGUIDE 與實際程式碼，報告不一致、缺漏、過時路徑與技術債 |
  | `audit --debt` | 找出同一個慣例有好幾種互相競爭的實作 |
  | `extract` | 產出結構化的清單，不立刻合併 |
  | `merge` | 把 `extract` 的結果在衝突檢視後合併進目標 FIELDGUIDE |
  | `promote` | 評估專案規則能不能晉升到全域 |
  | `design` | 從程式碼或網址產生、稽核 DESIGN.md |

- **參數**：沒給子命令時，從你的要求推斷最安全的唯讀動作，意圖不清楚時優先 `audit`、不寫入。
- **在哪用**：Worker session。修改量大的情況由塔台開工單交給它。
- **做什麼**：只寫 FIELDGUIDE 與 DESIGN.md，不改產品程式碼（除非工單明說）；寫入型子命令回報改了哪些檔、哪些章節、用了什麼證據，唯讀型的標成「僅稽核／擷取」。
- **起始版本**：v3.5.0（`design`：v3.6.0）
- **權威出處**：`ct-fieldguide/SKILL.md` § Command Routing
- **相關**：[`*fieldguide`](#fieldguide)、[觀測與改進](/deep/features/observability)

### `/ct-help [問題]` {#ct-help}

- **語法**：`/ct-help`、`/ct-help <問題>`（Codex：`$ct-help …`）
- **參數**：可選的自由文字問題，例如「`ct-done` 跟 `ct-exec` 差在哪？」。
- **在哪用**：任何 session。
- **做什麼**：操作手冊——先回答你眼前的問題，給確切的指令、紀錄檔的位置、狀態字的意思；新手只解釋接下來兩三步。**只解釋，不建立也不修改工單**，也不切換成塔台或 Worker。v6.1.0+：可以問〈與 BAT 協作〉：契約 v2、待辦分頁、`U-n`／`A-n` 回答格式、BAT 的 hooks 與 CT 的 hooks 有什麼不同、什麼時候要裝 `bat-hooks` plugin、版本要求。v6.2.0+：也可以問推薦標記、放棄與略過（含批次）、新舊版本搭配、選單的放棄項、Esc 之後怎麼辦、`pending_reminder`。v6.3.0+：也可以問多選怎麼回答、放棄的文字只當原因、新 BAT 搭配 6.2.x 塔台時看到什麼。v6.4.0+：也可以問選單開著時怎麼在待辦分頁作答、被關掉的題為什麼不重開、新 BAT 搭配 6.3.x 塔台時看到什麼。v6.5.0+：也可以問 Antigravity CLI 當 Worker 怎麼裝、怎麼呼叫，以及 Antigravity CLI 塔台（怎麼開、選單、Esc、塔台之間的訊息、Workflow、insights）。v6.5.1+：也可以問選單開出來之前從待辦分頁送出的回答會怎樣（BAT 0.8.2-pre.1）。v6.5.2+：也可以問 BAT 升級後要不要重新開塔台、面板派出的 Worker 的模式與 Windows PowerShell 5.1（BAT `0.8.2-pre.3`）。v6.6.0+：也可以問 `*clear`（收尾清單、和「收工」的差別）、BAT 自動換新怎麼取消與需要的 BAT 版號、context 門檻提醒與 status line 的用量檔。v6.7.0+：也可以問 BMAD v7（`bmad7`、預設仍是 v6、怎麼改用 v7）。v6.8.0+：也可以問題號前綴（怎麼開、顯示長什麼樣、回答兩種寫法都收、BAT 0.8.2-pre.9 以上顯示長形、舊版 BAT 也能用）。
- **起始版本**：v3.1.0（〈與 BAT 協作〉：6.1.0；推薦項、放棄、選單、`pending_reminder`：6.2.0；多選、放棄只當原因：6.3.0；選單開著時作答：6.4.0；Antigravity CLI：6.5.0；選單開出來之前的回答：6.5.1；BAT 升級後的塔台、面板 Worker 的模式、PowerShell 5.1：6.5.2；`*clear`、自動換新、門檻提醒：6.6.0；BMAD v7：6.7.0；題號前綴：6.8.0）
- **權威出處**：`ct-help/SKILL.md` § Command Families、§ User Guidance Patterns；6.1.0 起 § 與 BAT 協作（Working With BAT, v6.1.0+）
- **相關**：[`*help`](#help)、[CT Guide](#control-tower-guide)

### CT Guide（`control-tower-guide`） {#control-tower-guide}

- **語法**：沒有子命令。直接用問的，例如「CT 入門」「塔台教學」「為什麼 Worker 是無狀態的」「斷點 D 是什麼」。
- **在哪用**：任何 session；也可以上傳到 claude.ai 使用（見[安裝 › 在 claude.ai 使用](/install#claude-ai)）。
- **做什麼**：CT 的教科書，解釋**為什麼**這樣設計，不執行指令、不開工單。依問法分三種回應：概念理解（Learning）、實戰查詢（Practical）、比較釐清（Comparison），並畫可點擊的 SVG 圖讓你往下追問。要確切的旗標或設定值時，它會指向 `ct-help` 或 CT 的 reference。
- **版本**：與 CT 同版號發行，獨立安裝，不是 CT 的 8 個 skill 之一。
- **權威出處**：`control-tower-guide/SKILL.md` § Positioning、§ Response modes
- **相關**：[CT Guide Skill](/guide/ct-guide)、[CT Guide 學習路線](/guide/learning-path)

## 塔台內建命令 {#tower}

以下命令只在**進行中的塔台 session** 裡有意義。這 16 個命令依用途怎麼分組，見[功能總覽 › 塔台內建命令](/features#tower)。

<CardTable caption="塔台內建命令、常用參數與起始版本" :columns="['命令', '做什麼', '常用參數與子命令', '起始版本']" :rows="towerRows" />

下表的參數只列常用的；確切拼法與每個子命令的行為見下面各節。

### `*rescan` {#rescan}

- **語法**：`*rescan`
- **做什麼**：執行完整掃描，刷新 `_tower-state.md` 的環境快照。塔台啟動時只在狀態檔不存在、快照空白或超過 7 天時才自動做；其他時候想刷新快照，就手動輸入這個命令。
- **權威出處**：`control-tower/SKILL.md` § Startup Protocol 第 7 步、§ Built-In Commands；`control-tower/references/memory-protocol.md`

### `*config` {#config}

- **語法**：

  ```text
  *config                                   列出所有設定及來源
  *config <選項>                             查看單項設定
  *config <選項> <值>                         修改設定（只影響這個 session）
  *config <選項> <值> --save project          寫進 _ct-workorders/_tower-config.yaml
  *config <選項> <值> --save global           寫進 ~/.claude/control-tower-data/config.yaml
  *config reset                             所有設定重設為預設值（只影響 session）
  *config reset <選項>                       單項重設為預設值（只影響 session）
  *config methodology                       列出 9 個方法論設定鍵與每一層的解析結果（6.0.0 起）
  *config methodology bmad7 --save project  BMAD v7 的專案改用 bmad7（6.7.0 起；要另裝 bmad7-guide）
  *config project-prefix XX --save project  待決、待執行編號與新工單 ID 帶前綴 XX（題號前綴：6.8.0 起）
  *config user_inbox off --save project      不寫待決與待執行清單，回覆結尾照樣重列（6.1.0 起）
  *config pending_reminder on-change --save project   回覆結尾的待決提醒只在清單有變化時印（6.2.0 起）
  *config interactive-prompts off            需求對齊與塔台暫停都改用純文字提問
  *config clear_threshold_pct 0 --save global   關閉 context 門檻提醒（6.6.0 起）
  *config api_credit_worker off --save project   這個專案不用 API 額度 Worker（6.12.0 起）
  *config archive_hint_threshold 0 --save project   這個專案關閉熱區數量提醒（6.15.0 起）
  ```

- **作用域**：session > 專案 > 全域 > 預設，上面的蓋過下面的。值不在範圍內、或選項名稱不存在，會報錯並列出可用選項，不修改。
- **在 BAT 裡**：`auto-session` 的生效值一改，塔台會用新的模式再宣告一次自己的分頁（v6.1.0+ 也帶 `--bat-contract 2`）。
- **全部設定鍵**：

  | 選項 | 值 | 預設 | 說明 |
  |---|---|---|---|
  | `alignment-rounds` | `0`–`5` | `3` | 開單前最少問幾輪；`0` = 關閉強制提問 |
  | `interactive-prompts` | `on`／`off` | `on` | 選項式提問；`off` 退回純文字提問。6.2.0 起範圍擴大到塔台暫停（斷點、合併前確認、Worker 提問升級、塔台自己的提問）：`on` 時先寫待決再開原生選單，選項 1～3 個時最後一定有「放棄（停下等新方向）」、4 個時在「其他」打「放棄」，沒有選項或超過 4 個選項的題目用文字；按 Esc 後該筆照留、下一則回覆提醒並重列，之後仍開選單。Codex 塔台與 BAT 契約不是 `v2` 的分頁自動改用文字；`off` 時需求對齊與暫停都用純文字（見[待辦分頁 › 暫停改開原生選單](/deep/features/bat-todo#menu)）。6.3.0 起多選題（`multi: true`）開可以複選的選單、不加放棄項（在「其他」打「放棄」），用文字提問時多一行「可複選：回 `U-n：A、C`」；同一則回覆既處理回答又要開選單時，確認行（每個回答一段，以「；」分隔）寫進選單第一題的題目開頭、以「剛才的回答：」起頭；確認行超過 4 筆或自由回答需要說明時，這一則不開選單（見[待辦分頁 › 多選](/deep/features/bat-todo#multi)、[確認行](/deep/features/bat-todo#confirm)）。6.4.0 起開暫停選單前的最後一次寫入也寫 `menu_open`（給 BAT 的內部欄位；需求對齊的選單不寫）；選單被 Esc 關掉（你按的或 BAT 代按的）後，沒答的題不重開選單、下一則回覆在確認行之後提醒，新的待決只放新題，說「重問 U-n」才重開；同一則回覆有的題開選單、有的題用文字問（選項超過 4 個或自由回答）時，文字問的題寫進選單第一題的題目，超過 2 題或寫不下時這一則不開選單、全部用文字（見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)）。v6.5.0+：Antigravity CLI 塔台只有開工輸出有 `agent-menu: ok` 才開 agy 的 `ask_question`（多選同樣用它、不加放棄項，在「其他」輸入「放棄」），沒有就用文字範本（見 [Antigravity CLI（agy）](/deep/features/antigravity)）。v6.5.1+：建議分兩步寫——先寫待決並自檢，再另寫 `menu_open`，下一個動作就開選單（寫完 `menu_open` 不再自檢；沒照做不算違規）；選單開出來之前從待辦分頁送出的回答，BAT 0.8.2-pre.1 以上會先保留、等選單開出來再送（選用，見[待辦分頁 › `menu_open` 分兩步寫](/deep/features/bat-todo#menu-open-two-step)、[選單開出來之前送出的回答](/deep/features/bat-todo#menu-early)）。v6.5.2+：被關掉的選單裡寫進題目的文字題也一起提醒；agy 多選的回傳和 Claude Code 同形；`menu_open.opened_at` 取寫入前最後一次取得的系統時間即可（見[待辦分頁 › 被關掉的選單不重開](/deep/features/bat-todo#menu-closed)）。v6.10.1+：建議改回一步——`auto_commit: on` 時先 commit，再用一個 Edit 同時寫待決與 `menu_open`、自檢後立刻開選單（兩步寫法照舊不算違規）；Claude Code 選單每題的 `header` 寫題號（`U-n`，設了前綴寫 `XX-U-n`）（見[待辦分頁 › `menu_open` 的寫入順序](/deep/features/bat-todo#menu-open-two-step)） |
  | `experience-level` | `beginner`／`standard`／`expert` | `standard` | 提示詳細度與引導程度；`beginner` 啟用新手村教學 |
  | `verbose` | `on`／`off` | `on` | 派工摘要的詳細程度 |
  | `auto-session` | `on`／`ask`／`off`／`yolo` | `ask` | 派工後的行為：`on` 靜默開新分頁；`ask` 先問；`off` 只給文字提示；`yolo` 是 `on` 的超集，Worker 自動送出、塔台自主決定下一張。在 BAT 內，生效值也以 `--set-role tower --mode` 宣告給塔台分頁；v6.1.0+ 同一個宣告另帶 `--bat-contract 2`。v6.5.0+：BAT 工作區預設 agent 是 Antigravity CLI 時也能派 Worker（BAT 回傳有 `agentSessionId` 鍵才派；agy 自訂參數不放 `--settings`；yolo 不自動加 `--dangerously-skip-permissions`）；Antigravity CLI 塔台以 `--agent antigravity` 宣告；BAT 不支援 agy 塔台時不要設 `yolo`，啟動面板會印一行警語（見 [Antigravity CLI（agy）](/deep/features/antigravity)）。v6.5.2+：BAT 升級或「保留」接回同一個塔台時 BAT 會還原這個宣告，不必重新宣告（見[待辦分頁 › BAT 重開或升級之後](/deep/features/bat-todo#redeclare)）；BAT `0.8.2-pre.3` 起，面板「▶ 執行」派出、綁定唯一已宣告塔台的 Worker 也帶塔台宣告的模式（見[派工 › 面板「▶ 執行」與受限 Worker](/deep/features/dispatch#panel-run)） |
  | `yolo_max_retries` | `0`–`10` | `3` | 斷點 B 的門檻（Renew 次數或連續 `FAILED` 張數）；`0` = 停用斷點 B |
  | `worker_question_timeout` | `0`–`120`（分鐘） | `30` | yolo Worker 問塔台後最多等多久；逾時以 `BLOCKED` 收尾；`0` = 不等 |
  | `project-prefix` | 2–4 個大寫英文字母，或空 | 空 | 跨專案協調用的工單編號前綴。設了前綴時，Worker 回報、通知、提問一律用含前綴的完整 ID（v5.13.1 起）。6.8.0 起也用在待決、待執行編號的顯示：塔台給你看的文字寫 `XX-U-48`、`XX-A-3`，狀態檔另寫頂層 `id_prefix`、編號欄位照舊短形；設了之後新工單 ID 也帶前綴（原本的作用）（見[待辦分頁 › 題號前綴](/deep/features/bat-todo#prefix)） |
  | `enable_bug_tracking` | `true`／`false` | `true`（6.0.0 起；5.x 為 `false`） | 啟用 BUG 單（`*bug`）；啟用時產生 `_bug-tracker.md` |
  | `enable_plan_tracking` | `true`／`false` | `true`（6.0.0 起；5.x 為 `false`） | 啟用 PLAN 單（`*plan`）；啟用時產生 `_backlog.md` |
  | `enable_experiments` | `true`／`false` | `true`（6.0.0 起；5.x 為 `false`） | 啟用 EXP 實驗單（`*exp`） |
  | `archive_days` | `0`–`365` | `7` | 最終態超過幾天成為歸檔候選；`0` = 立即可歸檔 |
  | `auto_archive_prompt` | `on`／`off` | `off` | `*sync` 結束後是否提示歸檔候選數量 |
  | `archive_hint_threshold` | `0`–`10000`（整數，張） | `300` | 6.15.0 起。熱區數量提醒的門檻：熱區工單多於這個張數、其中可歸檔的也有門檻的三分之一以上（預設 100 張）時，開工面板與 `*clear`／收工 清單各印一行建議執行 `*archive`（不自動執行、不寫待辦清單）；`0` = 關閉。和 `auto_archive_prompt` 互不影響：`auto_archive_prompt: off`（預設）不會關掉它（見 [`*archive`](#archive)） |
  | `bug_review_open_threshold` | `0`–`500` | `20` | v5.13.0 起。熱區未結 BUG 多於這個張數時，`*sync`／`*insights` 印一行提示，建議逐張核對；`0` = 停用這個條件 |
  | `bug_review_stale_days` | `0`–`365`（天） | `30` | v5.13.0 起。有未結 BUG 超過這個天數沒更新時，同上提示；`0` = 停用這個條件 |
  | `customer_acceptance_gate` | `on`／`off` | `off` | v5.13.0 起。客戶驗收不回歸閘：`on` 時會改程式或資料的工單多一段〈相關通過案例〉，Worker 動工前逐案判定，會改變通過案例就停下交你決定。專案進入客戶驗收、有驗收案例表時才開 |
  | `research_interaction` | `true`／`false` | `true` | 研究型工單是否允許 Worker 互動；yolo 下一律不互動、改問塔台 |
  | `research_max_questions` | `1`–`5` | `3` | 研究型工單 Worker 每次提問的上限 |
  | `auto_commit` | `on`／`ask`／`off` | `ask` | 塔台直接處理小變動後的 commit 行為；只對「小且無邏輯變動」的修改生效。v6.9.0 起也管塔台檔（狀態檔、決策日誌、塔台寫的工單等）：`on` 每次回覆結束前 commit 這次寫的塔台檔，`ask`、`off` 平日不逐次 commit、照收工 C6（見[塔台收尾清單 › 塔台檔的 commit](/deep/features/tower-wrapup#auto-commit)） |
  | `auto_commit_format` | 字串模板 | `"chore: {description} ({scope})"` | 塔台自主 commit 的訊息格式。v6.9.0 起塔台檔的 commit `{scope}` 寫 `control-tower` |
  | `worker_max_retries` | `1`–`10` | `3` | Worker 熔斷上限，同一問題連續失敗達此次數即三振 |
  | `worker_strikeout_action` | `block`／`warn` | `block` | 三振後：`block` 強制收尾回報；`warn` 警告、由你決定（yolo 下照 `block`） |
  | `worker_commit` | `required`／`recommended`／`off` | `required` | Worker 收尾的 commit 政策；`ct-done` 也依此檢查 |
  | `worker_auto_close` | `off`／`done` | `off` | `done` = 工單 `DONE` 且不 Renew、收單確認後請 BAT 回收 Worker 分頁 |
  | `worker_close_delay` | `0`–`300`（秒） | `10` | 回收前的延遲；期間只有你在該分頁的輸入會取消回收 |
  | `workflow_integration` | `off`／`ask`／`on` | `on` | Claude Code Workflow 的整合強度：`off` 不建議也不授權；`ask` 每次授權前問你；`on` 知識卡到 ⭐ 之前問你。v6.5.0+：有授權的工單派工送 `--agent claude-cli`（Codex、Antigravity CLI 不支援 Workflow）；Antigravity CLI 塔台不適用 |
  | `methodology` | `auto`／`none`／adapter id | `auto` | 6.0.0 起。主方法論，沒有個別指定的層都跟它；`auto` = 與 5.x 相同（見[方法論轉接](/features#methodology)）。v6.5.0+：負責某一層的 adapter 沒列 `antigravity` 時（例 pstack），這張工單不派給 agy Worker。v6.7.0+：值可以寫 `bmad7`（BMAD v7，要另裝 `bmad7-guide`，例 `*config methodology bmad7 --save project`）；`auto` 永遠不選 `bmad7`，遇到有 v7 標記的 repo（含 v6→v7 遷移中）→ 派工摘要警告、這張工單不帶方法論（見 [BMAD v7](/features#bmad7)） |
  | `methodology_planning` | `inherit`／`none`／adapter id | `inherit` | 6.0.0 起。規劃層交給哪個 adapter |
  | `methodology_execution` | `inherit`／`none`／adapter id | `inherit` | 6.0.0 起。執行層 |
  | `methodology_review` | `inherit`／`none`／adapter id | `inherit` | 6.0.0 起。審查層 |
  | `methodology_verification` | `inherit`／`none`／adapter id | `inherit` | 6.0.0 起。驗證層 |
  | `methodology_delivery` | `none`／adapter id | `none` | 6.0.0 起。交付層（不接受 `inherit`）；`none` = 不開 PR、不發布、不開分支 |
  | `methodology_subagent_writes` | `deny`／`per-workorder` | `deny` | 6.0.0 起。方法論自己開的寫入型子代理怎麼處置 |
  | `methodology_guard` | `warn`／`block`／`off` | `warn` | 6.0.0 起。派工前的方法論注入／衝突檢查；`warn` = 自動在工單加〈方法論邊界〉段 |
  | `methodology_adapters_path` | 路徑／空 | 空 | 6.0.0 起。額外的 adapter 搜尋路徑（一個；相對路徑以 repo 根目錄為準） |
  | `user_inbox` | `on`／`off` | `on` | 6.1.0 起。BAT ↔ CT 契約 v2 的待決與待執行清單：`on` = 塔台把要你決定（`awaiting_user`）與要你執行（`user_actions`）的事寫進 `_tower-state.md` frontmatter，BAT 的「待辦」分頁可以顯示；`off` = 不寫這兩個清單，退回 6.0.x 寫法（只在終端輸出、待執行的項目照舊放 `todo`）；`bat_contract`、`ct_version`、`reminders` 與每次回覆結尾的重列照舊（見[待辦分頁](/deep/features/bat-todo#user-inbox)）。6.2.0 起能力旗標 `inbox_features` 不受 `off` 影響、每次照寫；在終端回 `U-n：放棄`、`A-n：略過` 一樣有效。6.3.0 起 `inbox_features` 多了 `multi`（`["recommended", "dismiss", "multi"]`）；在終端回多選 `U-n：A、C` 一樣有效。6.4.0 起 `inbox_features` 多了 `menu`（`["recommended", "dismiss", "multi", "menu"]`），開暫停選單前另寫 `menu_open`；`off` 時沒有待決清單，也不寫 `menu_open` |
  | `pending_reminder` | `every`／`on-change` | `every` | 6.2.0 起。回覆結尾 `⏸ 待你決定／🙋 待你執行` 那一行的頻率：`every` = 有待決時每則回覆都印（與 6.1.x 相同）；`on-change` = 只在 session 第一則回覆、清單新增項目、你問待決或下 `*sync`、暫停選單被 Esc 關掉後的下一則回覆印。狀態檔清單、BAT 待辦分頁、暫停訊息與選單不受影響；對話被壓縮後可能多提醒一次（見[待辦分頁 › 提醒頻率](/deep/features/bat-todo#pending-reminder)） |
  | `clear_threshold_pct` | `0`，或 `5`–`95`（整數，%） | `25` | 6.6.0 起。context 門檻提醒的門檻：塔台讀得到自己的 context 用量（你的 status line 寫的 `ctx-bridge/1` 用量檔）而且已用 ≥ 門檻時，在收單後或 `*sync` 結束時建議一次換新（只建議，不換新；同一個 session 之後每多 20 個百分點最多再提醒一次）；`0` = 關閉，而且優先於 BAT；不是 `0` 時，BAT（`0.8.2-pre.5` 起）回報了自己的門檻設定就以 BAT 為準，`*config` 的來源欄寫「BAT 設定」；只有 Claude Code 塔台。塔台讀，Worker 不讀（見[塔台收尾清單 › context 門檻提醒](/deep/features/tower-wrapup#threshold)） |
  | `api_credit_worker` | `auto`／`ask`／`off` | `auto` | 6.12.0 起。這個專案的塔台要不要派 API 額度 Worker（BAT 在「API 額度」分頁用 `claude -p` 跑、扣 API 附送額度）：`auto` = 跟著 BAT 設定的「自動判斷使用 API 額度」開關（BAT 預設停用，所以預設零變化）；`ask` = 每個塔台 session 只問一次；`off` = 不讀 BAT 的 `apiCreditWorker`，一律訂閱 Worker（例：客戶專案）。BAT 沒有回報 `apiCreditWorker` 時不論設什麼都是訂閱。可設在 global 與 project 層；`*config` 顯示值與來源，`ask` 時另顯示本 session 的答覆。塔台讀，Worker 不讀（見 [API 額度 Worker › 兩層開關](/deep/features/api-credit-worker#switches)） |

  Worker 只會讀 `worker_max_retries`、`worker_strikeout_action`、`worker_commit` 與 `experience-level` 這類調諧參數；`worker_auto_close`、`worker_close_delay` 雖然以 `worker_` 開頭，卻是塔台收單時讀的。

  `_tower-config.yaml` 另有 `gp-prefix`（Playbook 的 GP 編號前綴），但它不是 `*config` 選項，所以不在上表；定義與未設定時的 fallback 見 `multi-tower-protocol.md` § `gp-prefix` 設定（唯一權威定義）。

- **起始版本**：v3.2.0（各選項的版本見權威出處）
- **權威出處**：`control-tower/references/tower-config.md` § `*config` 命令、§ 可用選項、§ 作用域與持久化、§ 方法論設定鍵（6.0.0 起）；`user_inbox` 的欄位規則見 `memory-protocol.md` § 契約 v2 欄位；6.2.0 起 `interactive-prompts` 在塔台暫停時的問法見同一處〈暫停的提問方式〉，`pending_reminder` 見 `control-tower/SKILL.md` § Output Style；6.3.0 起多選題的選單與確認行也在〈暫停的提問方式〉；6.4.0 起 `menu_open`、被關掉的選單不重開、文字問的題寫進選單題目也在同一處（沒有新設定鍵）；6.6.0 起 `clear_threshold_pct` 的有效值與預設見 `tower-config.md` § 可用選項，提醒本身見 `session-wrapup.md` § context 門檻提醒，BAT 的門檻值見 `auto-session.md` § 塔台換新對話（`--new-conversation`）第 6 點；6.12.0 起 `api_credit_worker` 見 `tower-config.md` § `api_credit_worker`（判斷表與派工見 `auto-session.md` § API 額度 Worker）
- **相關**：[功能總覽 › 設定](/features#config)（四層覆蓋的概念）

### `*help` {#help}

- **語法**：`*help`、`*help <主題>`
- **主題**：`commands`（所有指令的用途與使用位置）、`workflow`（日常開發、中斷恢復、Sprint 結束）、`config`（設定與持久化）、`workorder`（工單生命週期與狀態流轉）、`status`（紀錄在哪裡）、`tips`（怎麼表達需求、確認理解）、`methodology`（adapter 是什麼、怎麼看與改方法論設定；6.0.0 起）。
- **做什麼**：不帶參數時顯示精簡的指令速查；帶主題時在塔台 session 裡回答，**不切換角色**，回答完繼續塔台的工作。完整的使用指南用 [`/ct-help`](#ct-help)。
- **起始版本**：v3.2.0
- **權威出處**：`control-tower/references/tower-config.md` § `*help` 命令

### `*sync` {#sync}

- **語法**：`*sync`
- **做什麼**：列出所有工單（6.15.0 起含帶前綴的 `<前綴>-T*.md`、只算工單本體，報告附檔不算；與開工時、熱區數量提醒同一個數法），讀每張的 metadata，交叉比對**塔台記憶、工單檔、`sprint-status.yaml`** 三方，以工單檔為唯一事實來源修正差異，顯示同步摘要。啟用了 BUG／PLAN 時一併掃描並重建 `_bug-tracker.md` 與 `_backlog.md`；不掃冷區。`auto_archive_prompt: on` 時，結尾提示歸檔候選數量。
- **v5.13.0 起多做的事**（都只多印一行，不阻擋）：
  - 量熱檔大小（`_tower-state.md`、`_decision-log.md`、`_bug-tracker.md`、`_backlog.md` 等，以及熱區單據檔），超過 400 KB 預算或 BAT 的 512 KiB 讀檔上限時提示，並指出怎麼收斂（見[觀測與改進 › BAT 塔台面板為什麼會空](/deep/features/observability#bat-panel)）。v6.11.0+：沿用開工時的預算級別、不另查，提示行帶出是哪一級（BAT 回報上限時預算例 3 MiB；未回報時照舊 400 KB；見[觀測與改進 › 兩級預算](/deep/features/observability#budget-tiers)）。v6.16.0+：`_tower-state.md`、`_decision-log.md` 另與塔台讀取預算（200 KB、400 KB）取小，不論 BAT 回報多大的上限，超過就提示（例「超過塔台讀取預算 400 KB」；見[觀測與改進 › 塔台讀取預算](/deep/features/observability#tower-read-budget)）。
  - 啟用 BUG 追蹤時，未結 BUG 張數或久未更新的天數超過門檻（`bug_review_open_threshold`、`bug_review_stale_days`），就建議照結案判準逐張核對（見 [BUG 結案判準](/deep/features/record-types#bug-closing)）。
  - 決策日誌的格式驗證多檢查 BAT 讀不讀得到（表頭 `ID`、每列以 `|` 開頭與結尾、標題格式）和檔案大小。
  - 索引格式照新規則重建；舊索引在下一次 `*sync` 時換成新格式。塔台改了 BUG／PLAN 狀態，同一批就重建索引，不等下一次 `*sync`。
- **v6.0.2+：frontmatter 自檢（只回報）**：同步流程的第 6 步對熱區（`_ct-workorders/` 的 `*.md`，不含 `_archive/`）跑 `check-frontmatter.py`，有解析失敗的檔就在同步摘要列出檔名、行號、問題類型，建議「把該值整個加引號」；不自動修、不阻擋 `*sync`，輸出不含檔案原文（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **v6.2.0+：待決完整列出**：有待決或待執行項目時，回覆結尾完整列出（`pending_reminder: on-change` 也一樣，見 [`*config`](#config)）。
- **v6.4.0+：自檢另報重複的鍵**：第 6 步的 frontmatter 自檢另列出同一層重複的鍵（`duplicate-key`，鍵名與兩處行號），照舊只回報、不修、不阻擋；處理方式是把兩段合成一個鍵（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **v6.5.2+：自檢另報縮排錯誤與可疑的鍵名**：另報 `bad-indent`（縮排比已有值的鍵深）與 `plain-key-suspicious`（鍵名含連續空白或「 - 」），只寫行號，照舊只回報、不修、不阻擋（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **v6.8.0+：自檢另報題號前綴與空清單**：狀態檔頂層 `id_prefix` 寫錯（`v2-id-prefix`）或寫在 `next_ids` 底下（`v2-id-prefix-misplaced`）照舊只回報；`v2-id-prefix-ignored`（有 `id_prefix` 但 `inbox_features` 沒有 `prefix`）與 `v2-empty-list`（清單寫成 `[]`）只是提示（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **v6.10.0+：自檢另報工單的產出文件**：第 6 步的 frontmatter 自檢另報工單的 `deliverables`（錯誤：形狀、路徑、長度、`series` 格式、不認得的鍵）與 `deliverables-empty-list`（提示：寫成 `[]` 或空值），照舊只回報、不修、不阻擋（見[工單系統 › 自檢新代碼](/deep/features/work-orders#deliverables-check)）。
- **v6.6.0+：結束時的門檻提醒**：同步結果摘要之後，塔台讀得到自己的 context 用量而且超過門檻（`clear_threshold_pct`，或 BAT 的門檻設定）時，建議換新一次：「適合換新對話，說 *clear 我就收尾」。只建議、不跑收尾清單、不說「可以 clear」；只有 Claude Code 塔台，讀不到用量就什麼都不說（見[塔台收尾清單 › context 門檻提醒](/deep/features/tower-wrapup#threshold)）。
- **起始版本**：v3.2.0（多類型掃描：v4.0.0；大小提示、未結 BUG 提示：v5.13.0；frontmatter 自檢：6.0.2；待決完整列出：6.2.0；自檢報重複的鍵：6.4.0；自檢報縮排錯誤與可疑的鍵名：6.5.2；結束時的門檻提醒：6.6.0；自檢報題號前綴與空清單：6.8.0；自檢報工單的產出文件：6.10.0；塔台讀取預算：6.16.0）
- **權威出處**：`control-tower/references/work-order-system.md` § sprint-status.yaml 同步；`control-tower/references/bug-plan-system.md` § 索引格式、§ 未結 BUG 清理提示；`control-tower/references/decision-log-system.md` § 格式驗證；`control-tower/references/memory-protocol.md` § BAT 塔台面板讀取契約 › 大小預算；`control-tower/references/archive-system.md` § 與 `*sync` 的協作；6.0.2 起 `control-tower/references/work-order-system.md` § 主方法論 tracker 同步 › 同步流程（第 6 步）；6.6.0 起 `control-tower/references/session-wrapup.md` § context 門檻提醒（結束時的門檻提醒）

### `*clear` {#clear}

- **語法**：`*clear`。也可以直接說「準備 clear」「換新對話」（clear 出口）或「收工」「收尾」（收工出口）；「收工 push」＝收工並在 commit 之後 push；「等 T#### 回報後再 clear」＝帶前置條件。
- **做什麼**：換新對話或收工前的收尾清單。C0～C6 擋住（你的前置條件、背景子代理與 Workflow 都已回報、決策與待決落檔、交接回查正本、討論到一半的方向與口頭偏好落檔、`_tower-state.md` 更新並自檢、塔台檔 commit），S1 不擋（6.16.0 起：本 session 的〈立即待辦〉紀錄原文搬到 `_ct-workorders/_archive/tower-state/`、原處折成一行摘要，做不到時寫一行原因，見[〈立即待辦〉與收工封存](/deep/features/tower-wrapup#s1)），W1～W5 只提示（進行中的工單、未答的 Worker 提問與待決、本機領先 origin 的 commit 數、context 用量，以及 6.15.0 起的熱區數量提醒）；每一項一行「✅／❌＋證據」，塔台能補的先補再重跑。擋住項全過才說「可以 clear」（下面接 `/clear`、`/control-tower` 兩行；Codex、Antigravity CLI 塔台是開新對話後輸入啟動指令）或「可以收工」（不印 `/clear`、不呼叫 BAT）。前置條件還沒滿足時只回一行、不跑後面任何一項。
- **在 BAT 裡**：Claude Code 塔台、BAT `0.8.2-pre.5` 以上並在 BAT 設定開啟自動換新時，清單全過後交給 BAT 倒數換新（`--new-conversation --now`）；倒數期間在塔台分頁打任何字，或按倒數橫幅的「取消」，都會取消。其他情況一律印手動兩行、不重試。
- **不是 git repo 的專案**（6.7.0 起）：專案資料夾不是 git repo 時，C6 改成列出本次寫過的塔台檔（路徑＋大小或修改時間）與驗證證據，仍是擋住項，列不出來就不通過；W3 寫「不是 git repo」，收工出口不 push（見[不是 git repo 的專案](/deep/features/tower-wrapup#non-git)）。
- **塔台檔的 commit**（6.9.0 起）：平日的塔台檔 commit 由 `auto_commit` 管。`on` 時每則回覆結束前已經 commit，C6 通常只剩收尾這次寫的檔；`ask` 在 C6 一起 commit（不另外再問）；`off` 在 C6 列出待 commit 的檔、不通過。commit 失敗不重試，一行照實回報（見[塔台檔的 commit](/deep/features/tower-wrapup#auto-commit)）。
- **專案擴充**：`_ct-workorders/_local-rules.md` 可以加「收尾檢查」條目（額外的檢查項、專案自訂的待決清單），只能加、不能取消或放寬 C0～C6。6.7.0 起：本地規則裡含「收工」字樣的流程是外層，CT 清單放在它的最後一步。
- **不做**：塔台自己覺得該換新時只說「適合換新對話，說 *clear 我就收尾」，不跑清單、不說「可以 clear」；context 門檻提醒也只建議、不換新。
- **起始版本**：v6.6.0（BAT 自動換新：BAT `0.8.2-pre.5` 起；不是 git repo 的專案、收工流程外層：6.7.0；塔台檔的 commit 歸 `auto_commit`：6.9.0；S1 收工封存：6.16.0）
- **權威出處**：`control-tower/references/session-wrapup.md`（唯一權威）；6.16.0 起 S1 的封存規則在 `control-tower/references/memory-protocol.md` § 標準區段結構〈段落上限與收工封存〉；BAT 自動換新 `control-tower/references/auto-session.md` § 塔台換新對話（`--new-conversation`）
- **相關**：[塔台收尾清單 `*clear` 與 context 門檻提醒](/deep/features/tower-wrapup)、[`*sync`](#sync)、[`*config`](#config)

### `*pause [原因]` {#pause}

- **語法**：`*pause [原因]`，例如 `*pause 正式版的登入 API 回 500`
- **做什麼**：不管塔台正在說什麼，立刻：凍結進行中的工單（狀態改成 `PAUSED`，記下原因與時間）→ 記進 `_tower-state.md` → 評估緊急任務的範圍與要不要另開分支 → 開一張標成 `URGENT` 的緊急工單 → 把原工單排進回歸佇列。在 yolo 派工前的緩衝時間裡輸入，也能手動介入。v5.13.0 起，寫 `_tower-state.md` 時同一次寫入更新檔頭的機器可讀摘要，BAT 指揮塔總覽跟著更新。
- **起始版本**：v3.2.0
- **權威出處**：`control-tower/references/interrupt-protocol.md` § 中斷協議

### `*resume [工單編號]` {#resume}

- **語法**：`*resume`（自動找最近一張 `PAUSED` 工單）、`*resume T0005`（恢復指定工單）
- **做什麼**：把暫停的工單接回來，並顯示當時的上下文摘要。v5.13.0 起，清除 `_tower-state.md` 的暫停紀錄時同一次寫入更新機器可讀摘要。
- **起始版本**：v3.2.0
- **權威出處**：`control-tower/references/interrupt-protocol.md` § HOTFIX 完成後恢復（`*resume`）；`control-tower/references/memory-protocol.md` § 機器可讀摘要（YAML frontmatter）

### `*bug` {#bug}

- **語法**：`*bug [標題]`，例如 `*bug 登入頁面白屏`
- **前提**：`enable_bug_tracking: true`（6.0.0 起是預設值）。沒啟用時，回報 bug 照一般工單（`T####`）處理。
- **做什麼**：互動登記 BUG 單 `BUG-###-<描述>.md`。最少要有標題、嚴重度與現象（預期與實際行為）；塔台會用選項問嚴重度、能不能重現、有沒有替代做法，並關聯相關工單。
- **起始版本**：v4.0.0
- **權威出處**：`control-tower/references/bug-plan-system.md` § BUG 單據

### `*plan` {#plan}

- **語法**：`*plan [標題]`，例如 `*plan 重構 API 層`
- **前提**：`enable_plan_tracking: true`（6.0.0 起是預設值）。
- **做什麼**：登記規劃或想法 `PLAN-###-<描述>.md`。最少要有標題與一句話的動機；塔台會問優先級與類型（功能想法、技術改善、架構調整、其他）。
- **起始版本**：v4.0.0
- **權威出處**：`control-tower/references/bug-plan-system.md` § PLAN 單據

### `*exp` {#exp}

- **語法**：`*exp [描述]`，例如 `*exp 嘗試 WebSocket`
- **前提**：`enable_experiments: true`（6.0.0 起是預設值）。
- **做什麼**：登記實驗單 `EXP-<TOPIC>-###-<描述>.md`（每個 TOPIC 各自編號）。最少要有 TOPIC 名稱與一句話的實驗假設；塔台會引導你在獨立的 git worktree 裡做實驗。實驗的狀態是 `EXPLORING` → `CONCLUDED` 或 `ABANDONED`。
- **起始版本**：v4.0.0
- **權威出處**：`control-tower/references/bug-plan-system.md` § EXP 實驗單據

### `*archive` {#archive}

- **語法**：

  | 語法 | 行為 |
  |---|---|
  | `*archive` | 掃描熱區 → 列出候選 → 確認後批次 `git mv` 到 `_archive/` |
  | `*archive --dry-run` | 只列出候選，不執行 |
  | `*archive T0001` | 強制歸檔指定單據（跳過天數與引用檢查） |
  | `*archive --search <關鍵字>` | 在冷區搜尋已歸檔的單據 |
  | `*archive --restore T0001` | 從冷區取回到熱區 |

- **做什麼**：最終態、而且超過 `archive_days` 天的單據才是候選；還被進行中的單據引用的會被豁免。工單的最終態是 `DONE`、`FIXED`、`FAILED`、`ABANDONED`、`PARTIAL`（`ABANDONED` 6.15.0 起才列入，之前這類工單永遠不會成為候選；`PARTIAL` 歸檔前要先覆核）。
- **帶前綴的工單**（6.16.0 起寫明）：`<前綴>-T####-*.md` 也搬到 `_archive/workorders/`，檔名照舊。
- **熱區數量提醒**（6.15.0 起）：熱區工單數 N 多於 `archive_hint_threshold`（預設 `300`），而且其中的候選數 M 有門檻的三分之一以上（預設 `100`）時，塔台在兩個時機各印一行建議，不自動執行、不開選單、不寫進待辦清單：
  - **開工**：塔台狀態面板在「立即待辦」之前印「📦 熱區已有 N 張工單，其中 M 張可歸檔；建議執行 *archive，減少掃描範圍與 token 消耗。」，同一個 session 只判斷一次。
  - **`*clear`／收工**：收尾清單的 W5 重新數一次，只提示、不影響「可以 clear」「可以收工」（見 [`*clear`](#clear)）。
  - **N 怎麼數**：熱區根目錄的 `T*.md` 與帶前綴的 `<前綴>-T*.md`，只算工單本體：frontmatter `schema_kind` 不是 `workorder` 的報告附檔、沒有 frontmatter 的檔不算。開工時與 `*sync` 第 1 步也改用這個數法（之前只列 `T*.md`）。
  - **M 怎麼數**：照歸檔的既有規則——最終態（`PARTIAL` 要先覆核，不算）、完成超過 `archive_days` 天（看 `completed_at`，沒有就看 `created_at`）、沒有被進行中工單或塔台狀態檔的起手式、待處理事項、進度快照提到（6.16.0 起不再讀從來沒有定義的 `pinned_items`；要留在熱區的單據寫進 § ⏳ 待處理事項或 § 📊 進度快照）。跨專案工單要看對方，提醒不檢查，所以 M 可能比 `*archive --dry-run` 列出的多一點；確切清單以 `*archive --dry-run` 為準。
  - 已結案的工單只讀 frontmatter，只有進行中工單讀全文，一次批次讀完；Claude Code、Codex、Antigravity CLI 塔台都照得做。
  - 關閉：`archive_hint_threshold: 0`。和 `auto_archive_prompt` 互不影響（後者仍只管 `*sync` 結尾的提示）。
- **起始版本**：v4.0.0（熱區數量提醒、`ABANDONED` 列入工單最終態：6.15.0；帶前綴工單的歸檔位置、移除 `pinned_items` 豁免：6.16.0）
- **權威出處**：`control-tower/references/archive-system.md` § `*archive` 命令；6.15.0 起 § 熱區數量提醒（唯一權威）、§ 最終態與日期欄位來源；`control-tower/references/tower-config.md` § 可用選項（`archive_hint_threshold`）

### `*evolve` {#evolve}

- **語法**：

  | 語法 | 行為 |
  |---|---|
  | `*evolve [主題]` | 從最近的工單萃取學習，寫入 `_learnings.md` |
  | `*evolve --playbook [名稱]` | 從驗證過（🟢 以上）的學習晉升成 Playbook，寫入 `_playbooks/`；會先問寫到專案還是全域 |
  | `*evolve --skill [名稱]` | 只產出 skill brief，提示你用 `skill-creator` 把 Playbook 永久化 |
  | `*evolve --status` | 顯示知識成熟度統計面板 |

- **起始版本**：v3.2.0（`--playbook`／`--skill`／`--status`：v4.0.0）
- **權威出處**：`control-tower/references/playbook-engine.md` § `*evolve` 擴展子命令；`control-tower/references/self-learning-core.md`

#### `*evolve --workflow [名稱]` {#evolve-workflow}

- **做什麼**：轉交給 [`/ct-evolve --workflow`](#ct-evolve)：只產 Workflow brief 與 🔵 知識卡，不寫 `.claude/workflows/`、不執行 Workflow。塔台不另做一套。
- **起始版本**：v5.11.0
- **權威出處**：`control-tower/references/playbook-engine.md` § `*evolve` 擴展子命令；`ct-evolve/SKILL.md` § Promotion Modes

### `*insights` {#insights}

- **語法**：`*insights`
- **做什麼**：在塔台角色裡，依 session 與工單歷史做有證據的使用模式分析，不離開塔台。完整報告用 [`/ct-insights`](#ct-insights)。v5.13.0 起，未結 BUG 超過門檻時，報告也帶和 `*sync` 同一行的清理提示。v6.1.1+：讀的 session 紀錄目錄預設跟隨 `CLAUDE_CONFIG_DIR`（設了就讀 `$CLAUDE_CONFIG_DIR/projects`，沒設時 `~/.claude/projects`；塔台收單寫的用量快照也一樣），命令列明確給的位置優先。v6.5.0+：Antigravity CLI 的塔台與 Worker 不統計。v6.12.0+：`*insights sessions` 沒給 `--project` 時，自動納入 BAT `.bat-worktrees` 的 worktree 專案目錄（隔離派工的 session），stderr 印納入的目錄數；給了 `--project` 時不變（見 [`*insights sessions`](#insights-sessions)）。
- **起始版本**：v3.4.0
- **權威出處**：`control-tower/SKILL.md` § Built-In Commands；`ct-insights/SKILL.md` § Scope；`control-tower/references/bug-plan-system.md` § 未結 BUG 清理提示；6.1.1 起 `ct-insights/references/analysis-rules.md`（`ct-session-stats.py` 的參數說明）

#### `*insights workflow [T#### …]` {#insights-workflow}

- **語法**：`*insights workflow`、`*insights workflow T0123 T0124`
- **做什麼**：執行 `ct-insights` 附帶的預篩腳本，做排除守門（不適合用 Workflow 的直接排除；重複出現在工單之間的序列建議改成 Playbook）與附證據位置的按需提示。**只提示，不標記也不修改工單**；提示仍要人工複核。塔台要把 Workflow 授權寫進工單之前，還要先看 `workflow_integration` 的設定。
- **起始版本**：v5.11.0
- **權威出處**：`ct-insights/references/analysis-rules.md` § 預篩腳本：排除守門與按需提示（v5.11.0+）；`control-tower/references/workflow-engine.md` § `workflow_integration` 的行為（v5.11.0+）

#### `*insights sessions [T#### …]` {#insights-sessions}

- **語法**：`*insights sessions`、`*insights sessions T0123 T0124`、`*insights sessions --since 2026-11-01`
- **做什麼**：讀 Claude Code 留在本機的 session 紀錄，依工單彙總 token 用量與估算成本；工單的 `session_ids`（Worker 收尾時寫、塔台收單時補記）讓原始紀錄清掉之後仍對得上工單。**只讀**，不改工單。產生的候選事實可以用 [`/ct-evolve --facts-from`](#ct-evolve) 接進學習流程。只支援 Claude Code。v6.1.1+：讀的 session 紀錄目錄預設跟隨 `CLAUDE_CONFIG_DIR`（見 [`*insights`](#insights)）。v6.5.0+：不統計 Antigravity CLI 的 session（工單 `session_ids` 照寫、統計時略過；不讀 agy 的 `log/`、`brain/`）。v6.12.0+：沒給 `--project` 時自動納入隔離派工的 worktree 專案目錄（BAT 把隔離工單的 worktree 放在 `<上層>/.bat-worktrees/<目錄名>/<T####>`；只用整串比對，名稱開頭相同的別的 repo 不會被收進來），以前會漏算這些 session；給了 `--project` 時不變，同一個 session id 只算一次。v6.13.0+：報告列出未計價的模型與各自的 token 數（`source.unpriced_models`），塔台與其他 session 的合計也帶 `unpriced_tokens`；Claude Haiku 5.5 的長 prompt request（prompt 超過 100,000 token）逐 request 用長 prompt 價計算。
- **起始版本**：6.0.0
- **權威出處**：`ct-insights/references/analysis-rules.md` § Session 用量統計；`ct-exec/SKILL.md` § Phase 4 › Session id

#### `*insights tools` {#insights-tools}

- **語法**：`*insights tools`、`*insights tools --all-projects`、`*insights tools --keep bmad-guide`、`*insights tools --since 2026-10-06 --until 2026-11-05`
- **做什麼**：用本機 Claude Code 的 session 紀錄，找出每一輪都載入、卻很少或從來沒用到的 skill、plugin、MCP server、agent 類型與內建工具，依工單類型分組，每項寫明層級（專案、使用者、claude.ai 帳號）與要改的設定。**只建議、不改設定**；套用與否由你決定，改完開新 session 才生效。v6.1.1+：讀的 session 紀錄與使用者設定位置預設跟隨 `CLAUDE_CONFIG_DIR`（設了就讀 `$CLAUDE_CONFIG_DIR/projects`、`$CLAUDE_CONFIG_DIR`、`$CLAUDE_CONFIG_DIR/.claude.json`，沒設時 `~/.claude/…`）；報告裡顯示的設定位置字串（例 `~/.claude/settings.json`）照舊。v6.5.0+：不出 Antigravity CLI 的工具清單建議。v6.16.0+：CT skill 的同步副本（claude.ai 同步的 `anthropic-skills:<名稱>`，與同步 plugin 形式 `<名稱>:<名稱>`，例 `ct-exec:ct-exec`）視為同一個 skill：有本體時只列在「同名重複」，不再列成「沒用到、建議停用」；沒有本體可配對時不建議。重複表另寫同步 plugin 的關法（`enabledPlugins` 寫 `"<名稱>@synced": false`）。
- **起始版本**：6.0.0（同步副本只列重複：6.16.0）
- **權威出處**：`ct-insights/references/analysis-rules.md` § 工具清單建議

### `*fieldguide` {#fieldguide}

塔台只做**讀取與分析**，不直接寫 FIELDGUIDE.md；需要改檔的都開成工單，交給 `/ct-fieldguide` 在 Worker session 執行。

| 子命令 | 什麼時候 | 塔台做什麼 | 產出 |
|---|---|---|---|
| `scan [N]` | 事後 | 讀最近 N 張（預設 5）已完成工單的回報區，提取 coding 標準候選 | 更新工單 → `/ct-fieldguide update` |
| `add [主題]` | 日常 | 互動式把你的判斷整理成決策樹 | 更新工單 → `/ct-fieldguide update` |
| `audit [模組]` | 主動盤點 | 確認範圍，比對 FIELDGUIDE 與實際程式碼 | 盤點工單 → `/ct-fieldguide audit` |
| `init` | 新專案 | 偵測全域種子與技術棧 | 初始化工單 → `/ct-fieldguide init` |
| `debt [主題]` | 技術債 | 找出同一議題有多種做法的地方 | 盤點工單 → `/ct-fieldguide audit --debt` |
| `design` | 視覺規範 | 檢查 DESIGN.md 狀態，建議下一步 | 狀態報告，或工單 → `/ct-fieldguide design` |
| `design generate` | 視覺規範 | 產生從程式碼擷取 DESIGN.md 的工單 | 擷取工單 → `/ct-fieldguide design` |
| `design check` | 一致性 | 快速比對 DESIGN.md 與程式碼 | 差異報告 |

- **起始版本**：v3.5.0（`design` 系列：v3.6.0）
- **權威出處**：`control-tower/references/fieldguide-commands.md` § 命令總覽

### `*import` {#import}

- **語法**：

  | 語法 | 行為 |
  |---|---|
  | `*import rule` | 互動式新增一條本地規則：讀取現有 → 衝突分析 → 確認 → 寫入 |
  | `*import playbook` | 互動式新增 Playbook，流程同上 |
  | `*import --from <檔案>` | 從指定檔案匯入（草稿，或另一個專案的 `_local-rules.md`） |
  | `*import --check` | 查看目前設定狀態（本地規則與學習紀錄概覽） |
  | `*import --fix` | 修正格式錯誤，保留內容 |

- **做什麼**：安全地合併 local rules、Playbook 與設定；有一組不可覆寫的硬限制。`*import` 管規則與學習紀錄，`*config` 管執行時的設定。
- **起始版本**：v4.0.0
- **權威出處**：`control-tower/references/safe-import.md` § 命令語法、§ 安全原則（硬限制）

### `*onboard` {#onboard}

- **語法**：`*onboard`（可以重複執行）
- **做什麼**：塔台切換成工作流程教練，用問答探索 5 個主題：Git 工作習慣、哪些小事不需要開工單、Worker 工單結束後的 Git 行為、遇到不清楚的問題怎麼辦、塔台與 Worker 的邊界；最後產出個人化的 `_local-rules.md`，透過 `*import` 安全合併。
- **起始版本**：v4.0.0
- **權威出處**：`control-tower/references/onboarding.md`

## 對話慣用語 {#phrases}

這些不是指令，而是 CT 會辨認的固定說法。

### yolo 中斷詞 {#yolo-stop}

- **說法**：在塔台 session 裡單獨輸入 `停`、`stop` 或 `abort`（整則訊息只有這個詞，不分大小寫）。
- **效果**：塔台顯示 `🛑 YOLO PAUSED — 使用者中斷`，擱置下一張派工，等你的指令。這是你主動觸發的，**不算斷點**，也不佔 `yolo_max_retries` 的次數。
- **另外**：yolo 每次派下一張之前，會先顯示派工面板並等 1–2 秒，讓你有時間按 Ctrl+C 或輸入 `*pause` 介入。
- **權威出處**：`control-tower/references/yolo-mode.md` § 使用者中斷（非斷點）、§ 派發下一張時的回報面板

### Renew 觸發詞 {#renew}

- **說法**：塔台在工單裡加了「塔台補充（Renew #N）」之後，回到**原本的 Worker 分頁**說「重讀工單」「renew」「塔台有新指示」或「工單已更新」。
- **效果**：Worker 重讀工單，只讀最新的那一段 Renew，向你確認補充內容與新指示後接著做，不重置已完成的工作，收尾時在回報區記下 Renew 歷程。在原分頁繼續時，塔台不會回收這個分頁。
- **權威出處**：`control-tower/references/research-workorder.md` § Renew 機制（F-07）

### 回報字串 {#report-strings}

Worker 收尾時送回塔台的是固定的一行，前面是工單的**完整 ID**。下表的 `T####` 代表訊息的種類，實際送的是收到的那個 ID，設了前綴就含前綴（例 `CP-T0113 完成`）；v5.13.1 起 Worker 送出前會和工單 frontmatter 的 `id` 比對，不一致就改用 `id`。

| 字串 | 什麼時候 |
|---|---|
| `T#### 完成` | `DONE` 或 `FIXED` |
| `T#### 部分完成` | `PARTIAL` |
| `T#### 需要協助` | `BLOCKED` 或 `FAILED` |
| `T#### 提問` | 只在 yolo：工單仍是 `IN_PROGRESS`，Worker 有問題在等塔台答覆，**不是收尾** |

yolo 下塔台另外也接受 `T#### 失敗`。不是這些格式的訊息，會觸發斷點 A。v5.15.0 起塔台看字串的結尾：前一則沒送出、和下一則黏在一起（例 `T0042 提問T0042 提問`）時，只要整串都是完整的通知，就照結尾那一則處理。

漏了前綴的回報（例 `T0113 完成`，熱區只有 `CP-T0113`）格式仍然合法，不算斷點 A：塔台在熱區恰好找到一張「前綴＋同號」的工單時，就當成那一張收單，並記一行「回報 ID 缺前綴」；同號的有好幾張或找不到，才停下來問你。這只保住塔台收單，BAT 能不能把 Worker 分頁標成 Done，仍看 Worker 送的 ID。

- **權威出處**：`ct-exec/SKILL.md` § BAT Notify And Fallback；`control-tower/references/work-order-system.md` § 回報與通知用的工單 ID、§ 回報處理流程 › 回報 ID 對不上時；`control-tower/references/yolo-mode.md` § 斷點 A：Worker 回報非預期狀態

### 回答待決與待執行（`U-n`／`A-n`） {#user-answers}

- **說法**：v6.1.0+。不是 `*` 命令，是在塔台分頁打的一行回答，或 BAT「待辦」分頁送出的同一行：`U-3：B`（選項代號）、`U-3：先不要發布`（自由回答）、`A-2：完成`、`A-2：失敗 安裝後啟動閃退`。v6.2.0+ 另有 `U-3：放棄 規格還沒定`（放棄一題，可附原因）、`A-2：略過 換機器了`（略過一項，可附原因）、`U-1、U-4：放棄`（一次好幾題）。v6.3.0+ 另有 `U-4：A、C`（多選題選好幾個）；要給新方向用自由回答，例 `U-3：改做 X`。v6.4.0+：選單開著時也可以在 BAT 待辦分頁送出這一行。v6.8.0+：設了 `project-prefix`（例 `XX`）的專案也收長形 `XX-U-3：B`。
- **規則**：全形 `：` 或半形 `:` 都可以；代號不分大小寫，只有唯一命中一個選項才算選了它，否則當自由回答。只有一題在等時直接回 `B` 也可以。塔台回一行確認，例 `U-3 已收到：B → 恢復 T0001`。
- **放棄與略過（v6.2.0+）**：只有冒號後第一個詞是「放棄」「略過」才算。放棄不套用任何選項、工單維持暫停；略過不是失敗，不開 BUG、不重開工單，決策日誌記「未驗（使用者略過）」。一次好幾題用 `、`、`,`、`，` 分隔，只用在放棄與略過；不接受 `U-*`、`U-1～U-3` 這類萬用字元與範圍，也不接受好幾題選同一個選項；已經不在清單的編號略過、其他照做。
- **放棄附的文字只當原因（v6.3.0+）**：`U-n：放棄 <文字>` 的文字塔台照記、不照做，工單維持暫停；原因看起來像指示時，確認行提醒你直接下指示。新方向用自由回答 `U-n：<文字>`（BAT 待辦分頁與原生選單的「其他」也是這個寫法）。6.2.x 會照文字重新對齊，這是行為改變。
- **多選（v6.3.0+）**：只有標成多選的題目（`multi: true`：塔台或 Worker 的提問、選項可以同時成立、至少 2 個選項；斷點一律單選）才收多個代號：`U-n：A、C`，分隔用 `、`、`,`、`，` 或空白，重複的去掉；混了別的字，或單選題回多個代號，都當自由回答。批次仍只用在放棄與略過，`U-1、U-3：A` 仍不支援。
- **確認行（v6.3.0+）**：塔台在同一則回覆為每個回答各回一行確認；多個代號依該題選項的順序列出（推薦項在前），不依手打順序。同一則回覆要開新選單時，確認行寫在選單第一題的開頭（「剛才的回答：…」）；確認行超過 4 筆或自由回答需要說明時，這一則不開選單。
- **選單開著時（v6.4.0+）**：選單開著時也可以在 BAT 待辦分頁送出這一行（BAT 0.8.1-pre.4 以上：BAT 先關掉選單再送出）；被關掉的選單裡沒答的題不重開，在待辦分頁或終端回答即可，要再用選單問就說「重問 U-n」；選單第一題的題目裡列出的文字問的題，照題目寫的回 `U-n：<代號>` 或 `U-n：<文字>`。
- **選單開出來之前（v6.5.1+）**：選單還沒開出來時從待辦分頁送出的回答，BAT 0.8.2-pre.1 以上會先保留、等選單開出來再送（選用；條件是回答的 `U-n` 在 `menu_open.ids` 裡、塔台這一回合還在進行、`opened_at` 在 5 分鐘內）。較舊的 BAT 會變成排隊訊息，塔台照常當成回答（見[待辦分頁 › 選單開出來之前送出的回答](/deep/features/bat-todo#menu-early)）。v6.10.1+：塔台建議把 `menu_open` 和待決同一筆寫入，題目一出現在待辦分頁，BAT 就能保留選單開出來之前送出的回答（見[待辦分頁 › `menu_open` 的寫入順序](/deep/features/bat-todo#menu-open-two-step)）。
- **決策日誌與 `A-n`（v6.5.2+）**：每個回答塔台都記一筆決策日誌（`_decision-log.md` 不存在就以初始模板建立，Codex 塔台也一樣）；選單開著時從待辦分頁回答 `A-n`，BAT 不代按 Esc，保留到選單關閉才送（見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)）。
- **題號前綴（v6.8.0+）**：設了 `project-prefix` 時塔台的文字寫長形 `XX-U-n`／`XX-A-n`（BAT 0.8.2-pre.9 以上待辦分頁也顯示長形，更舊的 BAT 顯示短形、照常能回答）；回答長形（`XX-U-48：A`、容錯 `XX-U48：A`，不分大小寫）與短形都收，批次可以混寫（`XX-U-1、U-3：放棄`）；別的專案的前綴不處理、回一行說明並列出目前未決的編號；沒設前綴的專案只收短形。冒號後的寫法不變，萬用字元與範圍照舊不支援（見[待辦分頁 › 題號前綴](/deep/features/bat-todo#prefix)）。
- **推薦項（v6.2.0+）**：塔台有推薦時，那個選項排第一、說明結尾有「（推薦）」；BAT 0.8.0-pre.4 起另顯示推薦標記並預設選取。v6.3.0+ 多選題可以有多個推薦項，都排在前面、都標「（推薦）」，BAT 預設勾選。
- **回覆結尾重列**：有待決或待執行項目時，塔台每次回覆的最後一行固定是 `⏸ 待你決定：…；🙋 待你執行：…`；沒有項目的那半段不印，兩邊都空就整行不印。任何終端都有，不需要 BAT。v6.2.0+ 頻率照 `pending_reminder`（預設 `every`，見 [`*config`](#config)）。
- **不寫清單**：`*config user_inbox off`（見 [`*config`](#config)），回覆結尾照樣重列。
- **起始版本**：v6.1.0（放棄、略過、批次、推薦項：6.2.0；多選、放棄只當原因、確認行：6.3.0；選單開著時作答、被關掉的選單不重開：6.4.0；選單開出來之前的回答：6.5.1；決策日誌寫進 `SKILL.md`、選單開著時回答 `A-n`：6.5.2；題號前綴：6.8.0；`menu_open` 與待決同一筆寫入：6.10.1）
- **權威出處**：`control-tower/references/memory-protocol.md` § 契約 v2 欄位（6.8.0 起含〈專案前綴〉與〈回答格式與解析〉的〈前綴〉）；`control-tower/SKILL.md` § Output Style
- **相關**：[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo)、[放棄與略過](/deep/features/bat-todo#dismiss)、[暫停改開原生選單](/deep/features/bat-todo#menu)、[多選](/deep/features/bat-todo#multi)、[確認行](/deep/features/bat-todo#confirm)、[選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)、[選單開出來之前送出的回答](/deep/features/bat-todo#menu-early)、[題號前綴](/deep/features/bat-todo#prefix)

## 不要找：不存在或已刪除的指令 {#not-commands}

| 你可能在找 | 實際情況 |
|---|---|
| `*dispatch` | **不存在**。派工是開單之後的一個步驟，依 `auto-session` 自動派，或塔台給你指令自己開 |
| `*help roles` | 職責速查卡，**已在 v5.0.3 刪除** |
| 粒度分析卡 | 塔台輸出的任務規模分析卡，**已在 v5.0.3 刪除**；粒度原則保留在工單粒度原則裡 |
| `*status` | 不是塔台內建命令。查狀態用 [`/ct-status`](#ct-status)，同步用 [`*sync`](#sync) |
| `*fieldguide design init`、`design url <網址>`、`design refresh` | 舊版子命令，不在現行版本；從網站擷取改用 [`/ct-fieldguide design`](#ct-fieldguide) |
| `REVIEW`、`TODO` 狀態 | 不是現行的工單狀態；需要審查就另開一張審查工單 |

## 延伸閱讀 {#further}

- `control-tower/SKILL.md` § Built-In Commands
- `ct-help/SKILL.md` § Command Families
- 各 skill 的 `SKILL.md`（`ct-exec`、`ct-done`、`ct-status`、`ct-evolve`、`ct-insights`、`ct-fieldguide`、`control-tower-guide`）
- CT 安裝與使用指南 § 13. Config 速查表（v6.16.0）、§ 14. 命令速查表（v6.16.0）
- `control-tower/references/tower-config.md` § `*config` 命令、§ 可用選項（表下註明 `gp-prefix` 不是選項）
- `control-tower/references/multi-tower-protocol.md` § `gp-prefix` 設定（唯一權威定義）
- `control-tower/references/fieldguide-commands.md`
- `control-tower/references/playbook-engine.md` § `*evolve` 擴展子命令
- `control-tower/references/yolo-mode.md` § 使用者中斷（非斷點）
- CT Guide `references/ecosystem.md` § 三軌前綴：`*`、`/`、`$`

Portal 是摘要，不具權威；與 reference 有出入時，以 reference 為準。
