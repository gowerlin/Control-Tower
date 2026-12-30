---
title: 相容版本對照
description: 每個 CT 功能從哪一版開始、需要哪一版 BAT 與 codex、BAT 太舊時會怎樣，以及 CT 和 bmad-guide、bmad7-guide 的版本關係。
---

# 相容版本對照

<p class="ct-lead">CT 不會先檢查 BAT 版本才決定要不要用某個功能。它一律照常呼叫，失敗時才依 exit code 降級，所以下表不是「用之前要先確認的條件」，而是「BAT 太舊時你會看到什麼」。</p>

## 原則

- **照常呼叫，失敗才降級**。BAT 太舊時，新參數通常會讓 helper 回 exit `1`；CT 依各功能的規則降級（例如去掉參數重派一次、改走工單檔往返、改用 git 計算），不會因此擋住整個流程。
- **不以錯誤訊息的字串判斷版本**。版本判斷只看 exit code 與回傳欄位有沒有出現。
- **任一邊較舊，就是那個功能不啟用**，其餘流程照舊。
- **塔台和 Worker 要同批升級**。新版塔台派工給舊版 Worker 時，應該看到明確的 `PARTIAL`／`BLOCKED` 或升級提示，不能當成 YOLO 自動回報已經生效。

## 每個功能需要的版本

「CT 起始版本」是這個功能在 CT 出現的版本；「BAT 最低版本」與「codex」是功能完整生效需要的版本。BAT 的最低門檻從 `0.5.9-pre.1` 一路提高到 `0.7.1-pre.1`；v5.10 到 v5.13 沒有再提高門檻。v5.14.2 只有「Codex 用 plugin 安裝又接 BAT 派工」需要 `0.7.2-pre.1`，其他功能的門檻不變。v5.14.3 是文件配置，v5.14.4 是 bmad-guide 偵測的規則修正，v5.15.0 改的是 yolo 提問的送法與處理，都沒有新門檻（v5.15.0 用到的 `--ask --no-pty-write`，BAT `0.7.0-pre.7` 起就是這個行為，`0.7.2-pre.4` 起列為正式契約）。6.0.0 的 BAT 介面同 v6.0.0-pre.1，最低 BAT 版本也不變，沒有新門檻；只有選用的「塔台收單時補記 Worker 的 session id」用到 BAT `>= 0.7.1-pre.1` 與 BAT MCP，沒有就跳過補記。6.0.1 是 PATCH，BAT 介面同 6.0.0，沒有新門檻；BAT 塔台面板讀取契約 v1（`summary_version: 1`）不變，改的是 CT 寫 frontmatter 的字串寫法與寫入後自檢。6.0.2 也是 PATCH，BAT 介面同 6.0.0，沒有新門檻；面板契約 v1 與 BAT helper 的參數都不變，改的是 CT 怎麼準備要送 stdin 的內容（先寫成檔再送入）。6.1.0 是 MINOR：BAT ↔ CT 契約 v2（待辦分頁、通知保護、回合訊息卡）是第一個需要 BAT `>= 0.8.0-pre.3` 的功能；更舊的 BAT 自動降級（塔台不帶 `--bat-contract` 重送一次宣告、開工面板一行降級提示，待決事項仍列在每次回覆的結尾），契約 v2 以外的功能最低版本不變。6.1.1 是 PATCH，沒有新門檻：契約 v2 的欄位不變、仍需要 BAT `>= 0.8.0-pre.3`，其餘仍是 `>= 0.7.0-pre.7`；改的是用量快照的預設讀取位置跟隨 `CLAUDE_CONFIG_DIR`（不經過 BAT）與兩處規格補句。6.2.0 是 MINOR：待辦清單的推薦標記與放棄控制項需要 BAT `>= 0.8.0-pre.4`（與 CT 6.2.0 同日發佈）；契約 v2 本身最低仍是 `0.8.0-pre.3`（`bat_contract` 仍是 `2`，新能力以狀態檔的 `inbox_features` 告訴 BAT）。搭 `0.8.0-pre.3` 時待辦分頁照常，看不到推薦標記與放棄按鈕，但推薦項排第一、說明有「（推薦）」，在塔台的輸入框打 `U-n：放棄` 一樣有效；CT 6.1.x 搭新 BAT 沒有推薦標記與放棄控制項，其他照舊。契約 v2 以外的功能最低仍是 `>= 0.7.0-pre.7`（見[待辦分頁 › 新舊版本搭配](../deep/features/bat-todo#versions)）。6.3.0 是 MINOR：複選畫面、待辦分頁的「其他」與放棄備註只寫原因需要 BAT `>= 0.8.0-pre.8`；推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 本身最低仍是 `0.8.0-pre.3`（`bat_contract` 仍是 `2`，多選以 `inbox_features` 的新值 `multi` 告訴 BAT）。搭舊 BAT（例 `0.8.0-pre.4`）時多選題照單選顯示，在塔台的輸入框打 `U-n：A、C` 一樣有效；新 BAT 搭 CT 6.2.x 時沒有複選，6.2.x 塔台自行用複選選單時，複選的回答會當自由回答。契約 v2 以外的功能最低仍是 `>= 0.7.0-pre.7`（見[待辦分頁 › CT 6.3.0 與 BAT 0.8.0-pre.8](../deep/features/bat-todo#versions-630)）。6.4.0 是 MINOR：選單開著時在待辦分頁作答（BAT 先關掉選單、再送出回答）需要 BAT `>= 0.8.1-pre.4`；複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 本身最低仍是 `0.8.0-pre.3`（`bat_contract` 仍是 `2`，選單交接以 `inbox_features` 的新值 `menu` 告訴 BAT）。搭舊 BAT（例 `0.8.1-pre.3`）時 BAT 不理會 `menu_open`，選單開著時在終端的選單作答即可；新 BAT 搭 CT 6.3.x 時，被關掉的選單裡沒答的題可能被 6.3.x 塔台重開成新選單，從待辦分頁逐題回答時每題多一次代按 Esc。寫入後自檢擋重複的鍵是 CT 這一側的改動，沒有 BAT 門檻。契約 v2 以外的功能最低仍是 `>= 0.7.0-pre.7`（見[待辦分頁 › CT 6.4.0 與 BAT 0.8.1-pre.4](../deep/features/bat-todo#versions-640)）。6.5.0 是 MINOR：Antigravity CLI（agy）當 Worker 與塔台需要 BAT `>= 0.8.1-pre.7`（塔台不比較版號，看 BAT 回傳有沒有 `agentSessionId` 鍵與 `agent-menu: ok` 能力行）；面板「▶ 執行」開的 Worker 分頁（Claude Code、Codex、agy）和塔台派工一致、受限 Worker，以及從面板一鍵派 agy Worker，需要 BAT `>= 0.8.1-pre.8`。只用 Claude Code、Codex 時門檻不變：契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、複選畫面仍是 `0.8.0-pre.8`、推薦標記與放棄控制項仍是 `0.8.0-pre.4`（`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變）。舊 BAT 不派 agy Worker，也不要在 yolo 下用 agy 當塔台；BAT `0.8.1-pre.6` 搭 agy 塔台時印一行、改用文字範本（見 [Antigravity CLI（agy） › 需要的 BAT 版本](../deep/features/antigravity#versions)）。6.5.1 是 PATCH，沒有新門檻：`menu_open` 的建議寫入順序改成兩步，是 CT 這一側的寫法；BAT `0.8.2-pre.1`（選用，已含在 `0.8.2` 正式版）起，選單開出來之前從待辦分頁送出的回答會先保留、等選單開出來再送，較舊的 BAT 照舊運作（回答變成排隊訊息，塔台當一般回答處理；見[待辦分頁 › 選單開出來之前送出的回答](../deep/features/bat-todo#menu-early)）。6.5.2 也是 PATCH，最低版本都不變（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）：BAT `0.8.2-pre.3`（選用，已含在 `0.8.2` 正式版）起，面板「▶ 執行」派出、綁定唯一已宣告塔台的 Worker 帶塔台的模式，Windows PowerShell 5.1 分頁可以派 agy Worker，塔台派出的 Codex Worker 不再停在「Trust this folder?」（BAT 只對那次的工作資料夾設定信任、不寫進 Codex 設定檔；CT 的派工命令不變）；接回同一個塔台時 BAT 還原宣告，「保留」接回要 `0.8.1-pre.1`、升級後自動接回要 `0.8.2-pre.2`（見[待辦分頁 › BAT 重開或升級之後](../deep/features/bat-todo#redeclare)）。6.6.0 是 MINOR：收尾清單 `*clear` 與 context 門檻提醒不需要 BAT；自動換新對話與 BAT 的門檻設定需要 BAT `>= 0.8.2-pre.5`，並在 BAT 設定開啟自動換新（門檻值不看開關；塔台不比較版號，看 `bat_whoami` 有沒有 `towerAutoNewConversation` 鍵），只限 Claude Code 塔台。其他門檻都不變（契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`；`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變），見[塔台收尾清單 › 需要的 BAT 版本](../deep/features/tower-wrapup#versions)。6.7.0 是 MINOR，沒有新的 BAT 門檻：內建 BMAD v7 的方法論轉接 `bmad7`（要明寫 `methodology: bmad7`，另裝 `bmad7-guide`）、收尾清單在不是 git repo 的專案的例外、決策編號三位以上，都是 CT 這一側的規則；需要的 BAT 與 6.6.0 相同（契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`、自動換新仍是 `0.8.2-pre.5`；`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變），方法論契約仍是 `ct-methodology-adapter/v1`。6.8.0 是 MINOR：待決、待執行編號顯示專案前綴（設了 `project-prefix` 時塔台的文字寫 `XX-U-48`），BAT 待辦分頁與總覽也顯示長形需要 BAT `>= 0.8.2-pre.9`（已含在 BAT `0.8.2` 正式版）；更舊的 BAT 不認得狀態檔頂層的 `id_prefix` 與 `inbox_features` 的新值 `prefix`，照舊顯示短形 `U-48`、照常能回答，不會壞（塔台的回覆文字一律長形，CT 不看 BAT 版號）。沒設前綴的專案沒有任何變化。其他門檻都不變（契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`、自動換新仍是 `0.8.2-pre.5`；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`），見[待辦分頁 › CT 6.8.0 與 BAT 0.8.2-pre.9](../deep/features/bat-todo#versions-680)。6.8.1 是 PATCH，行為不變，沒有新門檻：需要的 BAT 與 6.8.0 相同，下表的資料也與 6.8.0 相同（見[待辦分頁 › CT 6.8.1](../deep/features/bat-todo#versions-681)）。6.9.0 是 MINOR（`auto_commit` 也管塔台檔），沒有新門檻：需要的 BAT 與 6.8.1 相同，`bat_contract` 仍是 `2`（見[塔台收尾清單 › 塔台檔的 commit](../deep/features/tower-wrapup#auto-commit)）。6.10.0 是 MINOR（工單的產出文件 `deliverables`）：只有「產出文件」這一項需要 BAT `>= 0.8.3-pre.2`（預覽版），舊 BAT 直接忽略這個鍵；其他門檻都不變，`bat_contract` 仍是 `2`（見[工單系統 › 工單的產出文件](../deep/features/work-orders#deliverables)、[待辦分頁 › CT 6.10.0 與 BAT 0.8.3-pre.2](../deep/features/bat-todo#versions-6100)）。6.10.1 是 PATCH（開原生選單時待決與 `menu_open` 同一筆寫入、選單 `header` 寫題號），沒有新門檻：需要的 BAT 與 6.10.0 相同，下表的資料也與 6.10.0 相同；選單開出來之前送出的回答仍由 BAT `>= 0.8.2-pre.1` 保留（見[待辦分頁 › CT 6.10.1](../deep/features/bat-todo#versions-6101)）。6.11.0 是 MINOR（熱檔大小預算依 BAT 回報的 `ctReadLimitBytes` 分兩級）：要用 3 MiB 預算需要 BAT `>= 0.8.4-pre.1`（預覽版），遠端視窗的 bat-server 也要同版；沒有這個欄位時塔台照 400 KB 預算與 512 KiB 上限，與 6.10.1 相同，舊 BAT 不必升級也不會出錯；CT 只看欄位在不在、不比 BAT 版號。其他門檻都不變，`bat_contract` 仍是 `2`（見[觀測與改進 › 兩級預算](../deep/features/observability#budget-tiers)）。6.12.0 是 MINOR（API 額度 Worker）：要用 API 額度 Worker 需要 BAT `>= 0.8.4-pre.6`（含正式版 0.8.4），並在 BAT 設定打開「自動判斷使用 API 額度」；BAT 沒有回報 `apiCreditWorker` 時塔台一律派訂閱 Worker，與 6.11.0 相同，舊 BAT 不必升級也不會出錯；CT 只看這個鍵在不在、不比 BAT 版號。6.12.1 是 PATCH（`*insights sessions` 的價目表補 Claude Opus 5.6、Sonnet 5.6 等 4 個模型），沒有新門檻：需要的 BAT 與 6.12.0 相同，下表的資料也與 6.12.0 相同。6.13.0 是 MINOR（`*insights sessions` 列出未計價模型、Haiku 5.5 長 prompt 分段計價、API 額度 Worker 的模型係數補 Fable 與 Haiku），也沒有新門檻：需要的 BAT 與 6.12.1 相同，下表的資料也與 6.12.1 相同。6.14.0 是 MINOR（對應 BMAD-METHOD v7.3.0：`bmad7` 的執行層改派 Amelia；v6 的 spec 流程一張工單可以涵蓋多個 story），也沒有新的 BAT 門檻：需要的 BAT 與 6.13.0 相同；用 `methodology: bmad7` 的專案要 BMAD-METHOD 7.3.0 以上並設 `active_initiative`（見下方〈bmad-guide〉一節的 BMad-Method v7）。6.15.0 是 MINOR（熱區工單太多時提醒執行 `*archive`、新設定鍵 `archive_hint_threshold`；`RECOVERY_PENDING` 回答後重派仍被擋就停下；四項小修），也沒有新的 BAT 門檻：需要的 BAT 與 6.14.0 相同；BAT `0.8.5-pre.5` 起 `RECOVERY_PENDING` 的錯誤訊息會指出提示在第一個 BAT 視窗，只是訊息更清楚，不是門檻。6.16.0 是 MINOR（兩個熱檔的塔台讀取預算、〈立即待辦〉收工封存、〈允許的連帶修改〉與「需要使用者動手」題型、幾項小修），也沒有新的 BAT 門檻：需要的 BAT 與 6.15.0 相同；「需要使用者動手」沿用既有的提問通道與 `A-n` 回答格式，塔台讀取預算是 CT 自己的預算。其他門檻都不變，`bat_contract` 仍是 `2`（見[API 額度 Worker](../deep/features/api-credit-worker#versions)）。BAT `0.8.2` 是 `0.8.1`、`0.8.2` 預覽線的正式版，已包含上表產出文件、熱檔預算分級與 API 額度 Worker 以外的所有 BAT 門檻（最高是 `0.8.2-pre.9`），搭 CT 6.16.0 用 BAT `0.8.2` 即可，要在 BAT 看到產出文件再裝 `0.8.3-pre.2` 以上，要用 3 MiB 預算（6.16.0 起 `_tower-state.md`、`_decision-log.md` 另受塔台讀取預算 200 KB、400 KB 限制）再裝 `0.8.4-pre.1` 以上，要用 API 額度 Worker 再裝 `0.8.4-pre.6` 以上；與 CT 的介面不變，`bat_contract` 仍是 `2`。

<VersionMatrix />

## codex

只有一項功能另外需要 codex 的版本：v5.8.0 起，BAT 用 OSC 7501 判斷 codex 分頁「在等人回答」與「已啟動」，需要 codex `>= 0.163.0`（加上 BAT `>= 0.7.0-pre.9`）。版本不夠時，codex Worker 的狀態一律是「無法判斷」：斷點 D 不會因為 codex 在等人而觸發，啟動確認回 `started: unknown`。其他功能在 Claude Code 與 Codex 上的行為相同，差別只在指令前綴（`/` 與 `$`）。

## bmad-guide

CT 不內嵌 BMad-Method 的內容。需要 BMad 的 workflow 路由時，塔台去讀**另外安裝**的 `bmad-guide` skill；沒裝就靜默改用工單裡手動填的 workflow 欄位，不擋住塔台；CT 5.14.1 起，可用 skill 清單裡有 bmad-guide 卻讀不到檔案時，先提示你一次再改用手動欄位。6.0.0 起這件事由方法論轉接的內建 `bmad` adapter 承接（Level 2 改稱「方法論轉接」，見[功能總覽 › 方法論轉接](/features#methodology)），偵測順序與降級方式不變。

- bmad-guide 顯示 BMad-Method v6.10.0 或更新時，塔台改用 v6.10 起的替代名稱，例如 `bmad-investigate` 已退役、改開 CT 研究型工單或一般調查，`bmad-automator` 改建議 `bmad-loop`。
- 版本低於任務需要時，塔台只顯示升級提示，不阻塞。
- bmad-guide 用 plugin marketplace 安裝（`bmad-guide@control-tower`）時，CT 5.14.1 起塔台偵測得到。CT 5.14.4 起先找塔台所在 agent（Claude Code 或 Codex）自己的安裝：這個 agent 的手動安裝 → 這個 agent 的 plugin → 另一個 agent 的安裝（只拿來讀檔，第一次用到時註明一次）；同一個 agent 裡兩種並存時用手動那份。CT 5.14.0 與 6.0.0-beta.5 以前的 beta 只查 `skills/` 目錄，搭配它們時仍建議用 zip 手動安裝（6.0.0-beta.6 起 adapter 也偵測得到，beta.7 實機驗證過），見 [BMad Guide Skill › 用 plugin 安裝](/guide/bmad-guide#install-plugin)。
- Portal 的內容以 **bmad-guide v6.12.4** 為準。
- **BMad-Method v7**：CT 6.7.0 起另內建 adapter `bmad7`，搭配另一個 skill `bmad7-guide`（目前 v7.3.0，跟 BMad-Method v7 同號，和 `bmad-guide` 可以同時裝）。`methodology` 沒設（`auto`）時只看 `bmad-guide`、永遠不選 `bmad7`；要用 v7 要明寫 `methodology: bmad7`。CT 6.14.0 起 `bmad7`（adapter 0.2.1；6.15.0 是 0.2.2，只改說法）支援 BMad-Method `>=7.3.0 <8.0.0`（以 7.3.0 核對）：執行層派 Amelia（`bmad-agent-dev`），`bmad-build`／`bmad-build-auto` 已棄用、只在工單明寫時照跑，v7 專案要設 `active_initiative`；CT 6.7.0～6.13.0 的 `bmad7` 支援 `>=7.0.0 <8.0.0`（以 7.2.1 核對）、派 `bmad-build`／`bmad-build-auto`，專案還在 7.0～7.2 的留在 CT 6.13.0 或先把專案升到 7.3（見 [bmad7-guide › 和 CT 的關係](/guide/bmad7-guide#ct)）；找不到 `bmad7-guide` 時那一層退成自由文字（見[功能總覽 › BMAD v7](/features#bmad7)、[bmad7-guide](/guide/bmad7-guide)）。CT 6.6.0 以前沒有 `bmad7`，v7 專案請設 `methodology: none` 或用自由文字。

## BAT 太舊時會怎樣

大多數情況只是「那個功能不啟用」：

- 回收 Worker 分頁失敗：一行警告，照常收單或派工。
- 啟動確認的參數不被接受：去掉參數重派一次，本 session 之後不再帶。
- BAT 提問通道不可用：回到工單檔往返，題目本來就已經寫在工單裡。
- 查詢通道不可用：改走 helper、讀檔案或用 git 計算。
- 不支援契約 v2（v6.1.0 起）：塔台只重送一次宣告、印一行降級提示；沒有待辦分頁，待決事項仍列在每次回覆的結尾（見[待辦分頁](../deep/features/bat-todo#fallback)）。
- 不支援 agy（v6.5.0 起）：塔台不派 agy Worker；agy 塔台印一行、暫停改用文字範本，yolo 下另印警語，請改 `ask` 或改用 Claude Code／Codex 當塔台（見 [Antigravity CLI（agy）](../deep/features/antigravity#versions)）。
- 比 `0.8.2-pre.1` 舊（v6.5.1 起）：選單開出來之前從待辦分頁送出的回答不會先保留，照舊變成排隊訊息；塔台收到時當一般回答處理，你已在選單答過同一筆就照「晚到的那一行」處理（見[待辦分頁 › 選單開出來之前送出的回答](../deep/features/bat-todo#menu-early)）。
- 比 `0.8.2-pre.3` 舊（v6.5.2 起）：面板「▶ 執行」派出的 Worker 沒有模式，照 `ask` 收尾，完成訊息預填在塔台輸入框、要你按 Enter；Windows PowerShell 5.1 分頁派 agy Worker 會 exit `8`，改用 pwsh 7 或 Git Bash；塔台派出的 Codex Worker 遇到未信任的資料夾照舊停在「Trust this folder?」（見[派工 › 面板「▶ 執行」與受限 Worker](../deep/features/dispatch#panel-run)）。
- 比 `0.8.2-pre.2` 舊（v6.5.2 起）：升級 BAT 後接回的塔台，宣告不一定還原；待辦分頁說沒有已宣告的塔台時，在塔台分頁再執行一次 `/control-tower`。
- 比 `0.8.2-pre.5` 舊（v6.6.0 起）：`*clear` 全過後不會自動換新，塔台印手動兩行（`/clear`、`/control-tower`），自己打即可；context 門檻提醒改用 CT 的 `clear_threshold_pct`。BAT 是新版但沒開自動換新時，換新同樣印手動兩行（見[塔台收尾清單 › 換新](../deep/features/tower-wrapup#renew)）。
- 比 `0.8.2-pre.9` 舊（v6.8.0 起）：設了 `project-prefix` 的專案，待辦分頁照舊顯示短形 `U-48`、照常能回答；塔台的回覆文字是長形 `XX-U-48`，兩邊寫法不同但指同一題（見[待辦分頁 › 題號前綴](../deep/features/bat-todo#prefix)）。
- 比 `0.8.3-pre.2` 舊（v6.10.0 起）：工單的 `deliverables` 被忽略，待辦分頁沒有「📦 產出文件」區、指揮塔沒有「📦 產出」頁籤；工單卡片與其他功能照舊（見[待辦分頁 › 產出文件](../deep/features/bat-todo#deliverables)）。
- 比 `0.8.4-pre.1` 舊（v6.11.0 起），或遠端視窗的 bat-server 沒升級：塔台分頁不回報 `ctReadLimitBytes`，塔台照 400 KB 預算與 512 KiB 上限量檔，與 6.10.1 相同；超過 512 KiB 的熱檔在指揮塔面板讀不到（見[觀測與改進 › 兩級預算](../deep/features/observability#budget-tiers)）。
- 比 `0.8.4-pre.6` 舊（v6.12.0 起）：`bat_whoami` 沒有 `apiCreditWorker` 鍵，塔台一律派訂閱 Worker，與 6.11.0 相同；BAT 主程式支援而 helper 太舊時（`Unknown option '--credit'`），塔台改派訂閱一次、本 session 不再派 API（見 [API 額度 Worker › BAT 拒絕與舊 helper](../deep/features/api-credit-worker#exit-14)）。

只有一個例外會**停下來等你**：隔離工單（`--isolation worktree`）在舊 BAT 上回 exit `1` 時，塔台不會自動改成非隔離派工，而是停下等你決定；非隔離的工單不受影響。

`BAT_HELPER_NODE` 沒有版本門檻：本機沒有這個變數就用 `node`，只有遠端分頁才由 BAT 注入。

## 和 BAT 站的對照

BAT 站也有一張相容表，是從 BAT 的角度列（<BatLink path="compatibility">BAT 站：相容版本</BatLink>）。兩張表的最低版本一致。「收單後回收 Worker 分頁」與沿用它的「重派前回收」兩端都是 `>= 0.6.1-pre.4`：CT 原本寫 `0.6.1-pre.3`，v5.12.3 依 BAT 的相容表更正（pre.3 已有這個指令，但分頁剛有輸出會回 `BUSY`；等輸出安靜再關自 pre.4 起，見 CT CHANGELOG [5.12.3]）。

## 預發行（Beta、RC） {#preview}

上面的表格只列**正式版**。CT 6.0.0 是正式版，已列入表格；v6 的 Beta 與 RC（v6.0.0-pre.1～v6.0.0-rc.1）是預發行，內容都已納入 6.0.0。下面保留預發行期間各版的 BAT 對照作為歷史參考，各版的內容與當時的下載見「實驗功能」的[方法論轉接](../preview/methodology-adapters)。

BAT 指揮塔總覽讀塔台狀態摘要的版本需求如下；v5.13.0 起穩定版也寫同一份摘要（上表也列了這一項）：

| 功能 | BAT | CT |
|---|---|---|
| 總覽顯示最後更新與進行中工單 | `>= 0.7.1-pre.7`（預覽版） | 不限版本（BAT 直接讀工單檔） |
| 總覽顯示下一個編號與待辦 | `>= 0.7.1-pre.7`（預覽版） | 穩定版 `>= v5.13.0`（含 6.0.0、6.0.1、6.0.2、6.1.0、6.1.1、6.2.0、6.3.0、6.4.0、6.5.0、6.5.1、6.5.2、6.6.0、6.7.0、6.8.0、6.8.1、6.9.0、6.10.0、6.10.1、6.11.0、6.12.0、6.12.1、6.13.0、6.14.0、6.15.0、6.16.0）；v6 預覽版 `>= v6.0.0-pre.1`（含 Beta v6.0.0-beta.1～v6.0.0-beta.12 與 RC v6.0.0-rc.1）。塔台寫出 `_tower-state.md` 的機器可讀摘要 |

CT 版本不夠時，總覽只是少了這兩項，其他照常顯示。方法論轉接本身沒有改變 BAT 介面，也沒有提高 CT 要求的最低 BAT 版本；beta.1～beta.12 與 rc.1 的 BAT 介面與最低 BAT 版本都和 v6.0.0-pre.1 相同；beta.2 改的環境偵測寫法（bash 用 `compgen -e` 只列名稱）是 CT 這一側的指令寫法，不需要新的 BAT 版本。

beta.3 新增 BAT 塔台面板讀取契約：CT 寫的決策日誌、BUG／PLAN 索引、塔台狀態等檔案要長什麼樣、多大以內，BAT 指揮塔面板才讀得到（見 [BAT 塔台面板為什麼會空](../deep/features/observability#bat-panel)）。契約對照 BAT `0.7.1-pre.8`（預覽版）寫成，規範的是 CT 寫檔的格式與大小，不是新的最低 BAT 版本；穩定版 v5.13.0 起也有同一份契約，v5.13.1 把穩定版契約的對照版本改成 BAT `0.7.1-pre.9`（讀不到時顯示「無法讀取」），一樣沒有提高最低 BAT 版本。

beta.4 的 BAT 介面同 beta.3；面板讀取契約改成對照 BAT `0.7.1-pre.9`（預覽版）：pre.9 起讀不到檔時顯示「無法讀取」、`critical` 在任何讀取路徑都算 High，更舊的 BAT 照舊靜默變空，所以 400 KB 預算保留。這和穩定版 v5.13.1 是同一份契約，同樣不是新的最低 BAT 版本。beta.4 另把通知改成用完整工單 ID（設了前綴就含前綴），這是 CT 這一側的寫法，派工命令與 BAT 介面不變，不需要新的 BAT 版本。

beta.5 的 BAT 介面同 beta.4：移植的是穩定版 v5.14.0 的 plugin 安裝就緒規則，派工命令、斷點 A 的判定格式與最低 BAT 版本都不變，不需要新的 BAT 版本。BAT 對 Codex 派工送的是 `$ct-exec`，plugin 版的 Codex 叫不到，所以接 BAT 派工的 Codex 用 zip 手動安裝；Beta 本來就只提供 zip、沒有 plugin，不受影響。

beta.6 的 BAT 介面同 beta.5：移植的是穩定版 v5.14.1、v5.14.2 的規則，派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變。其中 Codex 搭配 BAT 派工改成依 BAT 版本：BAT `>= 0.7.2-pre.1` 依 Codex 端的安裝方式送 `$ct-exec` 或 `$ct:ct-exec`，zip 與 plugin 都能接派工；更舊的 BAT 一律送 `$ct-exec`，只有 zip 手動安裝叫得到。Codex 用 plugin 接 BAT 派工才需要 BAT `>= 0.7.2-pre.1`；Beta 本身只提供 zip，只有同一台機器另裝穩定版的 CT plugin 時才相關，這條端到端流程還沒實機驗證。

beta.7 的 BAT 介面同 beta.6：移植的是穩定版 v5.14.3 的「一個塔台、多個巢狀的獨立 repo」配置文件，派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。這個配置用穩定版 CT 5.14.2 搭配 BAT `0.7.2-pre.1` 實機驗證過；它要另開一個指向上層的 BAT workspace，面板一鍵派工還沒實機驗證（Beta 已知未驗第 20 項，beta.8 起改編為第 18 項；穩定版 v5.14.3 同樣還沒驗）。

beta.8 的 BAT 介面同 beta.7：移植的是穩定版 v5.14.4 的「找方法論 skill 依 runtime 分開、Claude plugin 位置只有一處」，並讓方法論 adapter 的 probe 可以標選填的 `runtime`；這些都是塔台這一側找檔的規則，派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。

beta.9 的 BAT 介面同 beta.8：移植的是穩定版 v5.15.0 的「一次問多題時塔台只被叫醒一次」、同一批重複通知的最少檢查、逐題計算的等待租約與「斷點 A 看字串結尾」。派工命令與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻：`--ask` 仍需要 BAT `>= 0.7.0-pre.7`；前幾題用的 `--ask --no-pty-write` 從 `0.7.0-pre.7` 起就是這個行為，BAT `0.7.2-pre.4` 起列為正式契約（最後一題送不上時，`0.7.2-pre.4` 起另印一行 `ask: NOTIFY_STEP`，可選用、不得依賴）。斷點 A 的關鍵字與工單 ID 格式也不變，只改成看字串結尾。穩定版 v5.15.0 是同一套規則（見上表）。

beta.10 的 BAT 介面同 beta.9：新增的 token 用量統計讀的是 Claude Code 留在本機的 session 紀錄，派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。塔台收單時補記 Worker 的 session id，用的是 BAT MCP `bat_get_state` 回傳的 `claudeSessionId`，需要 BAT `>= 0.7.1-pre.1` 並接上 BAT MCP；沒有就跳過補記，收單照常。另一條是寫法規則：在 BAT 下啟動 Claude 時，啟動參數不得放 `--settings`，否則 BAT 不注入 hooks，blocked 偵測、`--wait-started` 與 session id 回報會同時失效；要換 skill 組合改用專案的 `.claude/settings*.json`。helper 輸出 `question:` 等行的行首兩個空白是 BAT 既有的輸出，CT 只是寫明解析要容許，不需要新的 BAT 版本。這些都只在 v6，穩定版 v5.15.0 沒有。

beta.11 的 BAT 介面同 beta.10：執行中補充工單只靠 Worker 讀工單檔，不要求 BAT 開放寫入 Worker 分頁；派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。選用的跨 session 提醒只限 Claude Code 塔台＋BAT 派出的 Claude Code Worker（BAT `>= 0.7.1-pre.1`）：塔台用 ListAgents 與 BAT MCP `bat_list_terminals`（`scope: mine`）的 `claudeSessionName` 找自己的 Worker，找不到（例如 Codex Worker）就不送，靠 Worker 的節點檢查。BAT `>= 0.7.3-pre.8` 起，塔台停在權限對話框或等你回答問題時，Worker 的通知會延後送進塔台輸入框，塔台縮圖顯示「待送通知 N」，不會替你按 Enter；CT 的判讀規則不變。帶 `--settings` 啟動的分頁不保留這類通知（BAT `>= 0.7.2-pre.8` 起這類分頁也不會出現工作區的「等待你回應」⚠️，這是在 BAT 下不放 `--settings` 的第二個理由）；每個塔台最多 8 筆，第 9 筆照現有的通知失敗處理；遠端 bat-server 也要升到同版。這些都是文件補註，不升 BAT 照舊可用；只在 v6，穩定版 v5.15.0 沒有。

beta.12 的 BAT 介面同 beta.11：新增的工具清單建議 `*insights tools` 只讀 Claude Code 留在本機的 session 紀錄與設定檔，不經過 BAT；派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。報告給的套用建議照舊不在 BAT 的 Claude 啟動參數放 `--settings`，改用專案的 `.claude/settings*.json`；套用與否由你決定，改完開新 session 才生效。只在 v6，穩定版 v5.15.0 沒有。

rc.1（RC，正式版候選）的 BAT 介面同 beta.12：本版只有修正（Worker 塔台補充檢查的寫法與文件），不經過 BAT；派工命令、斷點 A 的判定格式與 CT 要求的最低 BAT 版本都不變，沒有新的版本門檻。

beta.1 改成 BUG／PLAN／EXP 預設開啟，啟用時立即產生 `_bug-tracker.md`、`_backlog.md`，BAT 指揮塔面板的「臭蟲」與「待辦池」因此不必等第一次 `*sync` 就有檔可讀；這不需要新的 BAT 版本。

## 延伸閱讀

- CT `auto-session.md` § BAT 內部終端路由（Better Agent Terminal）› 依賴的 BAT 基礎設施、§ 舊版 BAT 降級規則（帶前綴 `--workorder`）
- CT `yolo-mode.md` § 相容性 › BAT / Worker 版本相容
- CT `version-governance.md` § 歷史版號表、§ 相容性注意
- CT `enhancement-integration.md` § Level 2：方法論轉接（methodology adapter）
- Guide `references/bat-integration.md` § 版本對照表

Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
