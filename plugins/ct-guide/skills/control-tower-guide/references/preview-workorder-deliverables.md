# 工單的產出文件 `deliverables`（v6.10.0）

> **正式版**：CT 6.10.0 取代 6.9.0 成為穩定版；由 6.10.0-pre.1 預覽版定稿，Worker 實寫、`ct-done` 補寫、塔台收單核對與 BAT 讀取端已聯合驗收（下方〈已經驗過的〉），並依結果修正五處。
> 欄位規則的唯一權威是 CT `control-tower/references/work-order-template.md` § `deliverables`；本章只講為什麼與怎麼用，不複述條文。
> 版本紀錄見 CT `CHANGELOG.md` [6.10.0]（預覽時是 [6.10.0-pre.1]），安裝指南 § 2.82。本章檔名沿用預覽時的名稱。

## 一句話

工單 frontmatter 多一個**選填**鍵 `deliverables`：這張工單產出、要給人閱讀或對外交付的文件（報告、規格、試算表……）。
塔台開單時在〈預期產出〉標出哪些是「給人看」的，Worker 收尾時把真的產出了的那幾份寫進去，塔台收單時核對。BAT 讀它，把各工單的產出文件集中列出。

## 為什麼要

- **文件散在各工單的回報區**：要找上個月那份盤點試算表、那份研究報告，只能一張張翻工單，或在 `docs/` 裡猜檔名。
- **BAT 的「產出文件」視圖**：把需要你審閱或對外交付的文件集中列出（例如待辦分頁的精簡區、指揮塔頁籤），點了就開。它需要一份機器讀得到的清單。
- **為什麼放在工單、不放在塔台狀態檔**：工單會歸檔保存，產出文件跟著它走，翻舊帳也查得到；塔台狀態檔是熱檔，有 400 KB 的大小預算（`bat-integration.md`
  〈BAT 塔台面板讀取契約〉），一份只增不減的文件清單放進去遲早會擠爆，而且沒有人負責清。
- **為什麼要塔台先標**：只有塔台知道這張單哪些產出是要給人看的（程式碼、測試、設定檔都不是）。讓 Worker 自己判斷，容易把程式碼也列進去，或每次挑的都不一樣。

## 長什麼樣子

```yaml
deliverables:
  - path: "docs/wbs/WBS-盤點-2026-12-10.xlsx"   # 範例值
    summary: "整體進度與驗證結果"
    categories:
      - "WBS 盤點"
    series: "wbs-inventory"
    version: "12-10"
  - path: "_ct-workorders/research/T0123-example-report.md"
    summary: "研究報告：方案比較與建議"
```

| 鍵 | 用途 | 一定要有嗎 |
|---|---|---|
| `path` | 文件在 repo 裡的相對路徑 | 必填 |
| `summary` | 一句話說明 | 選填 |
| `categories` | 分類（BAT 用來分組） | 選填 |
| `series` | 系列鍵：每次檔名都不同、但其實是同一份文件的新版本時，用它串起來 | 選填 |
| `version` | 顯示用的版次 | 選填 |

細的規則（長度上限、路徑不能怎麼寫、`series` 的格式、每張最多 20 筆）都在 CT 條文；寫錯了 `check-frontmatter.py` 會報 `deliverables`。
路徑擋的是**路徑段**：某一段是 `..`、或第一段以 `~` 開頭才擋，`notes-v1..v2.md` 這類檔名可以（pre.1 曾經連檔名一起擋）。

**路徑的一個例外**：產出文件不能在 `_ct-workorders/` 底下（那裡是工單、狀態檔、索引這些追蹤檔），**但 `_ct-workorders/research/` 可以**。
研究型工單的報告就放在那裡，它正是 CT 專案裡最常要你審閱的文件；如果整個 `_ct-workorders/` 都排除，最常見的產出文件反而列不進去。

## 和 `affects_files` 有什麼不同

兩個都是檔案清單，很容易混：

| | `affects_files` | `deliverables` |
|---|---|---|
| 誰寫、何時 | 塔台，派工前 | Worker，收尾 |
| 列什麼 | Worker **會寫入的所有檔**（可用萬用字元） | 只列**給人看**的文件，一律具體路徑 |
| 給誰用 | 塔台：平行派工前的重疊檢查 | BAT 的產出文件視圖、日後查「這張單產出了什麼文件」 |
| 不寫會怎樣 | 視同 `*`，平行派工一律警告 | 沒有產出文件資料，其他一切照舊 |

回報區的〈產出摘要〉照舊寫「實際動過的所有檔」，那是給塔台收單看的自由文字；`deliverables` 是另一份、範圍更窄的機器清單。
方法論的 `delivery` 層（開 PR、release、deploy）跟它無關，只是名字相近；方法論產出的文件要給人看時，一樣在〈預期產出〉標出來。

## 塔台怎麼在〈預期產出〉標

在那一行末尾加「**（給人看）**」，需要時在同一個括號裡寫 `series`、分類、版次：

```markdown
### 預期產出
- `scripts/wbs/` 的盤點腳本修正
- docs/wbs/WBS-盤點-<日期>.xlsx（給人看；series: wbs-inventory；分類：WBS 盤點；版次：<月-日>）
- _ct-workorders/research/T0123-example-report.md（給人看；分類：研究報告）
```

- 第一行是程式碼，沒有標記，Worker 不會列進 `deliverables`。
- **`series` 由塔台決定**：它是跨工單的鍵，只有塔台看得到前後工單。同一系列每次用同一個鍵；開單前先看前一張同系列工單寫了什麼。
  同一個路徑每次原地覆寫的文件（例如固定叫 `docs/status.md`）不需要 `series`，BAT 依路徑就能串起來。
- **同一個路徑在前後工單要一致**：上一張給了 `series`，這一張同一個檔也給同一個；上一張沒給，這一張也不給。BAT 以有沒有 `series` 分組，
  一張有、一張沒有，同一份文件就會變成兩張卡。
- 分類用字也由塔台給，前後一致（「WBS 盤點」不要下次寫成「WBS盤點」）。

## Worker 什麼時候寫

在 `/ct-exec` 收尾、**寫完回報區之後**，和 `session_ids` 同一步寫：

1. 只看〈預期產出〉有「（給人看）」的那幾行。一行都沒有 → 不寫這個鍵，跟以前完全一樣。
2. 收尾時檔案真的存在才寫；標了卻沒產出的不寫，在回報區說明為什麼。
3. `series`、分類、版次照抄，〈預期產出〉沒給的**不要自己加**；`summary` 每筆自己寫一句。
4. `PARTIAL`（以及 `BLOCKED`、`FAILED`）也寫已經產出的文件：做到一半的報告也可能要你先看。
5. 寫完跑 `check-frontmatter.py`，通過才 commit。

`/ct-done` 補救收尾時，若回報區有給人看的文件、frontmatter 卻漏寫，會補上。
Codex、Antigravity CLI 的 Worker 用同一份規則；Codex 沙箱擋 `.git` 時 commit 照現行規則處理（commit 沒成功前，回報不寫成「已提交」），不影響 frontmatter 怎麼寫。

## 塔台收單核對

收單時多看一眼：`deliverables` 的路徑都在嗎？跟〈預期產出〉標的一致嗎（沒漏、沒多、`series` 和分類有照抄）？
收單確認多一行「產出文件：…」。不符就在收單確認指出，照平常的收單規則處理（要 Worker 補就 Renew，或塔台當場補正並記一筆）。

## BAT 怎麼顯示

> 要在 BAT 看到產出文件，需要 BAT `0.8.3-pre.2` 以上（預覽版）。以下讀法已用 BAT 原始碼的測試驗過，畫面以 BAT 實作為準。

- BAT 看到工單有 `deliverables` 就讀，**不看** `inbox_features`（跟 `waiting_user` 一樣）；沒有這個鍵的工單就是沒有產出文件。
- 文件的時間用工單的 `completed_at`，來源就是那張工單。
- 有 `series` 的文件依 `series` 串成同一份的多個版本，只顯示最新的；沒有 `series` 的依路徑串。
- 有 `categories` 就依分類分組。
- 工單歸檔後（`git mv` 不改內容）仍讀得到，勾「含歸檔」就查得到舊的產出文件。
- 讀到不合規則的值時 BAT 比較寬鬆：`summary`、`version`、分類超長會截斷（末字 `…`）；`path` 超長整筆略過，並計入略過數；`series` 格式不符只丟掉 `series`，項目照舊（改依路徑串）；
  `series` 不分大小寫。CT 這邊照樣只寫合規的值，自檢會擋。
- 舊 BAT 不認得這個鍵、直接忽略；舊 CT 寫的工單沒有這個鍵，新 BAT 也不會出錯。

契約版本不變：`bat_contract` 仍是 2、`summary_version` 仍是 1。

## 第二期才做的（本版沒有）

| 項目 | 為什麼延後 |
|---|---|
| 塔台狀態檔的產出文件清單（塔台自己產出、沒有工單承接的文件）與 `inbox_features` 的值 `deliverables` | 要先定好上限、誰寫、什麼時候清；狀態檔是熱檔，不能放一份只增不減的清單。`deliverables` 這個旗標名先保留給它 |
| 待執行、提醒項目上的文件連結欄位 | 摘要文字裡的路徑 BAT 已經能點；要「連到某系列的最新版」得先有第一期的 `series` 用起來 |
| 設定檔的分類清單 | 會是 CT 第一個清單型設定鍵；第一期由塔台在〈預期產出〉給分類用字就夠 |

第一期用過一段時間、確實有塔台自產文件的需求，再開研究。

## 常見誤解

- **「每張工單都要寫 `deliverables`」**：不用。〈預期產出〉沒有標「（給人看）」的工單完全不寫，大部分工單都是這樣。
- **「把改過的檔都列進去」**：那是〈產出摘要〉和 `affects_files` 的事。`deliverables` 只列給人看的文件。
- **「Worker 可以自己決定 `series`」**：不行，照抄塔台寫的，沒給就不加；Worker 看不到前後工單，自己取容易同一系列出現兩個鍵，或同一份文件被拆成兩張卡。
- **「寫成 `deliverables: []` 表示沒有」**：沒有就不寫這個鍵。寫 `[]` 自檢會提示 `deliverables-empty-list`（不算錯，讀者也當成沒有）。
- **「研究報告在 `_ct-workorders/` 底下，不能列」**：`_ct-workorders/research/` 底下可以。
- **「超過長度上限，BAT 會整欄丟掉」**：不是，BAT 會截斷（`path` 例外，整筆略過）。上限對 CT 仍是硬性規則，自檢會擋。

## 已經驗過的

與 CT `CHANGELOG.md` [6.10.0] § 實機驗證同義（預覽版在暫存測試專案以非互動模式跑 8 次，再用 BAT 原始碼的測試讀實際寫出的工單）：

- **Claude Code、Antigravity CLI Worker**：標了兩份給人看的文件（`docs/` 下的手冊、`_ct-workorders/research/` 下的研究報告）、另有一份不標的程式檔 → 兩筆 mapping，
  `series`、分類、版次照抄，每筆有 `summary`，程式檔沒列；和 `session_ids` 在同一個收尾 commit；自檢通過。
- **邊界情況（Claude Code）**：標了兩份只產出一份 → 只列存在的、回報說明；沒有標記 → 不寫這個鍵；`PARTIAL` → 列已產出的。
- **`/ct-done` 補救**：補上 `deliverables`、`session_ids`、完成時間，自檢通過，只 commit 工單。
- **Claude Code 塔台收單**：確認行列出產出文件；故意寫錯路徑的那張被指出，當場補正並記一行。
- **Codex Worker**：2 次中 1 次完全正確（沙箱擋 `.git` 時改成 `BLOCKED` 並寫明原因），另 1 次有偏差（下方〈已知未驗〉1）。
- **BAT 讀取端（原始碼測試）**：系列文件、同一路徑各收成一張，研究報告有顯示，含歸檔查得到，開檔變已閱、更新後重新提示，舊版抽屜打得開；
  舊 BAT 讀新工單無異狀，新 BAT 讀舊工單不顯示、沒有錯誤。

## 已知未驗

與 CT `CHANGELOG.md` [6.10.0] § Known unverified 同義：

1. **Codex Worker**：2 次中 1 次替沒有指定的文件自己加了 `series`、兩筆都沒寫 `summary`（格式合法，自檢抓不到）；commit 被沙箱擋下後工單仍寫 `DONE`＋已提交。
   本版已在 `ct-exec` 英文摘要與 Commit rules 補上對應的句子，補過之後 Codex 沒有再實機跑。
2. **BAT 安裝版的實機畫面**：檔案監看、以系統程式開啟、預覽上方的舊版提示、分頁與折疊狀態跨重開保存、遠端視窗等，目前只在 BAT 原始碼的測試裡驗過，還沒在安裝版 BAT `0.8.3-pre.2` 上實機確認。
3. **Codex、Antigravity CLI 塔台的收單核對**：只有 Claude Code 塔台實機跑過。

> 📌 **6.10.1 更新**：第 2 項已驗證——BAT 以安裝版 `0.8.3-pre.2` 自動驗收產出文件的兩個畫面，全部通過（CT `CHANGELOG.md` [6.10.1] § 實機驗證）。第 1、3 項照舊未驗。

範例工單在 CT 版本目錄的 `skills/control-tower/scripts/tests/fixtures/frontmatter/good/workorder-deliverables.md`（mapping）與 `workorder-deliverables-shorthand.md`
（同兩份文件的簡寫：研究報告寫成純字串，試算表只寫 `path` 與同一個 `series`）。
