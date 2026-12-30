---
title: 工單系統
description: 工單編號只有一個權威正則、一張工單只交一個交付物，派工前用 affects_files 做靜態 overlap check，回報後以工單檔為準同步進度；6.10.0 起，工單可以在 frontmatter 的 deliverables 列出給人看的產出文件。
---

# 工單系統

<p class="ct-lead">一句話：工單是塔台和 Worker 之間唯一的合約。它有固定的編號格式、一張只交一個交付物，元資料讓塔台在派工前就能算出風險，回報後再以工單檔為準把進度對齊。</p>

CT 的每一件事都從一張工單開始。Worker 不靠對話記住任務，只讀工單檔；塔台也不靠記憶判斷進度，只看工單檔的狀態欄位。所以工單系統的設計重點不在「怎麼寫得漂亮」，而在三件事：編號能不能被所有工具一致辨識、粒度能不能讓中斷後接得回來，以及元資料能不能讓塔台在派工前就先擋下衝突。

**6.10.0：工單的產出文件**：塔台在〈預期產出〉把要給人看的文件標成「（給人看）」，Worker 收尾時寫進工單 frontmatter 的 `deliverables`，塔台收單時核對，BAT `0.8.3-pre.2` 以上集中列出；沒有標記的工單零變化（見[工單的產出文件](#deliverables)）。

## 工單 ID：一個權威正則 {#id}

工單 ID 的格式只在一個地方定義，權威正則是：

```
^(?:[A-Z]{2,4}-)?T\d+$
```

也就是「可選的 2–4 位大寫英文前綴加連字號」，後面接 `T` 和純數字流水號。檔名再接 `-<簡短描述>.md`，描述用小寫英文、以 `-` 分隔，例如 `T0015-fix-auth-bug.md`。

| 合法 | 不合法 |
|---|---|
| `T0115`（單專案標準形式） | `cp-T0113`（前綴必須大寫） |
| `CP-T0113`（跨塔台交辦慣例前綴） | `PROJX-T0001`（前綴超過 4 字元） |
| `LC-T0001`（`project-prefix` 自動加上） | `T-0115`、`TASK0115`（主體不是 `T` + 數字） |
| `PROJ-T0001`（前綴 4 字元，上限） | `C-T0001`（前綴少於 2 字元） |

前綴有兩個來源：一是 `project-prefix` 設定，設了之後塔台派工一律自動加；二是跨塔台交辦的既有慣例（例如 `CP-`），由別的塔台或人工建立，不經 `project-prefix` 產生。所以**沒有設 `project-prefix` 的專案，一樣可能看到帶前綴的 ID**，任何「沒設前綴就只會有 `T####`」的假設都是錯的。

為什麼要收斂成一處？因為這條規則有實際代價。早期版本裡，「工單 ID 能不能帶前綴」散在好幾份文件，兩種立場彼此牴觸：有的說只能 `T` 加數字，有的說跨專案一定要帶前綴。每一處各自自洽，合起來就衝突，結果帶前綴的工單被下游驗證器擋下。逐處修改只會讓下次再發散，收斂成單一定義才是根治。

這個正則同時是防注入白名單：它不允許空白、引號、路徑分隔字元或任何 shell 元字元，因此可以直接用來驗證 BAT 派工參數 `--workorder`、回收參數 `--close-worker`，以及 `*sync`／`*archive` 掃描時辨識工單檔。其他文件要把工單 ID 組進更大的正則（例如比對 Worker 回報字串）時，一律用具名片段 `<WORKORDER_ID>`，不准就地展開成字面正則。展開等於複製一份定義，下次改規則時一定會漏改一處。

BUG、PLAN、EXP 單據有自己的編號規則，不適用這個正則（見 [BUG／PLAN／EXP 與研究型工單](./record-types)）。

## 粒度：一個交付物、可中斷、可恢復 {#granularity}

一張工單等於一個 BMad 工作流程，或一個明確的交付物。具體有三條：

- **單一職責**：不把多個工作流程塞進同一張工單。
- **完整可交付**：Worker 做完要有明確產出，塔台能驗收。
- **可中斷可恢復**：中途停下回報 `PARTIAL` 時，可以根據已完成的部分開接續工單。

粒度切得太大，中斷時沒有乾淨的接續點；切得太小，塔台光是派工與收單就吃掉大半注意力。「一個交付物」是兩者之間最容易判斷的界線：只要說得出「這張單交出什麼」，粒度通常就對了。

## 模板欄位與它們的設計依據 {#template}

工單模板的元資料除了編號、狀態、時間之外，還有幾個欄位不是裝飾，而是各自對應一個協調風險。v5.0.0 起這些欄位以 YAML frontmatter 為機器事實來源，正文的元資料表是給人看的鏡像；值怎麼加引號、寫完怎麼自檢見[字串寫法與寫入後自檢（v6.0.1+）](/deep/principles/files-as-truth#yaml-strings)。

| 欄位 | 用途 | 沒填時 |
|---|---|---|
| `intervention_type` | 標明 Worker 的互動策略：`fire-and-forget`（全程自動）、`context-dependent`（缺 context 時可問一次）、`decision-requiring`（到分叉點停下等決策） | 視為 `fire-and-forget` |
| `affects_files` | Worker 預期會寫入、修改或刪除的檔案清單，只列寫入目標，不列讀取的檔 | 視為 `*`（全專案），平行派工一律警告 |
| `memory_overrides` | 工單指示與 Worker 歷史慣例衝突時，明文宣告覆蓋哪一條、理由是什麼 | 不填；但有衝突卻沒寫，Worker 有照舊慣例做的風險 |
| 〈允許的連帶修改〉 | 6.16.0 起，選填，寫在 `affects_files` 下面（不是 frontmatter 欄位，BAT 不讀）。本單會牽動的範圍外檔類、可以改的條件與限度（見[允許的連帶修改](#allowed-edits)） | 不寫；範圍外的檔不改，要改就問 |
| `repo` | 落點檢查 C-0 的承重欄位，值是 repo 根目錄名稱 | 落點檢查改用啟發式判斷（見 [落點檢查](./landing-check)） |
| `deliverables` | 6.10.0 起。Worker 收尾時寫的給人看的產出文件；塔台在〈預期產出〉標「（給人看）」才寫（見[工單的產出文件](#deliverables)） | 不寫；〈預期產出〉沒有標記的工單本來就不寫 |
| `credit`、`api_max_budget_usd`、`api_model`、`api_cost_usd` | 6.12.0 起。塔台派 [API 額度 Worker](./api-credit-worker) 前寫 `credit: api` 與本單上限，收單時寫實際花費（見 [API 額度欄位](#api-credit-fields)） | 沒有 `credit` = `subscription`，與 6.11.0 以前的工單相同 |

`intervention_type` 的視角值得多說一句。傳統的 agent 分類看 agent 內部構造（有沒有記憶、有沒有目標），CT 看的是「這個 Worker 對塔台的介入成本」：`fire-and-forget` 幾乎不佔使用者的注意力，`decision-requiring` 中途會打斷好幾次。有了這個欄位，塔台可以讓前者多張並行、讓後者序列執行，也能在工單鏈裡看到 `decision-requiring` 時先預告使用者「等一下要做架構決策」。

派工前，塔台還會對工單做「規格層級自問」（`spec_level_check`）：目標是執行、設計還是研究？Worker 有沒有權自行決定技術方案、檔案位置、命名與介面？只讀工單和前置檔案夠不夠獨立完成？走錯方向的回頭成本有多大？有沒有和既有記憶衝突？背後的原則是**規格應停在架構邊界層**：產品意圖太淺，Worker 只能猜；寫到實作細節又太深，奪走了 Worker 的判斷空間。答案是「研究」就改開研究型工單，回頭成本是「整個子系統重設計」就先升級成 meta-PLAN。

## 允許的連帶修改（6.16.0 起） {#allowed-edits}

Worker 改完本單範圍內的檔，常發現範圍外有檔要跟著改：既有測試的斷言寫死了舊的輸出、別份文件引用了本單改名的項目。「範圍外的檔要不要一起改」是 Worker 最常問塔台的一類問題，每問一題就多一輪往返，yolo 下塔台還常要轉問你。塔台開單時就看得出來的，6.16.0 起可以事先寫進工單：

```markdown
- **affects_files**：
  - `src/utils/format-date.ts`
  - `src/utils/format-date.test.ts`
- **允許的連帶修改**（v6.16.0+）：
  - `src/**/*.test.ts`：只限因本單改了 `formatDate()` 的輸出格式而失敗的斷言，把期望值改成新格式；不改測試結構、不加刪測試
  - `docs/**/*.md`：提到 `formatDate()` 舊輸出格式的例子，改成新格式；不改其他內容
```

- **塔台何時寫**：答得出「本單的改動會讓哪些範圍外的檔失準」，而且改法只是**跟著本單的改動走**時才寫；答不出來就不寫，Worker 照舊提問。會改行為、介面、資料，或要選做法的修改不放這裡：那是範圍，寫進 `affects_files` 與任務指令。
- **要寫限度**：例如「只改期望值，不改測試結構」，讓 Worker 判斷得出條件符不符合。
- **Worker 怎麼用**：只在列出的檔類、列出的條件內改；改了就在回報區〈產出摘要〉另列「連帶修改」（`檔:行` 與原因），commit 時與 `affects_files` 一起只 commit 這些路徑。條件不符、或要改的檔不在清單裡，照舊提問。
- **overlap check 不變**：派工前只比 `affects_files`。連帶修改可能和平行工單撞到時，塔台把那幾個檔也列進 `affects_files`，或不平行派工（見[派工前 overlap check](#overlap)）。
- **還沒驗的**：這個寫法沒有在真實工單用過；Worker 依條件改範圍外的檔、在回報列出的做法只寫在規則裡。

## 派工前 overlap check {#overlap}

多張工單平行執行時，兩張改到同一個檔案就會互相覆蓋或產生 merge conflict。塔台在派工前，拿新工單的 `affects_files` 逐一比對所有 `IN_PROGRESS` 工單：

| 判定 | 條件 | 塔台動作 |
|---|---|---|
| 🚨 BLOCK | 有完全相同的檔案路徑 | 列出衝突清單；使用者要明確輸入「確認接受衝突」才繼續，否則取消派工 |
| ⚠️ WARN（wildcard） | 任一方是 `*`，或沒有宣告 | 顯示警告，`[Y/N]` 決定是否繼續 |
| ⚠️ WARN（same_dir） | 同目錄、不同檔案（只在目錄層標註時觸發） | 同上 |
| ✅ PASS | 沒有交集 | 正常派工 |

這個檢查刻意做成**靜態**：只比對工單宣告的字面內容，不在執行期間監看 Worker 實際動了哪些檔。理由是執行期的檔案監看要長駐程序和行程間通訊，成本高，而且「碰到同一個檔」不等於「邏輯衝突」，誤報比例也高。靜態比對用集合交集就能涵蓋大多數典型衝突，剩下的語意衝突本來就需要人判斷。Worker 實際動的檔案超出宣告範圍，不算這個機制的責任，這類落差會留給 `*evolve` 事後歸納。

單人單 session 工作時沒有 `IN_PROGRESS` 工單，這個檢查永遠 PASS，不會增加任何負擔。

## Story 與 Dev 之間的品質檢查點 {#quality-gate}

用 BMad 時，Story 產生後、Dev 實作前，塔台依情況決定要不要插入獨立審查：

- `bmad-create-story` 是保留的 shim；Story 拆分走 `bmad-spec` 的 Story Breakdown，審查在 `bmad-build` 的 Review Triage。不能因為用了 story 就省略審查：用 `bmad-build` 時看 spec 的 `## Review Triage Log`，沒跑就照下面的條件另派審查工單。
- 高風險 Story（安全、金流、資料遷移）或跨多個子專案、影響共用模組的 Story，派一張**獨立審查工單**，在不同 session 執行，避免確認偏誤。
- 沒用 BMad 的自訂流程，塔台主動提議審查步驟。
- 使用者明確跳過時，記進決策日誌。

審查回報裡有 CRITICAL 或 HIGH 發現時，塔台強制先派修正工單，修完才派開發（`bmad-build`）工單。這就是「審查 → 修正 → 交付」三步。

## 回報處理與進度同步 {#report}

使用者在塔台輸入 `T0001 完成`（或 BAT 通知自動送達）時，塔台不採信字串本身，而是讀工單檔的回報區：完成狀態、產出摘要、遭遇問題。接著依序做品質閘門檢查、更新進度表、靜默記一筆學習，然後依狀態決定下一步：

- `DONE` → 派下一張，或宣布階段完成
- `FAILED` → 啟動 Debug 策略
- `BLOCKED` → 記下卡點，評估有沒有可以並行的工單
- `PARTIAL` → 先判斷卡點是否還在；塔台一裁示剩下的部分怎麼處理（另開接手單，或判定不需再做），當下就補正為 `DONE`（v5.13.0 起），並保留原始回報

`PARTIAL` 是某個時間點的未完成狀態，不應該永久掛在待辦清單上。補正時不覆寫歷史結論，而是在原工單文末加一段〈塔台收尾補記〉，寫明剩下的部分由哪張工單完成，或依哪個決策不需再做；接手單完成後塔台再回頭確認。只有真的在等外部條件（廠商、客戶、環境）的才保留 `PARTIAL` 或改 `BLOCKED`。

進度同步用「雙重保障」：Worker 在工單指示裡被要求更新 `sprint-status.yaml`，塔台每次收單時再複查補漏。需要全面對齊時執行 `*sync`：塔台列出所有工單檔，交叉比對塔台記憶、工單檔與 `sprint-status.yaml` 三方，**以工單檔為唯一事實來源**修正差異。6.0.2 起 `*sync` 的第 6 步另對熱區做 frontmatter 自檢，列出解析失敗的檔，只回報、不修、不阻擋（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。

6.10.0 起，〈預期產出〉有「（給人看）」標記的工單，收單時另核對 `deliverables` 的路徑都存在、與〈預期產出〉相符，收單確認多一行「產出文件：…」（見[塔台收單核對](#deliverables-tower)）。

收單之後還有兩個附帶動作，都是 BAT 環境下才會做：`worker_auto_close: done` 時回收已完成的 Worker 分頁；要對同一張工單重派 Worker 之前，先回收舊分頁，避免同一張單同時開著兩個 Worker。這兩個動作的失敗都不影響收單結果。分頁回收的細節見 [派工：auto-session 與 BAT](./dispatch#recycle)。

::: tip 命令範例
本頁的正則、表格與命令都是摘要，完整參數以 reference 為準。
:::

## 工單的產出文件：`deliverables`（6.10.0 起） {#deliverables}

工單產出、要給人閱讀或對外交付的文件（報告、規格、試算表……），以前只寫在各工單的回報區，要找某份文件得一張張翻。6.10.0 起，這類文件由 Worker 在收尾時寫進工單 frontmatter 的選填鍵 `deliverables`；BAT `0.8.3-pre.2` 以上把各工單的產出文件集中列出（見[待辦分頁 › 產出文件](./bat-todo#deliverables)）。資料放在工單裡，跟著工單歸檔保存，不佔塔台狀態檔的大小預算。

**沒有寫這個鍵的工單零變化**：所有舊工單、〈預期產出〉沒有標記的新工單，Worker 照舊不寫，收單、歸檔照舊。`bat_contract`、`summary_version`、`inbox_features` 的值、狀態檔格式、設定鍵、命令都不變。規則的唯一權威是 `control-tower/references/work-order-template.md` § `deliverables`，本節只是摘要。

### 長什麼樣子 {#deliverables-shape}

範例值：

```yaml
deliverables:
  - path: "docs/wbs/WBS-盤點-2026-12-10.xlsx"
    summary: "整體進度與驗證結果"
    categories:
      - "WBS 盤點"
    series: "wbs-inventory"
    version: "12-10"
  - path: "_ct-workorders/research/<工單 ID>-example-report.md"
    summary: "研究報告：方案比較與建議"
```

| 鍵 | 必填 | 重點 |
|---|---|---|
| `path` | 是 | repo 根目錄起算的相對路徑、`/` 分隔，≤ 500 字；不以 `/` 開頭，不含磁碟代號與反斜線；以 `/` 切開的路徑段不得是 `..`、第一段不得以 `~` 開頭（`a..b.md` 這類檔名可以）；不得在 `_ct-workorders/` 之下，但 `_ct-workorders/research/` 之下的研究報告可以 |
| `summary` | 否 | 一句話，≤ 300 字 |
| `categories` | 否 | 分類字串清單，每項 ≤ 60 字 |
| `series` | 否 | 跨工單、檔名每次會變的系列文件才寫（例：每次盤點產出新檔名的試算表），小寫英數字與 `-`；同一路徑原地覆寫的文件不寫；**同一路徑在不同工單要一致**（都寫同一個，或都不寫） |
| `version` | 否 | 顯示用的版次，≤ 40 字 |

每張工單最多 20 筆；沒有項目時不寫這個鍵（不寫 `[]`）。CT 一律寫 mapping，讀者另外接受純字串簡寫（等同只有 `path`）。工單項目沒有 `ref`、`created_at`：來源就是這張工單，時間用工單的 `completed_at`。不收單數的 `category`。

### 塔台在〈預期產出〉標「（給人看）」 {#deliverables-mark}

塔台開單時，在〈預期產出〉把要給人看的文件那一行末尾加「（給人看）」，需要時在同一個括號裡寫 `series`、分類、版次：

```markdown
### 預期產出
- docs/wbs/WBS-盤點-<日期>.xlsx（給人看；series: wbs-inventory；分類：WBS 盤點）
- _ct-workorders/research/<工單 ID>-example-report.md（給人看）
- src/report/export.py
```

第三行是程式檔，沒有標記，Worker 不會列進 `deliverables`。`series` 由塔台決定，同一系列每次用同一個鍵；同一路徑的文件在前後工單也照同一個寫法（都給同一個 `series`，或都不給）。不一致時 BAT 會把同一份文件分成兩張卡。

### Worker 什麼時候寫 {#deliverables-worker}

`/ct-exec` 收尾時，寫完回報區之後、和 `session_ids` 同一步寫：

1. 只列〈預期產出〉有標記、而且收尾時檔案存在的文件；標了卻沒產出的不列，回報區說明。
2. `series`、分類、版次照抄；〈預期產出〉沒給的不要自己加。
3. 每筆寫一句 `summary`。
4. 程式碼與工單、狀態檔這類追蹤檔不寫；`PARTIAL`、`BLOCKED`、`FAILED` 也列已產出的文件；沒有標記就不寫這個鍵。
5. 寫完跑 `check-frontmatter.py`，通過才 commit。

用 `/ct-done` 補救收尾時，回報區有給人看的文件、frontmatter 卻漏寫的會補上。Codex、Antigravity CLI 的 Worker 用同一份規則。

### 塔台收單核對 {#deliverables-tower}

收單時多核對一項：`deliverables` 的路徑都在嗎？跟〈預期產出〉標的一致嗎（沒漏、沒多、`series` 和分類有照抄）？收單確認多一行「產出文件：…」。不符就在收單確認指出，照平常的收單規則處理：要 Worker 補寫就 Renew，或塔台當場補正並記一行。

歸檔時 `git mv` 不改內容，`deliverables` 原樣保留。

### 和 `affects_files` 有什麼不同 {#deliverables-vs}

| | `affects_files` | `deliverables` |
|---|---|---|
| 誰寫、何時寫 | 塔台，派工前 | Worker，收尾時 |
| 列什麼 | Worker 會寫入的所有檔（可用萬用字元） | 給人看的文件，一律具體路徑 |
| 給誰用 | 平行派工前的[重疊檢查](#overlap) | 你，以及 BAT 的產出文件視圖 |

回報區〈產出摘要〉仍是實際動過的所有檔，照舊寫。方法論的 `delivery` 層（開 PR、release、deploy）與這個欄位無關，只是名字相近。

### BAT 怎麼顯示 {#deliverables-bat}

要在 BAT 看到產出文件，需要 BAT `0.8.3-pre.2` 以上（預覽版）。BAT 有兩個畫面：待辦分頁的「📦 產出文件」精簡區，與指揮塔的「📦 產出」頁籤（見[待辦分頁 › 產出文件](./bat-todo#deliverables)）。

- BAT 看到工單有 `deliverables` 就讀，不看 `inbox_features`。
- 有 `series` 的文件串成同一份的多個版本，只顯示最新的；沒有 `series` 的依路徑串。有 `categories` 就依分類分組。
- 工單歸檔後仍讀得到，勾「含歸檔」就查得到舊的產出文件。
- 讀到不合規則的值時 BAT 比較寬鬆：`summary`、`version`、分類超長會截斷（末字 `…`）；`path` 超長整筆略過、計入略過數；`series` 格式不符只丟掉 `series`，項目照舊；`series` 比對不分大小寫。CT 這邊照樣只寫合規的值，自檢會擋。
- 舊 BAT 不認得這個鍵、直接忽略，工單卡片與其他功能照舊，不必和 CT 同時升級；新 BAT 讀舊工單不顯示產出文件、也不會出錯。

### 自檢新代碼 {#deliverables-check}

`check-frontmatter.py` 看到任何檔的 frontmatter 有 `deliverables` 就檢查，有沒有 PyYAML 都一樣；訊息只寫行號與規則，不印值。`*sync` 的 frontmatter 自檢也會列出（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。

| 代碼 | 等級 | 什麼時候出現 |
|---|---|---|
| `deliverables` | 錯誤（exit 1） | 不是 YAML block list、超過 20 筆、單筆形狀不對、缺 `path`、`path` 違反規則、欄位超長、`series` 格式不符、型別不對、不認得的鍵（含單數的 `category`） |
| `deliverables-empty-list` | 提示（不影響 exit code） | 寫成 `deliverables: []` 或空值；規則是沒有項目時不寫這個鍵 |

給讀取端對照的範例工單在版本目錄的 `skills/control-tower/scripts/tests/fixtures/frontmatter/good/`（`workorder-deliverables.md` 是 mapping 兩筆；`workorder-deliverables-shorthand.md` 是同兩份文件的簡寫：研究報告寫成純字串，試算表只寫 `path` 與同一個 `series`）；zip 不含 `scripts/tests/`。

### 第二期才做的 {#deliverables-later}

| 項目 | 為什麼延後 |
|---|---|
| 塔台狀態檔的產出文件清單（塔台自己產出、沒有工單承接的文件）與 `inbox_features` 的值 `deliverables` | 要先定好上限、誰寫、什麼時候清；狀態檔是熱檔，不能放一份只增不減的清單。`deliverables` 這個值先保留給它 |
| 待執行、提醒項目上的文件連結欄位 | 摘要文字裡的路徑 BAT 已經能點；要「連到某系列的最新版」得先有 `series` 用起來 |
| 設定檔的分類清單 | 會是 CT 第一個清單型設定鍵；現在由塔台在〈預期產出〉給分類用字就夠 |

### 從 6.9.0 升級會有什麼不同 {#deliverables-upgrade}

- 只換 skill 檔，不需要遷移、不需要改設定；`control-tower`、`ct-exec`、`ct-done` 三個要一起換（收尾寫 `deliverables` 的規則在 Worker 端，自檢用的 `check-frontmatter.py` 在 `control-tower`）。
- 沒有在〈預期產出〉標「（給人看）」的專案零變化。
- 新規則從換版後新開的 session 起生效（見[安裝 › 從 6.9.0 升級到 6.10.0](/install#upgrade-6100)）。

### 常見誤解 {#deliverables-faq}

- **「每張工單都要寫 `deliverables`」**：不用。〈預期產出〉沒有標「（給人看）」的工單完全不寫，大部分工單都是這樣。
- **「`deliverables` 就是 `affects_files` 的另一個名字」**：不是。`affects_files` 是塔台派工前寫的寫入範圍，`deliverables` 是 Worker 收尾寫的給人看的文件。
- **「Worker 可以替文件補上 `series` 或分類，比較好分組」**：不行。〈預期產出〉沒給的不要自己加；`series` 由塔台決定，同一路徑前後要一致。
- **「BAT 會截斷，所以 CT 寫長一點沒關係」**：不對。長度上限對 CT 是硬性規則，自檢會擋；截斷只是 BAT 讀到不合規的值時的寬鬆處理。

### 已經驗過的 {#deliverables-verified}

與 CT `CHANGELOG.md` `[6.10.0]` 的〈實機驗證〉同義：以預覽版 6.10.0-pre.1 在暫存測試專案自動跑（非互動模式：`claude -p`、`codex exec`、`agy -p`；共 8 次），再用 BAT 原始碼的測試讀這些實際寫出的工單。

- **Claude Code、Antigravity CLI Worker**：〈預期產出〉標了兩份給人看的文件（一份 `docs/` 下的手冊、一份 `_ct-workorders/research/` 下的研究報告）、另有一份不標的程式檔：兩筆都寫成 mapping，`series`、分類、版次照抄，每筆有 `summary`，程式檔沒列；與 `session_ids` 在同一個收尾 commit；自檢通過。
- **邊界情況（Claude Code Worker）**：標了兩份但一份沒產出 → 只列存在的那份，回報說明另一份沒產出；沒有標記 → 不寫這個鍵；`PARTIAL` 收尾 → 列已產出的文件。
- **`ct-done` 補救**：回報區已寫、frontmatter 沒收尾的工單，補上 `deliverables`（照抄分類與版次）、`session_ids`、完成時間；自檢通過；只 commit 工單。
- **Claude Code 塔台收單核對**：收單確認列出產出文件（含分類、系列、版次）；故意寫錯路徑的工單被指出，塔台當場補正並記一行。
- **Codex Worker**：同提示詞跑 2 次，1 次完全正確（沙箱擋下 `.git` 時把工單改成 `BLOCKED` 並寫明原因）；另 1 次有偏差，見[已知未驗](#deliverables-unverified) 1。
- **自檢**：錯誤樣本全部擋下、正確樣本全部通過，有沒有 PyYAML 各一次。
- **BAT 讀取端**（以 BAT 原始碼的測試，非安裝版）：讀 Worker 實際寫出的工單與範例工單——系列文件收成一張、同一路徑收成一張、研究報告有顯示、勾「含歸檔」仍查得到、開檔後變已閱、檔案更新後重新提示、舊版抽屜打得開；讀到超長與格式不符的欄位時，行為即上方〈BAT 怎麼顯示〉所寫。**舊版 BAT 讀本版工單**：解析不報錯、工單卡片無異狀、不顯示產出文件；**新版 BAT 讀舊工單**：不顯示產出文件、沒有錯誤。

正式版另依這次驗收修正五處：BAT 讀到超長或格式不符欄位的行為改成實際行為（截斷，不是丟掉）；`series` 同一路徑要一致（範例工單同步）；`..`／`~` 只擋路徑段（放寬，`a..b.md` 這類檔名現在可以）；`ct-exec` 英文摘要補「沒給的 `series`／分類／版次不自己加、每筆寫一句 `summary`」；`ct-exec` Commit rules 補「commit 沒成功前不寫成已提交」。用 pre.1 寫好的工單不必改。

### 已知未驗 {#deliverables-unverified}

與 CT `CHANGELOG.md` `[6.10.0]` 的 Known unverified 同義：

1. Codex Worker 寫入：同提示詞 2 次中 1 次偏差——替沒有指定 `series` 的文件自己加了 `series`、兩筆都沒寫 `summary`（自檢抓不到，因為格式合法）；commit 被沙箱擋下後，工單仍寫 `DONE` 與「已提交」，回覆卻說部分完成。本版已在 `ct-exec` 英文摘要補「沒給的不要自己加、每筆寫一句 `summary`」、在 Commit rules 補「commit 沒成功前不寫成已提交」；補過之後 Codex 沒有再實機跑。
2. BAT 安裝版的實機畫面：檔案監看觸發重新檢查、以系統程式開啟（含確認對話框）、檔案預覽上方的舊版提示、分頁與折疊狀態跨重開保存、遠端視窗不顯示外部開啟等，目前只在 BAT 原始碼的測試裡驗過，還沒在安裝版 BAT `0.8.3-pre.2` 上實機確認。**6.10.1 已驗證**：BAT 以安裝版 `0.8.3-pre.2` 自動驗收產出文件的兩個畫面，全部通過（CT `[6.10.1]`〈實機驗證〉）。
3. 塔台收單核對：只有 Claude Code 塔台實機跑過，Codex、Antigravity CLI 塔台還沒有。

6.10.0-pre.1 的三項：1（BAT 讀取端）以原始碼測試已驗證，安裝版的實機畫面是上方 2；2（Worker 實寫）Claude Code、Antigravity CLI 已驗證，Codex 是上方 1；3（塔台收單核對）Claude Code 已驗證，其餘是上方 3。6.9.0 的 8 項本版沒有改（見[塔台收尾清單 › 塔台檔的 commit › 已知未驗](./tower-wrapup#auto-commit-unverified)與[待辦分頁 › 題號前綴 › 已知未驗](./bat-todo#prefix-unverified)）。

6.10.1 起：上方 1、3 沒有改，仍照 `[6.10.0]`；2 已驗證。6.9.0 的 4～6 也已驗證（見[塔台收尾清單 › 已經驗過的](./tower-wrapup#auto-commit-verified)）。

## API 額度欄位：`credit` 等（6.12.0 起） {#api-credit-fields}

塔台派 [API 額度 Worker](./api-credit-worker) 之前，在工單 frontmatter 寫這幾個鍵（都是選填；沒有 `credit` 的工單與 6.11.0 以前相同）：

```yaml
credit: api                  # 塔台寫：api / subscription；沒有這個鍵 = subscription
api_max_budget_usd: 3.92     # 塔台寫：本單 API 額度上限（USD，數字，0.01～100）
api_model: example-model-id  # 選填，塔台個別指定模型時才寫（範例值）
api_cost_usd: 2.1            # 選填，塔台收單時寫：BAT 回報的實際花費（USD，數字 ≥ 0）
worker_question_timeout: 0   # API 額度工單一律 0
```

| 鍵 | 型別與值域 | 誰寫、何時 |
|---|---|---|
| `credit` | `api` 或 `subscription` | 塔台：派 API 額度 Worker 之前寫 `api`；BAT 拒絕（exit `14`）、helper 不認 `--credit`，或 Renew 改派訂閱時改成 `subscription`。`subscription` 時派工不帶任何 `--credit*` 參數 |
| `api_max_budget_usd` | 數字，`0.01`～`100`（不加引號） | 塔台：與 `credit: api` 同時寫，值照[預算表](./api-credit-worker#budget)；個別覆寫不低於 USD 1。派工時以 `--max-budget-usd` 傳給 BAT，這是軟上限，實際花費可能多一輪 |
| `api_model` | 模型 id 字串（≤ 128 字） | 塔台：只在個別指定模型時寫；有這個鍵才帶 `--model`，沒有就跟 BAT 工作區的 claude 設定，不預設任何模型 |
| `api_cost_usd` | 數字，≥ 0（不加引號） | 塔台：收單時，BAT 回報的金額已確定（`final: true`）才寫；金額是 BAT 的估計，不是帳單 |

- **API 額度工單一律 `worker_question_timeout: 0`**（不論 `CT_MODE`）：`claude -p` 沒有人在看、回合結束就結束，Worker 不能原地等塔台答覆；寫 `0` 讓不認得 `CT_RUN_MODE` 的舊 `ct-exec` 也不等。改派訂閱時改回一般派工的值。
- Worker 不改這四個鍵；BAT 也不讀（BAT 的包裝程式只讀 `status`）。
- `check-frontmatter.py` 檢查型別與值域，問題代碼 `api-credit`（錯誤，exit 1）：`credit` 不是 `api`／`subscription`、數字加了引號或超出範圍、`api_model` 不符合模型 id 規則。訊息只寫鍵名與規則，不印值；沒有這些鍵的工單不檢查。

## 延伸閱讀 {#further-reading}

- `control-tower/references/work-order-system.md` § 工單編號規則（含「工單 ID 格式（權威定義）」）、§ 工單粒度原則、§ Story → Dev 之間的品質檢查點、§ 派發前 overlap check（v4.4.0+）、§ 回報處理流程、§ PARTIAL 當下收尾（含 resolved `PARTIAL` 補正）、§ sprint-status.yaml 同步
- `control-tower/references/work-order-template.md` § 填寫 `intervention_type` 指引、§ 填寫 `affects_files` 指引、§ 填寫 `memory_overrides` 指引、§ Sprint 2 transition — YAML frontmatter SoT (v5.0.0+)
- `control-tower/references/doctrine.md` § `intervention_type` / `affects_files` / `spec_level_check` 的設計依據
- `control-tower/references/work-order-template.md` § `deliverables`（6.10.0 起，產出文件的唯一權威）；`control-tower/references/work-order-system.md` § 回報處理流程（第 1.5 步）；`control-tower/references/archive-system.md` § git mv 策略；`ct-exec/SKILL.md` § Phase 4（第 4 步）、§ Frontmatter Rules；`ct-done/SKILL.md`
- `control-tower-guide/references/preview-workorder-deliverables.md`、`control-tower-guide/references/bat-integration.md` § 工單的產出文件（v6.10.0）；CT `CHANGELOG.md` `[6.10.0]`、`[6.10.1]`（BAT 安裝版的畫面已驗證）；CT 安裝與使用指南 § 2.82、§ 2.83
- `control-tower/references/work-order-template.md` § `credit` 與 API 額度欄位（6.12.0 起，這四個鍵的唯一權威）；`control-tower/references/work-order-system.md` § 收單補記 API 花費；`control-tower/references/memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢（`api-credit`）
- 本站：[一張工單的一生](/lifecycle)、[檔案即真相來源](/deep/principles/files-as-truth)、[待辦分頁 › 產出文件](./bat-todo#deliverables)

::: warning 摘要不具權威
Portal 是摘要，不具權威，與 reference 有出入時以 reference 為準。
:::
