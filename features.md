---
title: 功能總覽
description: CT 由哪 8 個 skill 組成、各在哪種 session 做什麼，塔台內建命令依用途分成哪幾組，四級能力、設定的四層覆蓋、6.0.0 起的方法論轉接（6.7.0 起另內建 BMAD v7 的 bmad7），以及每項功能對應的進階篇。指令語法與參數見指令參考大全。
---

<script setup>
const mapRows = [
  ['工單：編號、粒度、模板欄位、重疊檢查、產出文件（deliverables）', '工單系統'],
  ['派工：四種模式、終端偵測、BAT、降級鏈、面板「▶ 執行」與受限 Worker', '派工：auto-session 與 BAT'],
  ['塔台要你決定、要你執行的事（U-n／A-n）、BAT 待辦分頁、user_inbox、推薦項與放棄、暫停選單、pending_reminder、多選與確認行、選單開著時作答、BAT 的產出文件區與頁籤', '待辦分頁（BAT ↔ CT 契約 v2）'],
  ['Antigravity CLI（agy）當 Worker 與塔台、session id 先判定 runtime', 'Antigravity CLI（agy）當 Worker 與塔台'],
  ['yolo 與斷點 A–E', 'yolo 與斷點 A–E'],
  ['Worker 在 yolo 下改問塔台', 'Worker 向塔台提問'],
  ['worktree 隔離與合併工單', 'worktree 隔離與三種合併模式'],
  ['Worker 寫入前確認 repo 身分', '落點檢查'],
  ['*pause／*resume、Renew、ct-done', '中斷、Renew 與補救收尾'],
  ['*clear 收尾清單、「收工」、不是 git repo 的專案、塔台檔的 commit（auto_commit）、context 門檻提醒、BAT 自動換新', '塔台收尾清單 *clear 與 context 門檻提醒'],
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

全部選項、值域、預設值與寫入方式見[指令參考大全 › `*config`](/reference/commands#config)。6.1.0 起多一個 `user_inbox`（預設 `on`）：要不要把待你決定、待你執行的事寫進 `_tower-state.md` 給 BAT 的待辦分頁讀，見[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo#user-inbox)。6.2.0 起再多一個 `pending_reminder`（預設 `every`）：回覆結尾的待決提醒每則都印，或只在清單有變化時印；`interactive-prompts` 的範圍也擴大到塔台暫停（先寫待決再開原生選單），見[待辦分頁 › 暫停改開原生選單](/deep/features/bat-todo#menu)與[提醒頻率](/deep/features/bat-todo#pending-reminder)。6.3.0 沒有新設定鍵：多選題的選單與確認行跟著 `interactive-prompts` 走，見[待辦分頁 › 多選](/deep/features/bat-todo#multi)。6.4.0 也沒有新設定鍵：選單開著時在待辦分頁作答、被關掉的選單不重開、文字問的題寫進選單題目，都跟著 `interactive-prompts` 走，見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)。6.5.0 也沒有新設定鍵：Antigravity CLI 塔台的選單同樣跟著 `interactive-prompts` 走，`auto-session`、`workflow_integration`、`methodology` 的說明多了 agy 的情況，見 [Antigravity CLI（agy）當 Worker 與塔台](/deep/features/antigravity)。6.5.1 也沒有新設定鍵：`menu_open` 建議分兩步寫，`interactive-prompts` 的說明多了這個寫法與 BAT 0.8.2-pre.1 保留選單開出來之前的回答，見[待辦分頁 › `menu_open` 分兩步寫](/deep/features/bat-todo#menu-open-two-step)。6.5.2 也沒有新設定鍵：`interactive-prompts` 的說明多了幾個選單細節，`auto-session` 的說明多了 BAT 接回時還原宣告與面板 Worker 的模式（BAT 0.8.2-pre.3，選用）。6.6.0 多一個 `clear_threshold_pct`（預設 25，`0` 關閉）：context 門檻提醒的門檻，BAT 回報了自己的門檻設定時以 BAT 為準，見[塔台收尾清單 › context 門檻提醒](/deep/features/tower-wrapup#threshold)。6.7.0 也沒有新設定鍵：`methodology` 的值可以寫 `bmad7`（BMad-Method v7，要明寫才用，例 `*config methodology bmad7 --save project`），見[方法論轉接 › BMAD v7](#bmad7)。6.9.0 也沒有新設定鍵：`auto_commit` 也管塔台自己寫的檔（`on` 每次回覆結束前 commit，預設 `ask` 平日不變），`auto_commit_format` 的 `{scope}` 寫 `control-tower`，見[塔台收尾清單 › 塔台檔的 commit](/deep/features/tower-wrapup#auto-commit)。6.10.0 也沒有新設定鍵：工單要不要寫產出文件 `deliverables`，由塔台在〈預期產出〉標「（給人看）」決定，見[工單系統 › 工單的產出文件](/deep/features/work-orders#deliverables)。6.10.1 也沒有新設定鍵：`interactive-prompts` 的說明多了開選單前待決與 `menu_open` 同一筆寫入、選單 `header` 寫題號，見[待辦分頁 › `menu_open` 的寫入順序](/deep/features/bat-todo#menu-open-two-step)。6.11.0 也沒有新設定鍵：熱檔大小預算依 BAT 回報的讀檔上限分兩級，由塔台開工時自己判斷，不用設定，見[觀測與改進 › 兩級預算](/deep/features/observability#budget-tiers)。6.12.0 多一個 `api_credit_worker`（預設 `auto`）：要不要派 API 額度 Worker，`auto` 跟著 BAT 設定的開關（BAT 預設停用，所以預設零變化），`ask` 每個塔台 session 問一次，`off` 一律訂閱，見 [API 額度 Worker › 兩層開關](/deep/features/api-credit-worker#switches)。6.12.1、6.13.0 都沒有新設定鍵。

::: tip Worker 不讀設定檔決定模式
塔台派工時把模式透過環境變數 `CT_MODE`、`CT_INTERACTIVE` 傳給 Worker；Worker 只從設定讀重試上限、commit 政策這類調諧參數，不用設定檔決定要不要自動回報。這樣同一張工單、同一組參數，在哪個 session 執行都會得到相同的行為。
:::

## 方法論轉接（6.0.0 起） {#methodology}

CT 管「編排」：工單、派工、驗收、收單；方法論（BMad-Method 等）管「一張工單裡怎麼做」。6.0.0 起兩者用 adapter 描述檔接起來，換方法論不必改 CT 本體。**什麼都不設，行為和 5.x 相同**：預設 `methodology: auto`，BMad 是內建、預設的 adapter（`bmad`）。

| 概念 | 簡述 |
|---|---|
| 5 層 | 規劃、執行、審查、驗證、交付，每一層可以交給不同的 adapter。交付層預設 `none`：不開 PR、不發布、不開分支 |
| 抽換與分層疊加 | `methodology` 換主方法論；`methodology_planning` 這類分層鍵讓某一層改用別家；工單寫「這張用 X 做」可以蓋過設定（交付層除外） |
| adapter 從哪來 | CT 內建 `bmad`（BMad-Method v6），6.7.0 起另內建 `bmad7`（BMad-Method v7，要明寫才用，見下方 [BMAD v7](#bmad7)）；官方外部 adapter `ct-adapter-pstack`（另出 zip，已經在用 pstack 才裝）；也可以放專案本地的 adapter。找不到或壞掉一律降級，不阻塞、不替方法論編造行為 |
| 注入防護 | 方法論在 session 開頭注入的指示，可能把 Worker 帶去別的流程。預設 `methodology_guard: warn`：塔台派工時自動在工單加〈方法論邊界〉段，衝突時 CT 規則優先 |
| Worker 這一側 | 工單有 frontmatter `methodology` 才帶入方法論；呼叫任何方法論 skill 都記進回報；方法論自己開的寫入型子代理預設不允許；被 compact 或 resume 後先重讀整張工單再繼續 |
| 設定 | 9 個 `methodology*` 鍵，全部預設時和 5.x 相同；在塔台輸入 `*config methodology` 看每一層的解析結果、`*help methodology` 看說明（見[指令參考大全 › `*config`](/reference/commands#config)） |

「能接」不等於「該接」：BMad 引入（內建、預設），pstack 選用，其他方法論多半只需要共存防護。設計理由、實測證據、各家方法論的定位，以及 6.0.0 預發行期間每一版的改動，保留在「實驗功能」的[方法論轉接](/preview/methodology-adapters)專章（6.0.0 的歷史參考；6.7.0 的 `bmad7` 寫在下面這一節）。

權威：`control-tower/references/methodology-adapters.md`（唯一權威）、`control-tower/references/tower-config.md` § 方法論設定鍵、`ct-exec/SKILL.md` § Methodology。

### BMAD v7（`bmad7`，6.7.0 起） {#bmad7}

BMAD-METHOD v7 是全面重建：很多 skill 名稱沒變、意思卻變了（`bmad-build`、`bmad-build-auto`、`bmad-code-review`…），v6 的規劃 skill 併進 Sofia（`bmad-agent-po`）與 `bmad-facilitate`，`sprint-status.yaml` 改成票證樹，build 停在新的狀態 `built`。拿 v6 的 `bmad` 去路由 v7 專案，會叫到不存在或同名但合約不同的 skill，狀態也對不上。所以 6.7.0 另內建一份 `bmad7`，與 `bmad` 並列，`bmad` 一行都沒改。

| 項目 | 說明 |
|---|---|
| 預設 | **仍是 v6**：`methodology` 沒設（`auto`）時只會選 `bmad`，**永遠不會自動選 `bmad7`**。沒有用 BMAD v7 的專案，行為和 6.6.0 相同 |
| 怎麼改用 v7 | 裝 [bmad7-guide](/guide/bmad7-guide)、由你先在專案跑過 `bmad setup`，再設 `*config methodology bmad7 --save project`（或只在某一層：`*config methodology_execution bmad7`；或單張工單「這張用 bmad7 做」）。步驟見[安裝 › 從 6.6.0 升級到 6.7.0](/install#upgrade-670) |
| v7 專案保護 | `auto` 選到 `bmad`，而**這張工單的 repo** 看得到 v7 的安裝標記（`bmod-method/bmod.toml`，或跑過 `bmad setup` 才有的 `_bmad/method/scripts/tickets.py`）→ 派工摘要警告一次，**這張工單不帶方法論**。只有 v7 標記，或 v6、v7 標記都有（遷移到一半：同名 skill 已經換成 v7 版）都一樣。寧可這張單用自由文字，也不要叫錯 skill |
| 明寫但版本不符 | 明寫 `bmad` 而 repo 是 v7、或明寫 `bmad7` 而 repo 是 v6 → 照你的設定，派工摘要警告一次。已派出的工單不重算；還沒派的單派工前照當下設定重算 |
| 路由 | 規劃 Sofia `bmad-agent-po`（研究 `bmad-deep-recon`）、執行 `bmad-build`（無人值守 `bmad-build-auto`）、審查 `bmad-code-review`、驗證 TEA 或 `bmad-qa-generate-e2e-tests`。派工時 ticket 參數寫成 `ticket <ref>`（例 `bmad-build-auto ticket 2.3`），只寫 `2.3` 會被當成一般描述。這是以 7.2.1 測試的路由（CT 6.13.0 仍是）：BMAD 7.3.0 起 `bmad-build`／`bmad-build-auto` 已棄用（叫名字仍可執行）、`bmad-qa-generate-e2e-tests` 已退役，見 [bmad7-guide › 7.3.0 的重點](/guide/bmad7-guide#v730) |
| `built` 與 `done` | v7 的 build 最遠寫到 `built`（做完、等人驗收），`done` 由人或編排者寫。在 CT 裡**塔台就是編排者**：Worker 跑到 `built`、工單驗證過了就回報 `DONE`，**不寫 `done`**；塔台收單判 `DONE` 後，先唯讀確認 plan 是 `built`，再回寫成 `done`，只提交那一個 plan 檔（不 push） |
| 回寫失敗 | 不重試；收單確認寫「未回寫」（或「已回寫、未提交」）與原因並告訴你，**收單結果不受影響**。最常見的是票證放在外部 tracker（回寫指令 exit `2`，要在 tracker 上改）。`PARTIAL`／`BLOCKED`／`FAILED` 不回寫 |
| `blocked` 之後重派 | 上游 build 停下（最常見：working tree 有本單以外的檔）時把 plan 標成 `blocked`，同一張票再跑會立刻停下。重派前先由你排除原因；塔台重派前確認 plan 是 `blocked` 就改回 `draft`（從規劃重來）並只提交那個 plan，任何一步失敗就**不重派**並告訴你。塔台不代刪、不代提交本單以外的檔 |
| CT 規則優先 | tree 不乾淨或分支不符、plan 核准選單在 yolo 下改問塔台；上游 build 自己做的 commit 照 CT 的 commit 規則；Worker 不跑 `bmad setup`、不安裝任何東西、不推外部 tracker；`bmad-build-auto` 要開子代理，工單要有〈方法論子代理授權〉 |
| Antigravity CLI | planning 層已實測；execution 與 review 層派給 agy Worker 時，派工摘要提示這兩層未驗證 |
| 契約 | 方法論契約仍是 `ct-methodology-adapter/v1`，只加了選填欄位（`detection.project_markers`、`handoff.writeback.by: tower-closeout`、`handoff.redispatch` 等），自己寫的 adapter 不必改 |

#### 已經驗過的 {#verified}

- **第一段（在 repo 外的暫存專案，全程不呼叫模型）**：以三種方式安裝 BMAD v7 7.2.1 並量了 v7 的安裝標記、以腳本跑完 `bmad setup`、實際跑了塔台的回寫指令（repo 內的票證成功、外部 tracker 失敗）。
- **第二段（真 Worker）**：Claude Code Worker 跑 `bmad-build-auto`（oneshot）、`bmad-build`（oneshot、full；Checkpoint 1 在 yolo 下改問塔台，答覆後繼續）、`bmad-deep-recon`，都在工單裡跑完；Antigravity CLI Worker 跑 `bmad-deep-recon`（自動載入工作區 `.agents/skills/`，沒有降級）；塔台在真正的收單流程裡跑回寫前確認、回寫與只提交 plan；上游 build 遇到 working tree 不乾淨時，在改程式之前回 `blocked`。

已知限制：Claude Code 有時會把沒有要求背景執行的子代理改成非同步執行（驗收中 4 次裡 2 次），結果都有正常交回；Worker 等結果交回再往下做，不算違反上游「同步子代理」的要求。

#### 已知未驗 {#unverified}

與 CHANGELOG `[6.7.0]` 的 Known unverified 同義（第 8 點收尾清單的非 git 例外見[塔台收尾清單 › 已知未驗](/deep/features/tower-wrapup#unverified)）：

1. Codex Worker 跑 v7 的 skill：未實測。
2. Antigravity CLI 的 execution 與 review 層（`bmad-build`、`bmad-build-auto`、`bmad-code-review`）：未實測；派這兩層給 Antigravity CLI Worker 時派工摘要會提示。
3. 重派前處理的整段流程（清掉 blocked → 重派 → build 從規劃重來）：指令與判斷已在暫存的票證專案以 `tickets.py` 逐步實跑，重派後的 build 未實測。
4. `-g`（使用者層）或 plugin 安裝的 v7 專案：`bmad setup` 之前認不出是 v7（已知漏報），跑過 setup 之後靠 `_bmad/method/scripts/tickets.py` 認出；這兩種安裝方式的標記只在暫存專案以腳本量過，沒有在這樣安裝的專案裡實際派工。
5. v6 沒有 `_bmad/method/scripts/tickets.py` 只對照過 6.12.4；更早的 v6 版本未查。
6. 在 coding tool 裡由 `bmad` 帶的 `bmad setup`（設定題、導覽、star 提示）：未實測（以腳本與預設答案跑）。
7. 上游 v7 改版很快，`bmad7` 是 7.2.1 的快照，可能落後；落後時路由以 `bmad7-guide` 為準，派工摘要會提示更新 adapter。

權威：`control-tower/references/methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存、欄位表；`control-tower/references/adapters/bmad7.yaml`；`control-tower/references/work-order-system.md` § 回報處理流程（塔台回寫）、§ 重派前回收舊 Worker 分頁（重派前的方法論準備）；`ct-exec/SKILL.md` § Methodology › Status and writeback。教材：CT Guide `references/preview-bmad7.md`；v7 本身怎麼用：[bmad7-guide](/guide/bmad7-guide)。

## 每項功能在進階區的哪一篇 {#deep-map}

<CardTable caption="功能與進階篇對照" :columns="['功能', '進階篇']" :rows="mapRows" />

進階篇的入口在[進階：功能深入](/deep/#features)；為什麼這樣設計，見[設計理念](/deep/#principles)。

## 延伸閱讀 {#further}

- `control-tower/SKILL.md` § Built-In Commands、§ Hard Boundaries
- `ct-help/SKILL.md` § Command Families
- CT 安裝與使用指南 § 4.3 Skill 架構（v6.13.0）、§ 5. 四級能力等級、§ 13. Config 速查表（v6.13.0）、§ 14. 命令速查表（v6.13.0）、§ 2.65 v6.0.0（正式版）、§ 2.66 v6.0.1（正式版 PATCH）、§ 2.67 v6.0.2（正式版 PATCH）、§ 2.69 v6.1.0（正式版）、§ 2.70 v6.1.1（正式版 PATCH）、§ 2.71 v6.2.0（正式版 MINOR）、§ 2.72 v6.3.0（正式版 MINOR）、§ 2.73 v6.4.0（正式版 MINOR）、§ 2.74 v6.5.0（正式版 MINOR）、§ 2.75 v6.5.1（正式版 PATCH）、§ 2.76 v6.5.2（正式版 PATCH）、§ 2.77 v6.6.0（正式版 MINOR）、§ 2.78 v6.7.0（正式版 MINOR）、§ 2.79 v6.8.0（正式版 MINOR）、§ 2.80 v6.8.1（正式版 PATCH）、§ 2.81 v6.9.0（正式版 MINOR）、§ 2.82 v6.10.0（正式版 MINOR）、§ 2.83 v6.10.1（正式版 PATCH）、§ 2.84 v6.11.0（正式版 MINOR）、§ 2.85 v6.12.0（正式版 MINOR）、§ 2.86 v6.12.1（正式版 PATCH）、§ 2.87 v6.13.0（正式版 MINOR）
- CT Guide `references/ecosystem.md` § 八個 Skill 元件、§ 三軌前綴：`*`、`/`、`$`、§ 能力等級（Level 0-3）
- `control-tower/references/tower-config.md` § `*config` 命令、§ 可用選項、§ 作用域與持久化

Portal 是摘要，不具權威；與 reference 有出入時，以 reference 為準。
