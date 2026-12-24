# API 額度 Worker（v6.12.0）

> **正式版**：CT 6.12.0 取代 6.11.0 成為穩定版，由 6.12.0-pre.2 預覽版定稿（Worker 端在 6.12.0-pre.1 預覽、塔台端在 6.12.0-pre.2 預覽；本章檔名沿用預覽時的名稱）。
> 需要 BAT `0.8.4-pre.6` 以上（CT 只看 `apiCreditWorker` 鍵在不在、不比版號，版號只給人看）；已在 BAT 實機用真的 API key 驗收（見〈已經驗過的〉）。
> 本章涵蓋 API 額度 Worker 的兩部分：塔台端（判斷、派工、改派、設定鍵、花費）與 Worker 端（`CT_RUN_MODE=print`）。
> 規則的唯一權威：塔台端是 CT `control-tower/references/auto-session.md` § API 額度 Worker（判斷表、派工、exit 14）、`work-order-system.md` § 回報處理流程 › API Worker 未收尾、
> § 收單補記 API 花費、`tower-config.md` § `api_credit_worker`、`work-order-template.md` § `credit` 與 API 額度欄位；Worker 端是 `ct-exec/SKILL.md` § Mode And Environment › Run mode。
> 本章只講為什麼與怎麼判斷，不複述條文。版本紀錄見 CT `CHANGELOG.md` [6.12.0]（預覽時是 [6.12.0-pre.1]、[6.12.0-pre.2]），安裝指南 § 2.85。

## 一句話

BAT 開關打開、附送的 API 額度還有剩、工單又小又不需要互動時，塔台把這張工單交給 BAT 用 API key、以 `claude -p` 跑的 Worker；
被拒或沒跑完就自動改用訂閱 Worker 重派一次。**BAT 沒有回報這項能力（舊 BAT）或開關關著時，一切照舊。**

## 為什麼 BAT 要用 `claude -p`

- **目的**：有些方案附送 API 額度，用不完就浪費。讓塔台在「BAT 開關打開、額度還有剩」時，把適合的小工單交給用 API key 執行的 Worker，訂閱的用量留給其他工作。
- **為什麼是 `-p`**：附送額度只涵蓋 `claude -p` 這類非互動執行，不涵蓋互動式的 Claude Code。`-p` 一次執行一個指令、結束時回報用量，也能設預算上限；
  BAT 在「API 額度」分頁執行 `claude -p "/ct-exec <工單>"`，key 由 BAT 加密保存、只放進那個分頁，並在那個分頁的環境變數加 `CT_RUN_MODE=print`。CT 不存、不讀任何 key。
- **`-p` 的三個特性**：沒有人在看；不能互動核准（工具權限提示沒有人能按）；回合結束行程就結束（不能「等一下再回來」）。
- **所以要兩邊配合**：Worker 端不能等、不能問人；塔台端只挑適合的工單、沒收尾時要接手。

## 兩層開關

| 開關 | 在哪裡 | 管什麼 | 預設 |
|------|------|------|------|
| 「自動判斷使用 API 額度」 | BAT 設定（全域一個、不分工作區） | 這台 BAT 允不允許用 API key 跑 Worker；關著時 BAT 一律拒絕 | 停用 |
| `api_credit_worker` | CT 設定（global 或 project 層） | 這個專案的塔台用不用、用之前要不要先問 | `auto` |

- `auto`：跟著 BAT 的開關，開了就照判斷表派。`ask`：每個塔台 session 只問一次「本 session 符合條件的工單是否用 API 額度？」，答「用」之後照 `auto`，答「不用」之後本 session 不再問。
  `off`：一律訂閱，連 BAT 的能力都不讀。
- **為什麼 CT 的鍵預設 `auto` 而不是 `off`**：如果兩邊都預設關，使用者在 BAT 打開開關之後還是什麼都不會發生，看起來像 BAT 的開關壞了。
  BAT 的開關才是唯一要打開的地方；「預設零變化」由 BAT 開關預設停用保證。CT 的鍵是給「某個專案不要用」（例：客戶專案不想用個人額度）和「想先問一聲」的人用。

## 塔台怎麼判斷

**核心不變式**：塔台只看 `bat_whoami` 有沒有 `apiCreditWorker` 鍵。沒有這個鍵 = 舊 BAT 或還不支援 → 一律派訂閱 Worker，派工命令和 6.11.0 逐字相同，不提示。
這和 CT 讀 BAT 其他能力（自動換新、讀檔上限）的做法一樣：只看鍵在不在、不比 BAT 版號、不升 `bat_contract`。

全部成立才派 API 額度 Worker，任一不成立就派訂閱 Worker、不提示：

1. `api_credit_worker` 不是 `off`（`ask` 時本 session 已答「用」），本 session 也沒有因為先前的失敗記成「停止派 API」。
2. **每張工單派之前**讀一次 `bat_whoami`（剩餘金額會變，不沿用舊值）：BAT 支援、開關開著、key 已存、格式版本是 1、有估計剩餘額度、有設本期預算。
   BAT 派工時不再檢查剩餘：讀完到派工之間預算被調低，那張照原上限跑完，下一張才依新的 `bat_whoami` 判斷（剩餘只由塔台判斷，BAT 的估計本來就擋不住軟上限超支）。
3. 工單適合：合併工單、docs，或 `sizing: S` 的 implementation／bugfix；不是 research、verification，不需要實機或 UI 實測，不互動、沒有 Workflow 授權，
   方法論不會開背景子代理，不是補救收尾（`ct-done`），也不是 Renew 重派。
4. 剩餘額度 ≥ 本單預算。
5. 期末（本期剩 ≤ 3 天）而且剩餘 ≥ 2 倍預算 → 第 3 條放寬到 `sizing: M` 的 implementation／bugfix（額度快過期，用掉比浪費好）。

**預算怎麼來**：近一個月 BAT 上的工單實測用量（Opus 等價 USD）取 P90——6.13.0 依規則重算（2026-11-24～2026-12-22，288 張）：合併 3.27、docs 3.92（樣本少，用中位數）、bugfix 11.27、implementation 15.21（6.12.0 的表是 280 張、bugfix 11.39、implementation 14.97）。
這些數字寫死在規則裡、附資料期間，每次 CT 發 MINOR 前用 `*insights sessions` 重算；不開設定鍵，因為它跟著實測資料走、不是使用者偏好。
模型一律跟 BAT 工作區的 claude 設定（塔台讀不到，以 Opus 計）。塔台個別指定模型時乘上模型係數（6.13.0 起依序看模型 id：含 `fable` 2 倍、含 `haiku` 0.025 倍、含 `sonnet` 0.5 倍、其他 1 倍；6.12.x 只分 Sonnet 減半與其他）。算出來低於 USD 1 時一律用 USD 1，所有模型同一個下限，所以指定 Haiku 時四類都是 USD 1。塔台也可以個別覆寫某張工單的預算，但不低於 USD 1（欄位值域仍是 0.01～100）。

**預算是軟上限**：claude 每一輪結束才檢查花費，實際花費可能比上限多一輪。驗收時把上限壓到 USD 0.05，一輪就花了 0.28（5.6 倍），所以覆寫不能太低。
每期總額真正的最後防線是 BAT 設定的本期預算與 Anthropic Console 工作區的月上限，不是這個值。

**為什麼排除這些工單**：

- research、互動型：`-p` 不能問人，問了就結束，那次的花費等於白花。
- Workflow、會開背景子代理的方法論：`-p` 會等背景工作做完再多跑一回合，時間與花費都難控制（BAT 實測：等待上限不可依賴）。
- 大型工單：一次跑不完就要改派，花費也難估；所以只放小型（期末才放寬到中型）。
- Renew：已經出過一次狀況，改用訂閱穩定收尾。

## 派工

和一般派工只差這幾處：`--agent` 改 `claude-cli`（只有 claude 能用 API 額度；`default` 可能解析成 codex 或 agy，BAT 會拒絕）、加 `--no-interactive`，
在 `--wait-started` 之前加 `--credit api --max-budget-usd <本單預算>`（塔台個別指定模型時再加 `--model`）。隔離工單照舊帶 `--isolation worktree`。
派之前工單寫 `credit: api`、`api_max_budget_usd`、`worker_question_timeout: 0`；派工摘要多一行「API 額度 Worker（估計剩 USD x，本單上限 USD y）」。

`worker_question_timeout: 0` 是雙保險：`print` 的 Worker 自己就不等，但萬一 Worker 裝的是不認得 `CT_RUN_MODE` 的舊 ct-exec，寫 `0` 也能讓它不原地等。

## 出錯時：一律改派訂閱一次

| 情況 | 塔台怎麼做 | 本 session 之後 |
|------|------|------|
| BAT 拒絕派工（exit `14`，BAT 不建分頁、不建 worktree） | 不提示錯誤，去掉 credit 參數、改回一般派工，改派訂閱一次；工單改 `credit: subscription` | 看 BAT 給的原因：開關剛被關掉、沒有 key、啟動環境有 `ANTHROPIC_AUTH_TOKEN`、遠端分頁 → 不再派 API（後兩種中的 key、環境問題各提示一行）；CT 自己送錯參數 → 提示一行、記決策日誌，照常。BAT 只看會傳進 Worker 分頁的 `ANTHROPIC_AUTH_TOKEN`（BAT 自身的啟動環境），只設在 BAT 工作區或全域設定的環境變數不會傳進塔台派的 API Worker，也就不會被拒絕 |
| BAT 的 helper 太舊、不認 `--credit` | 改派訂閱一次 | 記成「不支援」，不再試 |
| API Worker 用完附送額度、到了本單預算、用完輪數 | BAT 包裝程式代送 `需要協助`；塔台寫 Renew 段說明原因與已有的 commit，改 `credit: subscription`，改派訂閱 | 不再派 API；預算或輪數用完另記一筆學習紀錄（這一型的預算要不要調高） |
| API Worker 權限被拒 | 同上改派；另寫一筆待你執行：請檢查 BAT 工作區 claude 參數的權限模式 | 不再派 API |
| claude 啟動時的 key 來源不是 BAT 給的 API key（BAT 立刻結束 claude、沒跑工單） | 同上改派；另寫一筆待你執行：請檢查啟動 BAT 的環境裡有沒有其他 Anthropic 認證設定 | 不再派 API |
| API Worker 呼叫過 AskUserQuestion 或留了題目沒答 | 照現行提問備援，在 Renew 段答題後改派訂閱 | 照常 |
| 其他錯誤結束、其他沒收尾 | 先看分頁最後的輸出；回報區有部分結果就開接續單，空的就同一張單 Renew 改派訂閱 | 照常 |

- **怎麼分辨是誰送的 `需要協助`**：工單 `credit: api`、狀態還是 `PENDING`／`IN_PROGRESS` → BAT 的包裝程式代送（Worker 沒收尾）。
  Worker 自己送的 `需要協助`，工單一定已經是 `BLOCKED`／`FAILED`（或開工時就是終態），照現行處理。BAT 的包裝程式只在工單還沒到終態時代送，所以 Worker 先送了 `完成`，就不會再多一則。
- **找不到工單或多張同號**時：Worker 自己會送一則 `需要協助`；claude 中途出錯時 BAT 也可能代送一則。這時塔台不靠工單狀態分辨，照現行「工單找不到／同號」處理（先確認是哪一張），
  同一張工單收到兩則同內容的通知只處理一次。
- **要不要先問你**：yolo 而且 `api_credit_worker: auto` 時自動處理（訂閱本來就是預設路線，改派不會多花錢）；`ask` 或非 yolo 時照原本的 Renew 確認方式先問。
- **斷點 B 怎麼算**：改派的 Renew 照算 Renew 次數；額度、預算、輪數用完是資源問題，key 來源不對是環境設定問題，都不是工作失敗，不算「連續失敗」；權限被拒和其他沒收尾算。

## 花費從哪裡看

- **每張工單**：`credit: api` 的工單收單時，塔台讀一次 BAT 回報的花費；金額已確定（BAT 的包裝程式已經結束）才寫進工單 `api_cost_usd`。還沒確定就不寫、不重查。
- **本期剩多少**：塔台開工面板在 BAT 有回報時多一行「API 額度：可用（估計剩 USD x）」；BAT 的設定頁也看得到。
- 金額都是 BAT 的估計，不是帳單。

## Worker 端：`CT_RUN_MODE=print`

| 情況 | 一般 Worker | `CT_RUN_MODE=print` 的 Worker |
|------|------|------|
| 要問塔台（yolo） | 走 BAT 問答通道或原地等工單答覆，最多等 `worker_question_timeout` 分鐘 | **不等**：題目寫進 `### 待塔台決策` → `BLOCKED` → 通知 `需要協助`（不管工單寫多少，都當成 `0`） |
| 要問使用者（研究單互動、範圍外的要求、範圍守衛、方法論的提問與核准關卡） | 照 `CT_MODE` 問使用者或塔台 | **不問**：同上，寫題目 → `BLOCKED` → `需要協助`；不用 AskUserQuestion 之類的工具 |
| `CT_INTERACTIVE` | 照原值 | 一律當成 `0` |
| Workflow、背景子代理 | 工單有授權才用 | 不啟動，非用不可就寫題目 → `BLOCKED`；前景的唯讀子代理照常 |
| 開工時工單已是終態（例：`DONE`） | 先問使用者要不要重開 | 不重開、不改工單，送一則 `需要協助`，原因寫在最後一則訊息；找不到工單或找到多張同號工單也一樣 |
| 收尾通知、session id、commit | 照常 | 照常（不變） |
| `ct-done`（補救收尾） | 照常 | 不執行，直接通知 `需要協助`；補救收尾一律由一般 Worker 做 |

- **值怎麼判斷**：`print` 是正式的值；沒有設定或空字串 = 一般 Worker；其他非空值（例 `CT_RUN_MODE=example-value`）也當成 `print`，並在回報區記一行 WARN 寫明原值。
  寧可多當成 `print`：誤當成 `print` 只是不等待、多一次 `BLOCKED`；誤當成一般 Worker 卻可能在 `-p` 裡原地等、白白花錢。
- **和 `CT_MODE` 的分工**：`CT_MODE` 管通知怎麼送（帶不帶 `--submit`）、問題問誰；`CT_RUN_MODE` 管能不能等、能不能問人，兩者互不覆蓋。
  例：`CT_MODE=ask` 加 `print` 的研究單要問使用者 → 寫題目 → `BLOCKED` → `需要協助`（不帶 `--submit`）。
- **跨 session 的重讀提醒**：`-p` 的 Worker 可能收不到，以 Worker 自己在驗證前、產品 commit 前、寫回報前的三個檢查點為準。
- 同一版也修了 `*insights sessions` 漏算隔離派工（worktree）的 session：沒給 `--project` 時自動加上 BAT `.bat-worktrees` 的專案目錄。
- **隔離工單**：API 額度 Worker 也能跑 `isolation: worktree` 的工單（`--isolation worktree` 放在 credit 參數之前）；Worker 沒有 commit（`ahead 0`）時不需合併，直接移除 worktree。

## FAQ

- **為什麼這張單沒用 API 額度？** 依序對：BAT 有沒有回報這項能力（舊 BAT 沒有）→ BAT 設定的開關開了沒、key 存了沒、本期預算設了沒 →
  這個專案的 `api_credit_worker` 是不是 `off`（`ask` 時本 session 是否答了「不用」）→ 本 session 是否因為先前的失敗停止派 API →
  工單類型與大小（只有合併、docs、`sizing: S` 的 implementation／bugfix；research、Renew 一律訂閱）→ 剩餘額度夠不夠本單預算。都符合卻沒派，看派工摘要有沒有「BAT 沒有存 API key」那一行。
- **花費從哪裡看？** 工單 frontmatter 的 `api_cost_usd`（收單時 BAT 的金額已確定才寫）；本期剩多少看塔台開工面板的 API 額度列或 BAT 設定頁。
- **怎麼讓某個專案不用？** 在那個專案 `*config api_credit_worker off --save project`；只想這次不用就不加 `--save`（只改本 session）。所有專案都不用就關 BAT 的開關。
- **裝了新 CT、沒升 BAT 會怎樣？** 沒有影響：BAT 沒有回報這項能力，所有 Worker 照舊是訂閱 Worker。
- **API Worker 跑到一半沒了怎麼辦？** 不用處理：塔台收到 BAT 代送的 `需要協助`，會自動用訂閱 Worker 接著做（yolo＋`auto`）；塔台在 Renew 段寫明 API Worker 已經留下哪些 commit，讓新 Worker 從那裡接著做。

## 常見誤解

- 「`CT_RUN_MODE=print` 會讓 Worker 改用 yolo」：不會。通知帶不帶 `--submit`、問題問誰，仍由 `CT_MODE` 決定。
- 「API 額度用完會改扣訂閱」：BAT 不會自己改扣訂閱；改用訂閱重派是塔台的明示決定，而且是開一個新的訂閱 Worker。
- 「CT 也要打開一個開關」：不用，`api_credit_worker` 預設 `auto` 會跟著 BAT 的開關。
- 「`--max-budget-usd` 是硬上限」：不是，claude 每輪結束才檢查，可能多花一輪；所以塔台個別覆寫不低於 USD 1。
- 「在 BAT 工作區設了 `ANTHROPIC_AUTH_TOKEN` 就會被拒絕」：不會，BAT 只看它自己的啟動環境；工作區或全域設定的環境變數不會進塔台派的 API Worker。
- 「`print` 的 Worker 碰到問題就失敗」：不是失敗，是停下來等塔台：題目寫在工單裡、狀態 `BLOCKED`，塔台答覆後再派一次。

## 已經驗過的

塔台載入預覽版、在 BAT `0.8.4-pre.6` 實機上用真的 API key 派極小的 docs 工單驗收（每個會讓本 session 停派 API 的情境各用一個新塔台 session）：

- **API 派工**：命令照判斷表帶 `--agent claude-cli … --credit api --max-budget-usd 3.92`、不帶 `--model`；分頁標題帶 `· API`；Worker 讀到 `CT_RUN_MODE=print`，跑完通知 `完成`。
- **收單補記花費**：收單時 BAT 的金額已確定，塔台寫進 `api_cost_usd`。
- **BAT 拒絕與開關**：讀完 `bat_whoami` 才關開關 → exit `14`（`disabled`）、不建分頁，塔台不提示、改派訂閱一次；開關關著 → 直接訂閱；再打開後下一張恢復 API。
- **預算用完**：上限覆寫成 0.05 → BAT 代送 `需要協助`（`budget-reached`），塔台自動 Renew 改派訂閱、記學習紀錄、本 session 停派 API；實際花了 0.28（軟上限）。
- **剩餘不足**：剩餘低於本單預算 → 直接訂閱、不提示。
- **讀完 `bat_whoami` 後預算被調低**：塔台照原判斷派，BAT 不拒絕（設計如此），那張照原上限跑完。
- **`auth-token`**：塔台一行提示、寫一筆待你執行、停派 API、改派訂閱一次，之後直接訂閱（CT 端用模擬這個回應的替身 helper 驗；BAT 端以 BAT 的單元測試驗）。
- **隔離工單**：參數順序正確，Worker 讀寫主 checkout 那份工單，BAT 沒有誤送 `需要協助`；Worker 沒有 commit，免合併、直接移除 worktree。
- **舊 helper**：`Unknown option '--credit'` → 改派訂閱一次、本 session 記成不支援。
- BAT 帳本每一筆與回報的花費相同，Anthropic Console 的實際扣款已對照過。

預覽時列為已知未驗的四項，Worker 端（`CT_RUN_MODE` 傳得到 Bash、`-p` 下沒有 AskUserQuestion、背景工作的等待上限不可依賴、`print` 的 Worker 實跑）在 6.12.0-pre.2 時 BAT 端已實測；
塔台端的真 key 端對端、包裝程式代送的時間點、收單時金額已確定，都在上面驗過。

## 已知未驗

1. 包裝程式還沒結束時，收單回收不關 API Worker 分頁、等金額確定的延後路徑：驗收時收單前包裝程式都已結束，沒有觸發；以 BAT 的單元測試為準。
2. Anthropic 端的附送額度真的用完（`credit-exhausted`）：用真 key 做不出來，只有條文與紙上核對。
3. `auth-token` 以真 BAT 端對端：沒有從帶著 `ANTHROPIC_AUTH_TOKEN` 的環境重開 BAT 實跑。
4. 包裝程式代送的其他原因（key 來源不對、輪數用完、權限被拒、留了題目沒答、沒收尾、其他錯誤）：只有紙上核對或還沒實機觸發。
5. `api_credit_worker: ask` 與期末放寬到 `sizing: M`：只有紙上核對，驗收時用的是預設 `auto`、一般期間。
