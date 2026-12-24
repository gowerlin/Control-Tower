---
title: API 額度 Worker
description: 6.12.0 起，BAT 允許、額度還有剩、工單又適合時，塔台把小工單交給 BAT 的「API 額度」分頁用 claude -p 執行、扣 API 附送額度：為什麼、兩層開關、判斷表與預算表、軟上限、派工參數、Worker 的 CT_RUN_MODE=print、BAT 拒絕（exit 14）與改派訂閱、包裝程式代送、收單補記花費、隔離工單，以及需要的 BAT、已驗證與已知未驗。
---

# API 額度 Worker

<p class="ct-lead">一句話：6.12.0 起，BAT 設定的開關打開、API 附送額度還有剩、工單又是合併、docs 或小型的實作／修正時，塔台把這張單交給 BAT 的「API 額度」分頁，用 <code>claude -p "/ct-exec &lt;工單&gt;"</code> 執行、扣附送額度；其餘照舊是訂閱 Worker。BAT 拒絕、額度或預算用完時，塔台自動改派訂閱一次。</p>

這一版由兩個預覽版（6.12.0-pre.1 加入 Worker 端的 `CT_RUN_MODE=print`，6.12.0-pre.2 加入塔台端的判斷與派工）定稿，已在 BAT `0.8.4-pre.6` 用真的 API key 實機驗收，並依驗收結果補了五處說明（軟上限、覆寫下限、BAT 不檢查剩餘、`auth-token` 的範圍、隔離工單免合併）。判斷、預算、派工與處置的做法沒有因此改變。

**核心不變式：CT 只看 `bat_whoami` 有沒有 `apiCreditWorker` 鍵。** 沒有這個鍵（舊 BAT）時一律派訂閱 Worker，派工命令、輸出與 exit code 判讀都和 6.11.0 相同；BAT 的開關預設停用，所以裝了新 BAT 也是零變化，直到你自己打開。**契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 不變，`_tower-state.md` 不加欄位。

## 為什麼要有 API 額度 Worker {#why}

有些方案每月附送 API 額度，但它只涵蓋 `claude -p` 這類非互動執行，不涵蓋互動的 Claude Code。塔台平常派的 Worker 是互動的 Claude Code 分頁，用的是訂閱額度；附送額度沒人用就浪費了。

所以 BAT 把 API 額度 Worker 放在另一種分頁：「API 額度」分頁裡跑的是 `claude -p "/ct-exec <工單 ID>"`，分頁標題帶 `· API`。API key 由 BAT 加密保存、只放進那個分頁的環境；**CT 不存、不讀任何 API key**，你只要在 BAT 設定存好 API key。

`-p` 沒有人在看、回合結束程序就結束，所以只適合不需要互動、不需要實機或 UI 實測的小工單，也因此 Worker 要換一套「不等待、不問人」的規則（見 [Worker 這一邊](#worker)）。

## 兩層開關 {#switches}

| 開關 | 在哪 | 預設 | 決定什麼 |
|---|---|---|---|
| 「自動判斷使用 API 額度」 | BAT 設定（BAT 全域一個，不分工作區） | 停用 | 這台 BAT 允不允許用 API key 跑 Worker |
| `api_credit_worker` | CT 設定鍵（global 或 project 層） | `auto` | 這個專案的塔台用不用、用之前要不要先問 |

要開始用，**只要打開 BAT 的開關**，並在 BAT 設定存好 API key、設好本期預算；CT 這邊不用設定，`auto` 會跟著 BAT 的開關。某個專案不想用（例如客戶專案不想用個人額度）時設 `api_credit_worker: off`。

| `api_credit_worker` | 做法 |
|---|---|
| `auto`（預設） | 照判斷表：BAT 回報開關開著、key 已存、還有額度，而且工單適合，就派 API 額度 Worker；否則派訂閱 Worker，不提示。yolo 下不問你。BAT 沒有回報 `apiCreditWorker` 或開關關著時，與 6.11.0 相同 |
| `ask` | **每個塔台 session 只問一次**，不逐張問：本 session 第一張符合判斷表的工單先不派，寫一筆待你決定（「本 session 符合條件的工單是否用 API 額度？」），你答「用」之後這張與之後的都照 `auto`；答「本 session 不用」就這張派訂閱、本 session 不再問也不再派 |
| `off` | 不讀 BAT 的 `apiCreditWorker`，一律派訂閱 Worker；派工命令與 6.11.0 相同 |

`*config` 顯示這個鍵的生效值與來源層；是 `ask` 時另顯示本 session 的狀態（還沒問、已答：用、已答：不用）。Worker 不讀這個鍵，只看 BAT 注入的 `CT_RUN_MODE`。

## 什麼時候派：判斷表 {#rules}

派一張工單之前，判斷表第 1、3 條都成立時，塔台呼叫 `bat_whoami` **一次**讀 `apiCreditWorker`。每張工單各讀一次，不沿用之前的結果，因為剩餘金額會變。**全部成立才派 API 額度 Worker；任一不成立就照現行流程派訂閱 Worker，不提示。**

1. `api_credit_worker` 不是 `off`（`ask` 時本 session 已答「用」），本 session 也沒有記成「停止派 API」或「不支援 API Worker」。
2. `apiCreditWorker` 的 `supported`、`enabled`、`keyStored` 都是 `true`，`version` 是 `1`，`remainingUsdEstimate` 是數字，`budgetUsd` 不是 `null`。
3. 工單適合：合併工單、`type: docs`，或 `sizing: S` 的 implementation／bugfix；不是 research、verification 等其他類型；不需要實機或 UI 實測、不互動、沒有 Workflow 授權；方法論不會自己開背景子代理；不是 `ct-done` 補救、不是 Renew 重派。
4. 剩餘額度估計 ≥ 本單預算（見下一節）。BAT 的剩餘估計已經扣掉安全邊際，CT 不再另外打折。
5. 期末放寬：本期剩 ≤ 3 天而且剩餘 ≥ 2 倍本單預算時，第 3 條放寬到 `sizing: M` 的 implementation／bugfix。

幾個細節：

- **只有一種情況會提示**：`supported`、`enabled` 都是 `true` 而 `keyStored` 是 `false` 時，派工摘要多一行「BAT 沒有存 API key，本單用訂閱」。開關是你自己關的（`enabled: false`），不提示。
- BAT MCP 不可用、不在 BAT 裡，都當成不可用，照現行流程派訂閱。helper 沒有對應的查詢，不降級到 helper。
- **BAT 派工時不檢查剩餘額度**：從讀 `bat_whoami` 到派工之間有空窗，預算在這段時間被調低時，那一張照原上限跑完，下一張依新的 `bat_whoami` 判斷。

## 預算表與軟上限 {#budget}

本單預算 `api_max_budget_usd` = 下表該類型的值 × 模型係數，四捨五入到小數 2 位；低於 USD 1 時用 USD 1。

| 類型 | 預算（Opus 等價 USD） | Sonnet（×0.5） | Fable（×2） | Haiku（×0.025 → 下限） |
|---|---|---|---|---|
| 合併工單 | 3.27 | 1.64 | 6.54 | 1（算出 0.08） |
| docs | 3.92（樣本少，用中位數） | 1.96 | 7.84 | 1（算出 0.10） |
| bugfix | 11.27 | 5.64 | 22.54 | 1（算出 0.28） |
| implementation | 15.21（期末放寬的 `sizing: M` 用同一個值） | 7.61 | 30.42 | 1（算出 0.38） |

- 這些數字是 BAT 使用資料（2026-11-24～2026-12-22，288 張工單）各類型的 P90（docs 用中位數），寫死在規則裡，每次發 MINOR 前用 `*insights sessions` 重算一次；不開設定鍵，因為數字跟著實測資料走，不是使用者偏好。6.13.0 照這條規定重算：合併工單、docs 不變，bugfix 11.39 → 11.27、implementation 14.97 → 15.21。Sonnet、Fable、Haiku 欄是「預算 × 係數」，方便查表，以算式為準。
- **模型係數**（6.13.0 起分四級）：塔台個別指定模型時，依序看模型 id，第一個符合的就是係數：含 `fable` → 2、含 `haiku` → 0.025、含 `sonnet` → 0.5、其他（含 Opus、沒有指定）→ 1。依據是各模型對 Opus 的價格比（Fable 5.2 是 Opus 5.6 的 2 倍、Haiku 5.5 在 prompt ≤ 100,000 時是 0.025 倍、Sonnet 5.6 是 0.5 倍）；6.12.x 只分 Opus 1、Sonnet 0.5。模型一律跟 BAT 工作區的 claude 設定；CT 讀不到工作區設定，所以以 Opus 計。塔台個別指定模型（工單寫 `api_model`）時才帶 `--model`，不預設 Sonnet、Fable 或 Haiku。
- **下限 USD 1 適用所有模型**：`預算 × 係數` 低於 1 時，本單預算就是 1（Haiku 的四個類型都是這樣）。低於 1 時一輪就可能超出數倍；Haiku 5.5 的長 prompt（超過 100,000 token）價是標準價的 5 倍，Worker 的 context 常超過這個長度，0.025 倍只是下界。
- 塔台可以個別覆寫某張工單的 `api_max_budget_usd`，**覆寫值不低於 USD 1**：低於這個值，一輪就可能超出數倍。欄位值域仍是 0.01～100（BAT 接受的範圍）。
- **`--max-budget-usd` 是軟上限**：claude 每一輪結束才檢查花費，實際花費可能比上限多一輪（實測：上限 USD 0.05 時一輪花了 0.28）。每期總額的最後防線是 BAT 設定的本期預算與 Anthropic Console 工作區的月上限，不是這個值。

## 派工怎麼變 {#dispatch}

API 額度派工是現行的 BAT 派工命令只改幾處：`--agent` 改 `claude-cli`（`default` 可能解析成 Codex 或 agy，BAT 會拒絕）、一律加 `--no-interactive`、只派 `ct-exec`，並在 `--wait-started` **之前**加 credit 那一組參數：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR\\bat-terminal.mjs" \
  --notify-id "$BAT_TERMINAL_ID" --workspace "$BAT_WORKSPACE_ID" \
  --cwd "<專案根目錄>" \
  --mode <yolo|ask|off|on> --no-interactive \
  --agent claude-cli --skill ct-exec --workorder <工單 ID> \
  [--isolation worktree] \
  --credit api --max-budget-usd <api_max_budget_usd> [--model <api_model>] \
  --wait-started 30000
```

- **派之前**塔台先改工單 frontmatter：`credit: api`、`api_max_budget_usd`、`worker_question_timeout: 0`（API 工單一律 `0`，不論模式），個別指定模型時另寫 `api_model`（欄位見[工單系統 › API 額度欄位](./work-orders#api-credit-fields)）。
- 派工摘要多一行「API 額度 Worker（估計剩 USD x，本單上限 USD y）」，另說明 API Worker 沿用工作區 claude 參數的權限模式。
- 工單 `credit` 不是 `api`（或沒有這個鍵）時**不帶任何 `--credit*` 參數**，命令與 6.11.0 相同（見[派工：auto-session 與 BAT](./dispatch#api-credit)）。

## Worker 這一邊：`CT_RUN_MODE=print` {#worker}

BAT 以 `claude -p` 執行 Worker 時，在分頁設 `CT_RUN_MODE=print`。`ct-exec` 看到它就：

- **不等待**：不管工單寫多少，都當成 `worker_question_timeout = 0`，不用 BAT 提問通道、也不原地等工單答覆。
- **不問人**：不用 AskUserQuestion 與同類工具。本來要問的事（研究型互動、範圍外的要求、方法論的核准關卡）都寫進 `### 待塔台決策`，工單收成 `BLOCKED`、commit 後通知 `需要協助`。
- `CT_INTERACTIVE` 一律當成 `0`；不啟動 Workflow 與背景子代理（`-p` 等背景工作的時間有限）；前景的唯讀子代理照常可用。
- 開工時工單已是終態、找不到或有好幾張同號時，不改工單、只送一則 `需要協助`。
- 收尾通知、session id、commit 規則照舊。`ct-done`（補救收尾）在 `print` 時不執行，補救一律由一般 Worker 做。
- `CT_RUN_MODE` 和 `CT_MODE` 是兩件事、互不覆蓋：`CT_MODE` 決定通知怎麼送、問題問誰，`CT_RUN_MODE` 決定能不能等、能不能問人。其他非空值也當成 `print`，回報區記一行 WARN。

**沒有 `CT_RUN_MODE`（或是空字串）時，Worker 的行為與 6.11.0 完全相同。** 提問的備援流程見 [Worker 向塔台提問 › API 額度 Worker](./worker-questions#api-credit)。

## BAT 拒絕（exit 14）與舊 helper {#exit-14}

**exit `14`** 是 BAT 拒絕這次 API 額度派工：BAT 不建分頁、不建 worktree，所以立刻改派不會出現兩個 Worker。塔台**不走降級鏈、不提示錯誤**，去掉 `--credit`、`--max-budget-usd`、`--model`，`--agent` 改回 `default`、互動旗標改回一般派工的值，其餘參數不變，**改派訂閱一次**；改派前工單改 `credit: subscription`，`worker_question_timeout` 改回一般派工的值。改派的結果照一般規則判讀，不再重試。

BAT 寫在 stderr 的原因只用來挑提示、決定本 session 還派不派 API：

| 原因 | 意思 | 提示 | 本 session 之後 |
|---|---|---|---|
| `disabled` | 讀 `bat_whoami` 之後才關掉了 BAT 的開關 | 不提示 | 停止派 API；之後每張仍讀 `bat_whoami`，讀到開關打開就恢復 |
| `no-key` | BAT 沒有存 API key | 一行「BAT 沒有存 API key，本單改用訂閱」 | 停止派 API |
| `auth-token` | 啟動 BAT 的環境有非空的 `ANTHROPIC_AUTH_TOKEN` | 一行提示，並加一筆待你執行（請你檢查啟動 BAT 的環境） | 停止派 API |
| `remote` | 遠端分頁或 headless | 不提示 | 停止派 API |
| `not-claude`、`not-ct-exec` | CT 送錯參數（CT 的錯） | 一行提示，決策日誌記一筆 | 照常 |
| 其他、讀不到原因 | BAT 新增的原因 | 一行提示，寫出原文代號 | 停止派 API |

`auth-token` 只看**會傳進 Worker 分頁**的那個變數，也就是 BAT 自身的啟動環境；BAT 工作區或全域設定的環境變數不會傳進塔台派的 API Worker，只設在那裡不會被拒絕。

**舊 helper**：helper 回 exit `1` 而且 stderr 含 `Unknown option '--credit'`（BAT 主程式支援、helper 跟不上，沒有建立分頁）時，同樣改派訂閱一次，本 session 記成「不支援 API Worker」，不提示錯誤。

「停止派 API」「不支援 API Worker」只記在塔台 session 的記憶裡，不寫設定、狀態檔或工單；新 session 從頭判斷。

## 中途沒收尾：包裝程式代送與改派 {#wrapper}

`claude -p` 的結束碼不代表工單收尾了：權限被拒、要問人時 exit `0` 卻沒收尾，用完預算或輪數時 exit `1` 也沒收尾。所以 BAT 的包裝程式在 `-p` 結束後讀工單，**只在**狀態還是 `PENDING`／`IN_PROGRESS` 時代送一則 `<工單 ID> 需要協助`，原因記在那個分頁的 `apiCost.reason`。

塔台收到 `需要協助`、工單 `credit: api` 而且還是 `PENDING`／`IN_PROGRESS`，就知道是代送（Worker 自己送的，工單一定已經是 `BLOCKED`／`FAILED`），讀原因後處置：

| 原因 | 處置 | 本 session 之後 |
|---|---|---|
| `credit-exhausted`（附送額度用完）、`budget-reached`（到了本單上限）、`max-turns`（輪數用完） | Renew 改派訂閱；後兩種另記一筆學習紀錄（這一型的預算要不要調高） | 停止派 API |
| `permission-denied`（權限被拒） | Renew 改派訂閱，加一筆待你執行（檢查 BAT 工作區 claude 參數的權限模式） | 停止派 API |
| `key-source-mismatch`（claude 啟動時的 key 來源不是 BAT 給的，包裝程式立刻結束、沒跑工單） | Renew 改派訂閱，加一筆待你執行（檢查啟動 BAT 的環境裡有沒有其他 Anthropic 認證設定） | 停止派 API |
| `question-pending`（呼叫過 AskUserQuestion，或留了題目沒答） | 在 Renew 段答題後改派訂閱 | 照常 |
| `incomplete`、`claude-error`、其他、讀不到原因 | 回報區有部分結果就開接續單；沒有就 Renew 改派訂閱 | 照常 |

改派訂閱就是同一張單 Renew：`## 塔台補充（Renew #N）` 寫原因與 API Worker 已經留下的 commit，frontmatter 改 `credit: subscription`、Renew 次數 +1、狀態改回 `PENDING`，回收舊分頁後派訂閱 Worker（Renew 一律訂閱）。**yolo 而且 `api_credit_worker` 是 `auto` 時全部自動處理、不問你**，因為訂閱本來就是預設路線，改派不會多花錢；`ask` 或非 yolo 照各模式原本的 Renew 確認方式。斷點 B 怎麼計數見 [yolo 與斷點 › B](./yolo#b)。

## 收單補記花費 {#cost}

`credit: api` 的工單收單時，塔台在任何 `--close-worker` 之前讀一次那個分頁的 `apiCost`：金額已確定（`final: true`）才把它寫進工單的 `api_cost_usd`。Worker 先通知 `完成`、包裝程式還沒結束時常見 `final` 不是 `true`，這時不寫、不重查、不提示。收單確認可加一行「API 花費：USD x（估計）」。這個金額是 BAT 的估計，不是帳單。

## 隔離工單 {#worktree}

隔離工單也可以派 API 額度 Worker：`--isolation worktree` 放在 credit 參數之前，`--wait-started` 照舊放最後。Worker 讀寫主 checkout 那份工單，包裝程式也讀那份。收單照舊 `--close-worker … --worktree keep`；Worker 沒有 commit 的分支（`ahead 0`）不需要合併，直接移除 worktree（見 [worktree 隔離與合併](./worktree-merge#ahead-0)）。

`*insights sessions` 6.12.0 起會自動納入隔離派工的 worktree session（見[觀測與改進 › `ct-insights`](./observability#insights)）。

## 需要的 BAT 與升級 {#versions}

- 要用 API 額度 Worker，需要 BAT `0.8.4-pre.6` 以上（含正式版 0.8.4），並在 BAT 設定打開「自動判斷使用 API 額度」、存好 API key、設好本期預算。CT 只看 `apiCreditWorker` 鍵在不在、不比 BAT 版號，版號只是給人看的（見[相容版本對照](/versions/compatibility)）。
- 沒有這個鍵的 BAT，行為與 6.11.0 相同：所有 Worker 照舊是訂閱 Worker，舊 BAT 不會設 `CT_RUN_MODE`，Worker 也照舊執行。
- 從 6.11.0 升級只換 skill 檔；`control-tower`、`ct-exec`、`ct-insights`、`ct-done` 要一起換，塔台與 Worker 才是同一版規則（見[安裝 › 從 6.11.0 升級到 6.12.0](/install#upgrade-6120)）。
- 6.13.0 改的模型係數與預算表不需要新的 BAT：從 6.12.1 升級只換 skill 檔，BAT 不必升級（見[安裝 › 從 6.12.1 升級到 6.13.0](/install#upgrade-6130)）。

## 已經驗過的 {#verified}

塔台載入預覽版、在 BAT `0.8.4-pre.6` 的實機上用真的 API key 派極小的 docs 工單驗收（每個會在本 session 停派 API 的情境各用一個新塔台 session）；BAT 端的行為另由 BAT 的測試確認。與 CT `CHANGELOG.md` `[6.12.0]` 的〈實機驗證〉同義：

- **API 派工**：判斷表成立時，派工命令是 `--agent claude-cli … --credit api --max-budget-usd 3.92 --wait-started 30000`、不帶 `--model`；工單寫 `credit: api`、`worker_question_timeout: 0`；分頁標題帶 `· API`；Worker 讀到 `CT_RUN_MODE=print`，跑完通知 `完成`。
- **收單補記花費**：收單時 `apiCost` 已是 `final: true`，塔台把金額寫進 `api_cost_usd`。
- **BAT 拒絕與開關**：讀 `bat_whoami` 之後才關掉開關 → BAT 以 exit `14`（`disabled`）拒絕、沒有建立分頁，塔台不提示錯誤、工單改 `credit: subscription`、改派訂閱一次；開關關著（`enabled: false`）→ 直接派訂閱、不提示；再打開後下一張恢復 API。
- **預算用完的代送**：把本單預算覆寫成 0.05 → 包裝程式代送 `需要協助`（`budget-reached`），工單仍 `IN_PROGRESS` → 塔台自動 Renew 改派訂閱、Renew 次數 +1、記一筆學習紀錄、本 session 停派 API。實際花費 0.28（[軟上限](#budget)）。
- **剩餘不足**：本期剩餘估計低於 docs 預算 → 判斷表第 4 條不成立，直接派訂閱、不提示、工單不寫 `credit`。
- **讀 `bat_whoami` 後預算被調低**：塔台照原判斷帶 `--credit api` 派，BAT 不拒絕（設計如此）、照原上限跑完。
- **`auth-token`**：塔台收到 exit `14`（`auth-token`）→ 一行提示、加一筆待你執行、本 session 停派 API、改派訂閱一次；之後的工單直接派訂閱、不讀 `bat_whoami`、不提示（CT 端用模擬這個回應的替身 helper 驗；BAT 端以 BAT 的單元測試驗）。
- **隔離工單的 API 派工**：`--isolation worktree` 在 credit 參數之前、`--wait-started` 最後；Worker 讀寫主 checkout 那份工單，包裝程式只送 `完成`、沒有誤送 `需要協助`；收單 `--close-worker … --worktree keep`；Worker 沒有 commit，免合併、直接移除 worktree。
- **舊 helper**：helper 回 exit `1` 與 `Unknown option '--credit'`、沒有建立分頁 → 不提示錯誤、工單改 `credit: subscription`、改派訂閱一次；本 session 記成不支援 API Worker。
- BAT 帳本記的每一筆與 `apiCost` 的金額相同；Anthropic Console 的實際扣款已對照過。

## 已知未驗 {#unverified}

與 CT `CHANGELOG.md` `[6.12.0]` 的 Known unverified 同義：

1. 包裝程式結束前，`--close-worker` 不關 API Worker 分頁、等 `apiCost.final` 的延後路徑：實測時收單前包裝程式都已結束，沒有觸發；以 BAT 的單元測試為準。
2. Anthropic 端附送額度真的用完（`credit-exhausted`）時 `claude -p` 的結束方式與 BAT 回報的原因：用真 key 做不出來，只有條文與紙上核對。
3. `auth-token` 以真 BAT 端對端：CT 端以替身 helper 驗、BAT 端以單元測試驗，沒有從帶著 `ANTHROPIC_AUTH_TOKEN` 的環境重開 BAT 實跑。
4. 包裝程式代送的其他原因：`key-source-mismatch`、`max-turns`、`permission-denied` 只有紙上核對；`question-pending`、`incomplete`、`claude-error` 也還沒有實機觸發。
5. `api_credit_worker: ask`（每個塔台 session 問一次）與期末放寬到 `sizing: M`：只有紙上核對，驗收時用的是預設 `auto`、一般期間。

預覽版 6.12.0-pre.2 的四項：真 key 端對端與包裝程式代送的時間點已驗證（見[已經驗過的](#verified)）；額度用完是上方 2；收單與包裝程式結束的先後，收單時 `final` 已是 `true` 已驗證，延後路徑是上方 1。6.11.0 的已知未驗本版沒有改。

6.13.0 的模型係數（與 CT `CHANGELOG.md` `[6.13.0]` 的 Known unverified 同義）：Fable、Haiku 的係數只依官方價格比與紙上核對，沒有實機派過 Fable 或 Haiku 的 API Worker；實際花費與預算的比例（尤其 Haiku 長 prompt 時）沒有量過。上方 1～5 在 6.13.0 照舊。

## 延伸閱讀 {#further-reading}

- `control-tower/references/auto-session.md` § API 額度 Worker（`--credit api`，v6.12.0+）（能力偵測、判斷表、預算表、派工參數、exit `14` 與舊 helper、本 session 的記憶旗標的唯一權威）、§ BAT 派發成功判讀規則（唯一信號源）
- `control-tower/references/tower-config.md` § `api_credit_worker`（v6.12.0+）
- `control-tower/references/work-order-template.md` § `credit` 與 API 額度欄位（v6.12.0+，選填）
- `control-tower/references/work-order-system.md` § 回報處理流程 › API Worker 未收尾、§ 收單補記 API 花費（v6.12.0+）
- `control-tower/references/merge-workorder.md` § 直接合併的做法（`ahead 0` 免合併）
- `ct-exec/SKILL.md` § Mode And Environment › Run mode（`CT_RUN_MODE`，v6.12.0+）；`ct-done/SKILL.md`
- `control-tower-guide/references/preview-api-credit-worker.md`、`control-tower-guide/references/bat-integration.md`（版本對照表 v6.12.0 列）
- CT `CHANGELOG.md` `[6.12.0]`；CT 安裝與使用指南 § 2.85
- CT `CHANGELOG.md` `[6.13.0]`（模型係數、預算表重算）；CT 安裝與使用指南 § 2.87
- 本站：[派工：auto-session 與 BAT](./dispatch#api-credit)、[Worker 向塔台提問](./worker-questions#api-credit)、[yolo 與斷點](./yolo#b)、[工單系統 › API 額度欄位](./work-orders#api-credit-fields)

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
