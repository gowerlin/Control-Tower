# 歸檔子系統（Archive System）

> Control Tower v4 擴展：熱區（active）/ 冷區（`_archive/`）分離機制。
> 完成的單據定期歸檔到冷區，減少 `*sync` 掃描範圍，降低 token 消耗。

## 設計背景

- BAT 實驗：84 張文件歸檔後，目錄從 ~150 降到 ~80
- 專案 B 實驗：200 張封存 vs 107 張 active
- 學員需求 FR-01：避免 `*sync` 重複掃描封存檔浪費 token

**核心原則**：`*sync` 專注熱區（零 token 掃描冷區），冷區按需查詢。

---

## 歸檔目錄結構

```
_ct-workorders/
├── _archive/
│   ├── workorders/    # T####-*.md、<前綴>-T####-*.md（已完成工單；帶前綴的不另開子目錄）
│   ├── bugs/          # BUG-###-*.md（已關閉 BUG）
│   ├── plans/         # PLAN-###-*.md（已完成/放棄 PLAN）
│   ├── decisions/     # _decision-log-D###-D###.md（決策日誌收斂搬出的詳細紀錄，見 decision-log-system.md § 收斂；不經 *archive）
│   └── tower-state/   # <起日>_<迄日>-immediate-todo.md（v6.16.0+：收工時〈立即待辦〉逐筆紀錄的封存，見 memory-protocol.md § 標準區段結構〈段落上限與收工封存〉；不經 *archive）
├── T0080-active.md    # 熱區（active）
├── BUG-005-active.md
├── PLAN-003-active.md
└── ...
```

> EXP 單據歸檔到 `_archive/workorders/`（與工單共用），因 EXP 無獨立子目錄需求。

**目錄初始化**：首次執行 `*archive` 時，若 `_archive/` 不存在，自動建立含三個子目錄。

---

## 歸檔資格判定（決策樹）

```
單據是否為最終態？
├─ 否 → 不歸檔
└─ 是 → 超過 archive_days 天？
         ├─ 否 → 不歸檔
         └─ 是 → 被 active 單據引用？
                  ├─ 是 → 豁免（不歸檔）
                  └─ 否 → ✅ 歸檔候選
```

### 最終態定義

各類單據的最終態與日期欄位來源，以下方 § 最終態與日期欄位來源（v5.0.0 frontmatter-first 版）為唯一權威定義，
本節不複述。

### 天數計算

以單據完成時間（完成時間 / 關閉時間 / 結論時間）為基準，計算至今日的天數差。
若完成時間欄位為空，以建立時間為降級基準。

### 豁免規則

以下情況即使滿足歸檔條件，仍**不會被列為候選**：

1. **活躍引用豁免**：被 active 單據（非最終態）的「相關單據」或內文引用
   - 檢查方式：Grep 熱區所有非最終態單據，搜尋該編號
   - 範例：T0080 (IN_PROGRESS) 內文提到「參考 T0045」→ T0045 豁免
2. ~~**塔台標記保留**：`_tower-state.md` 的 `pinned_items` 列表中的單據~~（v6.16.0 刪除：`pinned_items` 從來沒有在記憶協議定義、也沒有寫入的地方；要留在熱區的單據寫進 `_tower-state.md` § ⏳ 待處理事項 或 § 📊 進度快照，照第 3 條豁免。編號保留，第 3 條起不重編）
3. **起手式引用**：`_tower-state.md` 的待處理事項或進度快照中直接提及的單據
4. **CP 工單歸檔豁免（F-23）**：跨專案 COORDINATED/DELEGATE 工單，本地完成但對方尚未完成
   - COORDINATED：`affected-projects` 中有尚未完成的 DELEGATE → 豁免
   - DELEGATE：對應 COORDINATED 工單尚未 DONE → 豁免
   - 檢查方式：讀取工單 `coordination` 元資料，確認對方工單狀態
   - 雙方皆為最終態 → 正常歸檔流程
5. **延後的 BUG**：`closed_reason: deferred` 的 BUG 留在熱區，讓 `_backlog.md`〈後續待辦〉完整（[bug-plan-system.md](bug-plan-system.md) § BUG 單據 › 結案判準）

> 強制歸檔（`*archive T0001`）跳過天數和引用檢查，但會顯示警告。

### 參考文件排除（F-24）

以下文件類型**完全不在歸檔範圍內**，`*archive` 掃描時直接跳過：

| 排除對象 | 原因 |
|---------|------|
| `_spec-*.md` | 技術規格，長期參考 |
| `_report-*.md` | 研究報告，長期參考 |
| `_spike-*.md` | 技術 spike，長期參考 |
| `_question-*.md` | 技術問題，長期參考 |
| `_roadmap-*.md` | 路線圖，長期參考 |
| `reports/` 子目錄 | 大型研究報告，長期參考 |

這些文件為非工單類型的參考文件，不適用歸檔生命週期（排除清單以本節上表為準）。

---

## `*archive` 命令

### 語法

| 語法 | 行為 |
|------|------|
| `*archive` | 掃描熱區 → 列出候選 → 確認 → 批次 `git mv` |
| `*archive --dry-run` | 只列出候選，不執行 |
| `*archive T0001` | 強制歸檔指定單據（跳過天數和引用檢查） |
| `*archive --search <keyword>` | 從冷區搜尋已歸檔單據（Grep `_archive/`） |
| `*archive --restore T0001` | 從冷區取回到熱區（`git mv` 反向） |

### 執行流程（無參數 / --dry-run）

```
1. 掃描 _ct-workorders/*.md（排除 _archive/ 和 _ 開頭系統文件）
2. 篩選最終態 + 超過 archive_days 天的單據
3. 檢查引用豁免（Grep 活躍單據是否引用候選編號）
4. 顯示候選列表：
   📦 歸檔候選（共 N 張）：
   - T0045-user-auth.md (DONE, 完成於 2026-04-01, 13 天前)
   - BUG-003-login-crash.md (CLOSED, 關閉於 2026-04-02, 12 天前)
   - PLAN-002-refactor.md (DROPPED, 放棄於 2026-03-28, 17 天前)

   豁免（N 張）：
   - T0048-xxx.md — 被 T0080 引用

   --dry-run 模式到此結束。
   非 dry-run 繼續：
5. 確認歸檔？[Y/n]
6. 確認後依類型 git mv 到對應子目錄：
   - T####-*.md → _archive/workorders/
   - <前綴>-T####-*.md → _archive/workorders/（v6.16.0 寫明：帶前綴的工單（CP 以外，例 LB-T0184）也是工單，與 CP-T#### 一樣放同一個子目錄，檔名照舊含前綴；前綴格式見 work-order-system.md § 工單 ID 格式）
   - BUG-###-*.md → _archive/bugs/
   - PLAN-###-*.md → _archive/plans/
   - EXP-*-*.md → _archive/workorders/
7. 自動觸發 *sync 重建索引
8. 顯示歸檔摘要
```

### 歸檔摘要格式

```
✅ 歸檔完成
───────────────────
📦 已歸檔 N 張：
  → workorders/: T0045, T0046
  → bugs/: BUG-003
  → plans/: PLAN-002

🔄 *sync 已自動執行，索引已更新。
💡 如需取回，使用 *archive --restore <編號>
```

### 強制歸檔（`*archive T0001`）

1. 定位指定單據（Glob `_ct-workorders/T0001-*.md`）
2. 顯示單據當前狀態
3. 若非最終態 → 警告「⚠️ T0001 狀態為 IN_PROGRESS，強制歸檔可能遺失進行中的工作。確認？[y/N]」
4. 若為最終態但被引用 → 警告「⚠️ T0001 被 T0080 引用，歸檔後引用將指向冷區。確認？[Y/n]」
5. 確認後 `git mv` 到對應子目錄
6. 自動觸發 `*sync`

### 搜尋冷區（`*archive --search <keyword>`）

1. Grep `_ct-workorders/_archive/` 目錄，搜尋 keyword
2. 搜尋範圍：檔名 + 文件內容
3. 顯示匹配結果：

```
🔍 冷區搜尋「auth」（共 N 筆）：
  📁 workorders/T0045-user-auth.md (DONE)
  📁 bugs/BUG-003-login-auth-crash.md (CLOSED)

💡 使用 *archive --restore T0045 取回到熱區
```

### 取回到熱區（`*archive --restore T0001`）

1. 搜尋 `_archive/` 下所有子目錄，找到匹配的單據
2. 顯示單據摘要（狀態、歸檔時間）
3. `git mv` 回 `_ct-workorders/`（熱區根目錄）
4. 自動觸發 `*sync` 重建索引
5. 顯示取回摘要：

```
↩️ 已取回 T0045-user-auth.md 到熱區
   原位置：_archive/workorders/
   目前狀態：DONE

🔄 *sync 已自動執行，索引已更新。
```

---

## Config 選項

`archive_days`、`auto_archive_prompt`、`archive_hint_threshold`（v6.15.0+）的有效值與預設值以 [tower-config.md](tower-config.md) § 可用選項（權威定義）為準，本節不複述；以下只說明它們在歸檔流程中的用法。

### archive_days

控制最終態單據需等待多少天才會成為歸檔候選。

- `0`：最終態立即成為候選（適合快速迭代專案）
- `7`：完成 7 天後成為候選（兼顧可追溯性）
- `30`：完成 30 天後（適合需要長期參考的專案）
- `365`：近乎不歸檔（僅手動 `*archive T####`）

### auto_archive_prompt

控制 `*sync` 執行後是否自動提示歸檔候選。

- `off`：`*sync` 不提示歸檔（減少雜訊）
- `on`：`*sync` 結束時顯示歸檔候選數量和提示

```
# auto_archive_prompt: on 時的 *sync 末尾提示
📦 歸檔候選：3 張（超過 7 天未活動）
💡 使用 *archive 查看詳情並執行歸檔
```

### archive_hint_threshold

v6.15.0+。熱區數量提醒的門檻（開工面板與 `*clear`／收工 的一行提醒），`0` = 關閉。和 `auto_archive_prompt` 是兩個獨立的鍵：
`auto_archive_prompt` 只管 `*sync` 結尾的提示，本鍵只管熱區數量提醒，改一個不影響另一個。做法只寫在下方 § 熱區數量提醒。

---

## 與 `*sync` 的協作

### *sync 跳過冷區

`*sync` 掃描 `_ct-workorders/` 時，**嚴格跳過 `_archive/` 子目錄**：

```
_ct-workorders/（*sync 掃描範圍）
├── T####-*.md        ✅ 掃描
├── CP-T####-*.md     ✅ 掃描（跨專案前綴工單，歸入主方法論 tracker（bmad 時為 sprint-status.yaml）同步）
├── BUG-###-*.md      ✅ 掃描（若啟用）
├── PLAN-###-*.md     ✅ 掃描（若啟用）
├── EXP-*-*.md        ✅ 掃描（若啟用）
├── _archive/         ❌ 嚴格跳過（零 token）
├── _spec-*.md 等     ❌ 跳過參考文件（見「參考文件排除」）
├── reports/          ❌ 跳過研究報告子目錄
└── _*.md             ❌ 跳過系統文件
```

### *sync 歸檔候選提示

`*sync` 結束時（步驟 10），統計歸檔候選：

1. 篩選熱區中所有最終態單據
2. 計算超過 `archive_days` 的數量
3. 若 `auto_archive_prompt: on`，顯示提示
4. 若 `auto_archive_prompt: off`，僅在摘要中顯示候選數量

### *archive 觸發 *sync

`*archive` 執行歸檔後，自動觸發 `*sync` 重建索引：
- 歸檔後的單據從索引中移除
- 活躍單據的引用關係可能改變
- 確保主方法論 tracker（bmad 時為 sprint-status.yaml） / _bug-tracker.md / _backlog.md 與熱區一致

---

## 熱區數量提醒（v6.15.0+）

> 本節是熱區數量提醒的**唯一權威定義**：何時判斷、條件、怎麼數、輸出、不做的事。其他檔只放一句摘要並引用這裡：
> `SKILL.md` § Startup Protocol、[memory-protocol.md](memory-protocol.md) § 塔台狀態面板（提示行）、[session-wrapup.md](session-wrapup.md)
> 收尾清單 W5、[tower-config.md](tower-config.md) § 可用選項 的 `archive_hint_threshold`。

**為什麼**：上方 § *sync 歸檔候選提示 只在 `*sync` 結束時出現，而且 `auto_archive_prompt` 預設 `off`。日常以派工、收單為主、
很少跑 `*sync` 的專案，熱區會在沒有任何提醒下累積到上千張，塔台、Worker 與宿主介面（例 BAT 面板）讀熱區都變慢。
開工時本來就會數熱區工單、讀各單 frontmatter `status`，這個提醒只在同一次讀取裡多讀進行中工單的內文（找豁免用的編號），不讀已結案工單的內文。

**何時判斷**（只有這兩個時機）：

1. **開工**：Startup Protocol 顯示塔台狀態面板時，同一個 session 只判斷一次（Fast Path 恢復也一樣）。
2. **`*clear`／收工**：收尾清單的 W5（[session-wrapup.md](session-wrapup.md) § 檢查項）。這時**重新數**，不沿用開工時的數字。

`archive_hint_threshold` 的生效值（三層設定，session > project > global > defaults）是 `0` → 兩個時機都不數、不印。

**條件**（兩個都成立才提醒；`T` = `archive_hint_threshold` 的生效值）：

1. 熱區工單數 `N` > `T`。
2. 其中的歸檔候選數 `M` ≥ ⌈`T` ÷ 3⌉（預設 `300` → `100`；`T` = 1～3 → `1`）。避免熱區雖多、但大多還在進行中時誤報。

**`N` 怎麼數**（與 Startup Protocol 第 4 步、`*sync` 第 1 步同一個數法，見 [work-order-system.md](work-order-system.md) § 主方法論 tracker 同步 的同步流程）：

- 只看熱區根目錄 `_ct-workorders/` 裡檔名符合工單 ID 的 `.md`：`T<數字>…` 與帶前綴的 `<前綴>-T<數字>…`（前綴是 2～4 個大寫英文，格式照
  [work-order-system.md](work-order-system.md) § 工單 ID 格式）。不含 `_archive/`、子目錄、BUG／PLAN／EXP、`_` 開頭的系統檔。
- **只算工單本體**：frontmatter 的 `schema_kind` 是 `workorder`，或有 frontmatter 但沒寫 `schema_kind`（較舊的工單）→ 算；
  `schema_kind` 是別的值（例 `report`、`research-report`，工單的報告附檔）→ 不算；沒有 frontmatter 的檔 → 不算
  （多半是報告附檔；v5.0.0 以前沒有 frontmatter 的舊工單也因此不算，要歸檔照樣用 `*archive`）。
- 6.14.0 以前第 4 步只數 `_ct-workorders/T*.md`：帶前綴的工單沒算到，報告附檔卻算進去了。

**`M` 怎麼數**：照上方 § 歸檔資格判定 的決策樹（最終態 → 超過 `archive_days` → 沒有被引用），提醒只多一條限制：

- **最終態**：工單的最終態照 § 最終態與日期欄位來源：`DONE`、`FIXED`、`FAILED`、`ABANDONED`、`PARTIAL`。其中 **`PARTIAL` 不算進 `M`**：
  它歸檔前要先覆核（同表），提醒只數不必覆核就能歸檔的。`status` 不是這些值（含沒寫）的工單當作進行中。
- **超過 `archive_days`**：用 `completed_at` 的日期（前 10 個字元），沒有 `completed_at` 就用 `created_at`（同 § 最終態與日期欄位來源 的降級）；
  兩個都沒有 → 不算。日期早於或等於「今天減 `archive_days` 天」就算超過（`archive_days` 是 `0` 時今天完成的也算，與 § archive_days 的「`0` = 立即」一致）。
- **豁免**（§ 豁免規則）：被進行中工單（frontmatter 或內文）提到編號的、`_tower-state.md` 的 § 🌅 起手式、§ ⏳ 待處理事項、§ 📊 進度快照
  提到編號的，不算（v6.16.0 起不再讀 `pinned_items`，見 § 豁免規則 第 2 條）。跨專案工單（第 4 條）要讀對方的工單，提醒**不檢查**；BUG（第 5 條）不在工單數裡。所以 `M` 可能比 `*archive --dry-run` 列出的多一點，
  確切的候選清單以 `*archive --dry-run` 為準。

**一次讀完**：用一個批次指令讀完（下方），不逐檔開檔：最終態工單只讀到 frontmatter 結束、其他 `.md` 只讀第一行，只有**進行中工單**讀全文
（找豁免用的編號）、`_tower-state.md` 讀一次。同一次讀到的 `status` 也可以給面板〈進行中工單〉用（[memory-protocol.md](memory-protocol.md) § 塔台狀態面板），不必再讀。

批次指令（在專案根目錄執行；`7` 換成 `archive_days` 的生效值；兩個版本結果相同，輸出一行 `N=<張數> M=<候選數>`）：

```bash
# bash（Claude Code、Codex 在 macOS／Linux／Git Bash）；date 先試 GNU 寫法，失敗再試 BSD／macOS 寫法
d=7; cut=$(date -d "-$d days" +%F 2>/dev/null || date -v-"$d"d +%F)
LC_ALL=C awk -v cut="$cut" '
  function ids(s,   t) { while (match(s, /[A-Z]*-?T[0-9]+/)) { t = substr(s, RSTART, RLENGTH); ref[t] = 1
                           sub(/^[A-Z]*-?/, "", t); ref[t] = 1; s = substr(s, RSTART + RLENGTH) } }
  FNR == 1 { f = FILENAME; sub(/.*\//, "", f); ts = (f == "_tower-state.md"); sec = 0; act = 0
             wo = (f ~ /^([A-Z][A-Z]([A-Z][A-Z]?)?-)?T[0-9]+.*\.md$/); if (!wo && !ts) nextfile
             if (wo && $0 !~ /^---[ \t\r]*$/) nextfile
             fm = wo; st = ""; ca = ""; cr = ""; sk = ""; buf = ""; next }
  ts { if (/^## /) sec = ($0 ~ /起手式|待處理事項|進度快照/)
       if (sec) ids($0); next }
  act { ids($0); next }
  fm && /^---[ \t\r]*$/ { fm = 0; if (sk != "" && sk != "workorder") nextfile
             n++; match(f, /^([A-Z]+-)?T[0-9]+/); id = substr(f, 1, RLENGTH)
             if (st ~ /^(DONE|FIXED|FAILED|ABANDONED|PARTIAL)$/) {
               dt = (ca != "") ? ca : cr; if (st != "PARTIAL" && dt != "" && dt <= cut) cand[id] = 1; nextfile }
             act = 1; ids(buf); next }
  fm { buf = buf "\n" $0; v = $2; gsub(/[\042\047\r]/, "", v)
       if (/^status:/) st = v; else if (/^completed_at:/) ca = substr(v, 1, 10)
       else if (/^created_at:/) cr = substr(v, 1, 10); else if (/^schema_kind:/) sk = v }
  END { for (i in cand) if (!(i in ref)) m++; printf "N=%d M=%d\n", n, m }' _ct-workorders/*.md
```

```powershell
# PowerShell（Windows 上的 Antigravity CLI、Codex；pwsh 7 與 Windows PowerShell 5.1 都可以）
$d = 7; $cut = (Get-Date).AddDays(-$d).ToString('yyyy-MM-dd'); $n = 0; $cand = @{}; $ref = @{}
$fin = 'DONE','FIXED','FAILED','ABANDONED','PARTIAL'
function Add-Ids([string]$s) { foreach ($x in [regex]::Matches($s, '[A-Z]*-?T\d+')) { $ref[$x.Value] = 1; $ref[($x.Value -creplace '^[A-Z]*-?', '')] = 1 } }
foreach ($f in Get-ChildItem -Path _ct-workorders -Filter '*.md' -File) {
  if ($f.Name -ceq '_tower-state.md') {
    $sec = $false
    foreach ($l in [IO.File]::ReadLines($f.FullName)) {
      if ($l -match '^## ') { $sec = $l -match '起手式|待處理事項|進度快照' }
      if ($sec) { Add-Ids $l }
    }
    continue
  }
  if ($f.Name -cnotmatch '^([A-Z]{2,4}-)?T\d+') { continue }
  $st = ''; $ca = ''; $cr = ''; $sk = ''; $buf = ''; $i = 0; $act = $false
  foreach ($l in [IO.File]::ReadLines($f.FullName)) {
    if ($i++ -eq 0) { if ($l -notmatch '^---\s*$') { break }; continue }
    if ($act) { Add-Ids $l; continue }
    if ($l -match '^---\s*$') {
      if ($sk -and $sk -cne 'workorder') { break }
      $n++; $id = [regex]::Match($f.Name, '^([A-Z]{2,4}-)?T\d+').Value
      if ($st -cin $fin) { $dt = if ($ca) { $ca } else { $cr }; if ($st -cne 'PARTIAL' -and $dt -and $dt -le $cut) { $cand[$id] = 1 }; break }
      $act = $true; Add-Ids $buf; continue
    }
    $buf += "`n" + $l
    if ($l -cmatch '^status:\s*["'']?([A-Z_]+)') { $st = $Matches[1] }
    elseif ($l -cmatch '^completed_at:\s*["'']?(\d{4}-\d{2}-\d{2})') { $ca = $Matches[1] }
    elseif ($l -cmatch '^created_at:\s*["'']?(\d{4}-\d{2}-\d{2})') { $cr = $Matches[1] }
    elseif ($l -cmatch '^schema_kind:\s*["'']?([\w-]+)') { $sk = $Matches[1] }
  }
}
$m = @($cand.Keys | Where-Object { -not $ref.ContainsKey($_) }).Count
"N=$n M=$m"
```

- 編號比對：進行中工單與 `_tower-state.md` 裡每個 `T<數字>`（含前面的 `<前綴>-`）都記下來，候選的編號（檔名開頭的工單 ID）在裡面就算被引用。
- 指令失敗或讀不到（例 `_ct-workorders/` 沒有 `.md`）→ 不印提醒、不報錯、不擋開工與收尾。

**輸出**（一行，措辭可精簡、意思不變）：

```
📦 熱區已有 N 張工單，其中 M 張可歸檔；建議執行 *archive，減少掃描範圍與 token 消耗。
```

- 開工：印在面板的提示行裡、`立即待辦` 之前（位置見 [memory-protocol.md](memory-protocol.md) § 塔台狀態面板 › 範本）。
- `*clear`／收工：W5 一行；條件成立寫 `W5 ⚠️ <上面那一行>`，不成立寫 `W5 ✅ 熱區 N 張，未達提醒條件`，門檻是 `0` 寫 `W5 — 熱區數量提醒已關閉`。
  W5 是只提示的項目，**不影響**「可以 clear」「可以收工」的判定（[session-wrapup.md](session-wrapup.md) § 判定與輸出）。

**不做的事**：

- 不自動執行 `*archive`、不開選單、不問使用者要不要歸檔；要歸檔由使用者自己說 `*archive`。
- 不寫進 `awaiting_user`、`user_actions`、`reminders`，也不寫進 `_tower-state.md` 的任何地方。
- 開工的提醒同一個 session 只判斷一次；之後的回覆不再提。
- 不改 § *sync 歸檔候選提示（`*sync` 第 10 步與 `auto_archive_prompt` 照舊）。

---

## Git 整合

### git mv 策略

歸檔和取回操作使用 `git mv`（而非檔案複製+刪除）：

- 保留完整的 git 歷史記錄
- 可透過 `git log --follow` 追蹤歸檔前後的修改歷程
- 歸檔操作本身成為可追溯的 commit
- 搬移不改內容：frontmatter 原樣保留（含 v6.10.0+ 工單的 `deliverables`；BAT 勾「含歸檔」時仍讀得到產出文件，欄位見 [work-order-template.md](work-order-template.md) § `deliverables`）

### 無 Git 環境

若偵測到不在 git 管理下：

1. 使用檔案移動（mv）替代 `git mv`
2. 顯示提示：「⚠️ 非 Git 環境，使用檔案移動。歸檔操作不可透過 Git 追溯。」

---

## 錯誤處理

| 情境 | 行為 |
|------|------|
| `_archive/` 不存在 | 自動建立（含 workorders/、bugs/、plans/ 子目錄） |
| 指定單據不存在 | 列出熱區所有單據，提示選擇 |
| 指定單據在冷區（搜尋/取回） | 搜尋 `_archive/` 所有子目錄 |
| `--restore` 目標在熱區已有同名檔案 | 報錯，提示手動處理 |
| `git mv` 失敗 | 報錯，提示手動移動，不繼續後續操作 |
| 無歸檔候選 | 顯示「✅ 熱區整潔，無需歸檔」 |

---

## PLAN-034 Sprint 2 transition — frontmatter-first archive (v5.0.0+)

> v5.0.0 起，歸檔資格判定從 grep body table 升級為 frontmatter-first parser。
> `_archive/**` 永遠排除在 hot-zone sync/migration/archive candidate scan 之外。

### Frontmatter-first 判定

`*archive` 判定單據狀態與日期時使用與 `*sync` 相同的 metadata reader：

1. 若檔案有 YAML frontmatter，frontmatter 是 SoT。
2. 若無 frontmatter，fallback 既有 markdown body metadata table，並輸出 `missing_frontmatter` warning。
3. 若 frontmatter 與 body table drift，使用 frontmatter，輸出 `metadata_drift` warning，不覆寫 body。
4. Unknown status 標為 invalid/unknown，不能 fallback 到 PENDING 或非最終態。

過渡期 legacy markdown table fallback 至少保留 1 個月，直到 PLAN-034 Sprint 5 dogfood criteria 通過。

### 最終態與日期欄位來源

| 單據類型 | 最終態 | frontmatter 日期欄位 | legacy fallback |
|---------|--------|----------------------|-----------------|
| Work Order (T####、`<前綴>-T####`) | DONE, FIXED, FAILED, ABANDONED（v6.15.0+）, PARTIAL（需覆核） | `completed_at` | `完成時間` |
| Bug Report (BUG-###) | CLOSED, WONTFIX | `closed_at` 或 `updated_at` | `關閉時間` / `更新時間` / `建立時間` |
| Plan (PLAN-###) | DONE, DROPPED | `completed_at` 或 `updated_at` | `完成時間` / `更新時間` / `建立時間` |
| Experiment (EXP-*) | CONCLUDED, ABANDONED | `concluded_at` 或 `updated_at` | `結論時間` / `建立時間` |

日期欄位優先使用 quoted ISO 8601 with offset，例如 `"2026-04-28T19:16:49+08:00"`。
若日期缺失，保留既有降級行為：以建立時間為候選天數基準，但摘要中標示 `date_fallback=created_at`。

> Work Order 最終態於 v5.0.0 從 `DONE, FAILED` 擴充為 `DONE, FIXED, FAILED, PARTIAL`；v6.15.0 補上 `ABANDONED`（[work-order-system.md](work-order-system.md) § PARTIAL 當下收尾 會把被設計方向淘汰的工單改成 `ABANDONED`，之前不在表裡，這類工單永遠不會成為歸檔候選）。superseded 類沒有固定的狀態值，不另列。
> v5.0.2 起，`PARTIAL` 歸檔前必須先覆核 blocker 是否已由後續工單、scope decision 或 final acceptance 解除。v6.0.0-beta.3 起這是**最後防線**：
> 塔台裁示當下就該收尾，做法以 [work-order-system.md](work-order-system.md) § 回報處理流程 › PARTIAL 當下收尾 為準。歸檔時仍掛著 `PARTIAL` 的，照該節補做後再歸檔；
> 只有仍在等外部條件、或被明確接受為部分完成結果的才保留 `PARTIAL`。

### 掃描排除

```text
1. 掃描 `_ct-workorders/*.md` hot-zone 檔案。
   - 永遠排除 `_ct-workorders/_archive/**`。
   - 永遠排除 `_ct-workorders/_spec-*.md`、`_report-*.md`、`_spike-*.md`、`_question-*.md`、`_roadmap-*.md`。
   - frontmatter migration 也不得掃描 `_archive/**`。
```

### Frontmatter transition warnings

```text
[PLAN-034 missing_frontmatter] T0045-user-auth.md
action=legacy_archive_parser_used; fallback_retained_until=2026-05-28

[PLAN-034 metadata_drift] BUG-003-login-crash.md
field=status frontmatter=CLOSED body=VERIFY
action=frontmatter_used; body_not_modified

[PLAN-034 invalid_status] PLAN-002-refactor.md
field=status value=COMPLETE
action=archive_candidate_skipped; reason=unknown_status
```

### 驗收

- 歸檔判定使用 frontmatter status first。
- `completed_at` / `closed_at` / `concluded_at` 等欄位優先於 body table。
- legacy markdown table fallback 明確保留至少 1 個月。
- Unknown status 不會被當成 PENDING 或安全非最終態靜默略過。
- `_archive/**` 在 sync、migration、archive candidate scan 中都明確排除。
