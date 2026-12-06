---
title: 功能總覽
description: CT 由哪 8 個 skill 組成、各在哪種 session 做什麼，塔台內建命令依用途分成哪幾組，四級能力、設定的四層覆蓋、6.0.0 起的方法論轉接，以及每項功能對應的進階篇。指令語法與參數見指令參考大全。
---

<script setup>
const mapRows = [
  ['工單：編號、粒度、模板欄位、重疊檢查', '工單系統'],
  ['派工：四種模式、終端偵測、BAT、降級鏈、面板「▶ 執行」與受限 Worker', '派工：auto-session 與 BAT'],
  ['塔台要你決定、要你執行的事（U-n／A-n）、BAT 待辦分頁、user_inbox、推薦項與放棄、暫停選單、pending_reminder、多選與確認行、選單開著時作答', '待辦分頁（BAT ↔ CT 契約 v2）'],
  ['Antigravity CLI（agy）當 Worker 與塔台、session id 先判定 runtime', 'Antigravity CLI（agy）當 Worker 與塔台'],
  ['yolo 與斷點 A–E', 'yolo 與斷點 A–E'],
  ['Worker 在 yolo 下改問塔台', 'Worker 向塔台提問'],
  ['worktree 隔離與合併工單', 'worktree 隔離與三種合併模式'],
  ['Worker 寫入前確認 repo 身分', '落點檢查'],
  ['*pause／*resume、Renew、ct-done', '中斷、Renew 與補救收尾'],
  ['*clear 收尾清單、「收工」、context 門檻提醒、BAT 自動換新', '塔台收尾清單 *clear 與 context 門檻提醒'],
  ['*bug、*plan、*exp、研究型工單', 'BUG／PLAN／EXP 與研究型工單'],
  ['*evolve、ct-evolve、Playbook、Workflow', '自我學習、Playbook 與 Workflow'],
  ['project-prefix、跨專案與多塔台', '跨塔台與跨專案協作'],
  ['ct-status、ct-insights、ct-fieldguide、*fieldguide', '觀測與改進']
]
</script>

# 功能總覽

CT 由 1 個塔台 skill 和 7 個 Worker／輔助 skill 組成，塔台在自己的 session 裡還有 16 個內建命令。這一頁講每個部分**做什麼、在哪裡用**；每個指令的語法、參數、前綴與設定值，只寫在[指令參考大全](/reference/commands)。 {.ct-lead}

## CT 由什麼組成 {#skills}

**塔台**（在你自己開的塔台 session 裡）

- **`control-tower`**：對齊需求、開單、派工、收單、記錄決策與學習；不寫產品程式碼。在 BAT 裡要從你自己開的一般分頁啟動，不能在被派出來的 Worker 分頁裡。

**Worker**（一張工單一個新的 session）

- **`ct-exec`**：主力。執行一張工單的完整生命週期：確認落點、開工、執行、驗證、收尾、通知塔台。
- **`ct-done`**：補救。session 中斷、漏了收尾或要更正狀態時，把回報與收尾補完，不做新的產品工作。
- **`ct-fieldguide`**：產生、更新、稽核專案的 FIELDGUIDE 與 DESIGN.md。

**輔助**（任何 session 都能用）

- **`ct-status`**：唯讀查單張或全部工單的狀態，以及 frontmatter 與 body 的不一致。
- **`ct-evolve`**：從執行紀錄萃取可複用的經驗，晉升成 Playbook，或寫成 skill／Workflow 的 brief。
- **`ct-insights`**：分析工單歷史與使用模式，找出好模式、壞模式與原則衝突。
- **`ct-help`**：操作手冊，回答「現在該輸入什麼」；只解釋，不建立也不修改工單。

**為什麼拆成 8 個？** 塔台 skill 帶著「不准寫程式碼」這類嚴格的硬邊界，但 Worker 必須直接讀寫程式碼。拆成獨立的 skill，Worker session 就不會載入塔台的角色限制。塔台啟動時會檢查其他 skill 有沒有裝，缺了會警告。

每個 skill 在 Claude Code 與 Codex 裡都能用，行為相同；兩種 CLI 的寫法與每個 skill 的參數見[指令參考大全 › skill 指令](/reference/commands#skills)。

另外有一個獨立發行、與 CT 同版號的 [CT Guide Skill](/guide/ct-guide)（`control-tower-guide`），它是解釋設計理由的教科書，不是 CT 的 8 個 skill 之一。

## 塔台內建命令 {#tower}

這 16 個命令只在進行中的塔台 session 裡有意義，在塔台角色裡就地處理，處理完繼續塔台的工作。依用途分成五組：

- **掃描與設定**（`*rescan`、`*config`、`*help`）：刷新塔台對環境的快照、調整塔台行為、不離開塔台查使用說明。
- **同步、收尾與中斷**（`*sync`、`*clear`、`*pause`、`*resume`）：以工單檔為準校準塔台記憶與進度；換新對話或收工前照固定清單逐項收尾（6.6.0 起，見[塔台收尾清單](/deep/features/tower-wrapup)）；緊急任務插進來時凍結手上的工單，處理完再接回來。
- **單據與歸檔**（`*bug`、`*plan`、`*exp`、`*archive`）：登記 BUG、規劃與實驗單（6.0.0 起預設開啟，可以個別關閉），把結案的單據移到冷區、需要時再找回來。
- **學習與分析**（`*evolve`、`*insights`、`*fieldguide`）：在塔台裡萃取學習、分析使用模式（6.0.0 起另有 `*insights sessions` 依工單彙總 token 用量、`*insights tools` 找出一直載入卻很少用到的工具）、盤點 FIELDGUIDE 與 DESIGN.md；要改檔的一律開成工單交給 Worker。
- **匯入與引導**（`*import`、`*onboard`）：安全匯入規則、Playbook 與其他專案的設定；用問答探索你的工作習慣，產出個人化的本地規則。

有幾個命令和獨立 skill 同名（例如 `*evolve` 與 `ct-evolve`），差別不在功能多寡，而在**在哪個角色裡執行**：塔台命令在塔台角色裡處理，獨立 skill 在自己的 session 以自己的角色執行。

每個命令的參數、子命令與起始版本，以及已經不存在的舊命令，見[指令參考大全 › 塔台內建命令](/reference/commands#tower)。

## 四級能力 {#levels}

CT 的功能隨可選元件遞增。每項偵測各自獨立，可以任意組合（例如只有第 0 級加 bmad-guide 也完全合法）；缺了任何一個都安靜降級，不會報錯。

<CapabilityLevels />

- **第 0 級已經完全可用**。工單、進度、Debug、中斷處理、多塔台與自我學習都只靠檔案。
- **bmad-guide 是外部依賴**。CT 不內嵌 BMad-Method 內容；沒有它時，工作流程欄位改由你手動指定。6.0.0 起這一級改稱「方法論轉接」，bmad-guide 由內建的 `bmad` adapter 偵測與使用，行為相同（見[方法論轉接](#methodology)）。
- **mem0 目前只單向寫出**。經驗會同步出去，塔台不會反過來查詢它；6.0.0 起要在專案的本地規則記錄例外才啟用。
- **ECC（第 1 級）在 6.0.0 退場**。CT 不再寫 ECC 的 observation，也不讀它的置信度；經驗照舊寫在 `_learnings.md`。編號保留，5.x 照舊。

## 設定 {#config}

設定屬於塔台，決定派工後要不要自動開 Worker、提示有多詳細、開單前問幾輪、啟用哪些單據類型、Worker 收尾的 commit 政策等。在塔台裡用 `*config` 查看與修改。

設定分四層，上面的蓋過下面的：**session（在塔台裡即時修改）> 專案（`_ct-workorders/_tower-config.yaml`）> 全域（`~/.claude/control-tower-data/config.yaml`）> 預設值**。只想試一下就只改 session；要讓這個專案或所有專案都這樣，再寫進對應的那一層。

全部選項、值域、預設值與寫入方式見[指令參考大全 › `*config`](/reference/commands#config)。6.1.0 起多一個 `user_inbox`（預設 `on`）：要不要把待你決定、待你執行的事寫進 `_tower-state.md` 給 BAT 的待辦分頁讀，見[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo#user-inbox)。6.2.0 起再多一個 `pending_reminder`（預設 `every`）：回覆結尾的待決提醒每則都印，或只在清單有變化時印；`interactive-prompts` 的範圍也擴大到塔台暫停（先寫待決再開原生選單），見[待辦分頁 › 暫停改開原生選單](/deep/features/bat-todo#menu)與[提醒頻率](/deep/features/bat-todo#pending-reminder)。6.3.0 沒有新設定鍵：多選題的選單與確認行跟著 `interactive-prompts` 走，見[待辦分頁 › 多選](/deep/features/bat-todo#multi)。6.4.0 也沒有新設定鍵：選單開著時在待辦分頁作答、被關掉的選單不重開、文字問的題寫進選單題目，都跟著 `interactive-prompts` 走，見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)。6.5.0 也沒有新設定鍵：Antigravity CLI 塔台的選單同樣跟著 `interactive-prompts` 走，`auto-session`、`workflow_integration`、`methodology` 的說明多了 agy 的情況，見 [Antigravity CLI（agy）當 Worker 與塔台](/deep/features/antigravity)。6.5.1 也沒有新設定鍵：`menu_open` 建議分兩步寫，`interactive-prompts` 的說明多了這個寫法與 BAT 0.8.2-pre.1 保留選單開出來之前的回答，見[待辦分頁 › `menu_open` 分兩步寫](/deep/features/bat-todo#menu-open-two-step)。6.5.2 也沒有新設定鍵：`interactive-prompts` 的說明多了幾個選單細節，`auto-session` 的說明多了 BAT 接回時還原宣告與面板 Worker 的模式（BAT 0.8.2-pre.3，選用）。6.6.0 多一個 `clear_threshold_pct`（預設 25，`0` 關閉）：context 門檻提醒的門檻，BAT 回報了自己的門檻設定時以 BAT 為準，見[塔台收尾清單 › context 門檻提醒](/deep/features/tower-wrapup#threshold)。

::: tip Worker 不讀設定檔決定模式
塔台派工時把模式透過環境變數 `CT_MODE`、`CT_INTERACTIVE` 傳給 Worker；Worker 只從設定讀重試上限、commit 政策這類調諧參數，不用設定檔決定要不要自動回報。這樣同一張工單、同一組參數，在哪個 session 執行都會得到相同的行為。
:::

## 方法論轉接（6.0.0 起） {#methodology}

CT 管「編排」：工單、派工、驗收、收單；方法論（BMad-Method 等）管「一張工單裡怎麼做」。6.0.0 起兩者用 adapter 描述檔接起來，換方法論不必改 CT 本體。**什麼都不設，行為和 5.x 相同**：預設 `methodology: auto`，BMad 是內建、預設的 adapter（`bmad`）。

| 概念 | 簡述 |
|---|---|
| 5 層 | 規劃、執行、審查、驗證、交付，每一層可以交給不同的 adapter。交付層預設 `none`：不開 PR、不發布、不開分支 |
| 抽換與分層疊加 | `methodology` 換主方法論；`methodology_planning` 這類分層鍵讓某一層改用別家；工單寫「這張用 X 做」可以蓋過設定（交付層除外） |
| adapter 從哪來 | CT 內建 `bmad`；官方外部 adapter `ct-adapter-pstack`（另出 zip，已經在用 pstack 才裝）；也可以放專案本地的 adapter。找不到或壞掉一律降級，不阻塞、不替方法論編造行為 |
| 注入防護 | 方法論在 session 開頭注入的指示，可能把 Worker 帶去別的流程。預設 `methodology_guard: warn`：塔台派工時自動在工單加〈方法論邊界〉段，衝突時 CT 規則優先 |
| Worker 這一側 | 工單有 frontmatter `methodology` 才帶入方法論；呼叫任何方法論 skill 都記進回報；方法論自己開的寫入型子代理預設不允許；被 compact 或 resume 後先重讀整張工單再繼續 |
| 設定 | 9 個 `methodology*` 鍵，全部預設時和 5.x 相同；在塔台輸入 `*config methodology` 看每一層的解析結果、`*help methodology` 看說明（見[指令參考大全 › `*config`](/reference/commands#config)） |

「能接」不等於「該接」：BMad 引入（內建、預設），pstack 選用，其他方法論多半只需要共存防護。設計理由、實測證據、各家方法論的定位，以及預發行期間每一版的改動，保留在「實驗功能」的[方法論轉接](/preview/methodology-adapters)專章。

權威：`control-tower/references/methodology-adapters.md`（唯一權威）、`control-tower/references/tower-config.md` § 方法論設定鍵、`ct-exec/SKILL.md` § Methodology。

## 每項功能在進階區的哪一篇 {#deep-map}

<CardTable caption="功能與進階篇對照" :columns="['功能', '進階篇']" :rows="mapRows" />

進階篇的入口在[進階：功能深入](/deep/#features)；為什麼這樣設計，見[設計理念](/deep/#principles)。

## 延伸閱讀 {#further}

- `control-tower/SKILL.md` § Built-In Commands、§ Hard Boundaries
- `ct-help/SKILL.md` § Command Families
- CT 安裝與使用指南 § 4.3 Skill 架構（v6.6.0）、§ 5. 四級能力等級、§ 13. Config 速查表（v6.6.0）、§ 14. 命令速查表（v6.6.0）、§ 2.65 v6.0.0（正式版）、§ 2.66 v6.0.1（正式版 PATCH）、§ 2.67 v6.0.2（正式版 PATCH）、§ 2.69 v6.1.0（正式版）、§ 2.70 v6.1.1（正式版 PATCH）、§ 2.71 v6.2.0（正式版 MINOR）、§ 2.72 v6.3.0（正式版 MINOR）、§ 2.73 v6.4.0（正式版 MINOR）、§ 2.74 v6.5.0（正式版 MINOR）、§ 2.75 v6.5.1（正式版 PATCH）、§ 2.76 v6.5.2（正式版 PATCH）、§ 2.77 v6.6.0（正式版 MINOR）
- CT Guide `references/ecosystem.md` § 八個 Skill 元件、§ 三軌前綴：`*`、`/`、`$`、§ 能力等級（Level 0-3）
- `control-tower/references/tower-config.md` § `*config` 命令、§ 可用選項、§ 作用域與持久化

Portal 是摘要，不具權威；與 reference 有出入時，以 reference 為準。
