---
title: CT Guide 學習路線
description: 依讀者分流的 CT Guide 教材閱讀順序：新手先讀哪三份，想懂架構、用 yolo、搭配 BAT 或整合其他工具的人各讀哪幾份。
---

# CT Guide 學習路線

<p class="ct-lead">Guide 有十份教材，不必從頭讀到尾。Guide 會從你的用詞判斷你是哪一類讀者，只讀那幾份；你自己讀的時候，也可以照同一套分流挑起點。</p>

這是 [CT Guide](./ct-guide)（`control-tower-guide`）的學習路線，教的是 CT。要學 BMad-Method，問另一個 skill [BMad Guide](./bmad-guide)（v6），v7 問 [bmad7-guide](./bmad7-guide)。

## 依讀者分流

Guide 回答前會先看問題裡的關鍵詞。像「入門、開始、新手、第一次、什麼是、怎麼用」這類詞，表示你是新手，它會從 `concepts.md` 和 `ecosystem.md` 開始講，再帶到 `work-order-lifecycle.md`。問到「三層、同構、Layer 1、跨專案、除錯、Playbook、決策日誌」，就改走架構那幾份；問到 YOLO、斷點、落點檢查、單一權威，走派工與治理；問到 BAT、Worker 分頁、範圍權杖，走 BAT 整合。

下面每條路線列出 Guide 的教材順序，以及 Portal 裡對應的入口頁。

<LearningPath />

## 新手路線：先讀這三份

1. **`concepts.md`**：CT 的核心哲學。為什麼把塔台和 Worker 分開、Worker 為什麼不帶狀態、塔台有哪些不能碰的硬邊界、為什麼一切以檔案為準。
2. **`ecosystem.md`**：CT 有哪些零件。8 個 skill 各自的 `/` 與 `$` 入口、`*`／`/`／`$` 三軌前綴、塔台指令、四級能力與完整設定表。
3. **`work-order-lifecycle.md`**：一張工單從開單到收單的完整過程，包括狀態機、Worker 執行的四個階段、回報規範與 commit 規則。

讀完這三份，再到 Portal 看[一張工單的一生](/lifecycle)，就能把概念對到實際的操作。

比起讀文件更想先看影片，可以從[推廣影片（第二季）](/podcast)的 S2-01、S2-03 開始。

## 進階路線：依主題挑

新手路線之外的七份教材彼此獨立，依你遇到的問題挑著讀即可。

- **`three-layer-arch.md`**：Core、Global、Project 三層資料各放什麼、誰能寫哪一層、設定的四層覆蓋、學習紀錄的分流，以及塔台自己的狀態檔與決策日誌。→ Portal：[三層資料與記憶](/deep/principles/data-layers)
- **`runtime-dispatch.md`**：派工怎麼和終端無關地運作。auto-session 四階、`CT_MODE` 怎麼送到 Worker、YOLO 的斷點 A–E、Claude Code 與 Codex 的中立性、成功判讀與降級鏈。→ Portal：[派工：auto-session 與 BAT](/deep/features/dispatch)、[yolo 與斷點 A–E](/deep/features/yolo)
- **`bat-integration.md`**：和 BAT 有關的一切。BAT 定介面、CT 照契約呼叫的分工，兩座塔台怎麼協作，一張 Worker 分頁的生命週期，範圍權杖、隔離派工、查詢通道、斷點 D，以及 CT 與 BAT 的版本對照；6.1.0 起另有 BAT ↔ CT 契約 v2（待辦分頁）一節，6.2.0 起再加〈推薦項、放棄與暫停選單〉一小節，6.3.0 起再加〈放棄只當原因、多選與確認行〉一小節，6.4.0 起再加〈選單開著時待辦分頁作答〉一小節，6.5.0 起再加〈Antigravity CLI（agy）當 Worker 與塔台〉一小節（預覽期間的說法保留在 `preview-antigravity-worker.md`），6.5.1 起〈選單開著時待辦分頁作答〉多一段〈為什麼 `menu_open` 分兩步寫〉，6.5.2 起〈塔台分頁角色宣告〉多一段〈BAT 重開或升級之後，宣告還在嗎〉，6.10.1 起〈選單開著時待辦分頁作答〉再多一段〈為什麼 6.10.1 改回同一筆寫入、選單 `header` 寫題號〉，6.11.0 起再加〈熱檔大小預算與 BAT 讀取上限〉一小節（詳細的在 `preview-read-limit-budget.md`），6.12.0 起版本對照表加 API 額度 Worker 一列（詳細的在 `preview-api-credit-worker.md`）。→ Portal：[派工：auto-session 與 BAT](/deep/features/dispatch)、[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo)、[Antigravity CLI（agy）](/deep/features/antigravity)、[相容版本對照](/versions/compatibility)
- **`governance.md`**：各道護欄的設計理由。落點檢查為什麼「身分不能用路徑證明」、摘要授權規則、單一權威定義、Layer 1 寫入機制、版本治理、合併護欄與棄用條款。→ Portal：[治理：單一權威與「摘要不具權威」](/deep/principles/governance)、[落點檢查](/deep/features/landing-check)
- **`advanced-patterns.md`**：五種跨專案協調類型、多塔台、中斷與恢復、mono-repo（含 v5.14.3 起一個塔台管多個巢狀的獨立 repo）、除錯防線、品質閘門、Worker 的四項防護、新手村、`ct-insights`、`ct-evolve`、FIELDGUIDE、歸檔與遷移。→ Portal：[跨塔台與跨專案協作](/deep/features/multi-tower)、[觀測與改進](/deep/features/observability)
- **`integration.md`**：CT 怎麼接其他工具。Level 1 ECC（6.0.0 起退場）、Level 2 外部 bmad-guide 與 6.0.0 起的方法論轉接、Level 3 mem0，Codex 整合、Playbook 引擎、`*import` 與 `*onboard`。→ Portal：[功能總覽](/features)

- **`preview-methodology.md`**（6.0.0 起）：方法論轉接的設計理由、實測證據與各家方法論的定位，以及預發行期間每一版的改動；6.0.0 起保留作為歷史參考。→ Portal：[功能總覽 › 方法論轉接](/features#methodology)、「實驗功能」的[方法論轉接](/preview/methodology-adapters)
- **`preview-bmad7.md`**（6.7.0 起，檔名保留預覽時的 `preview-` 字首）：CT 內建的 BMAD v7 方法論轉接 `bmad7`：為什麼 v6 與 v7 不能共用一份 adapter、預設仍是 v6、v7 專案保護、`built` 與 `done` 由誰寫、`blocked` 之後重派，以及 6.7.0 另外的改動。→ Portal：[功能總覽 › BMAD v7（`bmad7`）](/features#bmad7)、[bmad7-guide](./bmad7-guide)
- **`preview-api-credit-worker.md`**（6.12.0 起，檔名保留預覽時的 `preview-` 字首）：API 額度 Worker：為什麼附送額度只涵蓋 `claude -p`、兩層開關、判斷表與預算表、軟上限與覆寫下限、BAT 拒絕（exit `14`）與改派訂閱、包裝程式代送、收單補記花費、Worker 的 `CT_RUN_MODE=print`，以及已驗與未驗。→ Portal：[API 額度 Worker](/deep/features/api-credit-worker)

第十一份 `diagrams.md` 是圖表規格，給 Guide 自己畫圖時用，讀者不需要讀；它定義了哪些圖、節點代表什麼、點下去要展開哪一章（見 [CT Guide Skill](./ct-guide) 的「圖是現場畫的，而且可以點」一節）。

## 在意 Workflow 的人

如果你想知道 Claude Code 的 Workflow 工具在 CT 裡的位置，先讀 `concepts.md` 的「Workflow：單張工單內的執行方式」一節，再看 `advanced-patterns.md` 裡 `ct-insights` 與 `ct-evolve` 的規則。Portal 的對應篇是[自我學習、Playbook 與 Workflow](/deep/features/learning-playbook-workflow)。

## Portal 和 Guide 的分工

Portal 不重寫 Guide 的教材，這一頁只放摘要和導讀。想深入時，裝好 Guide 直接問它，或讀 Guide 的 `references/` 原文；教材本身以 Guide skill 為準。

## 延伸閱讀

- Guide `SKILL.md` § Audience routing、§ Reference file routing
- Guide `references/concepts.md`、`ecosystem.md`、`work-order-lifecycle.md`、`three-layer-arch.md`、`runtime-dispatch.md`、`bat-integration.md`、`governance.md`、`advanced-patterns.md`、`integration.md`、`preview-methodology.md`、`diagrams.md`（各檔 H1 與 H2）

Portal 是摘要，不具權威；與 Guide 或 CT reference 有出入時，以 reference 為準。
