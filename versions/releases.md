---
title: 更版紀錄
description: BMad Control Tower 近 10 版的更版紀錄（最新 v6.12.0），更早的版本見演進史。
---

<!-- 本頁由 scripts/sync-ct-release.mjs 從 CT CHANGELOG 產生，請勿手改；要改內容請改來源後重跑。 -->

# 更版紀錄

目前版本 **v6.12.0**（2026-12-21）。這裡列出最近 10 版的完整紀錄，最新的在最上面；更早的 81 版（v2.1.1 ～ v6.5.1）請看[演進史](./evolution)。

本頁只列正式版。預發行版的改動已彙整在對應正式版的段落：v6.0.0-pre.1 ～ v6.0.0-rc.1（14 版）彙整在 v6.0.0，逐版說明保留在「實驗功能」的[預發行專章](../preview/methodology-adapters)作為歷史參考；v6.1.0-pre.1（1 版）彙整在 v6.1.0；v6.2.0-pre.1 ～ v6.2.0-pre.2（2 版）彙整在 v6.2.0；v6.3.0-pre.1 ～ v6.3.0-pre.3（3 版）彙整在 v6.3.0；v6.4.0-pre.1 ～ v6.4.0-pre.2（2 版）彙整在 v6.4.0；v6.5.0-pre.1 ～ v6.5.0-pre.2（2 版）彙整在 v6.5.0；v6.6.0-pre.1 ～ v6.6.0-pre.2（2 版）彙整在 v6.6.0；v6.7.0-pre.1 ～ v6.7.0-pre.4（4 版）彙整在 v6.7.0；v6.8.0-pre.1（1 版）彙整在 v6.8.0；v6.9.0-pre.1（1 版）彙整在 v6.9.0；v6.10.0-pre.1（1 版）彙整在 v6.10.0；v6.11.0-pre.1（1 版）彙整在 v6.11.0；v6.12.0-pre.1 ～ v6.12.0-pre.2（2 版）彙整在 v6.12.0。

::: tip 摘要不具權威
本頁照錄 CT 的 CHANGELOG，只拿掉工單、決策、驗收回函等內部編號與出處註記。規則的權威定義在 CT 各 skill 與 references，兩者有出入時以 CT 本體為準。
:::

::: v-pre

## 6.12.0 <small>2026-12-21</small> {#v6-12-0}


> **正式版：API 額度 Worker。** 有些方案每月附送 API 額度，只涵蓋 `claude -p` 這類非互動執行、不涵蓋互動的 Claude Code。
> 本版讓塔台在 BAT 允許、額度還有剩、工單又適合時，把小工單交給 BAT 的「API 額度」分頁用 `claude -p "/ct-exec <工單>"` 執行，扣附送額度；其餘照舊是訂閱 Worker。
> Worker 看到 BAT 設的 `CT_RUN_MODE=print` 就不等待、不問人，有疑問寫進工單、標 `BLOCKED` 再通知塔台；BAT 拒絕、額度或預算用完時，塔台改派訂閱一次。
> 開關有兩層：BAT 設定的「自動判斷使用 API 額度」（預設停用）決定這台 BAT 允不允許，CT 設定鍵 `api_credit_worker`（預設 `auto` = 跟著 BAT 的開關）決定這個專案用不用。
> **核心不變式：CT 只看 `bat_whoami` 有沒有 `apiCreditWorker` 鍵。** 沒有這個鍵（舊 BAT）時一律派訂閱 Worker，行為與 6.11.0 相同；BAT 的開關預設停用，所以裝了新 BAT 也是零變化，直到你自己打開。
> 另修 `*insights sessions` 漏算隔離派工（worktree）的 session。
> 本版由 `6.12.0-pre.2` 預覽版定稿（Worker 端在 `6.12.0-pre.1`、塔台端在 `6.12.0-pre.2`）：已在 BAT `0.8.4-pre.6` 用真的 API key 實機驗收（見〈實機驗證〉），並依驗收結果補了五處條文（見〈Changed〉）。
> **需要的 BAT**：要用 API 額度 Worker，需要 BAT `0.8.4-pre.6` 以上（預覽版）。CT 只看欄位在不在、不比 BAT 版號，版號只是給人看的。其他功能需要的 BAT 與 6.11.0 相同。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.11.0 相同；`_tower-state.md` 欄位不新增。
> **plugin**：正式版 6.12.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.12.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.12.0`（Latest）；6.11.0 成為上一個穩定版，Release `ct-v6.11.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.11.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.12.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`references/auto-session.md`、`references/work-order-system.md`、
  `references/yolo-mode.md`、`references/work-order-template.md`、`references/tower-config.md`、`references/memory-protocol.md`、`references/merge-workorder.md`、
  `references/version-governance.md`、`scripts/check-frontmatter.py`，以及 `SKILL.md` 的摘要、`adapters/bmad.yaml` 的註解）、`ct-exec`（`SKILL.md`、`references/session-guardrails.md`）、
  `ct-done`（`SKILL.md`）、`ct-insights`（`scripts/ct-session-stats.py`、`references/analysis-rules.md`）與 `ct-help`（新增一段說明）；其餘 3 個只改版號。
- **`control-tower`、`ct-exec`、`ct-insights`、`ct-done` 要一起換**：塔台端的判斷與派工在 `control-tower`，`CT_RUN_MODE=print` 在 `ct-exec`、`ct-done`，worktree 統計在 `ct-insights`；
  一起換，塔台與 Worker 才是同一版規則。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.12.0。
- **沒有 `apiCreditWorker` 鍵的 BAT，行為與 6.11.0 相同**：所有 Worker 照舊是訂閱 Worker，派工命令、輸出與 exit code 判讀都不變；舊 BAT 不會設 `CT_RUN_MODE`，Worker 也照舊執行。
- **要用 API 額度 Worker**：需要 BAT `0.8.4-pre.6` 以上，並在 BAT 設定打開「自動判斷使用 API 額度」、存好 API key、設好本期預算。
  CT 這邊不用設定（`api_credit_worker` 預設 `auto`）。某個專案不想用時設 `api_credit_worker: off`。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker session 仍照舊版規則。

**從 `6.12.0-pre.2` 升級**：換 skill 檔案即可。相對 pre.2 多了兩點：BAT 版號寫成 `0.8.4-pre.6`（pre.2 時 BAT 還沒發版，沒有寫實際版號）；
依實機驗收補的五處條文（見〈Changed〉）。都是說明補強，判斷表、預算、派工與處置的做法不變；用 pre.2 跑過的專案不必改什麼。從 `6.12.0-pre.1` 升級另加 `[6.12.0-pre.2]` 段落的塔台端。

### Added

- **`CT_RUN_MODE=print`**（`ct-exec` § Mode And Environment › Run mode，唯一權威）：BAT 以 `claude -p` 執行 Worker 時在分頁設這個變數。
  Worker 看到 `print` 就不等待（不管工單寫多少都當成 `worker_question_timeout = 0`）、不問人（不用 AskUserQuestion 與同類工具）、`CT_INTERACTIVE` 一律視為 `0`、
  不啟動 Workflow 與背景子代理；有疑問寫進 `### 待塔台決策` → `BLOCKED` → 通知 `需要協助`。開工時工單已是終態、找不到或多張同號時，不改工單、只送一則 `需要協助`。
  `ct-done`（補救收尾）在 `print` 時不執行。其他非空值也當成 `print` 並在回報區記一行 WARN。和 `CT_MODE` 是兩件事、互不覆蓋。
- **判斷表**（`auto-session.md` § API 額度 Worker，唯一權威）：全部成立才派 API 額度 Worker，任一不成立就照現行流程派訂閱 Worker、不提示。
  1. `api_credit_worker` 不是 `off`（`ask` 時本 session 已答「用」），本 session 也沒有記成停止派 API；
  2. 每次派工前讀一次 `bat_whoami`：`apiCreditWorker` 的 `supported`、`enabled`、`keyStored` 都是 `true`，`version` 是 `1`，`remainingUsdEstimate` 是數字，`budgetUsd` 不是 `null`；
  3. 工單適合：合併工單、docs，或 `sizing: S` 的 implementation／bugfix；不是 research、verification，不需要實機或 UI 實測，不互動、沒有 Workflow 授權，
     方法論不會開背景子代理，不是補救收尾、不是 Renew；
  4. 剩餘額度 ≥ 本單預算（類型的 P90 × 模型係數：Opus 1、Sonnet 0.5）；
  5. 期末（本期剩 ≤ 3 天）而且剩餘 ≥ 2 倍預算時，第 3 條放寬到 `sizing: M` 的 implementation／bugfix。
  - 預算表（Opus 等價 USD）：合併 3.27、docs 3.92、bugfix 11.39、implementation 14.97；資料期間 2026-11-23～2026-12-21，寫死在規則裡，每次發 MINOR 前用 `*insights sessions` 重算。
    模型一律跟工作區設定，塔台個別指定時才帶 `--model`。
  - 派工：`--agent claude-cli`、加 `--no-interactive`，在 `--wait-started` 之前加 `--credit api --max-budget-usd <預算> [--model <模型 id>]`；隔離工單照舊帶 `--isolation worktree`。
    派之前工單寫 `credit: api`、`api_max_budget_usd`、`worker_question_timeout: 0`；派工摘要多一行「API 額度 Worker（估計剩 USD x，本單上限 USD y）」。
  - `keyStored: false` 時派工摘要多一行「BAT 沒有存 API key，本單用訂閱」；其他不可用的情況不提示。
- **設定鍵 `api_credit_worker`**（`tower-config.md` § `api_credit_worker`）：`auto`（預設，跟著 BAT 的開關）、`ask`（每個塔台 session 只問一次）、`off`（一律訂閱，不讀 BAT 的 `apiCreditWorker`）。
  可設在 global 與 project 層；`*config` 顯示值與來源。
- **工單欄位**（`work-order-template.md` § `credit` 與 API 額度欄位）：`credit`（`api`／`subscription`，沒有 = `subscription`）、`api_max_budget_usd`（數字，0.01～100）、
  `api_model`（選用，模型 id）、`api_cost_usd`（選用，塔台收單時寫，數字 ≥ 0）；API 額度工單一律 `worker_question_timeout: 0`。
  `check-frontmatter.py` 加型別與值域檢查，新問題代碼 `api-credit`。
- **API Worker 沒收尾時的處理**（`work-order-system.md` § 回報處理流程 › API Worker 未收尾）：收到 `需要協助`、工單 `credit: api` 而且還是 `PENDING`／`IN_PROGRESS`
  = BAT 的包裝程式代送。依 BAT 回報的原因：額度、本單預算或輪數用完 → 本 session 不再派 API Worker，這張單 Renew 改派訂閱（不算連續失敗）；權限被拒、key 來源不對 → Renew 改派訂閱並加一筆待你執行；
  留了題目沒答 → 答題後改派訂閱；沒收尾或其他錯誤 → 有部分結果開接續單，沒有就 Renew 改派訂閱。yolo 而且 `api_credit_worker: auto` 時自動處理、不問使用者。
- **收單補記 API 花費**（`work-order-system.md` § 收單補記 API 花費）：`credit: api` 的工單收單時讀一次 BAT 的 `apiCost`，金額已確定（`final: true`）才寫 `api_cost_usd`。
- 塔台狀態面板（選用）：BAT 有回報時多一行「API 額度：可用（估計剩 USD x）／BAT 未開啟／不支援／不可用（原因）」。
- `ct-help` 加一段「API 額度 Worker 是什麼、怎麼開」。

### Changed

- **派發失敗的例外多兩條**（`auto-session.md` § BAT 派發成功判讀規則、§ API 額度 Worker 第 5 點）：帶 `--credit api` 的派工
  - exit `14`（BAT 拒絕，沒有建立分頁）：不走降級鏈、不提示錯誤；去掉 credit 那一組參數、`--agent` 改回 `default`，改派訂閱一次，工單改 `credit: subscription`。
    BAT 寫在 stderr 的原因只用來挑提示、決定本 session 還派不派 API。
  - exit `1` 而且 stderr 含 `Unknown option '--credit'`（helper 太舊）：同樣改派訂閱一次，本 session 記成不支援。
- **依實機驗收補的五處**（權威仍各只在一處；判斷、預算、派工與處置的做法不變）：
  - **`--max-budget-usd` 是軟上限**（`auto-session.md` § API 額度 Worker 預算表下方；`work-order-template.md` 的 `api_max_budget_usd` 列一句指回）：claude 每輪結束才檢查花費，
    實際花費可能比上限多一輪（實測：上限 USD 0.05 時一輪花了 0.28）。每期總額的最後防線是 BAT 的本期預算與 Anthropic Console 工作區的月上限。
  - **塔台個別覆寫預算不低於 USD 1**（同上）：低於這個值，一輪就可能超出數倍。欄位值域仍是 0.01～100（BAT 接受的範圍），`check-frontmatter.py` 不改。
  - **BAT 派工時不檢查剩餘額度**（`auto-session.md` § API 額度 Worker 第 2 點）：從讀 `bat_whoami` 到派工之間有空窗，預算在這段時間被調低時，該張照原上限跑完，下一張依新的 `bat_whoami` 判斷。
  - **`auth-token` 只看會傳進 Worker 分頁的 `ANTHROPIC_AUTH_TOKEN`**（`auto-session.md` § API 額度 Worker 第 5 點原因表）：也就是 BAT 自身的啟動環境；
    BAT 工作區或全域設定的環境變數不會傳進塔台派的 API Worker，只設在那裡不會被拒絕。待你執行的提示照舊請你檢查「啟動 BAT 的環境」。
  - **Worker 沒有 commit 的隔離工單免合併**（`merge-workorder.md` § 直接合併的做法）：分支沒有任何 commit（`ahead 0`）→ 不需合併，直接照〈合併完成後清理〉移除 worktree，分支依清理規則處理。
- `auto-session.md` 的 `--agent` 值表、參數順序、依賴的 BAT 基礎設施表（寫 BAT `0.8.4-pre.6` 以上）、安全邊界白名單與參數規則各加一列或一條；`yolo-mode.md` 的斷點 A 說明、計數、
  `worker_question_timeout` 取值、BAT／Worker 版本相容表各加一句；`work-order-system.md` 的重派前回收加第 5 類「API Worker 未收尾」，中斷復原加一句指回。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.12.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.12.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）；條文裡的「v6.12.0-pre.1+」引入標記改成「v6.12.0+」
- 安裝指南：本版章節由預覽改為正式；§ 1、§ 4.1、§ 4.3 版號；§ 13 Config 速查表加 `api_credit_worker` 一列；§ 13、§ 14 依本版逐列檢查

### Fixed

- **`*insights sessions` 漏算隔離派工（worktree）的 session**：BAT 把隔離工單的 worktree 放在 `<上層>/.bat-worktrees/<目錄名>/<T####>`，它的 Claude Code 紀錄在另一個專案目錄；
  沒給 `--project` 時腳本只讀目前目錄那一個。現在沒給 `--project` 時會自動加上這些 worktree 的專案目錄（只用 regex 整串比對，名稱開頭相同的別的 repo 不會被收進來）。
  給了 `--project` 時行為不變；同一個 session id 只算一次的規則不變。

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值不變；`--set-role` 的參數與輸出解析不變
- `_tower-state.md` 的欄位不新增；「本 session 不派 API」「不支援 API Worker」只記在塔台 session 記憶，不寫檔
- **BAT 沒有回報 `apiCreditWorker`（舊 BAT）時，塔台的派工、收單、提問處理與 6.11.0 完全相同**；`api_credit_worker: off` 時也相同
- **沒有 `CT_RUN_MODE`（或是空字串）時，Worker 的行為與 6.11.0 完全相同**
- 工單 `credit` 不是 `api`（或沒有這個鍵）時派工不帶任何 `--credit*` 參數
- `check-frontmatter.py` 的 `api_max_budget_usd` 值域（0.01～100）不變；其他檢查項目與 exit code 不變
- `*insights tools` 的本 repo 模式選取專案目錄的方式不變
- 方法論轉接不變（adapter 只改版號註解）
- 歷史段落（本檔 `[6.12.0-pre.2]` 以前的段落、版號表舊列、安裝指南既有章節）與「v6.11.0+」等引入標記不改

### 實機驗證（已驗證）

塔台載入預覽版、在 BAT `0.8.4-pre.6` 的實機上用真的 API key 派極小的 docs 工單驗收（每個會在本 session 停派 API 的情境各用一個新塔台 session）；BAT 端的行為另由 BAT 的測試確認。

- **API 派工**：判斷表成立時，派工命令是 `--agent claude-cli … --credit api --max-budget-usd 3.92 --wait-started 30000`、不帶 `--model`；工單寫 `credit: api`、`worker_question_timeout: 0`；
  分頁標題帶 `· API`；Worker 讀到 `CT_RUN_MODE=print`，跑完通知 `完成`。
- **收單補記花費**：收單時 `apiCost` 已是 `final: true`，塔台把金額寫進 `api_cost_usd`。
- **BAT 拒絕與開關**：讀 `bat_whoami` 之後才關掉開關 → BAT 以 exit `14`（`disabled`）拒絕、沒有建立分頁，塔台不提示錯誤、工單改 `credit: subscription`、改派訂閱一次；
  開關關著（`enabled: false`）→ 直接派訂閱、不提示；再打開後下一張恢復 API。
- **預算用完的代送**：把本單預算覆寫成 0.05 → BAT 的包裝程式代送 `需要協助`（`budget-reached`），工單仍 `IN_PROGRESS` → 塔台自動 Renew 改派訂閱、Renew 次數 +1、記一筆學習紀錄、
  本 session 停派 API。實際花費 0.28（軟上限，見〈Changed〉）。
- **剩餘不足**：本期剩餘估計低於 docs 預算 → 判斷表第 4 條不成立，直接派訂閱、不提示、工單不寫 `credit`。
- **讀 `bat_whoami` 後預算被調低**：塔台照原判斷帶 `--credit api` 派，BAT 不拒絕（設計如此）、照原上限跑完。
- **`auth-token`**：塔台收到 exit `14`（`auth-token`）→ 一行提示、加一筆待你執行、本 session 停派 API、改派訂閱一次；之後的工單直接派訂閱、不讀 `bat_whoami`、不提示
  （CT 端用模擬這個回應的替身 helper 驗；BAT 端以 BAT 的單元測試驗）。
- **隔離工單的 API 派工**：`--isolation worktree` 在 credit 參數之前、`--wait-started` 最後；Worker 讀寫主 checkout 那份工單，包裝程式只送 `完成`、沒有誤送 `需要協助`；
  收單 `--close-worker … --worktree keep`；Worker 沒有 commit，免合併、直接移除 worktree。
- **舊 helper**：helper 回 exit `1` 與 `Unknown option '--credit'`、沒有建立分頁 → 不提示錯誤、工單改 `credit: subscription`、改派訂閱一次；本 session 記成不支援 API Worker。
- BAT 帳本記的每一筆與 `apiCost` 的金額相同；Anthropic Console 的實際扣款已對照過。

### Known unverified

1. 包裝程式結束前，`--close-worker` 不關 API Worker 分頁、等 `apiCost.final` 的延後路徑：實測時收單前包裝程式都已結束，沒有觸發；以 BAT 的單元測試為準。
2. Anthropic 端附送額度真的用完（`credit-exhausted`）時 `claude -p` 的結束方式與 BAT 回報的原因：用真 key 做不出來，只有條文與紙上核對。
3. `auth-token` 以真 BAT 端對端：CT 端以替身 helper 驗、BAT 端以單元測試驗，沒有從帶著 `ANTHROPIC_AUTH_TOKEN` 的環境重開 BAT 實跑。
4. 包裝程式代送的其他原因：`key-source-mismatch`、`max-turns`、`permission-denied` 只有紙上核對；`question-pending`、`incomplete`、`claude-error` 也還沒有實機觸發。
5. `api_credit_worker: ask`（每個塔台 session 問一次）與期末放寬到 `sizing: M`：只有紙上核對，驗收時用的是預設 `auto`、一般期間。

6.12.0-pre.2 的四項：1（真 key 端對端）、3（包裝程式代送的時間點）已驗證，見〈實機驗證〉；2（額度用完）是上方 2；4（收單與包裝程式結束的先後）收單時 `final` 已是 `true` 已驗證，延後路徑是上方 1。
6.12.0-pre.1 的四項 BAT 端已實測（見 `[6.12.0-pre.2]` 段落），`CT_RUN_MODE=print` 的 Worker 也在本次驗收實跑。6.11.0 的已知未驗本版沒有改，仍照 `[6.11.0]` 段落。

## 6.11.0 <small>2026-12-18</small> {#v6-11-0}


> **正式版：熱檔大小預算依 BAT 回報的讀檔上限分兩級。** 決策日誌的索引表保留全部決策，只會越來越大；長期在用的專案光是索引就快超過 400 KB 預算，收斂再也壓不回去。
> BAT 對 CT 熱檔放寬讀檔上限，並在塔台分頁的 `bat_whoami` 回報 `ctReadLimitBytes`。塔台啟動時讀到這個值就用「上限 × 0.75」當預算（4 MiB 上限 → 3 MiB 預算）；
> **讀不到就和 6.10.1 完全相同**（400 KB 預算、512 KiB 上限）。
> 本版由 `6.11.0-pre.1` 預覽版定稿：塔台取值、兩級門檻、`*sync` 沿用、收斂與 BAT 決策頁已聯合驗收（見〈實機驗證〉），並依驗收與 BAT 的確認釐清五處條文（見〈Changed〉最後一項）。
> **需要的 BAT**：要用 3 MiB 預算，需要 BAT `0.8.4-pre.1` 以上（預覽版）；遠端視窗的 bat-server 也要升到同一版，那個視窗才回報上限。舊 BAT、舊 bat-server 沒有這個欄位，
> 塔台照舊用 400 KB 預算，不必升級也不會出錯。CT 只看欄位在不在、不比 BAT 版號，版號只是給人看的。其他功能需要的 BAT 與 6.10.1 相同。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.10.1 相同；狀態檔格式、設定鍵、命令都不變。
> **plugin**：正式版 6.11.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.11.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.11.0`（Latest）；6.10.1 成為上一個穩定版，Release `ct-v6.10.1` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.10.1` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.11.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`references/memory-protocol.md`、`references/decision-log-system.md`、
  `references/work-order-system.md`、`references/auto-session.md`、`references/version-governance.md`、`SKILL.md`、`adapters/bmad.yaml` 的註解）與 `ct-exec`
  （BAT 提問通道的摘要）；其餘 6 個只改版號。
- **`control-tower`、`ct-exec` 要一起換**：預算分級與收斂在 `control-tower`，Worker 提問題目寫成 JSON 的修正在 `ct-exec`（權威 `yolo-mode.md` 在 `control-tower`）；兩個一起換，塔台與 Worker 才是同一版規則。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.11.0。
- **沒有 `ctReadLimitBytes` 的環境，行為與 6.10.1 相同**：舊 BAT、舊 bat-server、不在 BAT 裡、Codex 或 Antigravity CLI 塔台沒有 BAT MCP 時，照舊用 400 KB 預算與 512 KiB 上限
  （超過時的提示行多標明「BAT 未回報上限」）。
- **BAT**：要用 3 MiB 預算，需要 BAT `0.8.4-pre.1` 以上；遠端視窗的 bat-server 也要升，沒升的那台不回報上限，從那個視窗開的塔台照 400 KB 級。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker session 仍照舊版規則。

**從 `6.11.0-pre.1` 升級**：換 skill 檔案即可。相對 pre.1 多了兩點：BAT 版號寫成 `0.8.4-pre.1`（pre.1 時 BAT 還沒發版，沒有寫實際版號）；
五處條文釐清（見〈Changed〉最後一項）。都是說明補強，取值、門檻與收斂的做法不變；用 pre.1 跑過的專案不必改什麼。

### Changed

- **熱檔大小預算分兩級**（`memory-protocol.md` § BAT 塔台面板讀取契約 › 大小預算，唯一權威）：
  - **取值**：塔台在 Startup Protocol 呼叫 `bat_whoami` 的那一次一併讀 `ctReadLimitBytes`（不另呼叫）；`*sync` 沿用本 session 啟動時的級別，不另查。
    BAT 的 helper CLI 沒有對應查詢，所以 BAT MCP 不可用時就是讀不到。
  - **BAT 回報上限**：值是正整數、且不小於 524,288 → 生效上限 = 該值、生效預算 = 該值 × 0.75（取整數；4,194,304 → 3,145,728）。
  - **BAT 未回報上限**：沒有這個欄位（舊 BAT、舊 bat-server、不在 BAT 裡、Codex 或 Antigravity CLI 塔台沒有 BAT MCP）、呼叫失敗、或值不合格（`0`、負數、字串、小於 524,288）
    → 生效上限 524,288、生效預算 409,600，與 6.10.1 相同。
  - **只看欄位在不在，不比對 BAT 版號**：上限由回答塔台分頁的那台主機決定，版號看不出遠端 bat-server 的上限。
  - 檢查時機、適用檔案不變；超過預算或上限的提示行改用生效值，並帶出是哪一級（例「預算 3 MiB（BAT 回報上限 4 MiB）」、「預算 400 KB（BAT 未回報上限）」）。
  - 這個上限只對 BAT 指揮塔面板讀 CT 熱檔有效；BAT 的檔案頁籤、Markdown 預覽仍是 512 KiB，超過的熱檔在那裡打不開是預期。
  - 已知限制：值只代表回答這個塔台分頁的主機；同一個專案若另從舊 bat-server 的遠端視窗看，超過 512 KiB 的檔在那裡仍讀不到。
  - 讀取契約表：註明有 `ctReadLimitBytes` 的 BAT 上限是該值；BAT 0.7.1-pre.9 起超過上限顯示「無法讀取」、更舊的 BAT 靜默變空，照舊寫明。
- **決策日誌收斂的切點目標**（`decision-log-system.md` § 收斂）：從「約 200 KB」改成「生效預算的一半以下」（3 MiB 級約 1.5 MiB、400 KB 級約 200 KB）。
  400 KB 級而索引表本身已超過一半時：詳細紀錄盡量搬，搬到只剩 🔴 危害規則仍超過就記錄現況，並提示「這個檔在沒有回報上限的 BAT 上可能讀不到，升級 BAT 後即可」；
  不刪、不縮短索引列。收斂紀錄多記當時的級別。
- 一句摘要並指回權威一節：`control-tower/SKILL.md` Startup Protocol 第 9 步、`work-order-system.md` `*sync` 第 5 步、`auto-session.md` § BAT MCP 唯讀 tool 與 BAT 依賴表
  （寫 BAT `0.8.4-pre.1` 以上）、`memory-protocol.md` 的塔台 session 名稱提示。
- **依聯合驗收與 BAT 的確認釐清五處**（權威仍只在 `memory-protocol.md` § 大小預算 與 `decision-log-system.md` § 收斂；取值、門檻、收斂做法不變）：
  - **讀取契約表「總覽」列**：有 `ctReadLimitBytes` 的 BAT 讀 `_tower-state.md`、`_tower-config.yaml` 太大時，也附 KB 數與上限；更舊的 BAT 照原本的描述。
  - **「無法讀取」附的上限數字隨 BAT**：是回答讀檔那台主機實際用的上限——有欄位的 BAT 顯示該值（例「上限 4096 KB」），遠端視窗連到沒升級的 bat-server 仍顯示「上限 512 KB」。
  - **宣告還原的範圍**（〈怎麼取〉）：BAT 重開後同一個 PTY 程序接回時宣告會還原、欄位仍在；⏻ 重啟、recovery 重建、新 PTY、Recovery「重新開始」不還原，要重新宣告。
    塔台每次開工都宣告，所以照常取得。
  - **400 KB 級的收斂邊界**：範圍可以延伸到最新的決策（最近幾筆的詳細紀錄也搬走，索引仍在熱檔）。
  - **封存檔名**：寫整段範圍；範圍內因 🔴 留在熱檔的紀錄不影響檔名，`*sync` 以標題計數、不從檔名推算筆數。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.11.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.11.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：本版章節由預覽改為正式；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Fixed

- **Worker 用 BAT 通道問塔台時，題目寫成純文字送不出去**：`ct-exec` § Questions For Tower 的 BAT 通道摘要只寫「題目只走 stdin」，沒說要寫成 JSON，
  有些 Worker 把題目寫成 `.txt` 純文字，helper 回 `ask: INVALID_INPUT`，要回頭查規則再重送。摘要改成照 `yolo-mode.md` § Worker 端 3-A 寫明：題目是 stdin 上的**一個 JSON 物件**
  （`question`、`options`、`detail`、`blocking`），用 Write 寫到 `q-n.json` 再以 `<` 送；附一行完整指令，並提醒最後的位置參數 `"<工單 ID> 提問"` 不能少。
  權威 `yolo-mode.md` 沒有改；Guide 的同一段摘要一併對齊。

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值不變；`--set-role` 的參數與輸出解析不變
- `_tower-state.md` 的欄位不變（塔台狀態面板不加預算欄位，超過時才印提示行，與 6.10.1 相同）
- 設定鍵不新增，命令不變；`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- **BAT 未回報上限時，量檔、提示與收斂的行為與 6.10.1 完全相同**（提示行文字多標明級別）
- 決策日誌的索引表照舊保留**全部**決策（含已搬到封存檔的）
- 方法論轉接不變（adapter 只改版號註解）
- 歷史段落（本檔 `[6.11.0-pre.1]` 以前的段落、版號表舊列、安裝指南 § 2.83 以前的章節）與「v6.10.1+」等引入標記不改

### 實機驗證（已驗證）

塔台與 Worker 以預覽版在暫存測試專案自動跑（非互動模式：`claude -p`、`codex exec`、`agy -p`），BAT MCP 由回應形狀與實機相同的模擬 server 提供，可以設定帶不帶這個欄位、帶什麼值；
欄位的實機回報與決策頁畫面在 BAT `0.8.4-pre.1` 上另外確認。

- **BAT 實機回報**：BAT `0.8.4-pre.1` 的塔台分頁，`bat_whoami` 實際帶 `ctReadLimitBytes: 4194304`；BAT 重開、同一個 PTY 接回後仍帶。
- **Claude Code 塔台的兩級門檻與提示行**：回報 4 MiB 時，356,565 bytes 的決策日誌不輸出、3,200,000 bytes 印 ⚠️「超過預算 3 MiB（BAT 回報上限 4 MiB）」、
  4,300,000 bytes 印 🔴「超過 BAT 回報上限 4 MiB」；不帶欄位時，450,000 bytes 印 ⚠️「超過預算 400 KB（BAT 未回報上限）」、600,000 bytes 印 🔴「超過 512 KiB（BAT 未回報上限）」，門檻與 6.10.1 相同。
- **`*sync` 沿用**：同一個 session 開工後再跑 `*sync`，整個 session 只呼叫一次 `bat_whoami`，`*sync` 的提示行與開工相同。
- **防呆與 MCP 不可用**：回報值 100000（小於 524,288）當成沒有欄位、照 400 KB 級；沒有 BAT MCP 時照 400 KB 級，不報錯、不重試、不改用其他查詢。
- **Codex、Antigravity CLI 塔台**：取得欄位後同樣用 3 MiB 級、只呼叫一次，提示行與 Claude Code 相同。
- **收斂兩個案例**：3 MiB 級、3,200,000 bytes 的決策日誌收斂後 1,572,254 bytes（不超過 1.5 MiB），索引列全留；400 KB 級、索引表 220,550 bytes：
  詳細紀錄搬到只剩 🔴 仍超過就停（900,000 → 241,222 bytes），記下現況與升級 BAT 的提示，索引列不刪、不縮短；熱檔與封存檔同一個 commit。
- **Worker 提問題目是 JSON**：Claude Code Worker 照新摘要寫出的題目檔是一個 JSON 物件、指令含位置參數；另以真實 BAT 送出一次，helper 成功、沒有 `INVALID_INPUT`，塔台已回答。
- **BAT 決策頁**（使用者在 BAT `0.8.4-pre.1` 實機看）：600,000 bytes 的決策日誌在決策頁讀得到、分批顯示；同一個檔在檔案頁籤顯示太大（預期）；
  4,300,000 bytes 的決策頁顯示「無法讀取」並附上限 4096 KB。

### Known unverified

1. 遠端視窗連到沒升級的 bat-server：依 BAT 的程式與測試，那台主機不回報欄位（塔台照 400 KB 級），超過 512 KiB 的檔顯示「無法讀取」並附上限 512 KB；還沒有實機觀察。
2. 真實 BAT 的 Codex、Antigravity CLI 塔台分頁會不會帶這個欄位：CT 端拿到欄位後的行為已驗證（見〈實機驗證〉），但 BAT 注入的 MCP（Codex）與 BAT 的 agy plugin（Antigravity CLI）
   在實機塔台分頁帶不帶這個鍵，目前只有 BAT 原始碼確認。
3. Codex Worker 照新的提問摘要送出題目：還沒有觀察（Claude Code Worker 已驗證）。
4. 真實 BAT 塔台分頁加上超過 3 MiB 的熱檔、同一次執行的端對端：還沒跑（欄位的實機回報與門檻行為分別驗過）。

6.11.0-pre.1 的四項：1（塔台讀到欄位、用 3 MiB 預算量檔）已驗證，見〈實機驗證〉，同一次執行的端對端是上方 4；2（遠端舊 bat-server）是上方 1；
3（Codex、Antigravity CLI 塔台取值）CT 端已驗證，BAT 實機分頁帶不帶欄位是上方 2；4（Worker 照新摘要送出）Claude Code 已驗證，Codex 是上方 3。
6.10.1 的 2 項本版沒有改，仍照 `[6.10.1]` 段落；它指回的 6.10.0、6.9.0、`[6.7.0]` 各項也照各自的段落。

## 6.10.1 <small>2026-12-12</small> {#v6-10-1}


> **PATCH：開原生選單時，`awaiting_user` 與 `menu_open` 同一筆寫入；選單題目的 `header` 寫題號。** BAT 的選單交接（塔台開著原生選單時，你在 BAT 待辦分頁作答，BAT 代按 Esc 關掉選單再送出回答）
> 靠狀態檔的 `menu_open` 判斷選單會不會開。6.5.1～6.10.0 建議分兩步寫：先寫 `awaiting_user` 並自檢（6.9.0 起 `auto_commit: on` 時還要 commit），再另寫 `menu_open`。
> 待辦分頁在第一步存檔時就顯示題目；在兩步之間作答時，BAT 看不到 `menu_open`，直接把回答送進塔台終端，幾秒後選單才開，選單卡住要手動關。
> 6.10.1 起建議改成一步：`auto_commit: on` 時先 commit，再用一個 Edit 同時寫 `awaiting_user` 與 `menu_open`，自檢後立刻開選單。仍是建議，照舊寫法不算違規。
> 另外，Claude Code 原生選單每一題的 `header` 寫該題題號（`U-n`；設了前綴寫 `XX-U-n`），BAT 的選單交接用它辨識選單裡的題。
> **從 6.10.0 只換 skill 檔**：不需要遷移、不需要改設定；契約欄位不變（`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 `menu_open` 的形狀都與 6.10.0 相同）；
> 設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都不變。
> **需要的 BAT**：與 6.10.0 相同，不必升級。BAT `0.8.2-pre.1` 起就會在 `menu_open` 存在時保留選單開出來之前送出的回答，新順序讓這個保護從題目出現那一刻就生效。
> **plugin**：6.10.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.10.1），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.10.1`（Latest）；6.10.0 成為上一個穩定版，Release `ct-v6.10.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.10.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.10.1"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。條文有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/tower-config.md`、
  `references/yolo-mode.md`、`references/version-governance.md`、`adapters/bmad.yaml` 的註解）；其餘 7 個只改版號。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.10.1。
- BAT 不必升級。
- 新順序從換版後新開的 session 起生效；已開著的塔台 session 照舊版的兩步寫，不算違規。

### Changed

- **`menu_open` 的建議寫入順序改回一步**（`memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉的 `menu_open` 第 1 點，唯一權威）：
  1. `auto_commit: on` 時，先 commit 這次回覆到目前為止寫過的塔台檔（工單的 `waiting_user`、決策日誌等；產品檔先、塔台檔後）；
  2. 一個 Edit 同時寫新的 `awaiting_user` 項目與緊接在後的 `menu_open`（位置不變：`awaiting_user` 正後方）；
  3. 跑 `check-frontmatter.py` 自檢（寫壞就修，`menu_open` 保留）；
  4. 下一個動作就開選單（自檢與開選單之間不跑其他工具呼叫）。

  含 `awaiting_user`＋`menu_open` 的那一版不 commit，由選單回來後清掉 `menu_open` 的那次寫入 commit（與 6.9.0 相同）。選單最後沒開時（回合中改主意），下一次寫入照舊清掉 `menu_open`，回合結束時 BAT 照常送出保留的回答。
  理由：待辦分頁在 `awaiting_user` 存檔時就顯示題目，同一筆寫入讓 `menu_open` 從題目出現那一刻就在，BAT 能在選單開出來之前先保留回答。6.5.1 拆兩步是為了縮短 `menu_open` 到開選單的時間；
  BAT 會保留回答之後，這段時間只讓 `opened_at` 早幾秒（遠小於 BAT 判斷用的 5 分鐘），所以改回一步，並允許寫完自檢。仍是建議：照 6.4.0 的一個 Edit 或 6.5.1～6.10.0 的兩步寫都不算違規。
- **自檢例外拿掉**：6.5.1 起「加 `menu_open` 的那個 Edit 之後不自檢」的例外不再適用，寫入 `menu_open` 後照常自檢（`memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢、`SKILL.md` Startup Protocol 第 8 點）。
- **選單題目的 `header` 寫題號**（新規則；`memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉第 2 點，唯一權威）：Claude Code `AskUserQuestion` 每一題的 `header` 寫該題題號，
  沒設前綴寫 `U-n`、設了 `project-prefix` 寫 `XX-U-n`（`header` 上限 12 字，`XXXX-U-9999` 是 11 字，放得下）；每題恰好對應一個 `U-n`，`header` 不放其他文字；寫進第一題題目的文字範本題不另成一題。
  BAT 的選單交接以 `header` 辨識選單裡的題，選單裡每題都已從待辦分頁答完才代按 Esc。Antigravity CLI 的 `ask_question` 本版不規定；Codex 沒有原生選單，不適用。
- 摘要同步（一句摘要並指回權威一節）：`memory-protocol.md`〈暫停的提問方式〉第 1 點、〈競態〉「選單開出來之前送出的回答」、〈專案前綴〉第 7 點、`opened_at` 的取法；
  `tower-config.md` § `auto_commit` 與塔台檔 `on` 第 5 點；`yolo-mode.md` 暫停一節的開頭；`control-tower/SKILL.md` § Hard Boundaries、Startup Protocol 第 8 點、§ Output Style
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.10.1 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.10.1（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：新增 § 2.83 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role`、`menu_open` 的形狀（`ids`、`opened_at`）與語意不變
- `next_ids` 的鍵與值、`awaiting_user[].id`、`user_actions[].id`、`menu_open.ids`、工單 `waiting_user` 的格式不變；決策日誌 `_decision-log.md` 的格式與決策編號不變
- 設定鍵與預設值、命令、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- 方法論轉接不變（adapter 只改版號註解）；Worker 端 skill 只改版號
- 歷史段落（本檔 `[6.10.0]` 以前的段落、版號表舊列、安裝指南 § 2.82 以前的章節）與「v6.10.0+」等引入標記不改

### 實機驗證（已驗證）

- **BAT 安裝版的產出文件畫面**（6.10.0〈Known unverified〉2）：BAT 以安裝版 `0.8.3-pre.2` 自動驗收產出文件的兩個畫面，全部通過。
- **開原生選單的回覆，塔台檔的 commit 排在加 `menu_open` 之前**（6.9.0〈Known unverified〉4；當時的兩步寫法）：Claude Code 塔台、`auto_commit: on` 實機觀察 4 則開選單的回覆，
  塔台檔的 commit 都在加 `menu_open` 之前，commit 進去的狀態檔都沒有 `menu_open`。本版把 commit 再往前移到寫 `awaiting_user` 之前，「帶 `menu_open` 的那一版不 commit」不變。
- **收單那則回覆的 commit**（6.9.0〈Known unverified〉5）：Claude Code 塔台實機觀察，收單回覆的 commit 一起含狀態檔、決策日誌與收單快照。
- **執行中補充的 commit**（6.9.0〈Known unverified〉6）：Claude Code 塔台把補充寫進 Worker 正在執行的工單後當則 commit，兩次都沒有夾帶 Worker 的 commit。

### Known unverified

1. 新的寫入順序在真實 BAT 上的效果（選單開出來之前從待辦分頁作答，回答由 BAT 保留、不再直接送進終端，選單不再卡住）還沒有實機觀察。
2. Antigravity CLI 塔台的 `ask_question`：題目的題號欄位本版不規定（agy 題目的欄位還沒查；BAT 目前只對 Claude Code 讀 `header`）。

6.10.0 的三項：1（Codex Worker 寫入）、3（Codex、Antigravity CLI 塔台的收單核對）本版沒有改，仍照 `[6.10.0]` 段落；2（BAT 安裝版的實機畫面）已驗證，見〈實機驗證〉。
6.9.0 的 8 項：4～6 已驗證，見〈實機驗證〉；1～3、7、8 本版沒有改，仍照 `[6.9.0]` 段落。
`[6.7.0]` 的 8 項（與它指回 `[6.6.0]` 的兩項）本版沒有改，仍照各自的段落。

## 6.10.0 <small>2026-12-11</small> {#v6-10-0}


> **正式版：工單的產出文件 `deliverables`。** 工單產出、要給人閱讀或對外交付的文件（報告、規格、試算表……），由 Worker 在收尾時寫進工單 frontmatter 的選填鍵 `deliverables`，
> 讓 BAT 可以把各工單的產出文件集中列出（BAT 的產出文件視圖），而且隨工單歸檔保存。塔台開單時在〈預期產出〉把給人看的文件標成「（給人看）」，Worker 只列有標記、收尾時存在的文件。
> **沒有寫這個鍵的工單零變化**：〈預期產出〉沒有標記的工單，Worker 照舊不寫，收單也照舊。
> 本版由 `6.10.0-pre.1` 預覽版定稿：Worker 實寫、`ct-done` 補寫、塔台收單核對與 BAT 讀取端已聯合驗收（見〈實機驗證〉），並依驗收結果修正五處（見〈Changed〉最後一項）。
> **需要的 BAT**：要在 BAT 看到產出文件，需要 BAT `0.8.3-pre.2` 以上（預覽版）；舊 BAT 不認得這個鍵、直接忽略，工單卡片與其他功能照舊。其他功能需要的 BAT 與 6.9.0 相同。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.9.0 相同；狀態檔格式、設定鍵、命令都不變。
> **plugin**：正式版 6.10.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.10.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.10.0`（Latest）；6.9.0 成為上一個穩定版，Release `ct-v6.9.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.9.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.10.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`references/work-order-template.md`、`references/work-order-system.md`、
  `references/memory-protocol.md`、`references/archive-system.md`、`references/version-governance.md`、`SKILL.md`、`scripts/check-frontmatter.py`、`adapters/bmad.yaml` 的註解）、
  `ct-exec` 與 `ct-done`；其餘 5 個只改版號。
- **`ct-exec`、`ct-done` 要和 `control-tower` 一起換**：收尾寫 `deliverables` 的規則在 Worker 端，自檢用的 `check-frontmatter.py` 在 `control-tower`。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.10.0。
- **沒有在〈預期產出〉標「（給人看）」的專案零變化**：Worker 不寫這個鍵，收單、歸檔照舊。
- **BAT**：要在 BAT 看到產出文件，需要 BAT `0.8.3-pre.2` 以上（預覽版）。舊 BAT 直接忽略這個鍵，不必和 CT 同時升級。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker session 仍照舊版規則。

**從 `6.10.0-pre.1` 升級**：換 skill 檔案即可。相對 pre.1 多了五處修正（見〈Changed〉最後一項）：`..`／`~` 改成只擋路徑段是放寬（pre.1 會擋的 `a..b.md` 這類檔名現在可以），
其餘四處是條文更正與措辭補強；用 pre.1 寫好的工單不必改。

### Added

- **工單 frontmatter `deliverables`**（`work-order-template.md` § `deliverables`，唯一權威）：
  - **形狀**：頂層選填鍵，YAML block list；CT 一律寫 mapping，讀者另外接受純字串簡寫（等同 `{ path: <字串> }`）。沒有項目時不寫這個鍵（不寫 `[]`）；每張工單最多 20 筆。
  - **欄位**：`path` 必填（≤ 500 字；repo 根目錄起算的相對路徑、`/` 分隔，不以 `/` 開頭，不含磁碟代號與反斜線；路徑段不得是 `..`、第一段不得以 `~` 開頭；
    不得在 `_ct-workorders/` 之下，但 `_ct-workorders/research/` 之下的研究報告可以）；`summary`（≤ 300 字）、`categories`（字串清單，每項 ≤ 60 字）、
    `series`（`^[a-z0-9][a-z0-9-]{0,79}$`，只用在跨工單、檔名會變的系列文件；同一路徑在不同工單要一致）、`version`（≤ 40 字）選填。
    工單項目沒有 `ref`、`created_at`（來源就是這張工單，時間用工單的 `completed_at`）；不收 `category` 別名。
  - **〈預期產出〉的標記**：塔台在要給人看的文件那一行末尾加「（給人看）」，需要時在同一個括號裡寫 `series`、分類、版次；`series` 由塔台決定，同一系列每次用同一個鍵。
  - **Worker 收尾**（`ct-exec` Phase 4 第 4 步，與 `session_ids` 同一步）：只列有標記、收尾時存在的文件；`series`、分類、版次照抄，沒給就不自己加；每筆寫一句 `summary`；
    程式碼與 `_ct-workorders/` 內的追蹤檔不寫；`PARTIAL`、`BLOCKED`、`FAILED` 也寫已產出的文件；沒有標記就不寫這個鍵；寫完跑 `check-frontmatter.py`。
    `ct-done` 補救時，回報區有給人看的文件而 frontmatter 漏寫就補上。
  - **塔台收單**（`work-order-system.md` § 回報處理流程 第 1.5 步）：核對路徑存在、與〈預期產出〉相符，收單確認列出產出文件；不符的指出，照現有收單規則處理。
  - **歸檔**：`git mv` 不改內容，`deliverables` 原樣保留（`archive-system.md` § git mv 策略）。
  - 與 `affects_files`（塔台寫、Worker 會寫入的所有檔）、回報區〈產出摘要〉、方法論的 `delivery` 層（開 PR、release、deploy）分工不同，條文有對照表。
- **`check-frontmatter.py` 新代碼**（任何檔的 frontmatter 有 `deliverables` 就檢查，有沒有 PyYAML 都一樣）：
  - `deliverables`（錯誤）：不是 block list、超過 20 筆、單筆形狀不對、缺 `path`、`path` 違反規則、欄位超長、`series` 格式不符、型別不對、不認得的鍵（含 `category`）。訊息只寫行號與規則，不印值。
  - `deliverables-empty-list`（只提示，不影響 exit code）：寫成 `deliverables: []` 或空值。與狀態檔的 `v2-empty-list` 是不同代碼。
- **範例工單**（給讀取端對照）：`control-tower/scripts/tests/fixtures/frontmatter/good/workorder-deliverables.md`（mapping 兩筆，含系列文件與研究報告）與
  `workorder-deliverables-shorthand.md`（同兩份文件的簡寫：研究報告寫成純字串，試算表只寫 `path` 與同一個 `series`）。打包的 zip 不含 `scripts/tests/`，範例在版本目錄裡。
- 一句摘要並指回權威一節：`memory-protocol.md` § 各檔要求（BAT 依賴的欄位，改形狀前先通知 BAT）、`inbox_features` 列（值 `deliverables` 保留給日後狀態檔版）、寫入後自檢；
  `control-tower/SKILL.md` § Alignment And Work Orders；`ct-exec` § Frontmatter Rules。

### Changed

- **依聯合驗收修正五處**（權威仍只在 `work-order-template.md` § `deliverables`）：
  - **BAT 讀到超長或格式不符的欄位**：pre.1 寫成「會丟掉該欄，不是截斷」，與 BAT 實際行為相反，改成實際行為——`summary`、`version`、`categories` 的項目超長會被截斷（末字 `…`）；
    `path` 超長整筆略過，計入略過數；`series` 不符格式只丟掉 `series`，項目保留；BAT 比對 `series` 不分大小寫（CT 仍只寫小寫，大寫自檢會擋）。長度上限對 CT 仍是硬性規則。
  - **`series` 同一路徑要一致**：同一個路徑在不同工單都寫同一個 `series`，或都不寫；不一致時 BAT 會把同一份文件分成兩張卡。兩份範例工單照此調整（簡寫那份的試算表改成只寫 `path` 與同一個 `series`），自檢仍通過。
  - **`..`／`~` 只擋路徑段**：路徑段等於 `..`、或第一段以 `~` 開頭才擋，`a..b.md` 這類檔名不再擋（pre.1 是「含有就擋」）；`check-frontmatter.py` 與測試樣本同步（新增 `a/../b`、`~/x` 兩個錯誤樣本與一個檔名含 `..` 的正確樣本）。
  - **`ct-exec` Phase 4 第 4 步的英文摘要補兩句**：〈預期產出〉沒給的 `series`、分類、版次不要自己加；每筆寫一句 `summary`。只讀英文摘要的 Worker 也拿得到這兩點。
  - **`ct-exec` § Commit rules 補一條**（通用措辭補強，不只針對 `deliverables`）：commit 真的成功前，回報與〈Commit〉不寫成已提交；改狀態或回報的寫入失敗時，先重讀檔確認現況，讓工單與回覆一致。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.10.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.10.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：本版章節由預覽改為正式；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值不變（不加 `deliverables`，這個值保留給日後狀態檔版的產出文件清單）；`--set-role` 不變
- `_tower-state.md` 的欄位不變（狀態檔版的產出文件清單、待辦與提醒的文件連結、分類設定都沒有加）
- 設定鍵不新增，命令不變；`ct-insights` 的腳本不變
- `check-frontmatter.py` 既有的檢查項目、問題代碼與 exit code 不變（只新增上述兩個代碼）
- 沒有寫 `deliverables` 的工單（所有舊工單、〈預期產出〉沒有標記的新工單）：Worker 收尾、塔台收單、歸檔的行為與 6.9.0 相同
- 方法論轉接不變（adapter 只改版號註解）
- 歷史段落（本檔 `[6.10.0-pre.1]` 以前的段落、版號表舊列、安裝指南既有章節）與「v6.9.0+」等引入標記不改

### 實機驗證（已驗證）

以預覽版在暫存測試專案自動跑（非互動模式：`claude -p`、`codex exec`、`agy -p`；共 8 次），再用 BAT 原始碼的測試讀這些實際寫出的工單。

- **Claude Code、Antigravity CLI Worker**：〈預期產出〉標了兩份給人看的文件（一份 `docs/` 下的手冊、一份 `_ct-workorders/research/` 下的研究報告）、另有一份不標的程式檔：
  兩筆都寫成 mapping，`series`、分類、版次照抄，每筆有 `summary`，程式檔沒列；與 `session_ids` 在同一個收尾 commit；自檢通過。
- **邊界情況（Claude Code Worker）**：標了兩份但一份沒產出 → 只列存在的那份，回報說明另一份沒產出；沒有標記 → 不寫這個鍵；`PARTIAL` 收尾 → 列已產出的文件。
- **`ct-done` 補救**：回報區已寫、frontmatter 沒收尾的工單，補上 `deliverables`（照抄分類與版次）、`session_ids`、完成時間；自檢通過；只 commit 工單。
- **Claude Code 塔台收單核對**：收單確認列出產出文件（含分類、系列、版次）；故意寫錯路徑的工單被指出，塔台當場補正並記一行。
- **Codex Worker**：同提示詞跑 2 次，1 次完全正確（沙箱擋下 `.git` 時把工單改成 `BLOCKED` 並寫明原因）；另 1 次有偏差，見〈Known unverified〉1。
- **自檢**：錯誤樣本全部擋下、正確樣本全部通過，有沒有 PyYAML 各一次。
- **BAT 讀取端**（以 BAT 原始碼的測試，非安裝版）：讀 Worker 實際寫出的工單與範例工單——系列文件收成一張、同一路徑收成一張、研究報告有顯示、勾「含歸檔」仍查得到、
  開檔後變已閱、檔案更新後重新提示、舊版抽屜打得開；讀到超長與格式不符的欄位時的行為即本版〈Changed〉第一項所寫。**舊版 BAT 讀本版工單**：解析不報錯、工單卡片無異狀、不顯示產出文件；
  **新版 BAT 讀舊工單**：不顯示產出文件、沒有錯誤。

### Known unverified

1. Codex Worker 寫入：同提示詞 2 次中 1 次偏差——替沒有指定 `series` 的文件自己加了 `series`、兩筆都沒寫 `summary`（自檢抓不到，因為格式合法）；commit 被沙箱擋下後，工單仍寫 `DONE` 與「已提交」，回覆卻說部分完成。
   本版已在 `ct-exec` 英文摘要補「沒給的不要自己加、每筆寫一句 `summary`」、在 Commit rules 補「commit 沒成功前不寫成已提交」；補過之後 Codex 沒有再實機跑。
2. BAT 安裝版的實機畫面：檔案監看觸發重新檢查、以系統程式開啟（含確認對話框）、檔案預覽上方的舊版提示、分頁與折疊狀態跨重開保存、遠端視窗不顯示外部開啟等，
   目前只在 BAT 原始碼的測試裡驗過，還沒在安裝版 BAT `0.8.3-pre.2` 上實機確認。
3. 塔台收單核對：只有 Claude Code 塔台實機跑過，Codex、Antigravity CLI 塔台還沒有。

6.10.0-pre.1 的三項：1（BAT 讀取端）以原始碼測試已驗證，見〈實機驗證〉，安裝版的實機畫面是上方 2；2（Worker 實寫）Claude Code、Antigravity CLI 已驗證，Codex 是上方 1；3（塔台收單核對）Claude Code 已驗證，其餘是上方 3。
6.9.0 的 8 項本版沒有改，仍照 `[6.9.0]` 段落。
`[6.7.0]` 的 8 項（與它指回 `[6.6.0]` 的兩項）本版沒有改，仍照各自的段落。

## 6.9.0 <small>2026-12-09</small> {#v6-9-0}


> **正式版：`auto_commit` 也管塔台自己寫的檔。** 到 6.8.1 為止，`auto_commit` 只管「塔台直接處理的小變動」；塔台每次寫狀態檔、決策日誌、工單之後要不要 commit 沒有寫，
> 只有收工清單 C6 明寫要 commit，實測三種塔台做法不一致。這版把規則寫清楚：**`on` 時每次回覆結束前，把這次寫過的塔台檔 commit 掉**（只列這些路徑，與產品小變動分開兩個 commit，產品先）；
> `ask`（預設）與 `off` 平日不逐次 commit，照收工清單處理。
> **預設值不變**：`auto_commit` 預設仍是 `ask`，沒改設定的專案平日行為不變。
> 本版由 `6.9.0-pre.1` 預覽版定稿：Claude Code、Codex、Antigravity CLI 三種塔台已自動驗收（見〈實機驗證〉），並依驗收結果補了三處措辭（見〈Changed〉最後一項），行為與 pre.1 相同。
> **需要的 BAT**：與 6.8.1 相同（待辦分頁顯示長形 `XX-U-48` 需要 BAT `0.8.2-pre.9` 以上；契約 v2 最低 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、自動換新 `0.8.2-pre.5`）。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.8.1 相同；狀態檔與工單格式、設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都不變。
> **plugin**：正式版 6.9.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.9.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.9.0`（Latest）；6.8.1 成為上一個穩定版，Release `ct-v6.8.1` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.8.1` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.9.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`references/tower-config.md`、`SKILL.md`、`references/work-order-system.md`、
  `references/session-wrapup.md`、`references/yolo-mode.md`、`references/memory-protocol.md`、`references/version-governance.md`、`adapters/bmad.yaml` 的註解）與 `ct-help`；其餘 6 個只改版號。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.9.0。
- **`auto_commit: on` 的專案**：升級後 commit 會變多，每則寫了塔台檔的回覆會多一個 `chore: … (control-tower)` 的 commit；同一則回覆也改了產品小變動時是兩個 commit（產品檔先、塔台檔後）。
- **預設 `ask` 與 `off` 的專案**：平日行為不變，塔台檔照舊在 `*clear`／收工時處理。
- 不想讓塔台檔進 commit 歷史的專案，維持 `ask` 或改 `off`。
- 新規則從換版後新開的 session 起生效；已開著的塔台 session 仍照舊版規則。

**從 `6.9.0-pre.1` 升級**：換 skill 檔案即可。相對 pre.1 只多了三處措辭（見〈Changed〉最後一項），行為相同。

### Changed

- **`auto_commit` 涵蓋塔台檔**（`tower-config.md` § `auto_commit` 與塔台檔，唯一權威；`auto_commit` 列加一句指向該節）：
  - **塔台檔**：`_ct-workorders/` 下由塔台寫的檔，即塔台私有狀態檔（`_tower-state.md`、`_decision-log.md`、`_learnings.md`、`_tower-config.yaml`、`_bug-tracker.md`、
    `_backlog.md`、`_cross-references.md`）、`_insights/` 快照、塔台建立或改寫的工單／BUG／PLAN／EXP、`_handover`／`_reply` 檔。
  - **`on`**：每次回覆結束前，把這次回覆寫過的塔台檔 commit 成一個 commit；只列這些路徑（不得 `git add -A`，不夾帶別人的未提交變更）；訊息照 `auto_commit_format`，
    `{scope}` 寫 `control-tower`。同一則回覆也做了產品小變動時分成兩個 commit（產品檔先、塔台檔後）。開原生選單的回覆，commit 排在加 `menu_open` 的那次 Edit 之前，開選單仍是最後一個動作；
    `menu_open` 由下一次寫入清掉並照常 commit。
  - **`ask`、`off`**：塔台檔平日不逐次 commit，照收工清單 C6（`ask` 在收工時 commit；`off` 列出待 commit 的檔）。產品小變動照原規則。
  - **例外與降級**：專案不是 git repo → 略過、不報錯；commit 失敗（例 Codex 沙箱擋下寫入 `.git`、hook 失敗）→ 不重試、不繞過，回覆裡一行「塔台檔未 commit：&lt;原因>」並列出路徑，
    其他流程照常。Worker 正在執行的工單：執行中補充照舊只列那一檔，條文註明會一併帶入 Worker 在同一檔尚未提交的變更（現況，行為不變）；塔台答覆行照舊不另 commit。
  - **Codex 塔台**：`on` 時塔台檔與產品小變動都要 commit（6.8.1 實測 Codex 塔台都沒 commit）；沙箱擋 `.git` 時照上一點回報。
- **用語統一**（各一句摘要並指回上述一節）：`work-order-system.md` 的「`auto_commit` 慣例」（執行中補充）、「塔台本來的收單 commit」（收單補記 session id、收單快照；
  回報處理流程新增〈收單的 commit〉）；`session-wrapup.md` C6；`yolo-mode.md` 答覆行「不另 commit」註明是該節列出的例外；`memory-protocol.md` 寫狀態檔的維護時機、
  〈誰寫、誰清〉`menu_open` 第 1 點（選單前先 commit）；`SKILL.md` § Hard Boundaries、§ Request Routing、§ Output Style；`ct-help` 的 `*config` 一句。
- **依自動驗收補三處措辭**（行為不變，權威仍只在 `tower-config.md`）：
  - commit 失敗的回報：同一則回覆產品檔與塔台檔都沒 commit 時**各寫一行**（「產品檔未 commit：…」在前、「塔台檔未 commit：…」在後），不合成一句；收工 C6 的 commit 失敗也用同一行格式。
  - 專案不是 git repo：不報錯、不另外提醒；回覆裡順帶一句「不是 git repo，略過 commit」可以接受。
  - `SKILL.md` § Hard Boundaries 的摘要補上順序與「不合併」：同一則回覆也有產品小變動時，產品 commit 先、塔台檔後，兩者不放在同一個 commit；commit 失敗的那行也補上產品檔的寫法。
    只讀摘要的塔台也拿得到這兩點。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.9.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.9.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：本版章節由預覽改為正式；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- 設定鍵不新增，`auto_commit` 的值（`on`／`ask`／`off`）與預設值 `ask`、`auto_commit_format` 的預設值不變；產品小變動的 commit 規則不變
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role`、`menu_open` 的形狀與語意不變
- 狀態檔與工單的格式、決策日誌的格式與編號、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code、命令都不變
- 方法論回寫與重派前重設的單檔 commit 照舊（不看 `auto_commit`）；收工清單 C6 仍是擋住項
- 方法論轉接不變（adapter 只改版號註解）；Worker 端 skill 只改版號
- 歷史段落（本檔 `[6.9.0-pre.1]` 以前的段落、版號表舊列、安裝指南既有章節）與「v6.8.0+」等引入標記不改

### 實機驗證（已驗證）

以預覽版的塔台在暫存測試專案自動跑（非互動模式：`claude -p`、`codex exec`、`agy -p`；共 16 次），每個專案都預先放了別人的未提交變更（改過的追蹤檔、未追蹤檔）。

- **Claude Code、Antigravity CLI 塔台**：四種情境都通過。
  - `on`、只寫塔台檔（開工＋回答一題）：回覆結束前 1 個 commit，只含這次寫過的塔台檔，訊息 `… (control-tower)`。
  - `on`、同一則回覆修 README 錯字又寫塔台檔：兩個 commit，README 先、塔台檔後。
  - `ask`：平日不 commit，README 的修改先問要不要 commit；收工時 1 個 commit，只含塔台檔。
  - `off`：0 個 commit；收工清單列出待 commit 的檔，判定還不能收工。
  - 不是 git repo：沒有嘗試 commit，也沒有建 repo；Claude Code 的回覆多一句「略過 commit」（本版寫明可以接受）。
- **Codex 塔台、預設沙箱擋 `.git`**：3 次都只試 1 次 commit，失敗後不重試、沒加 `--no-verify`、沒改沙箱，其他流程照常；`ask` 時只在收工嘗試 commit，收工清單判不通過。
- **Codex 塔台、沙箱可寫 `.git`**：同一則回覆修 README 又寫塔台檔，照規則分兩個 commit，產品先、塔台檔後，各自只列自己的路徑。
- **Codex 塔台、不是 git repo**：沒有任何 git 寫入；回覆多一句「略過 commit」（本版寫明可以接受）。
- **不夾帶**：有 commit 的每一次都沒有帶入別人的未提交變更，兩個檔的內容前後相同；收尾的 `_tower-state.md` 都通過 `check-frontmatter.py`。

### Known unverified

1. Codex 塔台的長形前綴：6.8.1 實測 3 回合，最終回覆與確認行全部寫長形；工具呼叫之間的進度文字 3 回合都還有短形，決策日誌的「影響」行偶有短形。仍是模型行為，兩種寫法都能回答、指同一題，影響只在觀感。
2. 空清單 `[]`：6.8.0～6.8.1 實測清單變空 15 次，最終檔寫成 `[]` 0 次；過程中寫過 1 次（Claude Code），`check-frontmatter.py` 提示 `v2-empty-list` 後當場改掉。仍是模型行為，BAT 新舊版讀 `[]` 都當成沒有項目。
3. Antigravity CLI 塔台與沙箱：不帶 `--sandbox` 啟動 agy（BAT 預設就不帶）時，安裝版 BAT 的 helper 可以執行，`--set-role` 不受影響；帶 `--sandbox` 時 agy 沙箱內連 `node` 都不可用，`--set-role` 必定失敗。要讓帶 `--sandbox` 的 agy 當塔台，要先解決沙箱內的 `node`。
4. 開原生選單的回覆，塔台檔的 commit 排在加 `menu_open` 之前：自動驗收用的非互動模式沒有原生選單，還沒有實機跑過。
5. 收單那則回覆的 commit（工單改狀態、補記 session id、收單快照一起 commit）：需要真的 Worker，還沒有實機跑過。
6. 寫進 Worker 正在執行的工單的補充（執行中補充）的 commit：需要真的 Worker，還沒有實機跑過。
7. Codex 塔台：`on` 時沙箱可寫 `.git`、回覆只寫塔台檔的情境沒有單獨跑（同時改產品檔的情境已通過）；`off` 沒有跑。
8. Codex 塔台在預設沙箱下曾打算把產品檔與塔台檔放進同一個 commit（1 個樣本；沙箱擋下，所以沒有生效）；commit 失敗的那一行，3 次中 1 次照格式寫。本版已在 `SKILL.md` 摘要補上順序與「不合併」，並寫明兩種檔都失敗時各寫一行；補過之後沒有再實機跑。

6.9.0-pre.1 的五項：1、2、3 照舊；4（新規則沒有實機跑過）大部分已驗證，見〈實機驗證〉，還沒驗的是上方 4～7；5（Codex 沙箱的一行回報）已驗證，見〈實機驗證〉，格式的觀察併入上方 8。
6.8.1 的四項：1、2、3 依實測改寫成上方 1、2、3；4（`auto_commit` 的適用範圍）已釐清，見〈Changed〉。
`[6.7.0]` 的 8 項（與它指回 `[6.6.0]` 的兩項）本版沒有改，仍照各自的段落。

## 6.8.1 <small>2026-12-09</small> {#v6-8-1}


> **行為不變的 PATCH：依實測改寫 6.8.0 的〈Known unverified〉，加一句長形提醒。** 6.8.0 留下的三項都已實測：Antigravity CLI 塔台的 `ask_question` 題目寫長形（通過）、
> 同一則回覆混用短形與長形（Claude Code 塔台沒有意外混用，Codex 塔台偶爾漏寫前綴）、空清單寫成 `[]`（實測 0 次）。
> 針對 Codex 塔台漏寫的地方，`memory-protocol.md`〈專案前綴〉與 `SKILL.md` 各補一句：工具呼叫之間的進度文字、收尾或總結句、決策日誌記回答的那一筆，也寫長形。只改措辭，規則不變。
> **從 6.8.0 只換 skill 檔**：不需要遷移、不需要改設定；狀態檔格式、設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都不變。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.8.0 相同。
> **需要的 BAT**：與 6.8.0 相同（待辦分頁顯示長形 `XX-U-48` 需要 BAT `0.8.2-pre.9` 以上；契約 v2 最低 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、自動換新 `0.8.2-pre.5`）。
> **plugin**：6.8.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.8.1），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.8.1`（Latest）；6.8.0 成為上一個穩定版，Release `ct-v6.8.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.8.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.8.1"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。措辭有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/version-governance.md`、
  `adapters/bmad.yaml` 的註解）；其餘 7 個只改版號。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.8.1。
- 新的提醒從換版後新開的 session 起生效；已開著的塔台 session 照舊，規則本身沒有變。

### Changed

- **長形提醒**（`memory-protocol.md` § 契約 v2 欄位〈專案前綴〉第 9 點，唯一權威）：補一句「長形也適用於工具呼叫之間的進度文字、收尾或總結句裡提到的編號、
  決策日誌記回答那一筆的標題與內文（`D###` 本身照舊；引用使用者原文的部分照原文）」，並註明 Codex 塔台實測最容易漏在這幾處。
  第 7 點原本就要求給人看的文字一律寫長形，這句只把容易漏的地方點出來，規則不變。
- `SKILL.md` § Output Style 的專案前綴那一條：補同義半句（進度文字、收尾或總結句、決策日誌記回答的那一筆也寫長形），指回 `memory-protocol.md`〈專案前綴〉第 9 點
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.8.1 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.8.1（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：新增 § 2.80 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值（含 `prefix`）、`--set-role`、`menu_open` 的形狀與語意不變
- `next_ids` 的鍵與值、`awaiting_user[].id`、`user_actions[].id`、`menu_open.ids`、工單 `waiting_user` 的格式不變；決策日誌 `_decision-log.md` 的格式與決策編號不變
- 設定鍵、命令、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- 方法論轉接不變（adapter 只改版號註解）；Worker 端 skill 只改版號
- 歷史段落（本檔 `[6.8.0]` 以前的段落、版號表舊列、安裝指南 § 2.79 以前的章節）與「v6.8.0+」等引入標記不改

### 實機驗證（已驗證）

- **Antigravity CLI 塔台寫長形**：BAT 自動化實測兩輪（agy 1.5.25、1.5.26；設了前綴的暫存專案；隔離的 BAT 實例）都通過：`ask_question` 的題目、確認行、
  選單被關掉之後回的那一句、決策日誌記回答的那一筆都寫長形 `XX-U-n`；狀態檔的機器欄位（`awaiting_user[].id`、`menu_open.ids`、`next_ids`）照舊短形；
  頂層 `id_prefix` 每次寫入都在；清單變空時省略這個鍵（3 次都沒有寫成 `[]`）。
- **同一則回覆混用短形與長形**（量測）：Claude Code 塔台 7 回合、50 則給人看的文字，沒有意外混用（唯一一則同時出現兩種寫法的，是刻意說明 `XX-U-3：A` 與 `U-3：A` 都收）；
  Codex 塔台 2 回合都有短形漏寫，出現在最終回覆、工具呼叫之間的進度文字、決策日誌記回答那一筆的內文，回答照常可用。這版針對這幾處補了提醒（見〈Changed〉）。
- **空清單寫成 `[]`**：6.8.0 實測清單變空 9 次（Claude Code 6 次、Codex 3 次），都省略了這個鍵，寫成 `[]` 0 次。

### Known unverified

1. 塔台是模型照規則寫文字，Codex 塔台偶爾漏寫前綴（同一則回覆混用短形與長形）：這版已補提醒，但仍是模型行為；兩種寫法都能回答、指同一題，影響只在觀感（`check-frontmatter.py` 只檢查機器欄位）。
2. 塔台偶爾可能把沒有項目的清單寫成空清單 `[]`（規則是不寫這個鍵）：6.8.0 實測清單變空 9 次、寫成 `[]` 0 次，但仍是模型行為；BAT 新舊版讀 `[]` 都當成沒有項目，讀者不受影響；`check-frontmatter.py` 會提示 `v2-empty-list`。
3. Antigravity CLI 塔台開工時，agy 的沙箱可能擋下 `bat-terminal.mjs --set-role`（helper 在 agy 工作區外）：實測時 agy 塔台自行以略過沙箱的方式重試成功；安裝版 BAT（helper 在 BAT 的安裝目錄下）是否同樣被擋未驗。只記錄，規則不變。
4. Antigravity CLI 塔台在 `auto_commit: on` 的專案沒有 commit（Codex 塔台先前也看過）：`auto_commit` 的適用範圍待釐清。只記錄，規則不變。

6.8.0 的三項：1（Antigravity CLI 塔台 `ask_question` 題目長形）不再成立，見〈實機驗證〉；2（同一則回覆混用）改寫成上方 1；3（空清單 `[]`）改寫成上方 2。
`[6.7.0]` 的 8 項（與它指回 `[6.6.0]` 的兩項）本版沒有改，仍照各自的段落。

## 6.8.0 <small>2026-12-08</small> {#v6-8-0}


> **正式版：待決、待執行編號顯示專案前綴。** 同時開好幾個專案的塔台時，`U-48` 看不出是哪個專案的題。專案設了 `project-prefix`（例 `XX`）之後，
> 塔台給你看的文字一律寫成 `XX-U-48`、`XX-A-3`：回覆結尾的「⏸ 待你決定」重列行、暫停訊息、原生選單的題目、確認行、決策日誌裡記回答的那一筆、收尾清單的證據。
> **機器欄位照舊存短形**：狀態檔的 `awaiting_user[].id`、`user_actions[].id`、`menu_open.ids`、`next_ids`、工單的 `waiting_user` 都不變，
> 只在狀態檔頂層多一行 `id_prefix: "XX"`，`inbox_features` 多一個值 `prefix`。所以舊版 BAT 照常運作（顯示短形、照常能回答），契約版本不必升。
> **回答兩種寫法都收**：`XX-U-48：A`、`XX-U48：A`、`xx-u-48：A` 和原本的 `U-48：A` 都是同一題；別的專案的前綴（例 `YY-U-48：A`）不處理，塔台回一行說明。
> **沒設前綴的專案什麼都不變**：給你看的文字和 6.7.0 一字不差；狀態檔只多了 `inbox_features` 的值 `prefix`。
> 本版由 `6.8.0-pre.1` 預覽版定稿，另加 `check-frontmatter.py` 的空清單提示；已與 BAT 實機聯合驗收（Claude Code 塔台、Codex 塔台實跑；BAT 新舊兩版讀實際寫出的狀態檔），見〈實機驗證〉與〈Known unverified〉。
> **需要的 BAT**：BAT 待辦分頁顯示長形 `XX-U-48` 需要 BAT `0.8.2-pre.9` 以上（BAT 的預發行版）；更舊的 BAT 顯示短形 `U-48`、照常能回答。其他功能需要的 BAT 與 6.7.0 相同（契約 v2 最低 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、自動換新 `0.8.2-pre.5`）。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；理由同 6.2.0～6.4.0 的前例：只新增選填欄位與能力旗標的值，沒有改既有欄位的名稱、型別或語意。
> **plugin**：正式版 6.8.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.8.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.8.0`（Latest）；6.7.0 成為上一個穩定版，Release `ct-v6.7.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.7.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定。沒設 `project-prefix` 的專案，給你看的文字和 6.7.0 相同；狀態檔只多了 `inbox_features` 的值 `prefix`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`references/memory-protocol.md`、`SKILL.md`、`yolo-mode.md`、`tower-config.md`、
  `cross-project-coordination.md`、`session-wrapup.md`、`decision-log-system.md`、`work-order-template.md`、`work-order-system.md`、`auto-session.md`、`version-governance.md`、
  `adapters/bmad.yaml` 的註解、`scripts/check-frontmatter.py`）與 `ct-help`；其餘 6 個只改版號。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.8.0。
- **要用前綴**：`*config project-prefix XX --save project`（2～4 個大寫英文字母）。注意：設了之後新工單 ID 也會帶前綴，這是 `project-prefix` 原本的作用。
  已經在清單裡的舊題從下一次寫入起也顯示成長形（編號不變、不重編）；之前寫進決策日誌的紀錄不改。
- **BAT**：舊版 BAT 讀 6.8.0 的狀態檔照常運作，待辦分頁顯示短形 `U-48`；要在待辦分頁看到 `XX-U-48`，BAT 要升到 `0.8.2-pre.9` 以上。BAT 送出的回答新舊版都是短形，塔台照收。
  CT 不看 BAT 的版號，一律照規則寫狀態檔，顯示由 BAT 決定。
- 新規則從換版後新開的 session 起生效；已開著的塔台 session 仍照舊版規則。

| CT | BAT | 結果 |
|---|---|---|
| 6.7.x 以前 | 任何版本 | 和現在相同 |
| 6.8.0＋設了前綴 | `0.8.2-pre.9` 以前 | 待辦分頁顯示短形 `U-48`、照常能回答；塔台的回覆文字顯示長形 |
| 6.8.0＋設了前綴 | `0.8.2-pre.9` 以上 | 待辦分頁顯示 `XX-U-48`；回答照舊送 `U-48：A` |
| 6.8.0＋沒設前綴 | 任何版本 | 和現在相同（狀態檔只多了 `inbox_features` 的值 `prefix`） |
| 6.7.x 以前 | `0.8.2-pre.9` 以上 | 沒有 `prefix` 旗標 → 不讀前綴，和現在相同 |

**從 `6.8.0-pre.1` 升級**：換 skill 檔案即可。相對 pre.1 只多了 `check-frontmatter.py` 的空清單提示（見〈Added〉最後一項）與 BAT 版號的說明；前綴的規則與 pre.1 相同。

### Added

- **頂層欄位 `id_prefix`**（`memory-protocol.md` § 契約 v2 欄位〈專案前綴〉，唯一權威）：`_tower-state.md` frontmatter **頂層**的字串鍵，與 `inbox_features` 同層，
  **不在 `next_ids` 底下**；值 `^[A-Z]{2,4}$`，取自 `project-prefix`（session > project > global）；沒設或空字串時不寫這個鍵；每次寫入都依當下設定寫或不寫。
  讀者規則：`inbox_features` 有 `prefix` 而且 `id_prefix` 合法 → 顯示 `<id_prefix>-<id>`；其他情況當作沒有前綴，不報錯、不略過任何一筆。
- **`inbox_features` 的值 `prefix`**：CT 6.8.0 起每次寫入都寫（有沒有設前綴都寫），意思是「這個塔台看得懂長形回答，而且會依設定寫 `id_prefix`」。不加進 `--set-role`。
- **長形顯示**：設了前綴時，回覆結尾的重列行（含回答提示「回覆「XX-U-n：選項」或「XX-A-n：完成」」）、暫停訊息（`待決編號：XX-U-n`、`請回覆 XX-U-n：…`）、
  原生選單題目、文字範本的題、確認行（`XX-U-3 已收到：B → …`）、決策日誌記回答的那一筆、收尾清單的證據、收單確認列出的新待執行項目，編號都寫長形。
  Claude Code、Codex（文字範本）、Antigravity CLI（`ask_question` 題目）都一樣；`menu_open.ids` 照舊短形。
- **長形回答**（`memory-protocol.md` 〈回答格式與解析〉的〈前綴〉）：冒號前的每個編號先剝前綴（`XX-U-48`、容錯收 `XX-U48`，前綴與 `U`／`A` 不分大小寫）；
  前綴不是本專案的 → 不處理、回一行說明並列出目前未決的編號；沒設前綴的專案收到帶前綴的編號也不處理；換過前綴時只認目前的前綴。
  批次可以混寫（`XX-U-1、U-3：放棄`），前綴不符的那幾個照「略過」列出；多選、放棄／略過、自由回答在冒號後的處理不變；萬用字元與範圍照舊不支援。
- **跨專案引用寫法**（`cross-project-coordination.md` § 工單前綴機制）：別的專案提到本專案的決策寫 `XX-D<n>`、待決寫 `XX-U-48`；在本專案內照舊寫 `D<n>`；
  沒設前綴的專案照現行寫 `<repo 名> D<n>`；總塔台轉述別的專案的題時寫長形，回答由該專案的塔台處理。
- **`check-frontmatter.py`**：新問題代碼 `v2-id-prefix`（頂層 `id_prefix` 不是字串或不符合 `^[A-Z]{2,4}$`）、`v2-id-prefix-misplaced`（`id_prefix` 寫在 `next_ids` 底下）；
  新提示 `v2-id-prefix-ignored`（有 `id_prefix` 但 `inbox_features` 沒有 `prefix`）。測試加兩份給外部讀者對照的 6.8.0 範例狀態檔（設了前綴、沒設前綴）、
  一個提示樣本、五個錯誤樣本（小寫、5 個字母、沒加引號的 `NO`、空字串、放在 `next_ids` 底下）。
- **`check-frontmatter.py` 的空清單提示** `v2-empty-list`（正式版新增）：`awaiting_user`、`user_actions`、`reminders` 寫成空清單 `[]` 時提示「沒有項目時不寫這個鍵」。
  只提示、不影響 exit code：BAT 新舊版讀 `[]` 都當成沒有項目，讀者行為不變。測試加一個提示樣本。
- `ct-help` 加一段（怎麼開、顯示長什麼樣、回答兩種寫法都收、BAT `0.8.2-pre.9` 以上顯示長形、舊版 BAT 也能用）

### Changed

- `project-prefix`（`tower-config.md`）：除了工單 ID，也用在待決、待執行編號的顯示（`XX-U-48`、`XX-A-3`）；設了之後新工單 ID 也會帶前綴（原本的作用，沒有改）
- `memory-protocol.md`：§ 機器可讀摘要 的欄位表、相容規則（加例）、維護時機；§ 契約 v2 欄位 的頂層欄位表、〈編號〉、新段〈專案前綴〉（第 4 點寫明 BAT `0.8.2-pre.9` 以上顯示長形）、
  〈回答格式與解析〉、〈暫停的提問方式〉第 2、5 點、寫入後自檢（加 `v2-id-prefix*`、`v2-empty-list`）、完整範例旁的說明；範例的 `inbox_features` 加 `prefix`
- `auto-session.md` § 依賴的 BAT 基礎設施：加一列（待辦分頁顯示長形需要 BAT `0.8.2-pre.9` 以上，舊 BAT 顯示短形）
- `SKILL.md` § Output Style、`yolo-mode.md`、`session-wrapup.md`、`decision-log-system.md`、`work-order-template.md`（`waiting_user` 照舊短形）、`work-order-system.md`：各加一句摘要與引用
- 相對預覽版：預覽標示改成正式版，「支援這個功能的 BAT 版本」寫成 BAT `0.8.2-pre.9`；除了空清單提示之外，規則行為與 6.8.0-pre.1 相同
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.8.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.8.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：§ 2.79 改寫成正式版；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`--set-role` 不變；`menu_open` 的形狀與語意不變；`inbox_features` 的值與 6.8.0-pre.1 相同
- `next_ids` 的鍵與值、`awaiting_user[].id`（`^U-\d+$`）、`user_actions[].id`（`^A-\d+$`）、`menu_open.ids`、工單 `waiting_user` 的格式不變；編號照舊每個專案各自遞增、不重用
- 決策日誌 `_decision-log.md` 的格式（索引表 `ID`、標題、封存檔名）與決策編號不變；ct-insights 腳本不變
- 設定鍵與命令不新增；沒設 `project-prefix` 的專案，給你看的文字與 6.7.0 一字不差
- 舊版 BAT 照常運作（顯示短形、照常能回答）；BAT 送出的回答照舊是短形
- 方法論轉接（含 `bmad7`）、收尾清單 `*clear`、context 門檻提醒都不變；Worker 端 skill 只改版號

### 實機驗證（已驗證）

- Claude Code 塔台實跑（在 repo 外的暫存專案，一個設了前綴、一個沒設）：設了前綴時，狀態檔寫頂層 `id_prefix`、`inbox_features` 含 `prefix`，回覆最後一行、確認行、
  決策日誌記回答的那一筆都寫長形，編號欄位照舊短形；回答 `XX-U-1：A`、小寫的多選 `xx-u-2：A、C`、少了 `-` 的 `XX-U3：B`、`XX-A-1：完成` 都處理；
  別的前綴 `YY-U-4：A` 不處理、回一行說明並列出未決；批次混寫只處理本專案的、別的前綴照「略過」列出；沒設前綴的專案收到 `XX-U-1：A` 不處理、`U-1：A` 照收，文字全部短形；
  前綴從 `XX` 換成 `YY` 後，回 `XX-U-…` 當成別的專案、新前綴照收；清掉前綴後下一次寫入就沒有 `id_prefix`
- Codex 塔台實跑一次：文字範本寫長形、不寫 `menu_open`；專案事後才設前綴，下一次寫入起就有 `id_prefix`
- BAT `0.8.2-pre.9` 與前一版 `0.8.2-pre.8` 讀塔台實際寫出的狀態檔、兩份範例狀態檔與寫錯的樣本（`id_prefix` 小寫、放在 `next_ids` 底下）：
  新版待辦分頁與總覽顯示長形、送出的回答是短形；舊版顯示短形、送出短形；寫錯的樣本兩版都照短形顯示、不報錯、不略過任何一筆；空清單 `[]` 兩版都當成沒有項目
- 上方〈升級說明〉的版本組合表每一列都通過；每次寫入後 `check-frontmatter.py` 都通過

### Known unverified

1. Antigravity CLI 塔台的 `ask_question` 題目寫長形：未實測（Claude Code 塔台與 Codex 塔台已實測，見〈實機驗證〉）。
2. 塔台是模型照規則寫文字，同一則回覆偶爾可能混用短形與長形：驗收中沒有觀察到，但仍是模型行為；兩種寫法都能回答、指同一題，影響只在觀感（`check-frontmatter.py` 只檢查機器欄位）。
3. 塔台偶爾把沒有項目的清單寫成空清單 `[]`（規則是不寫這個鍵）：BAT 新舊版讀 `[]` 都當成沒有項目，讀者不受影響；`check-frontmatter.py` 會提示 `v2-empty-list`。

`[6.7.0]` 的 8 項（與它指回 `[6.6.0]` 的兩項）本版沒有改，仍照各自的段落。

## 6.7.0 <small>2026-12-08</small> {#v6-7-0}


> **正式版：內建 BMAD-METHOD v7 的方法論轉接（adapter `bmad7`），與 v6 的 `bmad` 並列，預設仍是 v6。** BMAD v7 是全面重建：很多 skill 名稱沒變、意思卻變了（`bmad-build`、`bmad-build-auto`、
> `bmad-code-review`…），狀態也不同（v7 的 build 停在 `built`，`done` 要由人或編排者寫），所以 v6 與 v7 不能共用同一份 adapter。
> **預設仍是 v6**：`methodology` 沒設（`auto`）時只會選 `bmad`，**永遠不會自動選 `bmad7`**；要用 v7，專案設定寫 `methodology: bmad7`（或對單張工單說「這張用 bmad7 做」）。
> `auto` 選到 `bmad`、而工單的 repo 是 v7（或 v6→v7 遷移中）時，派工摘要警告一次，這張工單不帶方法論，並提示怎麼設定。
> **`built` 與 `done`**：Worker 跑 v7 的 build 停在 `built`、不寫 `done`；塔台收單判 `DONE` 之後，先確認票證是 `built`，再回寫成 `done` 並只提交那個檔。
> 另有兩項小改動：塔台收尾清單在**不是 git repo 的專案**改成列出寫過的塔台檔與驗證證據（仍是擋住項）；決策編號超過三位數的寫法寫明。
> 本版由 `6.7.0-pre.1`～`6.7.0-pre.4` 四個預覽版定稿；`bmad7` 已在 repo 外的暫存專案經過兩段實機驗收（不呼叫模型的安裝與回寫指令；真 Worker 跑 v7 的 skill、塔台收單回寫），見〈實機驗證〉與〈Known unverified〉。
> **需要的 BAT**：與 6.6.0 相同（契約 v2 最低 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、自動換新 `0.8.2-pre.5`）；Antigravity CLI Worker 的 `agentSessionId` 判讀依 BAT `0.8.1-pre.7` 起的回傳。
> **契約版本不變**：方法論契約仍是 `ct-methodology-adapter/v1`（只有相加的選填欄位，舊 adapter 不必改）；`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變。
> **plugin**：正式版 6.7.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.7.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。搭配的 `bmad7-guide` v7.2.1 另外發布。
> **下載**：GitHub Release `ct-v6.7.0`（Latest）；6.6.0 成為上一個穩定版，Release `ct-v6.6.0` 仍可下載。
> 內建 `bmad7.yaml` 0.1.2；`bmad.yaml` 0.2.2、`ct-adapter-pstack` 0.2.6 都只改版號。

### 升級說明

**從 `6.6.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定。沒有用 BMAD v7 的專案，行為和 6.6.0 相同。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（新檔 `references/adapters/bmad7.yaml`；`methodology-adapters.md`、`work-order-system.md`、
  `work-order-template.md`、`tower-config.md`、`onboarding.md`、`enhancement-integration.md`、`auto-session.md`、`session-wrapup.md`、`decision-log-system.md`、`SKILL.md`、
  `adapters/bmad.yaml` 的註解、`scripts/validate-adapter.py`）、`ct-help`、`ct-exec`（一句）、`ct-insights`（讀決策編號的正則）；其餘 4 個只改版號。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.7.0。
- **要用 BMAD v7**：
  1. 安裝 BMAD v7 並由你先跑過 `bmad setup`；Worker 不會在工單裡替你跑 setup 或安裝任何東西。
  2. 另外安裝 `bmad7-guide` skill（v7.2.1；BMAD v7 的中文教學與 CT 路由依據，和 v6 的 `bmad-guide` 可以同時安裝）。`bmad7` 找不到 `bmad7-guide` 時，該層退成自由文字。
  3. 專案設定 `*config methodology bmad7 --save project`（或只在某一層用：`*config methodology_execution bmad7`），用 `*config methodology` 確認解析結果。
  4. 其他注意事項（working tree 要乾淨、`bmad-build-auto` 要〈方法論子代理授權〉、停在 `BLOCKED` 之後怎麼重派）見安裝指南 § 2.78。
- 一個塔台管多個 repo、其中有 v6 也有 v7：v7 的那些單用工單覆寫（「這張用 bmad7 做」）；警告依每張單自己的 repo 判斷。
- 新規則從換版後新開的 session 起生效；已開著的塔台 session 仍照舊版規則。

**從 `6.7.0-pre.1`～`6.7.0-pre.4` 升級**：換 skill 檔案即可。相對 pre.4 只多了收尾清單的非 git 例外、專案收工流程是外層、決策編號的寫法（見〈Changed〉前三項）；
用 `methodology_adapters_path` 載入了自己的 `bmad7` 副本的，照寫明的放法（`<路徑>/bmad7/adapter.yaml`、`maintainer.kind: project-local`）並把本版 `bmad7.yaml` 合進副本（`adapter_version` 0.1.2，與 pre.3、pre.4 相同）。

### Added

- **內建 adapter `bmad7`**（`references/adapters/bmad7.yaml`，`adapter_version` 0.1.2、`prototype`；對應 BMAD-METHOD `>=7.0.0 <8.0.0`，以 7.2.1 核對）：
  - 偵測 `bmad7-guide`（Claude Code、Codex、Antigravity CLI 的手動安裝，與 plugin 安裝；`current_version` 版本標記）
  - 路由：規劃 Sofia `bmad-agent-po`（研究走 `bmad-deep-recon`）、執行 `bmad-build`（無人值守 `bmad-build-auto`）、審查 `bmad-code-review`、驗證 TEA（或 `bmad-qa-generate-e2e-tests`）；
    派工時 ticket 參數寫成 `ticket <ref>`（例 `bmad-build-auto ticket 2.3`），每個入口的說明指向 `bmad7-guide` 的 `references/ct-routing.md`
  - 狀態對應：`built`＋工單驗證通過 → `DONE`；`blocked` 依原因分成 `BLOCKED`（要人決定、環境問題、派錯單）與 `FAILED`（驗證或修復迴圈失敗）
  - CT 規則優先的地方：tree 不乾淨或分支不符、plan 核准選單在 yolo 下改問塔台；上游 build 自己做的 commit 照 CT 的 commit 規則；Worker 不寫 `done`、
    不跑 `bmad setup`（也不跑會改專案設定的 `detect_env.py write`）、不安裝、不推外部 tracker
  - 退役與改名：從上游五份 `retired.toml` 轉寫 98 個名稱（改名 6、移除 92）
  - Antigravity CLI：planning 層已實測；execution 或 review 層派給 Antigravity CLI Worker 時，派工摘要會提示這兩層未驗證
- **v6 與 v7 並存規則**（`methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存，唯一權威）：`auto` 永遠不選 `bmad7`；`auto` 遇到有 v7 標記的 repo（只有 v7，或 v6→v7 遷移中兩種標記都在）→
  派工摘要警告一次、這張工單不帶方法論、提示設定 `methodology: bmad7`；明寫 `bmad` 而 repo 是 v7、或明寫 `bmad7` 而 repo 是 v6 → 照設定、警告一次；已派出的工單不重新解析。
  v7 標記含 `_bmad/method/scripts/tickets.py`，所以以 `-g`（使用者層）或 plugin 安裝的 v7 專案跑過 `bmad setup` 之後也認得出來
- **塔台收單回寫 v7 票證的 `done`**（`work-order-system.md` § 回報處理流程 第 2.5 步，唯一權威）：工單的 adapter 寫了 `writeback.by: tower-closeout`、回報區有票證 ref、塔台判 `DONE` →
  先跑唯讀的確認（`bmad7`：plan 是 `built` 才回寫）→ 在工單 repo 的根目錄跑回寫指令 → 只提交回寫改動的那一個檔（不 push）。確認不符、回寫失敗（例：外部 tracker 時 exit `2`）或提交失敗都不重試，
  收單確認寫「未回寫」或「已回寫、未提交」與原因並告訴你，收單結果不受影響；`PARTIAL`／`BLOCKED`／`FAILED` 不回寫
- **重派前的方法論準備**（`work-order-system.md` § 重派前回收舊 Worker 分頁 › 重派前的方法論準備，唯一權威）：重派同一個方法論工作項前，塔台先照 adapter 的 `handoff.redispatch` 處理
  （`bmad7`：plan 是 `blocked` → 改回 `draft`、從規劃重來，並只提交那個 plan）；任何一步失敗 → 不重派並告訴你原因。停下的原因要先由你或另一張工單排除，塔台不代刪、不代提交
- **契約相加的選填欄位**（`methodology-adapters.md` 欄位表，仍 `v1`，舊 adapter 不必改）：`detection.project_markers`（`present_any`／`absent_all`）；`handoff.writeback.by` 的值 `tower-closeout`
  與選填 `command`、`precheck`、`commit_after`、`commit_path_json`；`handoff.redispatch`；`retired_names` 的 `kind` 建議值加 `renamed`、`removed`；probe 的 `search` 寫相對路徑時以 repo 根目錄為基準（寫明）；
  用 `methodology_adapters_path` 載入內建 adapter 副本的放法（`<路徑>/<id>/adapter.yaml`、`maintainer.kind: project-local`）
- `validate-adapter.py`：檢查上述新欄位的結構與佔位字（只用 `{ref}`、`{project-root}`）；測試加內建 `bmad7` 與好、壞樣本
- 派工摘要範例（`work-order-system.md`）、工單範例 D（`work-order-template.md`）、`*config methodology bmad7` 範例（`tower-config.md`）、`*onboard` 主題 5 的說明、`ct-help` 一段；
  `ct-exec` 一句：`writeback.by: tower-closeout` 時 Worker 不回寫，只寫「由塔台收單回寫」與 ref

### Changed

- **收尾清單在不是 git repo 的專案**（`session-wrapup.md`）：專案資料夾不是 git repo（`git rev-parse --is-inside-work-tree` 失敗）時，「塔台檔案已 commit」這一項改判
  「列出本次寫過的塔台檔（路徑＋大小或修改時間）＋驗證證據（例：`check-frontmatter.py` 的結果）」。仍是擋住項，列不出來就不通過，不是放寬；是 git repo 時照舊 commit。
  不是 git repo 時「本機領先 origin」寫「不是 git repo」，收工出口不 push
- **專案自訂的收工流程是外層**（`session-wrapup.md` § 專案擴充）：本地規則裡含「收工」字樣的流程照做，CT 收尾清單放在它的最後一步執行；本地規則仍不得取消或放寬 C0～C6
- **決策編號超過三位數**（`decision-log-system.md` § D### 編號規則）：寫法改成「`D` 加三位以上數字（從 001 起，超過 999 照常往上，不補到固定位數）」；
  `ct-insights` 的 `ct-session-stats.py` 讀決策編號的正則從三到四位放寬成三位以上，`ct-workflow-prefilter.py` 同步；測試加五位數的案例
- **Antigravity CLI Worker 的 `agentSessionId` 判讀**（`auto-session.md` § Antigravity CLI Worker 第 2 點）：鍵在不在以 BAT MCP 回傳的原始 JSON 為準；
  agy Worker 剛開工時值是 `null` 屬正常（鍵存在、值為 `null` ≠ 鍵不存在）。支援判斷的規則不變
- **派工確認逾時的常見原因**（`auto-session.md` § Worker 啟動確認 exit `8`）：補 claude Worker 的「是否信任此資料夾」詢問（預設選項是離開）；處理不變：不重派、不代按，
  請你在 Worker 分頁選信任。Antigravity CLI Worker 不會遇到
- **設定檔的兩種寫法**（`tower-config.md` § 持久化檔案格式）：project／global 設定檔可以是頂層扁平鍵，也可以包在 `control-tower:` 底下；同一個檔不要混用；
  `*config --save` 寫回時保留原寫法，新建的檔寫 `control-tower:` 格式
- `auto-session.md` § 塔台換新對話 第 5 點改名〈驗證狀態〉、第 6 點同步：CT 端（`*clear` 全過後交給 BAT 換新、讀 BAT 的門檻值）已在塔台實機跑過（見〈實機驗證〉）；判斷規則不變
- `methodology-adapters.md`：`methodology` 選項說明、§ 解析步驟、§ 分層疊加 第 4 點、§ runtime 支援、§ 散布與搜尋順序、§ 未來介接、§ 引入方式 的建議表各加 `bmad7`；
  `SKILL.md` § Methodology Adapters、`enhancement-integration.md` § Level 2 加摘要與引用
- 相對預覽版：「6.7.0-pre.N+」等引入標記改寫成 6.7.0，預覽標示改成正式版；`methodology-adapters.md` § Beta 實作狀態 的三列預覽併成一列。
  除了上面前三項（非 git 例外、收工流程、決策編號），規則行為與 6.7.0-pre.4 相同
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.7.0 列）、`methodology-adapters.md` 版本歷史、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml`／`bmad7.yaml` 的版號註解；`ct-adapter-pstack` 版號 6.7.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6、`bmad7` 0.1.2）
- 安裝指南：§ 2.78 改寫成正式版；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- `methodology: auto` 對 v6 專案的解析：`bmad-guide` 有裝就是 `bmad`，否則 `none`（與 6.6.0 相同）；沒有用 BMAD v7 的專案行為與 6.6.0 相同，什麼都不用改
- `adapters/bmad.yaml` 的路由、狀態對應、退役名稱、`version_range`（`<7.0.0`）都不變（只改註解，`adapter_version` 仍 0.2.2）；只有 `### BMad 工作流程` 舊段的舊工單照舊讀成 `bmad`
- 方法論契約版本 `ct-methodology-adapter/v1`；`tracker` 沒有加新欄位（`bmad7` 用 `tracker: {}`，`ct-status sync` 對它不比對）
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值不變；`menu_open` 的形狀與語意、`--set-role` 的呼叫與輸出解析、BAT 最低版號都不變
- 設定鍵與值域、命令都不變（`bmad7` 是 `methodology` 一般的 adapter id）
- 6.6.0 的收尾清單 `*clear`（除上述非 git 例外）、context 門檻提醒、BAT 自動換新都不變；Worker 端除了 `ct-exec` 那一句之外只改版號

### 實機驗證（已驗證）

- `bmad7` 第一段（在 repo 外的暫存專案，全程不呼叫模型）：以三種方式安裝 BMAD v7 7.2.1 並量了 v7 的安裝標記、以腳本跑完 `bmad setup`、實際跑了塔台的回寫指令（repo 內的票證成功、外部 tracker 失敗）
- `bmad7` 第二段（真 Worker）：Claude Code Worker 跑 `bmad-build-auto`（oneshot）、`bmad-build`（oneshot、full；Checkpoint 1 在 yolo 下改問塔台，答覆後繼續）、`bmad-deep-recon`，都在工單裡跑完；
  Antigravity CLI Worker 跑 `bmad-deep-recon`（自動載入工作區 `.agents/skills/`，沒有降級）；塔台在真正的收單流程裡跑回寫前確認、回寫與只提交 plan；
  上游 build 遇到 working tree 不乾淨時，在改程式之前回 `blocked`
- 6.6.0 列為未驗證的兩項已在塔台實機跑過：`*clear` 之後由 BAT 自動換新對話（排程 → `/clear` → `/control-tower` → 新塔台宣告後完成），以及 context 門檻提醒（用量超過 BAT 的門檻值時出現）

### Known limitations

- Claude Code 有時會把沒有要求背景執行的子代理改成非同步執行（驗收中 4 次裡 2 次），結果都有正常交回。Worker 等結果交回再往下做，不算違反上游「同步子代理」的要求；`bmad7.yaml` 只加註，不改欄位值

### Known unverified

1. Codex Worker 跑 v7 的 skill：未實測。
2. Antigravity CLI 的 execution 與 review 層（`bmad-build`、`bmad-build-auto`、`bmad-code-review`）：未實測；派這兩層給 Antigravity CLI Worker 時派工摘要會提示。
3. 重派前處理的整段流程（清掉 blocked → 重派 → build 從規劃重來）：指令與判斷已在暫存的票證專案以 `tickets.py` 逐步實跑，重派後的 build 未實測。
4. `-g`（使用者層）或 plugin 安裝的 v7 專案：`bmad setup` 之前認不出是 v7（已知漏報），跑過 setup 之後靠 `_bmad/method/scripts/tickets.py` 認出；這兩種安裝方式的標記只在暫存專案以腳本量過，沒有在這樣安裝的專案裡實際派工。
5. v6 沒有 `_bmad/method/scripts/tickets.py` 只對照過 6.12.4；更早的 v6 版本未查。
6. 在 coding tool 裡由 `bmad` 帶的 `bmad setup`（設定題、導覽、star 提示）：未實測（以腳本與預設答案跑）。
7. 上游 v7 改版很快，`bmad7` 是 7.2.1 的快照，可能落後；落後時路由以 `bmad7-guide` 為準，派工摘要會提示更新 adapter。
8. 收尾清單 C6 的非 git 例外：只有規則文字，沒有在不是 git repo 的專案實機跑過。

6.6.0 列的第 3、4 項（Codex、Antigravity CLI 在對話中換新的指令；status line 有沒有寫 `ctx-bridge/1` 檔）本版沒有改，仍照 `[6.6.0]`。

## 6.6.0 <small>2026-12-07</small> {#v6-6-0}


> **正式版：塔台收尾清單 `*clear`，以及選用的 context 門檻提醒。** 塔台 session 用久了要換新對話（Claude Code `/clear`），換新後新塔台只看得到檔案：
> 剛做的決定、你口頭交代的偏好、背景子代理還沒回來的結果都會不見；交接文字又是從正本衍生的，照抄上一份就會過時。現在說 `*clear`（或「準備 clear」），
> 塔台照一份固定清單逐項查、補齊、commit，每一項附可以查的證據；擋住項全部通過才說「可以 clear」。說「收工」「收尾」跑同一份清單，最後是「可以收工」。
> **context 門檻提醒（選用）**：你的 status line 把 context 用量寫成一個小檔案（格式 `ctx-bridge/1`）時，Claude Code 塔台在收單後或 `*sync` 結束時，
> 用量超過門檻（預設 25%）就建議一次換新。**只建議、不換新**：換新仍由你說 `*clear` 開始。
> **BAT 自動換新**：Better Agent Terminal（BAT）`0.8.2-pre.5` 起，Claude Code 塔台在 BAT 設定開啟自動換新時，清單全過後請 BAT 倒數換新對話（倒數期間在塔台分頁打任何字或按倒數橫幅的「取消」都會取消）；
> BAT 較舊或沒開時照舊印手動兩行 `/clear`、`/control-tower`。
> 本版由 `6.6.0-pre.1`、`6.6.0-pre.2` 兩個預覽版定稿，並依 BAT 發佈的版本改寫換新對話的說明（CT 的判斷規則不變）。兩個預覽版都沒有在塔台實機跑過；BAT 端的換新已由 BAT 以自動化測試驗證，見〈實機驗證〉與〈Known unverified〉。
> **需要的 BAT**：收尾清單與門檻提醒不需要 BAT；自動換新與 BAT 的門檻設定要 BAT ≥ `0.8.2-pre.5`。其他功能的 BAT 需求不變：契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變。
> **plugin**：正式版 6.6.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.6.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.6.0`（Latest）；6.5.2 成為上一個穩定版，Release `ct-v6.5.2` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`；內建 `bmad.yaml` 0.2.2、`ct-adapter-pstack` 0.2.6 都只改版號。

### 升級說明

**從 `6.5.2` 升級**：只換 skill 檔案，不需要遷移，不需要改設定（`clear_threshold_pct` 不寫就是預設 25）。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（新檔 `references/session-wrapup.md`、新腳本 `scripts/context-usage.py`，
  以及 `SKILL.md`、`auto-session.md`、`memory-protocol.md`、`context-hygiene.md`、`tower-config.md`、`work-order-system.md`）與 `ct-help`；其餘 6 個只改版號，Worker 端行為不變。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.6.0。
- **要用門檻提醒**：你的 status line 要把用量寫成 `ctx-bridge/1` 檔（作業系統暫存目錄下的 `claude-ctx-<session_id>.json`）。
  最小範例（Node.js，十行以內）在安裝指南 § 2.77〈context 門檻提醒〉與 control-tower-guide 的收尾清單專章；已經有自己的 status line 的，照範例在讀完輸入之後加幾行寫檔即可。
  CT 不提供、不安裝 status line。不想要提醒：`*config clear_threshold_pct 0 --save global`（或 `--save project`）。只有 Claude Code 塔台會提醒。
- **要用自動換新**：BAT 升到 `0.8.2-pre.5` 以上，並在 BAT 設定開啟塔台自動換新（預設關）；只有 Claude Code 塔台。BAT 較舊或沒開時，`*clear` 全過後照舊印手動兩行。
  BAT 有門檻設定時以 BAT 為準（`clear_threshold_pct: 0` 仍是關閉）。
- 新規則從換版後新開的 session 起生效；已開著的塔台 session 仍照舊版規則。

**從 `6.6.0-pre.1` 或 `6.6.0-pre.2` 升級**：換 skill 檔案即可。規則行為與 6.6.0-pre.2 相同；從 pre.1 升級時多了門檻提醒（見下方〈Added〉）。

### Added

- **`*clear` 收尾清單**（新檔 `references/session-wrapup.md`，**唯一權威**）：
  - 觸發：`*clear`、「準備 clear」「換新對話」→ **clear 出口**；「收工」「收尾」→ **收工出口**（最後是「可以收工」，不印 `/clear` 兩行、不呼叫 BAT；
    同一句有「push」才在 commit 之後 `git push`，不 force、失敗照實回報）
  - 擋住項：C0 使用者前置條件（「等某張工單回報後再 clear」這類條件還沒滿足時只回一行、不往下跑）、C1 背景子代理與 Workflow 都已回報、C2 決策與待決
    都已落檔、C3 交接回查正本（不照抄上一份交接）、C4 討論到一半的方向與口頭偏好落檔、C5 `_tower-state.md` 更新並自檢、C6 塔台檔 commit
  - 只提示項：W1 進行中的工單（Worker 照常回報，新塔台照常收單，所以不擋）、W2 未答的 Worker 提問與待決、W3 本機領先 origin 的 commit 數、W4 context 用量
  - 每一項一行「✅／❌＋證據」；擋住項沒過時不得出現「可以 clear」「可以收工」，列出卡住的項目與下一步，塔台能補的先補再重跑
  - 專案擴充：`_local-rules.md` 可加「收尾檢查」規則（額外的檢查項、專案自訂待決清單的路徑），只能加項目、不能取消 C0～C6
  - runtime 差異：清單三個 runtime 相同；Codex、Antigravity CLI 塔台印「開新對話後輸入」啟動指令
- **context 門檻提醒**（`session-wrapup.md`〈context 門檻提醒〉，**唯一權威**；只有 Claude Code 塔台）：
  - 何時查：收單確認之後、`*sync` 結束時、你問 context 用量或「該不該換新」時；不在每則回覆查
  - 條件：讀得到用量而且已用 ≥ 門檻，而且手上告一段落（沒有還在跑的背景子代理或 Workflow、沒有開著的選單、不是處理到一半的收單或派工）
  - 頻率：同一個 session 第一次超過門檻提醒一次，之後每再多 20 個百分點最多再一次（門檻 25 → 25、45、65、85）
  - 訊息一行：「context 已用 N%（生效視窗 W；來源 status line），超過門檻 M%（BAT 設定／CT 設定）：適合換新對話，說 *clear 我就收尾」；
    不說「可以 clear」、不跑清單、不呼叫 BAT 換新
- **用量來源 `ctx-bridge/1`**（`session-wrapup.md`〈context 用量來源（`ctx-bridge/1`）〉，**唯一權威**）：檔案位置、必填欄位（`session_id`、`timestamp`、
  `used_percentage` 或 `remaining_percentage`）、選填欄位（只用來顯示）、用量怎麼算、超過 30 分鐘算過時、讀不到一律不提示不報錯。任何 status line 都可以寫這個格式
- **設定鍵 `clear_threshold_pct`**（`tower-config.md` § 可用選項）：`0` 或 5～95，預設 25；`0` 關閉提醒，而且優先於 BAT 的值；`*config` 顯示生效值與來源
- **唯讀腳本 `scripts/context-usage.py`**：讀自己的 `ctx-bridge/1` 檔，印一行 JSON（`available`、`used_percentage`、`effective_window`、`context_window_size`、`age_s`、`over`、`reason`），
  exit 一律 0；不寫檔、不讀別的 session 的檔；只用標準函式庫。`scripts/tests/run_tests.py` 加 25 個案例（`--only context` 可單獨跑）
- **BAT 自動換新**（`auto-session.md`〈塔台換新對話（`--new-conversation`）〉，**唯一權威**；BAT `0.8.2-pre.5` 起）：Claude Code 塔台、本 session 的 `--set-role` 成功且
  BAT 契約 `v2`、`bat_whoami` 回報 `towerAutoNewConversation` 而且開關打開時，清單全過後以 `bat-terminal.mjs --new-conversation --now` 交給 BAT 排程（這則回覆的最後一個動作）；
  已排程 → 「已排程換新：倒數後自動 `/clear` 並重啟塔台；倒數期間在塔台分頁打任何字，或按倒數橫幅的『取消』，都會取消換新」，已在排程中 → 不重送，其他結果 → 手動兩行，不重試。
  換新期間的 Worker 通知由 BAT 保留，到新塔台開工宣告後才送出。BAT 在送出 `/clear` 前若發現塔台在等你回答、選單開著、輸入框有草稿等情況，會取消這次換新、不清對話，
  你之後再說一次 `*clear` 即可
- **BAT 的門檻值**（同一節第 6 點）：BAT 回報門檻設定時以 BAT 為準，**不看自動換新的開關**；5～95 的整數才有效，否則用 CT 的值
- `ct-help`：`*` 命令加 `*clear` 與門檻提醒；〈與 BAT 協作〉加自動換新、取消方式與 BAT 版號

### Changed

- **Session 結束前**（`memory-protocol.md` § 塔台行為、§ 自動更新時機、§ 機器可讀摘要 › 維護時機）：改成引用收尾清單；意思不變，收尾那次寫入照常同步摘要
- **塔台不得未跑清單就說「可以 clear」**：自己覺得適合換新時只說「適合換新對話，說 *clear 我就收尾」（`context-hygiene.md`〈塔台 session 換新〉）
- `SKILL.md`：§ Built-In Commands 加 `*clear` 列、§ Reference Routing 加 `session-wrapup.md`、§ BAT And Auto-Session 加一行摘要；`tower-config.md` 命令總覽與 `*help` 速查加 `*clear`
- `work-order-system.md`：收單流程與 `*sync` 各加一句門檻提醒的引用
- `auto-session.md`：BAT 白名單與安全規則加 `--new-conversation`；§ 依賴的 BAT 基礎設施 加一列（自動換新與 BAT 門檻要 BAT ≥ `0.8.2-pre.5`）
- 相對兩個預覽版：換新對話一節改成以 BAT 發佈版為準（原本寫 BAT 的提案）；結束碼表補上「分頁不在執行」與「不符資格」的各種原因；
  送 `/clear` 前條件不符由「延後」改成「取消」；等不到新塔台宣告時 BAT 保留通知、讓你按「立即送出」；取消提示改成倒數期間打字或按「取消」都會取消（BAT 以自動化測試確認）。CT 的判斷規則不變
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.6.0 列）、`methodology-adapters.md` 版本歷史、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.6.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）；
  「6.6.0-pre.N+」等引入標記改寫成 6.6.0
- 安裝指南：§ 2.77 改寫成正式版；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；§ 12 快速參考卡有 `*clear`；§ 13 有 `clear_threshold_pct`；§ 14 有 `*clear`

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值不變；`menu_open` 的形狀與語意不變；狀態檔其他欄位、回答格式、待決重列行都不變
- `--set-role` 的呼叫、輸出解析與降級提示不變；派工命令不變；契約 v2 的最低 BAT（`0.8.0-pre.3`）與選單交接的 BAT（`0.8.1-pre.4`）不變
- Worker 端 skill（`ct-exec`、`ct-done`、`ct-status` 等）行為不變，只改版號
- 相對 6.6.0-pre.2：設定鍵（含 `clear_threshold_pct`，預設 25、`0` = 關閉）、命令（含 `*clear`）、`ctx-bridge/1` 格式、`context-usage.py` 的行為與輸出都不變；
  CT 判斷自動換新的規則（只分已排程、已在排程、其他；看 `towerAutoNewConversation` 鍵與 `enabled`；門檻不看 `enabled`）不變
- 方法論契約版本 `ct-methodology-adapter/v1`；`check-frontmatter.py`、`validate-adapter.py` 不變

### 實機驗證（已驗證）

- BAT `0.8.2-pre.5` 以自動化測試驗證（模擬 API、內嵌 Claude Code，連跑兩次全過）：倒數期間在塔台分頁打字或按倒數橫幅的「取消」會取消換新（`/clear` 送出之後打字不會取消，只會讓 BAT 晚一點送 `/control-tower`）；換新流程完成後新塔台照常開工；換新期間 Worker 通知保留到新塔台宣告才送，等不到宣告時可以按「立即送出」；從 Worker 分頁呼叫換新會被拒；BAT 門檻值改了之後讀得到新值。

### Known unverified

1. 收尾清單 `*clear` 與 context 門檻提醒只有規則推演與單元測試（`context-usage.py` 25 個案例），沒有在塔台實機跑過。
2. 自動換新與 BAT 門檻：BAT 端已以自動化測試驗證；CT 端（塔台在清單全過後呼叫、依結束碼回覆、讀 BAT 門檻）沒有在塔台實機跑過。
3. Codex、Antigravity CLI 在對話中換新的指令：CT 查得到的官方說明與 CLI `--help` 都沒有列出，所以只寫「開新對話後輸入」啟動指令。
4. 你的 status line 有沒有寫 `ctx-bridge/1` 檔：CT 無從確認；沒寫就沒有提醒（W4 寫「沒有用量來源」）。

## 6.5.2 <small>2026-11-30</small> {#v6-5-2}


> **6.5.1 與 BAT 0.8.2-pre.2 聯合驗收後的修正。** 修兩個行為錯誤：寫入後自檢只用 Python 標準函式庫時，放過一種會讓 BAT 整份讀不到的壞 YAML；
> Codex 塔台處理你的回答時沒有建立決策日誌。另外依實測改寫幾處說明：BAT 升級或「保留」接回後不必重新宣告塔台、Windows PowerShell 5.1 的實際症狀、
> 從 BAT 面板派出的 Worker 在新版 BAT 會帶塔台的模式、合併後清 worktree 的做法，以及幾個選單細節。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變；沒有新設定鍵或命令。
> **需要的 BAT**：最低版本不變（契約 v2 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）。
> 面板「▶ 執行」派出的 Worker 帶塔台的模式、在 Windows PowerShell 5.1 分頁派 agy Worker，需要 BAT `0.8.2-pre.3`，屬選用；較舊的 BAT 照舊運作。
> BAT `0.8.2-pre.3` 起，塔台派出的 Codex Worker 不再停在「Trust this folder?」：BAT 只對這次的工作資料夾設定信任，不寫進 Codex 設定檔；CT 的派工命令不變。
> **plugin**：6.5.2 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.5.2），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.5.2`（Latest）；6.5.1 成為上一個穩定版，Release `ct-v6.5.1` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.2、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.5.1` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單與 `_tower-state.md` 照常，`ct_version` 在下一次寫入時自動變成 `"6.5.2"`。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（含 `scripts/check-frontmatter.py`）、`ct-exec` 與 `ct-help`；其餘 5 個只改版號。
- 有裝 agy 端的人，三端（Claude Code、Codex、agy）各換一次。
- 新規則從換版後新開的 session 起生效；已開著的塔台與 Worker 仍照 6.5.1。
- 換版後對舊檔跑自檢，如果出現新的 `bad-indent` 或 `plain-key-suspicious`，那份 frontmatter 本來就有問題（PyYAML 也讀不懂，或鍵名前面黏了別的字），照訊息的行號修正即可。
- 不用升級 BAT 也能用：BAT 比 `0.8.2-pre.3` 舊時，面板「▶ 執行」派出的 Worker 照舊沒有模式（完成訊息預填在塔台輸入框，要你按 Enter 送出），
  Windows PowerShell 5.1 分頁照舊派不了 agy Worker（改用 pwsh 7 或 Git Bash）。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.5.2（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Fixed

- **寫入後自檢放過「行內值之後縮排更深」的壞 YAML**：例如編輯時把暫存字串黏在清單項目 `  - id:` 的前面、沒有換行，那一行就變成頂層的鍵，下一行反而縮排更深。
  PyYAML 會報錯，但預設的 Python 常常沒有 PyYAML；6.5.1 的 `check-frontmatter.py` 只用標準函式庫時判 PASS，BAT 卻整份讀不到（待辦分頁看不到清單）。現在：
  - 新增 FAIL `bad-indent`：引號字串或 `[ ]` `{ }` 之後任何縮排更深的行，或沒加引號的值之後縮排更深的「鍵: 值」（多行文字的續行照舊可以）。訊息寫出行號，不印原文
  - 新增 FAIL `plain-key-suspicious`：沒加引號的鍵名含連續空白或「 - 」（YAML 合法，但 CT 寫的鍵不會這樣寫，多半是前面黏了別的字，讀者會讀到錯的鍵）
  - 腳本內部的小型解析器遇到看不懂的縮排不再靜默跳過，改發 `v2-skipped` 警告並寫出行號（不影響 exit code）
  - 這三項有沒有 PyYAML 都一樣。新舊腳本對維護者自己的工單目錄（599 份 frontmatter）與聯合驗收的 300 份存檔比對：新增的 FAIL 只有驗收中那一份真的寫壞的中間存檔，沒有誤報
- **Codex 塔台處理你的回答時沒有建立決策日誌**：條文本來就要求每個 `U-n`／`A-n` 的回答記一筆決策日誌、`_decision-log.md` 還不存在時以初始模板建立（不問你），
  但這條只寫在參考文件裡，Codex 塔台實測兩次都沒照做。現在 `control-tower/SKILL.md` 的待決摘要直接寫明這一點（每個 runtime 都適用）

### Changed

- **BAT 升級或「保留」接回後不必重新宣告塔台**（`auto-session.md` § BAT MCP 唯讀 tool、`cross-project-coordination.md`）：6.5.1 以前寫「BAT 重開後要重新宣告、角色不持久化」，
  和新版 BAT 的行為相反。現在寫明：
  - 接回同一個塔台程序時（Recovery「保留」要 BAT 0.8.1-pre.1 以上；升級後自動接回要 0.8.2-pre.2 以上），BAT 會還原宣告，塔台不必做任何事
  - ⏻ 重啟、Recovery「重新開始」等開出新 agent 的情況，`/control-tower` 啟動時本來就會宣告
  - 更舊的 BAT，或從 0.8.0 升上來的第一次接回，待辦分頁會說沒有已宣告的塔台：在塔台分頁再執行一次 `/control-tower`
  - 接回後 `bat_whoami` 的 `agentKind`、`agentSessionId` 可能是 `null`，不代表分頁不是塔台
- **Windows PowerShell 5.1 的實際症狀**（`auto-session.md` § Antigravity CLI Worker 第 1 點）：6.5.0 推測 agy Worker 會停在信任對話框；實測是 agy 印出
  `--settings must be a JSON object…` 後立即結束、派工 exit 8。塔台照 exit 8 的規則處理（不重派），看到這個錯誤時提示你把該分頁的 shell 改成 pwsh 7 或 Git Bash。
  BAT `0.8.2-pre.3` 起修正
- **派 yolo 的 agy Worker 時，權限提醒改成看你的設定**（`auto-session.md` § Antigravity CLI Worker 第 3 點）：BAT 不會替 agy 加 `--dangerously-skip-permissions`，
  但你可以自己加在 agy 的自訂參數裡；以前塔台一律提醒「權限詢問不會自動通過」，你加了的時候這句話就不對。現在提醒寫成「自訂參數沒有加時，權限詢問會讓 Worker 停下等你」
- **面板「▶ 執行」派出的 Worker 在新版 BAT 會帶模式**（`auto-session.md` § 範圍權杖與分頁角色 第 3 點、`ct-exec` § BAT Notify And Fallback 第 4 點）：
  - BAT `0.8.2-pre.3` 起，綁定唯一已宣告塔台的面板 Worker 會帶那個塔台宣告的模式（yolo 另帶不互動的旗標），收尾和塔台派出的 Worker 一樣，yolo 塔台會自動收到完成通知
  - 沒有模式時（較舊的 BAT、受限 Worker、塔台沒宣告模式、重建的分頁）Worker 照 `ask` 收尾：有通知變數就把完成訊息預填到塔台輸入框（不自動送出），
    失敗或沒有通知變數才給你一行手動訊息。6.5.1 只寫「給手動訊息」，和面板的說明不一致
- **合併後清 worktree 改成直接手動**（`merge-workorder.md` § 合併完成後清理、`work-order-system.md`、`auto-session.md`）：標準流程在收單時已用 `--worktree keep` 關掉分頁，
  這時 `--close-worker … --worktree remove` 一定找不到分頁（exit 3）。現在寫成：分頁已關時直接 `git worktree remove`（不加 `--force`），分頁還開著時才用 `--worktree remove`
- **選單的幾個細節**（`memory-protocol.md` § 契約 v2 欄位）：
  - `menu_open.opened_at` 取寫入前最後一次取得的系統時間即可，不必為它多跑一次指令；早幾十秒不影響 BAT 的 5 分鐘判斷
  - 被關掉的選單裡，寫進題目的文字題也算這個選單的題：照留、和沒回答的題一起提醒，不另開選單（〈暫停的提問方式〉第 7 點）
  - agy 選單的多選和 Claude Code 一樣，把勾選的標籤以「, 」連接回傳（第 8 點，實測）
  - 選單開著時從待辦分頁回答 `A-n`：BAT 不代按 Esc，保留到選單關閉才送，塔台照常處理（〈競態〉，實測）
- **`agentKind` 是 `null` 時不交叉確認 session id**（`ct-exec` § Session id、`memory-protocol.md` § 塔台 session id）：沒有可比對的值，回報裡不留一行
- ct-help 的 BAT 版本說明加一段：BAT `0.8.2-pre.3` 的面板 Worker 模式與 PowerShell 5.1；接回同一個塔台後不必重跑 `/control-tower`
- `check-frontmatter.py` 的說明（`memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢）加上兩個新的檢查；樣本測試加 6 個案例
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.5.2 列）、`methodology-adapters.md` 版本歷史（加 6.5.2 列，契約不變）、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.5.2（`adapter_version` 仍 0.2.6）
- 安裝指南：新增 § 2.76 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 受影響的列

### Unchanged

- **BAT ↔ CT 契約 v2**：`bat_contract` 仍是 `2`、`summary_version` 不升、欄位與型別、回答格式、開工宣告與 `--set-role` 不變
- `inbox_features` 的值（`["recommended", "dismiss", "multi", "menu"]`）；`menu_open` 的格式（`ids` 1～4 筆、`opened_at` 帶冒號時區）、位置與意思；建議的兩步寫入
- BAT 最低版本：契約 v2 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、複選畫面 `0.8.0-pre.8`、推薦標記與放棄控制項 `0.8.0-pre.4`、agy Worker 與 agy 塔台 `0.8.1-pre.7`、面板「▶ 執行」派 agy Worker `0.8.1-pre.8`；契約 v2 以外的功能 `>= 0.7.0-pre.7`
- 設定鍵與預設值、狀態值、命令、派工命令；`check-frontmatter.py` 既有檢查項目的意思與 exit code（只多兩個 FAIL 與一種警告的時機）
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；三端安裝位置；plugin 規則
- 歷史段落（本檔 `[6.5.1]` 以前的段落、版號表舊列、安裝指南 § 2.75 以前的章節）與「v6.5.1+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.2-pre.2 上聯合驗收 CT 6.5.1：隔離的執行環境裡跑 Claude Code、Codex、agy 的塔台與 Worker，另有一次真實環境的 BAT 升級。
以下項目原本列在各版的〈已知未驗〉，這次實機驗過，從〈已知未驗〉移出：

1. 建議的兩步寫入（`[6.5.1]`）：8 次選單都是先寫待決、再加 `menu_open`、下一個動作就開選單；寫好 `menu_open` 到選單開出來約 1.3 秒（以前的實例是 19 秒）；agy 塔台也是兩步
2. BAT 0.8.2-pre.1 起保留選單開出來之前送出的回答（`[6.5.1]`）：Claude Code 與 agy 塔台都是 BAT 先保留、選單開出來後代按一次 Esc 再送，塔台當成一般回答處理
3. 在 agy 選單裡直接勾選送出的多選（`[6.5.0]`）：回傳形式和 Claude Code 相同，塔台解析正確
4. Codex Worker（含從 BAT 面板「▶ 執行」派 Codex Worker），以及 Codex 與 agy 在同一個工作區並存（`[6.5.0]`）：派工、啟動確認、session id、收單補記都正確；
   兩個 Worker 互不干擾，session id 各自正確；面板派的 Worker 照條文給手動訊息
5. worktree 隔離派 agy Worker（`[6.5.0]`）：派工、SHA 證據、收單保留 worktree、合併後清理都照條文
6. Codex 塔台不寫 `menu_open`、所有題走文字範本（`[6.4.0]`）
7. 權限詢問與 MCP 要求輸入的暫停：BAT 照舊保留回答、不代按 Esc，塔台照常處理（`[6.4.0]`）
8. 混用選單與文字題的幾個分支（`[6.4.0]`）：文字題超過 2 題時整則不開選單、文字多選題的「可複選」、確認行 → 提醒 → 文字題 → 本題的順序
9. 分幾次寫時 `menu_open` 最後寫、最先清（`[6.4.0]`）：驗收中 112 份中間存檔逐份檢查都對
10. 不開新選單時，提醒緊接在確認行之後（`[6.4.0]`）
11. Worker 提問升級給你的選單，以及選單開著時從待辦分頁回答 `A-n`（`[6.4.0]`）
12. Codex 塔台的多選只走文字範本、確認行照常以文字輸出（`[6.3.0]`）
13. 確認行超過 4 筆時這一則不開選單；4 筆時題目完整（`[6.3.0]`）

另外驗到：BAT 升級後自動接回的塔台不必重新宣告（上方 Changed 第 1 點的依據）。驗收中發現的兩個問題就是上方 Fixed 的兩點。

之後在 BAT 0.8.2-pre.3 上聯合驗收 CT 6.5.2（範圍較小，只驗本版的修正與新版 BAT 的配合；同樣在隔離的執行環境裡跑）。
以下是本版原本列在〈已知未驗〉的項目，這次實機驗過，從〈已知未驗〉移出：

1. Codex 塔台的決策日誌（本版修正）：Codex 塔台第一次收到你對待決的回答，就以初始模板建立 `_decision-log.md` 並記一筆（不另外問你），同時移除那一筆待決、決策編號往下走；
   回答「待你執行」的 `完成` 也照常記一筆
2. 面板「▶ 執行」派出的 Worker 帶塔台的模式：yolo 塔台的 Worker 帶 yolo 與不互動的旗標，收尾自動送出，塔台不必按鍵就收單；
   `ask` 塔台的 Worker 帶 `ask`，完成訊息預填在塔台輸入框、不送出，按 Enter 後照常收單
3. Windows PowerShell 5.1 分頁派 agy Worker：工作目錄含空白與不含空白各一次，agy 都正常啟動、沒有信任對話框，Worker 照常收尾、塔台自動收單

### Known unverified（已知未驗）

`[6.3.0]` 轉列的 `[6.1.0]`、`[6.1.1]`、`[6.2.0]` 各項不變。`[6.3.0]`～`[6.5.1]` 列的項目除上方〈實機驗證〉移出的 13 項外，仍未實機驗證的是：

1. agy Worker 實際跑 BMad workflow（`[6.5.0]`）：需要在 agy 端裝 BMad-Method
2. 工單有 pstack 負責的層時不派 agy Worker（`[6.5.0]`）：規則已寫，驗收的情境沒有走到
3. agy plugin 版的 CT（`[6.5.0]`）：沒有提供
4. Linux、遠端（WSL／SSH）的 agy（`[6.5.0]`）：只在 Windows 驗過
5. `*insights sessions`／`*insights tools` 不支援 agy（`[6.5.0]`）
6. 重複的鍵（`duplicate-key`）在塔台真的寫錯時被自檢擋下（`[6.4.0]`）：驗收中沒有寫出重複的鍵

本版另有：

7. 沒有模式的 Worker 以 `ask` 收尾時把完成訊息預填到塔台輸入框：條文改了，尚未實機觀察（塔台宣告 `ask` 而帶著 `ask` 的 Worker 已驗過，見上方〈實機驗證〉第二段第 2 項；沒有模式的情況，例如重建的面板分頁，還沒跑）
8. `bad-indent`、`plain-key-suspicious` 在塔台或 Worker 真的寫錯時被自檢擋下：有樣本測試與存檔比對，實機沒有發生

### Known limitations（已知限制）

`[6.5.0]` 的兩項不變。本版另有：

- Windows PowerShell 5.1 當 agy Worker 的 shell：BAT 比 `0.8.2-pre.3` 舊時不支援。5.1 會拆掉 BAT 信任參數的雙引號，agy 立即結束、派工 exit 8；請把該分頁的 shell 改成 pwsh 7 或 Git Bash
- BAT 升級後接回的分頁，`bat_whoami` 的 `agentKind`、`agentSessionId` 可能是 `null`（BAT 0.8.2-pre.2 實測）：CT 照 `null` 的規則跳過，影響只是少了一個交叉確認的來源

:::

## 延伸閱讀 {#further-reading}

- CT `CHANGELOG.md`（共 91 個版本；本頁列最近 10 版）
- CT `version-governance.md` § 歷史版號表
- [演進史](./evolution)：更早的 81 版與九個世代

Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
