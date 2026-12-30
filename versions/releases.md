---
title: 更版紀錄
description: BMad Control Tower 近 10 版的更版紀錄（最新 v6.16.0），更早的版本見演進史。
---

<!-- 本頁由 scripts/sync-ct-release.mjs 從 CT CHANGELOG 產生，請勿手改；要改內容請改來源後重跑。 -->

# 更版紀錄

目前版本 **v6.16.0**（2026-12-30）。這裡列出最近 10 版的完整紀錄，最新的在最上面；更早的 86 版（v2.1.1 ～ v6.8.1）請看[演進史](./evolution)。

本頁只列正式版。預發行版的改動已彙整在對應正式版的段落：v6.0.0-pre.1 ～ v6.0.0-rc.1（14 版）彙整在 v6.0.0，逐版說明保留在「實驗功能」的[預發行專章](../preview/methodology-adapters)作為歷史參考；v6.1.0-pre.1（1 版）彙整在 v6.1.0；v6.2.0-pre.1 ～ v6.2.0-pre.2（2 版）彙整在 v6.2.0；v6.3.0-pre.1 ～ v6.3.0-pre.3（3 版）彙整在 v6.3.0；v6.4.0-pre.1 ～ v6.4.0-pre.2（2 版）彙整在 v6.4.0；v6.5.0-pre.1 ～ v6.5.0-pre.2（2 版）彙整在 v6.5.0；v6.6.0-pre.1 ～ v6.6.0-pre.2（2 版）彙整在 v6.6.0；v6.7.0-pre.1 ～ v6.7.0-pre.4（4 版）彙整在 v6.7.0；v6.8.0-pre.1（1 版）彙整在 v6.8.0；v6.9.0-pre.1（1 版）彙整在 v6.9.0；v6.10.0-pre.1（1 版）彙整在 v6.10.0；v6.11.0-pre.1（1 版）彙整在 v6.11.0；v6.12.0-pre.1 ～ v6.12.0-pre.2（2 版）彙整在 v6.12.0；v6.14.0-pre.1（1 版）彙整在 v6.14.0。

::: tip 摘要不具權威
本頁照錄 CT 的 CHANGELOG，只拿掉工單、決策、驗收回函等內部編號與出處註記。規則的權威定義在 CT 各 skill 與 references，兩者有出入時以 CT 本體為準。
:::

::: v-pre

## 6.16.0 <small>2026-12-30</small> {#v6-16-0}


> **MINOR：塔台的熱檔另有「塔台讀取預算」，〈立即待辦〉只留本 session 的紀錄、收工時封存；Worker 常問的兩類問題（範圍外的檔要不要一起改、需要使用者動手）改成事先寫進工單或固定題型；另有自檢指令、時區、commit 指令、探測寫法、工具清單建議等小修。**
> 本版依每月使用紀錄分析的結果。塔台每次開工都整份讀 `_tower-state.md`，但大小預算之前只看 BAT 讀得到多大；BAT 能讀 4 MiB 之後，狀態檔長到塔台一次讀不完（Claude Code 的 Read 一次最多 256 KB）也不會提示，塔台只好分段讀、用臨時腳本改檔，常常出錯。最大的一段是〈立即待辦〉裡逐筆累積的派工、收單紀錄。
> Worker 問塔台的問題裡，最常見的是「本單改動讓範圍外的檔失準，可以一起改嗎」與「要請使用者登入、填金鑰、開裝置或實測」；前者塔台開單時多半就看得出來，後者其實是要使用者做事，不是要塔台決定。
> **從 6.15.0 只換 skill 檔**：不需要遷移；已經很長的〈立即待辦〉在第一次收工時才封存，不必先整理。**需要的 BAT**：與 6.15.0 相同，不必升級。**沒有新設定鍵**。
> **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.15.0 相同；狀態檔 frontmatter 欄位、工單 frontmatter 欄位、命令都不變。
> **plugin**：6.16.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.16.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.16.0`（Latest）；6.15.0 成為上一個穩定版，Release `ct-v6.15.0` 仍可下載。

### 升級說明

**從 `6.15.0` 升級**：只換 skill 檔案，不需要遷移；`ct_version` 在下一次寫入時自動變成 `"6.16.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。內容有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/decision-log-system.md`、
  `references/session-wrapup.md`、`references/work-order-template.md`、`references/work-order-system.md`、`references/yolo-mode.md`、`references/tower-config.md`、
  `references/archive-system.md`、`references/data-layer-architecture.md`、`references/context-hygiene.md`、`references/fieldguide-commands.md`、`scripts/check-frontmatter.py`；
  另有版號：`references/version-governance.md`、`references/methodology-adapters.md`、`references/adapters/bmad.yaml`）、`ct-exec`（`SKILL.md`）、`ct-insights`
  （`references/analysis-rules.md`、`scripts/ct-session-stats.py`）與 `ct-help`（`SKILL.md`）；其餘只改版號註解。
- 狀態檔超過 200 KB（或決策日誌超過 400 KB）的專案，升級後開工面板會多一行收斂提示，即使 BAT 回報的上限是 4 MiB。狀態檔照提示收工一次（收尾清單 S1 會把〈立即待辦〉的逐筆紀錄搬到封存檔）；
  決策日誌照 `decision-log-system.md` § 收斂。
- 開工面板的「立即待辦」改從 frontmatter `todo` 取。〈立即待辦〉還是舊寫法（待辦清單）的狀態檔照舊顯示，第一次收工時才改成新寫法。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.16.0。BAT 不必升級。
- 有用 `ct-adapter-pstack` 的專案一併換成 6.16.0 的 zip（`adapter_version` 仍是 0.2.7，只改版號）。

### Added

- **塔台讀取預算**：`_tower-state.md` 200 KB、`_decision-log.md` 400 KB。開工與 `*sync` 量檔時和既有的兩級預算（依 BAT 回報的上限）**取小**，所以不論 BAT 回報多大的上限，
  狀態檔超過 200 KB、決策日誌超過 400 KB 就印一行收斂提示（例 `⚠️ _decision-log.md 711,376 bytes，超過塔台讀取預算 400 KB，建議收斂（decision-log-system.md § 收斂）`）。
  理由：塔台每次開工都整份讀狀態檔，Claude Code 的 Read 一次最多 256 KB；決策日誌塔台分段讀，可以大一點，但越大越容易讀錯行、改錯地方。BAT「讀不到」的 🔴 門檻不變。
- **〈立即待辦〉的寫法與收工封存**：〈立即待辦〉只放本 session 的紀錄（開工條目與底下的派工、收單、決策、提問）與過去每個 session 一行摘要
  （時間、CT 版號、runtime、session id 前 8 碼、該 session 記的決策號範圍），一行摘要最多 30 行；未完成的事一律寫在 frontmatter `todo` 與 § ⏳ 待處理事項。
  `*clear`／收工 的收尾清單加一項 **S1**（不擋）：本 session 的逐筆紀錄**原文照搬**到 `_ct-workorders/_archive/tower-state/<起日>_<迄日>-immediate-todo.md`（追加；同一個檔超過 200 KB 換新檔），
  原處折成一行摘要；做不到時 S1 寫一行原因，不影響「可以 clear」「可以收工」。已經很長的舊狀態檔在第一次收工時一起封存。
- **其他段落的上限**：近期完成摘要 20 列、進度快照 40 行、本 Session 決策日誌 30 行，超過時刪最舊的（工單檔、PLAN 檔、決策日誌有完整紀錄）。
- **工單的〈允許的連帶修改〉**（選填）：塔台開單時看得出本單會牽動 `affects_files` 以外的哪些檔（例：因本單改動而失敗的既有測試斷言、引用本單改名項目的文件），就在 `affects_files` 下面列出檔類、可以改的條件與限度。
  Worker 只在條件內改，改了在回報區〈產出摘要〉列「連帶修改」；不在清單或條件不符，照舊提問。工單範本附一個例子。
- **「需要使用者動手」題型**（yolo Worker 問塔台）：要使用者登入、填金鑰、開裝置、實機實測才能繼續時，Worker 問一題標題以 `[需要使用者動手]` 開頭的題，寫清楚要做什麼、做完怎麼判斷；不給選項、一律阻塞。
  塔台不代決，把它轉成「待你執行」的 `A-n`，並顯示「⏸ YOLO PAUSED — Worker 需要你動手」；你回 `A-n：完成`／`A-n：失敗 <說明>`／`A-n：略過` 後，塔台把結果用一句話答覆 Worker。
  沿用既有的提問通道（BAT 問答或工單）與 `A-n` 的回答格式，BAT 契約不變；回報區另外計數「需要使用者動手」的題數。

### Changed

- **自檢等 CT 腳本給可以照抄的指令**：`ct-exec` 與規則檔寫出 Claude Code（Git Bash 用 `"$(cygpath -m "$HOME/.claude/skills/…")"`、PowerShell 用 `"$HOME\.claude\skills\…"`）、Codex、
  Antigravity CLI、macOS／Linux 的寫法，並註明 Windows 上腳本路徑不能寫 `~` 或 `/c/…` 直接交給 python（會讀成 `<目前磁碟>:\c\…` 而找不到檔）。`*insights` 的腳本入口說明同一寫法。
- **時間一律帶冒號的時區**：取時間的範例改成 `date "+%Y-%m-%dT%H:%M:%S%:z"`（PowerShell `Get-Date -Format "yyyy-MM-ddTHH:mm:ssK"`），輸出 `+08:00`；寫明 `%z` 的 `+0800` 不符合 `menu_open.opened_at`，
  並在 `menu_open` 列補兩個錯誤寫法的例子（時區沒有冒號、不是物件）。舊值 `+0800` 照舊可讀、不追改。
- **`check-frontmatter.py` 的 `v2-menu-open` 訊息**：`opened_at` 的錯誤訊息附上取時間的兩個指令；只改訊息文字，判斷不變。
- **commit 的完整指令形**（`ct-exec` § Commit rules，塔台寫自己的檔照同一寫法）：`git commit --only -m "<訊息>" -- <路徑…>`，選項一律寫在 `--` 前；新檔先 `git add -- <新檔>`；
  沒有變更就不 commit，回報寫「無變更」；Windows 上新檔要可執行位元時，`git add --chmod=+x -- <檔>`、確認暫存區只有這次的路徑後**不帶路徑** commit，再用 `git ls-files -s` 核對是 `100755`
  （實測：`--only` 與任何帶路徑的 commit 都會丟掉可執行位元）。
- **探測寫法**：`ct-exec` 與塔台開工讀 `AGENTS.md`、`CLAUDE.md` 等專案說明檔時，改用 Glob／Read 工具找出有哪些再讀；用 shell 探測時以 `|| true` 結尾，檔案不在時不會顯示「1 failed」。
- **`*insights tools` 的不建議規則**：CT skill 的同步副本（claude.ai 同步的 `anthropic-skills:<名稱>`，與同步 plugin 形式 `<名稱>:<名稱>`，例 `ct-exec:ct-exec`）視為同一個 skill：
  有本體時只列在「同名重複」，不再列成「沒用到、建議停用」；沒有本體可配對時不建議。重複表另寫同步 plugin 的關法（`enabledPlugins` → `"<名稱>@synced": false`）。
- **決策日誌收斂的切點**：生效預算與塔台讀取預算 400 KB 取小，收斂目標一律約 200 KB（之前 BAT 回報 4 MiB 上限時是約 1.5 MiB）；索引表本身已超過一半時盡量往新的方向延伸，現在不分級別。
- **開工面板的「立即待辦」**改從 frontmatter `todo` 取（〈立即待辦〉現在是 session 紀錄）。收尾清單 C4 交代的偏好改寫在 § ⏳ 待處理事項（〈立即待辦〉收工時會封存）。
- **熱區工單的數法統一引用**：Context 衛生、FIELDGUIDE 命令、YOLO 判定、記憶協議、`ct-help` 裡掃 `_ct-workorders/T*.md` 的地方，都寫明含帶前綴的工單、只算工單本體，並引用歸檔規則的同一個數法。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.16.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解（`adapter_version` 仍 0.2.4）、
  `ct-adapter-pstack` 版號 6.16.0（`adapter_version` 仍 0.2.7）
- 安裝指南：新增 § 2.90 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Fixed

- **帶前綴的工單歸檔到哪裡**：`*archive` 的搬移步驟之前只寫 `T####-*.md → _archive/workorders/`；本版寫明帶前綴的工單（例 `XX-T####-*.md`）也放 `_archive/workorders/`，檔名照舊。
- **歸檔豁免裡沒有定義的 `pinned_items`**：歸檔規則與熱區數量提醒會讀 `_tower-state.md` 的 `pinned_items`，但記憶協議從來沒有定義這個欄位，也沒有任何地方寫它；
  另外 `todo` 裡只要出現這個字，後面的 todo 都會被當成要保留的單據。本版刪掉這條豁免與兩段批次指令裡的對應寫法；要留在熱區的單據寫進 § ⏳ 待處理事項 或 § 📊 進度快照（原本就豁免）。

### Unchanged

- 兩級大小預算（依 BAT 回報的上限）、BAT 讀不到時的 🔴 提示、`ctReadLimitBytes` 的取法都不變；塔台讀取預算只加在兩個熱檔、只影響 ⚠️ 提示
- 狀態檔的 frontmatter 欄位（含 `todo`、`awaiting_user`、`user_actions`、`menu_open`）、`bat_contract` 2、`summary_version` 1、`inbox_features`、`--set-role` 都不變；`check-frontmatter.py` 的判斷不變（只改一則訊息）
- yolo 提問的通道、`--ask` 的參數、等待與備援、題號規則不變；`A-n` 的回答格式不變
- 既有設定鍵的值域與預設、命令、方法論轉接契約、`bmad`／`bmad7`／pstack 的路由與狀態對應都不變
- 歷史段落（本檔 `[6.15.0]` 以前的段落、版號表舊列、安裝指南 § 2.89 以前的章節）與「v6.15.0+」等引入標記不改

### 驗證（合成資料與腳本）

- **收工封存**：用合成的狀態檔（315,729 bytes；〈立即待辦〉36 個 session、310,705 bytes；近期完成 25 列、進度快照 45 行、本 Session 決策日誌 35 行）照規則跑一次第一次收工封存：
  狀態檔變成 7,738 bytes，〈立即待辦〉剩 30 行一行摘要（最新的在上），逐筆紀錄分成 2 個封存檔（各 ≤ 200 KB，照時間排、每段逐位元組相同），其他三段刪到 20／40／30；`todo` 與待處理事項沒動；
  封存前量檔會印塔台讀取預算的提示、封存後不印；自檢 exit 0。
- **自檢指令**：Claude Code（Git Bash、PowerShell 7）、Codex、Antigravity CLI 的照抄寫法都 exit 0；把路徑寫成 `~/…` 交給 python 會 exit 2（找不到檔），與文件說的相同。
- **commit 指令**：在暫存 repo（Git for Windows，`core.filemode=false`）實跑：新檔沒先 `git add` 會失敗、`-m` 寫在 `--` 後會失敗、選項在 `--` 前成功、沒有變更時 exit 1；
  可執行位元用 `--only` 或帶路徑的 commit 都變成 `100644`，照新寫法不帶路徑 commit 才是 `100755`。
- **`v2-menu-open` 訊息**：兩個時區錯誤的測試樣本都只出一則 `v2-menu-open`，訊息含兩個取時間的指令；其他 frontmatter 測試結果不變。
- **工具清單建議**：用合成資料測同步 plugin 形式、`anthropic-skills:` 形式與沒有本體的副本三種情況；在一台開發機實跑 `--tools --all-projects`，建議停用從 62 項降到 52 項，
  同名重複從 12 組變成 21 組，CT skill 的副本沒有一項留在建議表。
- **熱區數法（刪掉 `pinned_items` 之後）**：沿用 6.15.0 的三組合成熱區，原本靠 `pinned_items` 保留的單據改寫在待處理事項，結果照舊被豁免；`todo` 裡出現 `pinned_items` 字樣後面的單據不再被豁免。
  bash、pwsh 7、Windows PowerShell 5.1 三種結果都和預期相同。

### Known unverified

1. 收工封存（S1）沒有在真實塔台跑過：只用合成狀態檔照規則跑過一次；真實塔台第一次收工時，舊的長〈立即待辦〉怎麼折成一行摘要（例如同一個 session 跨日的紀錄）沒有實測。
2. 「需要使用者動手」題型沒有在真實 Worker 實跑：BAT 問答通道送沒有選項的題、塔台轉成 `A-n` 再答覆 Worker 的整段流程都沒有實機跑過。
3. 〈允許的連帶修改〉沒有在真實工單用過：Worker 依條件改範圍外的檔、在回報列出的做法只寫在規則裡。
4. 塔台讀取預算的提示沒有在真實塔台開工時印過：只量了一個專案的兩個熱檔大小（狀態檔低於 200 KB、決策日誌超過 400 KB），開工面板實際印出提示沒有實跑。
5. 照抄的自檢指令只在 Windows 上實跑；macOS／Linux 那一列沒有實跑。

6.15.0 的兩項（熱區數量提醒沒有在上千張工單的專案實跑、`RECOVERY_PENDING`「回答後只重派一次」沒有實機遇過）本版都沒有改，仍照 `[6.15.0]` 段落；
6.14.0 的九項與 6.13.0、6.12.0、6.11.0 的已知未驗也照舊。

## 6.15.0 <small>2026-12-27</small> {#v6-15-0}


> **MINOR：熱區工單太多時，塔台開工與收尾會提醒你執行 `*archive`（新設定鍵 `archive_hint_threshold`，預設 300）；熱區工單的數法與 `ABANDONED` 的歸檔一併修正，另有四項小修。**
> 之前只有 `*sync` 結束時會提示歸檔候選，而且 `auto_archive_prompt` 預設關閉。日常以派工、收單為主、很少跑 `*sync` 的專案，`_ct-workorders/` 會在沒有提醒的情況下累積到上千張，塔台、Worker 與 BAT 面板讀取都變慢。
> 本版依公開 issue #3 的建議：熱區工單多於門檻、其中可歸檔的也夠多時，開工面板與 `*clear`／收工 清單各印一行建議，不自動執行、不打斷手上的事。數熱區工單時加上帶前綴的工單、不再算報告附檔；`ABANDONED` 的工單之前永遠不會被歸檔，本版補上。
> 四項小修：BAT 的 Recovery 提示回答後重派仍被擋時改成停下並說明怎麼做；`bmad7` adapter 的兩處說法照上游 7.3.0 改正；pstack adapter 一個被截斷的值；`*insights sessions` 報告範本補「未計價」一行。
> **從 6.14.0 只換 skill 檔**：不需要遷移；新設定鍵不寫就用預設 `300`，不想要提醒時設 `0`。**需要的 BAT**：與 6.14.0 相同，不必升級。
> **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.14.0 相同；狀態檔格式、命令、工單欄位都不變。
> **plugin**：6.15.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.15.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.15.0`（Latest）；6.14.0 成為上一個穩定版，Release `ct-v6.14.0` 仍可下載。

### 升級說明

**從 `6.14.0` 升級**：只換 skill 檔案，不需要遷移；`ct_version` 在下一次寫入時自動變成 `"6.15.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。內容有改的是 `control-tower`（`references/archive-system.md`、`references/memory-protocol.md`、
  `references/session-wrapup.md`、`references/tower-config.md`、`references/auto-session.md`、`references/methodology-adapters.md`、`references/adapters/bmad7.yaml`、
  `scripts/validate-adapter.py`、`SKILL.md`；另有範例與版號：`references/work-order-system.md`、`references/work-order-template.md`、`references/version-governance.md`、`references/adapters/bmad.yaml`）、
  `ct-insights`（`references/report-template.md`）與 `ct-help`（`SKILL.md`）；其餘只改版號註解。
- 新設定鍵 `archive_hint_threshold` 不必寫：沒寫時用預設 `300`。已經用 `auto_archive_prompt: off` 關掉 `*sync` 提示的專案，新提醒仍會出現（兩個鍵互不影響）；不想要就設 `archive_hint_threshold: 0`。
- 開工與 `*sync` 數到的熱區工單數可能和之前不同：帶前綴的工單（`<前綴>-T*.md`）算進去，報告附檔不算。`ABANDONED` 的工單在下一次 `*archive` 會成為候選（照 `archive_days`）。
- 熱區本來就超過門檻的專案，升級後第一次開工就會看到提醒；執行 `*archive`（可先 `*archive --dry-run` 看清單）後熱區變小，提醒就不再出現。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.15.0。BAT 不必升級。
- 有用 `ct-adapter-pstack` 的專案一併換成 6.15.0 的 zip（`adapter_version` 0.2.7）。

### Added

- **熱區數量提醒**（依公開 issue #3 的建議）：熱區工單多於 `archive_hint_threshold`（預設 `300`），而且其中可歸檔的有門檻的三分之一以上（預設 `100` 張）時，
  開工的塔台狀態面板在「立即待辦」之前印一行「📦 熱區已有 N 張工單，其中 M 張可歸檔；建議執行 *archive，減少掃描範圍與 token 消耗。」；`*clear`／收工 清單也多一個只提示的項目 W5（收尾時重新數），不影響「可以 clear」「可以收工」。
  - 工單數 N：`_ct-workorders/` 裡的 `T*.md` 與帶前綴的 `<前綴>-T*.md`，只算工單本體（frontmatter `schema_kind` 不是 `workorder` 的報告附檔、沒有 frontmatter 的檔不算）。
  - 可歸檔數 M：照歸檔的既有規則——最終態（`DONE`、`FIXED`、`FAILED`、`ABANDONED`；`PARTIAL` 要先覆核，不算）、完成超過 `archive_days` 天（看 `completed_at`，沒有就看 `created_at`）、
    沒有被進行中工單或塔台狀態檔的起手式、待處理事項、進度快照、`pinned_items` 提到。跨專案工單要看對方，提醒不檢查，所以 M 可能比 `*archive --dry-run` 列出的多一點；確切清單以 `*archive --dry-run` 為準。
  - 一次批次讀完：已結案的工單只讀 frontmatter，只有進行中工單讀全文（找被提到的編號）；規則檔附 bash 與 PowerShell 兩種寫法，Claude Code、Codex、Antigravity CLI 塔台都照得做。
  - 只提醒：不自動執行 `*archive`、不開選單、不寫進待辦清單與 `_tower-state.md`；開工同一個 session 只判斷一次。
- **新設定鍵 `archive_hint_threshold`**：`0`～`10000` 的整數，預設 `300`，`0` = 關閉；照其他設定鍵的三層（session > project > global > 預設）。和 `auto_archive_prompt` 互不影響：
  `auto_archive_prompt` 仍只管 `*sync` 結束時的提示，改一個不會關掉另一個。
- **adapter 檢查**：`validate-adapter.py` 多一個警告（不是錯誤）：沒有加引號的值裡出現「 #」而且 # 後面不是空白（例 `… ### 方法論邊界`）時，YAML 會把 # 之後當成註解、把值截斷而不報錯；警告會指出行號，整個值加引號即可。
  新 adapter 的最小檢查清單也補上這一項。

### Changed

- **熱區工單的數法**：開工時數熱區工單（Startup Protocol 第 4 步）與 `*sync` 第 1 步列工單，都改成和熱區數量提醒同一個數法：加上帶前綴的工單檔（`<前綴>-T*.md`），
  不再把工單的報告附檔（`schema_kind` 不是 `workorder`、或沒有 frontmatter 的 `T*.md`）算成工單。之前只列 `_ct-workorders/T*.md`。
- **BAT 的 Recovery 提示（`RECOVERY_PENDING`）**：使用者回報已回答提示之後，塔台只重派一次；那一次仍被擋就停下、不再重派，並提示：再看一次 BAT 視窗；找不到 Recovery 提示時，結束 BAT 再重開後告訴塔台；
  或自己在 BAT 開 Claude 分頁執行 `/ct-exec <工單 ID>`。之前的規則只寫「不自動重派、不重試」，沒寫回答後仍被擋要怎麼辦。判斷仍只看 exit code。
  BAT 0.8.5-pre.5 起的錯誤訊息會指出提示在第一個 BAT 視窗；「找不到提示時結束 BAT 再重開」適用所有 BAT 版本。
- **`bmad7` adapter 0.2.1 → 0.2.2**（只改說法，路由、狀態對應與測試版本 7.3.0 不變）：
  - bug 修正的路由說明：有票證（附重現步驟）的 bug，Amelia 照 ticket 請求走 `BUILD`；沒有票證、原因不明的 bug 才走 `DEBUG`（先重現、找根因再修）。之前寫成「`DEBUG` 先重現」，和上游 7.3.0 不符。
  - 臨時請求的監看檔名：輸入的 spec 檔在 initiative 資料夾內時，result 檔寫在它旁邊（`spec-<slug>.md` → `spec-<slug>-result.md`）；輸入不在 initiative 資料夾時才是 `<initiative 資料夾>/<slug>-result.md`。之前只寫了後者。
  - 派工摘要與工單範本的範例跟著寫 `adapter 0.2.2`。
- **`*insights sessions` 報告範本**：加一行「未計價：N tokens（模型：…），est_usd 不含這部分」，數字取自報告的未計價模型清單（6.13.0 起的欄位）；照範本寫報告時，不會再只看到 `est_usd` 偏低而不知道原因。腳本沒有改。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.15.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解（`adapter_version` 仍 0.2.4）、
  `ct-adapter-pstack` 版號 6.15.0（`adapter_version` 0.2.7）
- 安裝指南：新增 § 2.89 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查（§ 13 加 `archive_hint_threshold` 一列）

### Fixed

- **`ABANDONED` 的工單可以歸檔了**：塔台收尾時會把「剩餘部分被設計方向淘汰」的工單改成 `ABANDONED`，但歸檔規則的工單最終態沒有列它，這類工單永遠不會成為歸檔候選。
  本版把 `ABANDONED` 加進工單的最終態（`DONE`、`FIXED`、`FAILED`、`ABANDONED`、`PARTIAL`），`*archive` 與熱區數量提醒都照這張表。
- **`ct-adapter-pstack` 0.2.6 → 0.2.7**：`session.hooks` 的 `ct_guard` 沒有加引號，YAML 把「 ###」之後當成註解，讀出來的值停在「…塔台自動加」；本版加引號，值與原意完整一致。adapter 的其他值不變。

### Unchanged

- `*sync` 結束時的歸檔提示（第 10 步）與 `auto_archive_prompt` 的意思、`archive_days`、`*archive` 的流程與豁免都不變（候選只多了 `ABANDONED` 的工單）
- `RECOVERY_PENDING` 的判斷（只看 exit code）、第一次被擋時的提示文字、不自動重派都不變；`Forbidden` 的處理不變
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role` 不變；既有設定鍵的值域與預設、命令、`check-frontmatter.py` 不變
- 方法論轉接契約、`bmad`／`bmad7` 的路由與狀態對應不變；Worker 端 skill（`ct-exec`、`ct-done`）只改版號
- 歷史段落（本檔 `[6.14.0]` 以前的段落、版號表舊列、安裝指南 § 2.88 以前的章節）與「v6.14.0+」等引入標記不改

### 驗證（合成資料與腳本）

- **熱區數量提醒的數法**：用合成熱區照規則檔的兩段指令（bash 版與 PowerShell 版；PowerShell 在 pwsh 7 與 Windows PowerShell 5.1 都跑）實際數過。
  觸發組：356 張工單（含帶 2～4 字前綴的、`ABANDONED`、只有 `created_at` 的、單雙引號與 CRLF、剛好滿 `archive_days` 天的；另有 30 張 `PARTIAL`、40 張剛完成、報告附檔與不合法前綴的檔不算）
  → N=356、M=134（被進行中工單內文與 frontmatter、塔台狀態檔起手式與 `pinned_items` 提到的 21 張扣掉；只在決策日誌段提到的不扣）；
  250 張（120 張可歸檔，另有 80 個報告附檔）→ 不觸發；400 張但只有 99 張可歸檔（另 101 張 `PARTIAL`）→ 不觸發。三種 shell 的結果都和預期相同。
- **adapter 截斷警告**：內建的 `bmad`、`bmad7` 與 `ct-adapter-pstack` 0.2.7 都是 0 個警告；pstack 0.2.6 與一個合成的壞檔都會出警告並指出行號。

### Known unverified

1. 熱區數量提醒沒有在真的大熱區（上千張工單）專案開工時實跑：數法只用合成資料與一個約百張的真實熱區驗過，塔台在真實專案開工時照規則印出提醒、以及上千張時的讀取時間都沒有量過。
2. `RECOVERY_PENDING`「回答後只重派一次、仍被擋就停下」沒有實機遇過（規則是依之前的實際情況補寫的）。

6.14.0 的九項（`bmad7` 的 `FAILED` 列、改檔後才 `blocked` 的重派、BMAD-METHOD 7.0～7.2 專案、Antigravity CLI／Codex 跑 v7、`ORCHESTRATE` 與審查 `high`、外部 tracker、從 v6 遷移的舊 plan、舊的互動 `bmad-build`、v6 多 story 結果不同時的彙總）本版都沒有改，仍照 `[6.14.0]` 段落；
6.13.0、6.12.0、6.11.0 的已知未驗也照舊。

## 6.14.0 <small>2026-12-25</small> {#v6-14-0}


> **MINOR：BMAD-METHOD v7.3.0 對應——`bmad7` 的執行層改派 Amelia（`bmad-agent-dev`）；v6 的 spec 流程一張執行工單可以涵蓋多個 story。**
> BMAD-METHOD 7.3.0 把建置、除錯、重構、測試與審查統一交給開發 agent Amelia，無人值守寫成 `bmad-agent-dev auto`；原本的 `bmad-build`、`bmad-build-auto` 改成「已棄用、仍可叫名稱執行」，
> 建置紀錄改寫成 result 檔（`*-result.md`），`blocked_reason` 改成自由文字，Amelia 預設會自己 commit。本版的 `bmad7` adapter 照 7.3.0 改路由、監看檔、狀態對應與退役名單，
> 並讓 Worker 叫 Amelia 時帶 `workflow.commit=none`，commit 仍由 CT 的規則負責。
> 由 6.14.0-pre.1 定稿：在 BMAD-METHOD 7.3.0 與 6.12.4 的暫存專案以真 Claude Code Worker 跑過（見〈實機驗證〉），依結果補了幾處說明與一個 YAML 值的修正。
> **只影響用方法論轉接的專案**：設了 `methodology: bmad7` 的專案要 BMAD-METHOD 7.3.0；用 v6 `bmad` 的專案路由與狀態對應不變，多了「一張工單多個 story」的寫法；沒用方法論的專案沒有差別。
> **從 6.13.0 只換 skill 檔**：不需要遷移、不需要改設定。**需要的 BAT**：與 6.13.0 相同，不必升級。
> **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.13.0 相同；狀態檔格式、設定鍵、命令、工單欄位都不變。
> **plugin**：6.14.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.14.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.14.0`（Latest）；6.13.0 成為上一個穩定版，Release `ct-v6.13.0` 仍可下載。
> `bmad7.yaml` 0.2.1、`bmad.yaml` 0.2.4；`ct-adapter-pstack` 只改版號（`adapter_version` 仍 0.2.6）。

### 升級說明

**從 `6.13.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.14.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。內容有改的只有 `control-tower`：`references/adapters/bmad7.yaml`、`references/adapters/bmad.yaml`、
  `references/methodology-adapters.md`、`references/work-order-template.md`、`references/work-order-system.md`、`references/auto-session.md`、`SKILL.md`
  （另有版號：`references/version-governance.md`、`references/memory-protocol.md` 的範例值）；其餘 7 個只改版號註解。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.14.0。
- **用 BMAD v7 的專案（`methodology: bmad7`）要 BMAD-METHOD 7.3.0 以上**：Amelia 的 `auto` 7.3.0 才有。還在 7.0～7.2 的專案，先把專案升到 7.3（`bmad setup`），或留在 CT 6.13.0。
  CT 讀的是 `bmad7-guide` 的版號，不是專案實際裝的版本，所以專案停在舊版時 CT 不會自動提醒；請同時把 `bmad7-guide` 換成 7.3.0。
- **v7 專案要設 `active_initiative`**：在 `_bmad/custom/config.user.toml` 的 `[core]` 寫 `active_initiative = "<相對輸出資料夾的容器路徑>"`（BMAD 的個人設定檔，不進版控）。
  沒設時 Amelia 看到的是「no active ticket tree」，result 檔與 `deferred-work.md` 會落在輸出資料夾的根。由你或設定工單設，Worker 不改這個設定。
- **用 v6 的專案**：不必做什麼。已經開好、一張工單一個 story 的執行工單照常可用。
- **BAT**：不必升級。
- **從 `6.14.0-pre.1` 升級**（有裝預覽版的人）：同樣只換 skill 檔；和預覽版不同的只有 `control-tower` 的 `adapters/bmad7.yaml`、`adapters/bmad.yaml`、`methodology-adapters.md`、
  `work-order-system.md`、`work-order-template.md`（下方〈Changed〉標「定稿」的幾項）與各檔版號。

### Added

- **v6 spec 流程的 story 對應規則**（`adapters/bmad.yaml` `workorder` 〈spec 流程的 story 對應〉，唯一權威；`work-order-template.md` 範例 B、`work-order-system.md` 各一句引用）：
  - 一張執行工單可以涵蓋 `<spec-folder>/stories.yaml` 的 1 個以上 story；Worker 對每個 story 各叫一次 `bmad-build <spec-folder> <story-id>`，每個 story 各留一份 `<spec-folder>/stories/<id>-*.md`。
  - 涵蓋哪些 story 記在工單既有的 `methodology.layers.execution.detail`，不新增工單欄位；狀態回寫每個 story 各自做。
  - 自由描述的叫法（產出 `spec-*.md`）只用在不屬於 `stories.yaml` 的工作。
  - CT 不在方法論的產出檔（`SPEC.md`、`stories.yaml`、story spec、`spec-*.md`）加自己的欄位，追蹤資訊只放在 CT 工單；既有專案裡多出的這類鍵當舊資料，不再寫、也不刪。
  - **多個 story 結果不同時的工單狀態**（定稿）：每個 story 先照狀態對應各自判，再彙總——全部 `done` → `DONE`；任一落在 `FAILED` → `FAILED`；其他（有 story 沒做完，含卡住等外部條件或要人決定）→ `PARTIAL`，回報區逐 story 列狀態與阻擋原因。
  - **多個 story 時先 commit 工單**（定稿）：Worker 開工把工單改成 `IN_PROGRESS` 後、第一次叫 `bmad-build` 之前先 commit 工單檔；`bmad-build` 開工要乾淨的 working tree、完成時自己 commit，不先 commit 的話第一個 story 就會停下，或把工單檔夾進上游的 commit。
- **BAT 版號讀法**（`auto-session.md` § 依賴的 BAT 基礎設施）：讀 BAT 安裝目錄 `resources/package.json` 的 `version`，或執行 `bat-terminal.mjs --version`；不要用 `BetterAgentTerminal.exe --version`（不印版號）。只給人看，CT 不據此改變派工。

### Changed

- **`bmad7` 執行層改 Amelia**（`adapters/bmad7.yaml` 0.1.2 → 0.2.1）：`feature`、`bugfix`、`refactor` 的執行層是 `bmad-agent-dev`，無人值守 `bmad-agent-dev auto`；
  `bmad-build`、`bmad-build-auto` 降為已棄用的備用（只在工單明寫時照跑，派工摘要提示已棄用與替代）。`small-change` 的退路改 `bmad-agent-dev`；`test` 的替代改 Amelia 的 `TEST`。
  有票證與重現步驟的 bug，Amelia 走的是 `BUILD`（不是 `DEBUG`）。
- **監看 result 檔**：無人值守時的 `### Autonomous Contract` 改看 `<type>-<slug>-result.md`（不屬於票證的工作是 `<slug>-result.md`），同時認舊的 `*-plan.md`（從 v6 遷移的專案仍寫 `story-<slug>-plan.md`）；
  結束狀態看 result 檔的 `status`（`ready-for-dev`／`built`／`blocked`）與收尾的五鍵 JSON 摘要。
  明寫舊 `bmad-build-auto` 的工單（定稿）：7.3.0 下它的 plan 也取 `tickets.py find` 給的路徑，所以票證工作同樣寫 `*-result.md`（已有舊 `*-plan.md` 時沿用）；回報區的五鍵 JSON 與 `## Verification & AC Proof` 兩項寫「不適用」（舊 build 沒有）。
- **狀態對應**：Amelia 的 `blocked_reason` 是自由文字 → 工單 `BLOCKED`（CT 認不出的原因也是 `BLOCKED`）；修正後檢查仍紅、根因沒解 → `FAILED`。舊 `bmad-build-auto` 的 17 種固定原因照舊對應。
  回報項目拿掉 `route`，加上 result 檔路徑、實際跑的審查等級（`review`）與 `review_model`、JSON 摘要的 `unverified_risks`、標 `NOT VERIFIED` 的項目；`commit=none` 時列未提交的檔。
  `FAILED` 那一列在驗收時沒有觸發（定稿時在 adapter 註明，見 Known unverified 1）。
- **commit 與審查**：Worker 叫 Amelia 時帶 `workflow.commit=none`（Amelia 預設會自己本機 commit），由 CT 的 commit 規則只提交工單範圍內的檔；
  無人值守的 `bmad-code-review` 沒有明說要修時帶 `workflow.fixes=handoff`（只報告、不改程式）。`bmad-code-review` 的深度改寫成 `low`／`medium`／`high`（預設 `medium`）。
  審的是 commit 或 range 而不是票證時（定稿），上游不寫 `## Code Review` 區塊，回報區照抄發現；defer 的項目寫在 `{initiative_folder}/deferred-work.md`。
  叫 `medium`／`high` 審查前（定稿），Worker 不要自己先讀上游的審查協定檔（`review-two-pass.md`、`review-high-protocol.md`），上游要求那兩份只交給全新的審查子代理。
- **Amelia 的停止條件**寫進 adapter：目前分支是 `main`／`master` 且呼叫端沒有明確同意、要改的檔有預期外的未提交變更、票證已 `done`、`hitl` 票證；互動時問人（yolo 下改問塔台），`auto` 時回 `blocked`。
  與要改的檔無關的未提交檔不會讓 Amelia 停（舊 build 要求整個 working tree 乾淨）。
- **`active_initiative`**（定稿）：`bmad7.yaml` `worker.requires.setup` 寫明 v7 執行層工單的專案要設；`work-order-system.md` § 方法論的派發規則 加一句，塔台派 v7 執行層工單前確認，沒設就請使用者先設。
- **重派**：塔台重派前清掉 `blocked`（`tickets.py mark <ref> draft`、只提交那個檔）的流程不變；定稿時在 adapter 註明 Amelia 在改檔前 `blocked` 的情況已實測——重派後沿用 draft 的 result 檔、`baseline_revision` 重新取，審查範圍只含本單的 commit。
- **子代理**：Amelia 直接建置不需要子代理；`review=medium`／`high` 與 `ORCHESTRATE` 才開。只有舊 `bmad-build-auto` 沒有同步子代理會 `blocked`。`ORCHESTRATE` 會自建整合分支與 worktree，工單沒寫就不用。
- **退役與棄用名單**：照 BMAD-METHOD 7.3.0 五份 `retired.toml` 重新核對：新增 `bmad-ingest`（→ `bmad-distill`）、`bmad-qa-generate-e2e-tests`（→ Amelia 的 `TEST`）；
  `bmad-quick-dev`、`bmad-dev-auto` 由「改名」改列「已移除」（替代 `bmad-agent-dev`／`bmad-agent-dev auto`）；`bmad-build`、`bmad-build-auto` 列「已棄用」；`bmad-distillator` 的替代改 `bmad-distill` 或 `bmad-shard-pro`；其他替代說明裡的 `bmad-build` 改成 Amelia。
  上游的棄用提示由 skill 自己輸出一行（`bmad-build` 在開頭、`bmad-build-auto` 在收尾摘要）。
- **版本範圍**：`bmad7` 的 `version_range` 改 `>=7.3.0 <8.0.0`、`tested_version` 7.3.0（tag `v7.3.0`；定稿時依實機驗收成立）；`detection.min_version` 7.3.0。
- **其他 `bmad7` 細節**：產物補 `brainstorm-<topic>/ideas.md`、`distill-sources/`、`notes/`；`tickets.py` 的行號更新到 7.3.0（`mark` 指令語法不變，`--baseline` 只是可選）；
  `bmad-project-context` 改成維護整份精簡的 `AGENTS.md`；plugin probe 的「還沒上架」註解改正。
- **`methodology-adapters.md`**：§ 抽換 R-1～R-6 不變；`required_when` 的例子加 Amelia；§ 降級加〈已知限制〉一句（有 guide 的 adapter 比對的是 guide 版號）；
  § 散布與搜尋順序 補一句後果（定稿）：`methodology_adapters_path` 照 `<path>/<id>/adapter.yaml` 找不到時不報錯、繼續往下找，最後落到目前安裝的 CT 內建 adapter，派工摘要的來源欄會是「內建」——驗收新版或改過的 adapter 時要看來源欄。版本歷史加兩列。
- **`work-order-system.md`**：派工摘要範例改成 Amelia 與 adapter 0.2.1；派工摘要的來源值加「專案本地（methodology_adapters_path）」（定稿）。**`work-order-template.md`** 範例 D 改成 Amelia、範例 B 加多 story 的狀態彙總一句；v6 的其他範例不改。
- **`control-tower/SKILL.md`** 的 `--close-worker`（隔離收單、重派前回收）與 `--answer` 摘要寫出 `--notify-id "$BAT_TERMINAL_ID"` 等必帶參數，不再用「…」省略（摘要仍標 non-authoritative）。
- `adapters/bmad.yaml` 0.2.2 → 0.2.4（story 對應規則、交接說明、多 story 的狀態彙總與先 commit 工單、`status_mapping` 一行引用註解；路由、狀態對應與 `tested_version` 6.12.4 不變）
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.14.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.14.0（`adapter_version` 仍 0.2.6）；條文裡「v6.14.0-pre.1 起」等引入標記改寫成 v6.14.0
- 安裝指南：新增 § 2.88 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Fixed

- `bmad7.yaml` 的 `status_mapping.required_report` 有一項「result 檔 `## Verification & AC Proof` 中標 `NOT VERIFIED` 的項目」沒有加引號，YAML 把 `##` 之後當成註解，讀出來的值只剩「result 檔」；定稿時加上引號（6.14.0-pre.1 有這個問題，6.13.0 以前沒有這一項）。

### Unchanged

- `methodology: auto` 仍永遠不會解析成 `bmad7`；v7 專案保護（R-4、R-5）與 v6／v7 標記不變（v7 標記在 7.3.0 仍有效）
- v6 `bmad` 的路由、狀態對應、`auto` 解析、`version_range` 與 `tested_version`（6.12.4）不變
- 方法論轉接契約仍 `ct-methodology-adapter/v1`、沒有新欄位；`validate-adapter.py` 不變
- 塔台收單回寫 BMAD 票證 `done` 的流程（先 `find` 確認 `built`、`mark … done`、只提交那個檔）與重派前清掉 `blocked` 的流程不變
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role` 不變；設定鍵與預設值、命令、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- 歷史段落（本檔 `[6.14.0-pre.1]` 以前的段落、版號表舊列、安裝指南 § 2.87 以前的章節）與「v6.13.0+」等引入標記不改

### 實機驗證（已驗證）

在 BMAD-METHOD 7.3.0 與 6.12.4 的暫存專案（各自在專案內安裝、跑過 `bmad setup`、開 feature 分支），由塔台以 BAT 派真的 Claude Code Worker；CT 的 adapter 經 `methodology_adapters_path` 載入，派工摘要的來源欄都是「專案本地」。

- **Amelia `auto` 跑到 `built`**：`bmad-agent-dev auto ticket <ref> commit=none` 實作一個 story 與測試，result 檔 `status: built`、五鍵 JSON 摘要齊全；Worker 照狀態對應判 `DONE`，回報項目沒有缺。
- **`commit=none` 被遵守**：Worker 叫 Amelia 時帶 `--set workflow.commit=none`，Amelia 沒有 commit；`baseline_revision..HEAD` 只有 Worker 照 CT 規則做的 commit（只含工單範圍內的檔）。
- **審查 `medium`／`low`**：預設 `medium` 開 1 個全新的審查子代理（唯讀；Claude Code 有時把它轉成背景執行，結果正常交回）；`review=low` 在同一個 session 做兩段式審查、不開子代理。
- **result 檔監看**：Worker 回報的監看檔與 `tickets.py find` 給的 `plan` 相同（`*-result.md`）；result 檔 frontmatter 的 `ticket` 是票證的 entry id（例 `1`），不是 `1.1`，`find 1.1` 照樣找得到。
- **塔台回寫 `done`**：收單時 `tickets.py find` 是 `built` → `mark <ref> done` 成功（輸出的 `plan` 是 result 檔）→ 只提交那個檔，working tree 乾淨；四個票證都照這樣回寫。
- **改檔前 `blocked` → `BLOCKED`**：要改的檔有預期外的未提交修改時，Amelia 在改檔前停下、回 `blocked`，`blocked_reason` 是自由文字；Worker 照兜底規則判 `BLOCKED`、照抄原文，沒有還原或提交那個修改。
  spec 在它的 Boundaries 內做不到時，Amelia 也是在改檔前停下（有票證與重現步驟的 bug 走 `BUILD`），同樣落在 `BLOCKED`。
- **清除後重派**：塔台排除原因，`find` 是 `blocked` → `mark <ref> draft` → 只提交那個檔 → 重派；Amelia 沿用 draft 的 result 檔、重新取 `baseline_revision`，做到 `built`，審查範圍只含本單的 commit。
- **審查 `fixes=handoff`**：無人值守的 `bmad-code-review`（`workflow.interactive=false`、`workflow.fixes=handoff`）審一段 commit range：走 No-code review、程式與測試沒改；審的不是票證，所以沒有寫 `## Code Review` 區塊（沒有 defer，也沒有寫 `deferred-work.md`）。
- **舊 `bmad-build-auto` 照跑**：工單明寫 `bmad-build-auto ticket <ref>`，照跑到收尾、收尾摘要有一行棄用提示，`built` 判 `DONE`；上游的 intent gap 在 yolo 下改成問塔台，經 BAT 提問通道答覆後繼續。
- **v6 一張工單兩個 story**：Worker 開工先 commit 工單，再依序叫 `bmad-build <spec-folder> 1`、`… 2`；產生兩份 `stories/<id>-*.md`、各自 `done`、上游各自 commit；回報區逐 story 列項目，工單照彙總規則判 `DONE`。
- **goal-text**：不屬於 `stories.yaml` 的小修正用自由描述叫 `bmad-build`，產出 `spec-*.md`。
- **不加 CT 欄位**：`SPEC.md`、`stories.yaml` 與兩份 story spec 在收單時和派工前相同（story spec 只有上游範本的鍵，`baseline_revision` 記在 CT 工單）。

### Known unverified

1. `bmad7` 狀態對應「修正後檢查仍紅、根因沒解 → `FAILED`」這一列未實機觸發：要 Amelia 先嘗試修正才會走到；驗收時 spec 在 Boundaries 內做不到，Amelia 改檔前就 `blocked`，落在兜底 `BLOCKED`（已實測）。
2. Amelia 改檔之後才 `blocked` 時的重派：result 檔已有 `baseline_revision`，`mark … draft` 會保留它，重派後審查範圍是否多含其他工單的 commit 沒有實測（改檔前 `blocked` 的重派已實測）。
3. BMAD-METHOD 7.0～7.2 的專案：CT 讀的是 `bmad7-guide` 的版號，專案停在舊版時不會提醒，Amelia 的 `auto` 叫不到時會怎樣沒有實測。
4. Antigravity CLI 跑 `bmad7` 的執行與審查層、Codex Worker 跑 v7 skill：沒有實測（驗收只用 Claude Code Worker）。
5. Amelia 的 `ORCHESTRATE` 與審查深度 `high`：沒有在 CT 工單內跑過（`ORCHESTRATE` 工單沒寫就不用）。
6. 票證放在外部 tracker（Sofia 推到 GitHub Issues、Jira 等）的 v7 專案：沒有在 7.3.0 跑過（塔台回寫會以 exit `2` 結束、要在 tracker 上改，是 7.2.1 時以腳本驗的）。
7. 從 v6 遷移、仍寫舊 `story-<slug>-plan.md` 的專案：`tickets.py find`／`mark` 認得舊檔名（以腳本實測），Amelia 在舊 plan 上續跑沒有以真 Worker 跑過。
8. 舊的互動 `bmad-build` 在 7.3.0：沒有重測（驗收只跑了 `bmad-build-auto`）。
9. v6 一張工單多個 story、結果不同時的工單狀態彙總（有 story 沒做完 → `PARTIAL`、任一 `FAILED` → `FAILED`）：只照規則紙上核對；驗收時兩個 story 都 `done`，只跑到「全部 `done` → `DONE`」。

6.14.0-pre.1 的九項：Amelia `auto` 跑完、`commit=none`、`fixes=handoff`、審查 `low`／`medium`、result 檔監看、塔台回寫與重派前清除、v6 多 story 已實測，移到〈實機驗證〉；
7.0～7.2 專案、Antigravity CLI／Codex 照列（3、4）；舊 `bmad-build*` 拆成已實測的 `bmad-build-auto` 與未重測的互動 `bmad-build`（8）；從 v6 遷移的舊 plan 名改列 7。
6.13.0 的已知未驗（Fable、Haiku 的 API 額度 Worker 係數）、6.12.0 的五項與 6.11.0 的已知未驗本版都沒有改，仍照各自的段落。

## 6.13.0 <small>2026-12-24</small> {#v6-13-0}


> **MINOR：`*insights sessions` 的計價報告更清楚、Haiku 5.5 依 prompt 長度分段計價，API 額度 Worker 的模型係數補上 Fable 與 Haiku。**
> 之前價目表沒有的模型只會算進 `unpriced_tokens`，整段都是這種模型時估算花費顯示 `0.0`，看起來像沒有花費；本版在報告裡列出是哪些模型、各多少 token，塔台與其他 session 的合計也帶 `unpriced_tokens`。
> Haiku 5.5 的官方價格依 prompt 長度分兩段（超過 100,000 token 的 request 全部用較高的價），之前一律用低價估算；本版逐 request 判定。
> API 額度 Worker 的模型係數之前只分 Sonnet 0.5、其他 1，塔台指定 Fable 時預算會少一半、指定 Haiku 時多約 40 倍；本版改成 Fable 2、Haiku 0.025、Sonnet 0.5、其他 1，下限 USD 1 照舊適用所有模型。
> **規則變更只有 API 額度 Worker 的模型係數**（以及依規則重算的預算表）；預設模型仍跟工作區設定，沒有指定模型時一律以 Opus 計，所以沒有個別指定模型的塔台行為不變。
> **從 6.12.1 只換 skill 檔**：不需要遷移、不需要改設定。
> **需要的 BAT**：與 6.12.1 相同，不必升級。契約版本不變：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.12.1 相同。
> **plugin**：6.13.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.13.0），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.13.0`（Latest）；6.12.1 成為上一個穩定版，Release `ct-v6.12.1` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.12.1` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.13.0"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。內容有改的是 `ct-insights`（`scripts/ct-session-stats.py`、`scripts/pricing.json`、`references/analysis-rules.md`）
  與 `control-tower`（`references/auto-session.md` § API 額度 Worker；另有版號：`SKILL.md`、`references/version-governance.md`、`references/memory-protocol.md` 的範例值、`adapters/bmad.yaml` 的註解），其餘 6 個只改版號註解。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.13.0。
- BAT 不必升級。
- 換版後，`*insights sessions` 對已經存在的 session 也照新規則計價：有 Haiku 5.5 長 prompt request 的 session 估算花費會變高；其他 session 的數字不變。
- 自己用 `--pricing` 指定的舊價目檔（`ct-session-stats-pricing/0.1`）照樣可以讀，只是不分段。

### Added

- **未計價模型清單**（`*insights sessions`）：報告加 `source.unpriced_models`，列出價目表沒有的模型 id 與各自的 token 數（多的在前；沒有未計價時是空清單，價目表讀不到時是 `null`）。
  `tower_usage`、`other_usage` 也加 `unpriced_tokens`（每張工單與每個 session 本來就有）。文字輸出在有未計價時多一行「N tokens 未計價（模型：…），est_usd 不含這部分」。
  只新增欄位，既有欄位的名稱與意思都不變；報告與快照的格式版本不變。
- **Haiku 5.5 長 prompt 分段計價**：價目表的模型可以帶選用的長 prompt 價（`long_context`），目前只有 Claude Haiku 5.5：prompt 超過 100,000 token 的 request 用 0.50、2.50、0.05、0.625、1
  （USD／百萬 token，依序 input、output、快取讀取、快取寫入 5 分鐘、快取寫入 1 小時），否則照舊 0.10、0.50、0.01、0.125、0.20。
  prompt 長度 = input＋快取讀取＋快取寫入（不含 output），逐 request 判定，剛好 100,000 不算超過；超過時那個 request 的全部 token 都用長 prompt 價。價格取自官方 pricing 頁。

### Changed

- **API 額度 Worker 的模型係數**（`auto-session.md` § API 額度 Worker）：塔台個別指定模型時，依序看模型 id：含 `fable` → 2、含 `haiku` → 0.025、含 `sonnet` → 0.5、其他（含 Opus、沒有指定）→ 1。
  依據是各模型對 Opus 的價格比。本單預算低於 USD 1 時一律用 USD 1（所有模型同一個下限；Haiku 的四個類型都會落在下限）。沒有指定模型時照舊以 Opus 計。
- **預算表依規則重算**：照「每次發 MINOR 前重算」的規定，用 BAT 使用資料 2026-11-24～2026-12-22（288 張工單）重算 Opus 等價 USD：合併工單 3.27、docs 3.92 不變，
  bugfix 11.39 → 11.27、implementation 14.97 → 15.21。表格補 Sonnet、Fable、Haiku 欄（Fable：6.54、7.84、22.54、30.42；Haiku 都是 USD 1），並寫明重算方法。
- **價目表格式**：`ct-insights/scripts/pricing.json` 的 `schema` 改成 `ct-session-stats-pricing/0.2`（多了選用的 `long_context`），`as_of` 改成 2026-12-24；
  Haiku 5.5 那行說明改成「已分段（逐 request 判定）」。其他模型的價格不變。舊的 `0.1` 價目檔仍可讀。
- `ct-insights/references/analysis-rules.md`：補新欄位的讀法（〈未計價 token〉）與分段規則（〈長 prompt 分段〉）。
- 測試：新增未計價清單（含整段都未計價）、`tower_usage`／`other_usage` 的 `unpriced_tokens`、Haiku 剛好 100,000 與 100,001、以快取撐過門檻、舊價目檔仍可讀且不分段的測試；`as_of` 斷言跟著改（測試不在 zip 裡）。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.13.0 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.13.0（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：新增 § 2.87 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- API 額度 Worker 的其他規則：判斷表、能力偵測、派工參數、BAT 拒絕的處理、預設模型（跟工作區設定，CT 讀不到時以 Opus 計）、覆寫下限 USD 1 都不變
- 模型比對仍是完全比對；不在價目表的模型照舊計入 `unpriced_tokens`（現在另外列出是哪些模型）
- `*insights sessions` 的命令、參數、exit code、隱私自檢、歸屬規則不變；報告 `ct-session-stats-report/0.1`、快照 `ct-session-stats-snapshot/0.2`、腳本版本 `0.2.0` 不變
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role` 不變；設定鍵與預設值、命令、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- 方法論轉接不變（adapter 只改版號註解）；Worker 端 skill 只改版號
- 歷史段落（本檔 `[6.12.1]` 以前的段落、版號表舊列、安裝指南 § 2.86 以前的章節）與「v6.12.0+」等引入標記不改

### 實機驗證（已驗證）

- **5.6 的模型字串**（6.12.1 的 Known unverified 1）：本機 session 紀錄寫的是不帶日期的 `claude-opus-5-6`，6.12.1 起的價目表照完全比對就認得，統計 `unpriced_tokens` 是 0。
  Sonnet 5.6 的字串本機還沒出現，照同一個規則推論是 `claude-sonnet-5-6`。
- **Haiku 5.5 長 prompt 分段**：本機真實紀錄裡有 48 個 Haiku 5.5 request 的 prompt 超過 100,000（3 個專案目錄）。同一批資料用 6.12.1 與 6.13.0 各跑一次，
  估算花費的差額（USD 1.7167）與逐 request 另外手算「長 prompt 價減標準價」的結果（USD 1.7163）相同（差在每個 session 的四捨五入），未計價 token 兩版相同。

### Known unverified

1. Fable、Haiku 的 API 額度 Worker 係數：只依官方價格比與紙上核對，沒有實機派過 Fable 或 Haiku 的 API Worker；實際花費與預算的比例（尤其 Haiku 長 prompt 時）沒有量過。

6.12.0 的五項（包裝程式延後關分頁、額度真的用完、`auth-token` 以真 BAT 端對端、包裝程式代送的其他原因、`ask` 模式與期末放寬）本版沒有改，仍照 `[6.12.0]` 段落；6.11.0 的已知未驗也照舊。

## 6.12.1 <small>2026-12-22</small> {#v6-12-1}


> **PATCH：只更新 `*insights sessions` 的價目資料。** Claude Opus 5.6、Sonnet 5.6 已上市，Claude Code 的 `opus`／`sonnet` 別名也已指向它們；
> 6.12.0 的價目表沒有這些模型，`*insights sessions` 會把它們的 token 記成未計價（`unpriced_tokens`），整段都未計價時估算花費顯示 `0.0`。
> 本版在價目表補上 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5 四個模型，價格取自 Anthropic 官方 pricing 頁。
> **規則、契約、設定鍵、命令都不變**：估算程式、模型比對方式、API 額度 Worker 的預算表與模型係數都沒有改。
> **從 6.12.0 只換 skill 檔**：實際只有 `ct-insights` 的內容變了，其餘 7 個 skill 只改版號；照例 8 個一起換。
> **需要的 BAT**：與 6.12.0 相同，不必升級。契約版本不變：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.12.0 相同。
> **plugin**：6.12.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.12.1），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.12.1`（Latest）；6.12.0 成為上一個穩定版，Release `ct-v6.12.0` 仍可下載。
> `bmad.yaml` 0.2.2、`bmad7.yaml` 0.1.2、`ct-adapter-pstack` 0.2.6 都只改版號（`bmad7.yaml` 不必改）。

### 升級說明

**從 `6.12.0` 升級**：只換 skill 檔案，不需要遷移，不需要改設定；`ct_version` 在下一次寫入時自動變成 `"6.12.1"`。

- 8 個 skill 建議一起換（8 個 `SKILL.md` 版本註解都變了）。內容有改的只有 `ct-insights`（`scripts/pricing.json`、`references/analysis-rules.md`）；
  `control-tower` 只改版號（`SKILL.md`、`references/version-governance.md`、`references/memory-protocol.md` 的範例值、`adapters/bmad.yaml` 的註解），其餘 6 個只改版號註解。
- Claude Code、Codex、Antigravity CLI 端照舊換各自 skill 目錄裡的 8 個 skill；plugin 使用者升到 `ct@control-tower` 6.12.1。
- BAT 不必升級。
- 換版後，`*insights sessions` 對已經存在的 session 也會重新計價：之前算成未計價的 Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5 session 會有估算花費。

### Changed

- **價目表加 4 個模型**（`ct-insights/scripts/pricing.json`；USD／百萬 token，依序 input、output、快取讀取、快取寫入 5 分鐘、快取寫入 1 小時）：
  - Claude Opus 5.6（`claude-opus-5-6`）：4、20、0.20、5、8（與 Opus 5.5 同價）
  - Claude Sonnet 5.6（`claude-sonnet-5-6`）：2、10、0.10、2.50、4
  - Claude Fable 5.2（`claude-fable-5-2`）：8、40、0.20、10、16
  - Claude Sonnet 5.5（`claude-sonnet-5-5`）：2、10、0.10、2.50、4（之前也沒有列）

  現有三筆（Opus 5.5、Fable 5.1、Haiku 5.5）的值不變。同家族新版排在前面。
- **價目來源與日期**：`source` 改指官方 pricing 頁（`platform.claude.com/docs/en/about-claude/pricing`），並註明與 Claude Code 2.1.354 內附 claude-api skill 的價目表對照一致；`as_of` 改成 2026-12-22。
- **價目說明（notes）**：保留快取寫入倍率（5 分鐘 1.25 倍、1 小時 2 倍）與 Haiku 5.5 不分段兩行；新增快取讀取倍率（Opus 5.5／5.6 與 Sonnet 5.5／5.6 是 input 的 0.05 倍、Fable 5.1／5.2 是 0.025 倍、其他 0.1 倍），
  與「除 Haiku 5.5 外，現行模型 1M context 全段標準價（沒有長 context 加價）」。
- `ct-insights/references/analysis-rules.md`〈已知限制〉加一句：新模型上市（或預設模型換代）時要補 `pricing.json`，否則該模型的 token 計入 `unpriced_tokens`、不計價。
- 測試：`*insights sessions` 的測試改用新的 `as_of`，並新增以 Opus 5.6、Sonnet 5.6 session 用預設價目表估算的測試（未計價 0、估算金額與手算相同），以及四個新模型兩種快取寫入的計價測試（測試不在 zip 裡）。
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.12.1 列）、`memory-protocol.md` 的 `ct_version` 範例值、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.12.1（`adapter_version` 不變：bmad 0.2.2、pstack 0.2.6）
- 安裝指南：新增 § 2.86 本版變更；§ 1、§ 4.1、§ 4.3 版號；§ 13、§ 14 依本版逐列檢查

### Unchanged

- **API 額度 Worker 的預算表與模型係數**（`auto-session.md` § API 額度 Worker）：Sonnet 5.6 的五項價格正好都是 Opus 5.6 的一半，「Opus 1、Sonnet 0.5」的係數照樣成立；
  Opus 5.6 與 Opus 5.5 同價，以 Opus 等價 USD 訂的預算表不用重算。
- **模型比對仍是完全比對**：session 紀錄裡的模型字串要與價目表的 id 完全相同才計價，不做前綴或別名對應；不在價目表的模型照舊計入 `unpriced_tokens`。
- 估算程式 `ct-session-stats.py`、價目表格式（`schema` 仍是 `ct-session-stats-pricing/0.1`）、`*insights sessions` 的輸出欄位不變
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`；`inbox_features` 的值、`--set-role` 不變；設定鍵與預設值、命令、`check-frontmatter.py` 的檢查項目、問題代碼與 exit code 不變
- 方法論轉接不變（adapter 只改版號註解）；Worker 端 skill 只改版號
- 歷史段落（本檔 `[6.12.0]` 以前的段落、版號表舊列、安裝指南 § 2.85 以前的章節）與「v6.12.0+」等引入標記不改

### Known unverified

1. 本機還沒有 Opus 5.6、Sonnet 5.6 的 session，session 紀錄實際寫入的模型字串沒有實測：依官方文件（5.x 只有不帶日期的 id）與過去 session 都寫不帶日期的 API id 推論是 `claude-opus-5-6`、`claude-sonnet-5-6`；若出現其他寫法，那些 token 會計入 `unpriced_tokens`。

6.12.0 的五項（包裝程式延後關分頁、額度真的用完、`auth-token` 以真 BAT 端對端、包裝程式代送的其他原因、`ask` 模式與期末放寬）本版沒有改，仍照 `[6.12.0]` 段落；6.11.0 的已知未驗也照舊。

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

:::

## 延伸閱讀 {#further-reading}

- CT `CHANGELOG.md`（共 96 個版本；本頁列最近 10 版）
- CT `version-governance.md` § 歷史版號表
- [演進史](./evolution)：更早的 86 版與九個世代

Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
