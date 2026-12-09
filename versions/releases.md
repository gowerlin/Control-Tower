---
title: 更版紀錄
description: BMad Control Tower 近 10 版的更版紀錄（最新 v6.8.1），更早的版本見演進史。
---

<!-- 本頁由 scripts/sync-ct-release.mjs 從 CT CHANGELOG 產生，請勿手改；要改內容請改來源後重跑。 -->

# 更版紀錄

目前版本 **v6.8.1**（2026-12-09）。這裡列出最近 10 版的完整紀錄，最新的在最上面；更早的 76 版（v2.1.1 ～ v6.1.1）請看[演進史](./evolution)。

本頁只列正式版。預發行版的改動已彙整在對應正式版的段落：v6.0.0-pre.1 ～ v6.0.0-rc.1（14 版）彙整在 v6.0.0，逐版說明保留在「實驗功能」的[預發行專章](../preview/methodology-adapters)作為歷史參考；v6.1.0-pre.1（1 版）彙整在 v6.1.0；v6.2.0-pre.1 ～ v6.2.0-pre.2（2 版）彙整在 v6.2.0；v6.3.0-pre.1 ～ v6.3.0-pre.3（3 版）彙整在 v6.3.0；v6.4.0-pre.1 ～ v6.4.0-pre.2（2 版）彙整在 v6.4.0；v6.5.0-pre.1 ～ v6.5.0-pre.2（2 版）彙整在 v6.5.0；v6.6.0-pre.1 ～ v6.6.0-pre.2（2 版）彙整在 v6.6.0；v6.7.0-pre.1 ～ v6.7.0-pre.4（4 版）彙整在 v6.7.0；v6.8.0-pre.1（1 版）彙整在 v6.8.0。

::: tip 摘要不具權威
本頁照錄 CT 的 CHANGELOG，只拿掉工單、決策、驗收回函等內部編號與出處註記。規則的權威定義在 CT 各 skill 與 references，兩者有出入時以 CT 本體為準。
:::

::: v-pre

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

## 6.5.1 <small>2026-11-30</small> {#v6-5-1}


> **收窄「寫好 `menu_open` 到選單開出來」的空窗。** 塔台暫停開原生選單前，會在 `_tower-state.md` 寫 `menu_open`，讓 BAT 知道待辦分頁的回答屬於這個選單。
> 如果寫完 `menu_open` 之後又跑了自檢等工具呼叫，選單要等十幾秒才開出來；使用者在這段時間從待辦分頁送出回答，BAT 還沒看到選單，回答就變成排隊訊息，使用者得在選單裡再選一次。
> 本版把寫入順序改成**建議**的兩步：先寫 `awaiting_user` 並自檢，再用另一個 Edit 加 `menu_open`，下一個動作就開選單。沒照這個順序寫不算違規。
> 另外寫明 BAT 0.8.2-pre.1（預覽版）起，選單開出來之前送出的回答在哪些條件下會先保留、等選單開出來再送。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變；沒有新設定鍵或命令。
> **需要的 BAT**：最低版本不變（契約 v2 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）。
> 選單開出來之前的回答要保留，需要 BAT `0.8.2-pre.1`（預覽版），屬選用；較舊的 BAT 照舊運作。
> **plugin**：6.5.1 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.5.1），只有 Claude Code 與 Codex 的 plugin；agy 用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.5.1`（Latest）；6.5.0 成為上一個穩定版，Release `ct-v6.5.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.2、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.5.0` 升級**：只換 skill 檔案；沒有新設定鍵、新的 frontmatter 欄位或新命令，舊工單與 `_tower-state.md` 照常，`ct_version` 在下一次寫入時自動變成 `"6.5.1"`。

- 建議 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md`、`yolo-mode.md`、`SKILL.md`）與 `ct-help`；其餘 6 個只改版號。
- 有裝 agy 端的人，三端（Claude Code、Codex、agy）各換一次。
- 新規則從換版後新開的 session 起生效；已開著的塔台仍照 6.5.0 寫法，兩種寫法 BAT 都讀得懂。
- 不用升級 BAT 也能用：BAT 比 `0.8.2-pre.1` 舊時，選單開出來之前送出的回答照舊變成排隊訊息，塔台收到時當成一般回答處理。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.5.1（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

### Changed

- **`menu_open` 的建議寫入順序**（`memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉的 `menu_open` 第 1 點，定位是建議）：
  1. 寫 `awaiting_user`（有工單時同時寫該工單的 `waiting_user`），然後對寫過的檔跑 `check-frontmatter.py`
  2. 用另一個 Edit 在 `awaiting_user` 正後方加 `menu_open`
  3. 下一個動作就是開原生選單，中間不跑任何工具呼叫；自檢、讀檔、指令都排在第 2 步之前
  - 第 2 步之後不跑自檢；選單回來後清掉 `menu_open` 的那次寫入照常自檢，commit 前的自檢也照舊（§ YAML frontmatter 字串寫法與寫入後自檢、`SKILL.md` 啟動第 8 點各補一句例外）
  - 取代 6.4.0 的「新增的 `U-n` 和 `menu_open` 用一個 Edit 寫完」。「寫在 `awaiting_user` 正後方」與「分幾個 Edit 時 `menu_open` 最後寫、最先清」不變；兩步寫法本來就符合這條
  - 「同一次寫入」的說法改成「開選單前的最後一次寫入」，意思不變：`menu_open` 只出現在開選單前那次寫入的結果裡，之後任何一次寫入都不寫
  - 理由：寫 `menu_open` 和開選單之間只要有工具呼叫，空窗就會拉長（實例 19 秒）；模型產生選單呼叫本身也要幾秒，所以空窗會縮短，但不會完全消失
  - 〈暫停的提問方式〉第 1 點、`SKILL.md` 的暫停摘要、`yolo-mode.md` 的斷點說明同步改成兩步寫法
- **〈競態〉補上選單開出來之前送出的回答**：BAT 0.8.2-pre.1 起，以下條件都成立時，BAT 先保留回答，等選單開出來再代按 Esc、送出：
  1. 回答的是 `U-n`，而且題號在 `menu_open.ids` 裡（`A-n`、不在 `ids` 裡的 `U-n`、`menu_open` 有任何一筆無效時，照舊直接送出）
  2. 塔台這一回合還在進行（回合結束都沒開選單時照常送出；回合中 60 秒完全沒有輸出也當成回合結束）
  3. `opened_at` 在 5 分鐘內（超過就照常送出；之後選單才開時 BAT 判定為過期，不代按 Esc）
  - Claude Code 與 Antigravity CLI 塔台都適用，塔台不需要做任何 agy 專屬設定
  - 條件不成立或 BAT 較舊時，回答直接寫進終端、變成排隊訊息；塔台當成一般回答處理，使用者已在選單裡答過同一筆時照「晚到的那一行」處理，沒答到的題不重開
- ct-help 的 BAT 版本說明加一句：BAT 0.8.2-pre.1 會保留選單開出來之前送出的回答（選用）
- 版號：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.5.1 列）、`methodology-adapters.md` 版本歷史（加 6.5.1 列，契約不變）、
  `memory-protocol.md` 的 `ct_version` 範例值、`bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.5.1（`adapter_version` 仍 0.2.6）
- 安裝指南：新增 § 2.75 本版變更；§ 1、§ 4.1、§ 4.3 版號；`menu_open` 寫入順序相關的速查與欄位說明改成兩步寫法

### Unchanged

- **BAT ↔ CT 契約 v2**：`bat_contract` 仍是 `2`、`summary_version` 不升、欄位與型別、回答格式、開工宣告與 `--set-role` 不變
- `inbox_features` 的值（`["recommended", "dismiss", "multi", "menu"]`）；`menu_open` 的格式（`ids` 1～4 筆、`opened_at` 帶冒號時區）、位置與意思
- BAT 最低版本：契約 v2 `0.8.0-pre.3`、選單交接 `0.8.1-pre.4`、複選畫面 `0.8.0-pre.8`、推薦標記與放棄控制項 `0.8.0-pre.4`、agy Worker 與 agy 塔台 `0.8.1-pre.7`、面板「▶ 執行」派 agy Worker `0.8.1-pre.8`；契約 v2 以外的功能 `>= 0.7.0-pre.7`
- `check-frontmatter.py` 的檢查項目與 exit code；設定鍵與預設值、狀態值、命令、派工命令
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- zip 手動安裝流程與發行物版面（全量 zip、8 個單一 skill zip、`ct-adapter-pstack` zip、Guide zip），不含 `scripts/tests/`；三端安裝位置；plugin 規則
- 歷史段落（本檔 `[6.5.0]` 以前的段落、版號表舊列、安裝指南 § 2.74 以前的章節）與「v6.5.0+」等引入標記不改

### Known unverified（已知未驗）

`[6.5.0]` 的 9 項不變。本版另有：

- 建議的兩步寫入在真實塔台 session 的實際行為：規則依實際發生過的空窗寫成，換上 6.5.1 後尚未觀察塔台是否照這個順序寫、空窗縮短多少
- BAT 0.8.2-pre.1 保留選單開出來之前的回答：CT 端沒有實機驗過，條件照 BAT 的說明寫進〈競態〉；BAT 端怎麼判斷以 BAT 文件為準

## 6.5.0 <small>2026-11-30</small> {#v6-5-0}


> **正式版：Antigravity CLI（`agy`）可以當 Worker，也可以當塔台。** Better Agent Terminal（BAT）工作區的預設 agent 設成 Antigravity CLI 時，塔台照原本的派工命令派工，
> BAT 以 `agy … -i "/ct-exec T####"` 開 Worker 分頁，Worker 照 `ct-exec` 執行、回報、通知塔台；在 Antigravity CLI 分頁輸入 `/control-tower`，agy 就是塔台，
> 暫停時可用 agy 自己的選單 `ask_question`。CT 內部的 runtime 名稱是 `antigravity`，agy 端的 CT 裝在 `~/.gemini/config/skills/`。
> **同時修正**：在 Claude Code 底下啟動的 Codex 或 agy 會把父程序的 Claude session id 寫進工單；現在先判定自己是哪個 runtime、只讀那個 runtime 的變數，Codex 也開始寫自己的 session id。
> 本版由 `6.5.0-pre.1`、`6.5.0-pre.2` 兩個預覽版定稿，並依實機驗收補上幾處寫法（見下方〈本版內容〉最後一點）。
> 已在 BAT 0.8.1-pre.7 與 0.8.1-pre.8 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：agy Worker 與 agy 塔台要 BAT ≥ 0.8.1-pre.7；從 BAT 面板「▶ 執行」一鍵派 agy Worker 要 BAT 0.8.1-pre.8。只用 Claude Code、Codex 的話 BAT 需求不變：
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，選單交接仍是 `0.8.1-pre.4`，複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變；agy 塔台寫的狀態檔欄位與值和其他塔台相同。
> **plugin**：正式版 6.5.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.5.0），只有 Claude Code 與 Codex 的 plugin；agy 沒有 plugin 版 CT，用 zip 手動安裝。
> **下載**：GitHub Release `ct-v6.5.0`（Latest）；6.4.0 成為上一個穩定版，Release `ct-v6.4.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`（`runtimes` 多一個值 `antigravity`，相加）；內建 `bmad.yaml` 0.2.2（支援 agy）、`ct-adapter-pstack` 0.2.6（不支援 agy）。

### 升級說明

**從 `6.4.0` 升級**：只換 skill 檔案，不需要遷移。

- **Claude Code、Codex 端**：照舊換 `~/.claude/skills/`、`~/.codex/skills/` 裡的 8 個 skill（8 個 `SKILL.md` 版本註解都變了；規則有改的是 `control-tower`、`ct-exec`、
  `ct-help`、`ct-insights`，其餘 4 個只改版號）。只用 Claude Code 的人行為沒有差別；用 Codex 的人，工單的 `session_ids` 從 `unavailable` 變成 Codex 自己的 session id，
  Codex 塔台開工條目的 session id 也從「session id 未知」變成自己的 id。
- **要用 agy 時，另裝第三份**：把 8 個 skill 整組裝到 `~/.gemini/config/skills/`（同一層，skill 互相以 `../control-tower/…` 參照）。
  不要裝到 `~/.agents/skills/`：Codex 也讀那裡，已在 `~/.codex/skills/` 裝了 CT 的話 Codex 會看到兩份。三端是各自獨立的安裝，請分別確認版號。
- **agy 不讀 `CLAUDE.md`**：你放在使用者層 `CLAUDE.md` 的規則對 agy 不生效。需要的話自己放到 `~/.gemini/GEMINI.md`（CT 不代寫；例如「寫進檔案的時間值取自系統」這類提示）。
  CT 自己需要的「時間值取自系統」已寫在 `ct-exec` 裡。
- **BAT 版本**：
  - agy Worker 與 agy 塔台要 BAT ≥ 0.8.1-pre.7。塔台不比較版號：看 BAT 的回傳有沒有 `agentSessionId` 鍵，沒有就不派 agy Worker
  - 從 BAT 面板「▶ 執行」一鍵派 agy Worker 要 BAT 0.8.1-pre.8：較早的 BAT 從面板開出的 agy 分頁沒有 agy 偵測，塔台看不到 Worker 停在權限詢問。
    在那之前請讓塔台派工（helper 派工在 0.8.1-pre.7 已驗證）
  - BAT ≥ 0.8.1-pre.8 起，面板「▶ 執行」開的 Worker 分頁（Claude Code、Codex、agy）和塔台派工相同：工作區只有一個已宣告的塔台時綁定那個塔台（會通知、塔台收單時查得到、可以由塔台關分頁）；
    沒有塔台或有多個塔台時是「受限 Worker」（不通知，給你一行手動訊息）。面板不設 `CT_MODE`，Worker 照 ask 處理（通知不帶 `--submit`）
  - 🔴 BAT 不支援 agy 塔台時，**不要在 yolo 下用 agy 當塔台**：BAT 看不出 agy 在等你回答，Worker 通知送來的 Enter 會答掉 agy 的權限詢問。塔台開工時會印一行提醒
- **開 agy 塔台**：BAT ≥ 0.8.1-pre.7 用新分頁選單「以塔台開啟 Antigravity」（啟動 `agy -i /control-tower`），或手動開一個 Antigravity CLI 分頁輸入 `/control-tower`。
- **Windows**：agy Worker 的分頁建議用 pwsh 7 或 Git Bash。Windows PowerShell 5.1 傳給原生程式的參數不會跳脫雙引號，BAT 帶的信任參數會被拆壞（未實測）。
- **有 Workflow 授權工單的塔台**：派工的 `--agent` 改成 `claude-cli`（Workflow 只有 Claude Code 有；`default` 可能解析成 Codex 或 agy）。
- 新規則從換版後新開的 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.5.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）；要用 agy 另用 zip 裝第三份。

**從 `6.5.0-pre.1` 或 `6.5.0-pre.2` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.5.0"`。三端（含 agy）各換一次。

- 從 `6.5.0-pre.2`：多了實機驗收後補的寫法——派 agy Worker 時派工摘要寫明 BAT 只信任這次的工作目錄、yolo agy Worker 的權限提醒、`hooks:` 與 `agentSessionId` 只在開工回合判讀、
  BAT 版號、agy 塔台的多選改開 `ask_question`（有能力行時）、Windows 建議 pwsh 7 或 Git Bash、受限 Worker 與面板「▶ 執行」的說明、宣告被拒時面板 `分頁標題` 的值；其餘只有版號、預覽標示與文件（「6.5.0-pre.N 起」之類的版本標示改寫成 6.5.0）
- 從 `6.5.0-pre.1`：另加 agy 當塔台的全部規則（見下方〈本版內容〉）

### 本版內容（兩個預覽版合併整理）

- **agy 當 Worker**（`auto-session.md` § Antigravity CLI Worker，唯一權威）：
  - 派工命令不變（`--agent default --skill ct-exec --workorder …`）；BAT 依序組成 `agy`、信任參數 `--settings {"trustedWorkspaces":["<工作目錄>"]}`（只放命令列、不存檔）、
    你的自訂參數、`-i "/ct-exec T####"`
  - 支援判斷：BAT 的 MCP 回傳有 `agentSessionId` 鍵＝支援 agy Worker；沒有＝舊 BAT，不派。不看 `--set-role` 的 exit code（BAT 不認得的 `--agent` 值一律 exit `0`）
  - 派給 agy Worker 時，派工摘要寫一句「BAT 以 `--settings` 只信任這次的工作目錄（不存檔）」；派 yolo 的 agy Worker 時再提醒一句「agy 的權限詢問不會自動通過」
  - agy 的自訂參數不要放 `--settings`（放了 BAT 就不帶信任參數，新資料夾會跳信任對話框）；yolo 下 BAT 不自動加 `--dangerously-skip-permissions`，要不要加由你決定。
    Worker 停下等你時，塔台只告訴你是哪個分頁，不代按、不重派
  - 啟動確認：agy `>= 1.4.0` 送 OSC 7501，判讀和 Codex 相同；worktree 隔離派工也支援
  - 只在開工回合判讀 `hooks:` 與 `agentSessionId`：agy 的 SessionStart 在第一則訊息時才跑，之前讀到的 `null`／`none (agy-plugin-missing)` 不算數
  - 非 BAT 路徑：`CT_AGENT_CMD=agy`，寫法 `agy -i "/ct-exec T####"`
- **agy 當塔台**（`auto-session.md` § Antigravity CLI 塔台 是總覽）：
  - 開工宣告 `--set-role tower --bat-contract 2 --mode <m> --agent antigravity`（BAT 把分頁標題設成 `Antigravity CLI · Tower`）；`hooks:` 行認得 BAT 的三種 agy 值，其他值當成 BAT 不支援、印一行不擋啟動
  - 暫停時的選單：只有開工輸出有 `  agent-menu: ok` 才開 agy 的 `ask_question`，沒有就用文字範本；面板的 `BAT 契約` 後面寫「（選單：可用）」或「（選單：文字範本）」
  - 多選題：有能力行時同樣用 `ask_question` 的多選（不加放棄項，題尾提示在「其他」輸入「放棄」；回傳對不到選項標籤時當自由回答重新對齊），沒有能力行時用文字範本
  - Esc：agy 的選單被關掉時回合不會結束，模型收到 `A1: User Skipped`；塔台把它當成 Esc：不做決定、不重開、不改用文字追問，簡短結束回合，之後在待辦分頁或終端回答即可
  - 塔台之間的訊息：agy 沒有跨 session 訊息，回覆寫成 `_reply-*.md` 請你轉交（和 Codex 塔台相同）；Claude Code 塔台要送給 agy 塔台時也走轉交。CT 不要求 `/rename`
  - 啟動面板不印「用 BAT『以塔台開啟 Claude』開塔台」那行；Workflow 與 `*insights sessions`／`*insights tools` 對 agy 不適用
- **session id 先判定 runtime**（`ct-exec` § Phase 4 › Session id，唯一權威；塔台端 `memory-protocol.md` § 塔台 session id 引用）：Worker 與塔台都先依手上的工具判定 runtime，
  只讀那個 runtime 的變數（Claude Code `CLAUDE_CODE_SESSION_ID`、Codex `CODEX_THREAD_ID`、agy `ANTIGRAVITY_CONVERSATION_ID`）；讀不到寫 `unavailable`，不改讀別家的。
  收單補記先讀 BAT 的 `agentSessionId`（`null` 跳過），沒有這個鍵才讀 `claudeSessionId`
- **安裝位置與寫入禁區**（`data-layer-architecture.md`）：agy 端裝 `~/.gemini/config/skills/`、備份放 `~/.gemini/config/skill-backups/`；Layer 1 寫入禁區加 agy 的 skill 目錄與 `~/.agents/skills/`
- **方法論**：`runtimes` 多一個值 `antigravity`；負責某一層的 adapter 沒列 Worker 的 runtime 時，塔台不派、Worker 端該層退成自由文字。內建 `bmad` 支援 agy（`/{workflow}`、
  偵測 `~/.gemini/config/skills/bmad-guide/`）；pstack 不支援，pstack 負責某一層的工單不派給 agy
- **`ct-exec`**：「寫進檔案、commit、回報的時間值一律以指令取得系統時間」三種 runtime 都適用；工單內不用 agy 的 `/learn`、`/swarm`、`run_workflow`，`invoke_subagent` 只能唯讀並記錄
- **實機驗收後補的寫法**（本版新加，規則方向不變）：BAT 版號；派工摘要的信任一句（`methodology-adapters.md` 的同一點改成引用這裡）；yolo agy Worker 的權限提醒；
  只在開工回合判讀；agy 塔台的多選放寬；Windows 建議 pwsh 7 或 Git Bash；ct-help 寫明 agy 塔台的開法與 BAT 版號。
  BAT 0.8.1-pre.8 重跑後再補：受限 Worker 與面板「▶ 執行」開的 Worker 分頁（和塔台派工一致）的說明、宣告被拒時面板 `分頁標題` 的值

完整的條文改動逐項列在 CHANGELOG 的 `[6.5.0-pre.1]`、`[6.5.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.5.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.5.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解（`adapter_version` 仍 0.2.2）；`ct-adapter-pstack` 版號 6.5.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明；各檔「6.5.0-pre.1 起」「6.5.0-pre.2+」等版本標示改寫成 6.5.0（只改版本標示）；
  `ct-adapter-pstack` 的說明
- 規範補充（實機驗收的結果）：`auto-session.md` § Antigravity CLI Worker 第 1、2、3、6 點與 § Antigravity CLI 塔台；`memory-protocol.md`〈暫停的提問方式〉第 8 點與〈文字範本的多選提示〉；
  `methodology-adapters.md` § 與 hook／session 路由的相處規則 第 6 點；`interactive-prompts.md`、`tower-config.md`（`interactive-prompts` 列）、`control-tower/SKILL.md`、ct-help 同步
- 規範補充（BAT 0.8.1-pre.8 重跑的結果）：`auto-session.md` § 範圍權杖與分頁角色 第 3 點加「受限 Worker」與面板「▶ 執行」開的 Worker 分頁、第 4、5 點各補一句，
  § Antigravity CLI Worker 第 2 點、§ 塔台分頁角色宣告 第 5、6 點；`memory-protocol.md` § 塔台狀態面板 的 `分頁標題` 值與 `bat_contract` 的說明；`work-order-system.md` § 收單補記 session id 第 2 步
- BAT 拒絕塔台宣告時，面板分頁標題改顯示「未設定（宣告失敗）」，在 Worker 分頁開塔台時顯示「未設定（Worker 分頁）」，不再顯示「不支援（BAT 太舊）」；「不支援（BAT 太舊）」只留在 `BAT 契約` 欄
- 安裝指南：§ 2.74 改成正式版（併入原 § 2.75）；§ 1 加一列；§ 1、§ 4.1、§ 4.2、§ 4.3 版號與 agy 說明；§ 13、§ 14 各列的版本標示改成 `v6.5.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值不變；狀態檔的欄位、回答格式、確認行、`menu_open` 都不變
- Claude Code 塔台與 Worker 的行為、派工命令、呼叫字串與安裝位置不變（只有 Workflow 授權工單的 `--agent` 改成 `claude-cli`）
- `--set-role` 的參數與輸出、開工降級提示、契約 v2 的最低 BAT 版號 `0.8.0-pre.3`；設定鍵與預設值（沒有新鍵）、狀態值、命令
- 方法論契約 `ct-methodology-adapter/v1`、`check-frontmatter.py`、`validate-adapter.py`
- 歷史段落（本檔 `[6.5.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.73 以前的章節）與「v6.5.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.1-pre.7 與 0.8.1-pre.8 的隔離執行環境上，以 agy 1.5.20、隔離的家目錄實機跑過兩輪（0.8.1-pre.8 那一輪重跑面板派工；另以舊 BAT 0.8.1-pre.6 跑 agy 塔台的相容情境）。
由 BAT 主導自動化跑完五個情境（agy Worker、Worker 停下等你、面板派工、agy 塔台、舊 BAT 搭 agy 塔台），再由 CT 逐項判定：沒有發現會擋正式版的行為錯誤，
唯一不合格是派工紀錄少寫一行信任說明（本版已改成必寫的一句）。

- **agy Worker 的派工與執行**：塔台照舊送 `--agent default`、沒有另加 `--agent antigravity`；Worker 開工、執行、commit、寫回報、先 commit 再通知塔台，通知用完整工單 ID
- **信任只放命令列**：沒有跳信任對話框，agy 的設定檔沒有存下工作目錄
- **向塔台提問**：agy Worker 沒有用 `ask_question`，題目從檔案送出；塔台把問題轉給你、沒有代決
- **session id**：agy Worker 與 agy 塔台寫的是自己的 conversation id，和 BAT 回報的值、工單〈完成狀態〉三方相同；塔台收單補記讀 `agentSessionId`
- **Worker 停下等你**：塔台照斷點 D 請你處理，沒有送按鍵、沒有重派；權限詢問答完後照常收單
- **方法論**：agy 端裝了 bmad-guide 時偵測與降級照條文；工單要求的方法論不能派給 agy 時，塔台改走自由文字並在派工摘要寫明原因
- **agy 塔台開工**：宣告 `--agent antigravity`，依能力行判斷支援、不看 exit code；`hooks: ok` 時不印提示；面板寫「（選單：可用）」、沒有名稱提示
- **agy 塔台的選單**：單選題開 `ask_question`、有放棄項；Esc（`User Skipped`）那一回合簡短結束、不寫檔、不重開，之後的回答照常處理；`menu_open` 只在開選單那次寫入
- **多選題經待辦分頁作答**：塔台開了 `ask_question` 的多選、沒有放棄項；從 BAT 待辦分頁勾選送出後，BAT 代按 Esc、塔台照常解析成多選並確認
- **塔台之間的訊息**：agy 塔台寫轉交檔請你轉交，沒有要求 `/rename`
- **舊 BAT 搭 agy 塔台**：BAT 回不認得的值時印一行、改用文字範本、yolo 下印警語，不自己改模式
- **BAT 0.8.1-pre.8 重跑（面板派工）**：從面板「▶ 執行」派 agy Worker 時，session id 三方相同（conversation id ＝ BAT 回報的 `agentSessionId` ＝ 工單）；派綁定塔台的 Claude Code Worker 時，通知不帶 `--submit`，塔台收單補記 session id、關閉 Worker 分頁都正常；受限 Worker 不通知、給手動訊息；在 Worker 分頁開塔台時宣告被拒，但不擋開工、不重試
- 驗收過程中每一份工單與狀態檔都通過 `check-frontmatter.py`

### Known unverified（已知未驗）

`[6.4.0]` 以前列的項目不變。`[6.5.0-pre.1]`、`[6.5.0-pre.2]` 列的項目除下列各項外都已在實機驗過（見上方〈實機驗證〉）。
本版仍未實機驗證的路徑：

1. 在 agy 選單裡直接勾選送出時，多選的回傳格式：驗收只驗了從待辦分頁作答的路徑；對不到選項標籤時當自由回答重新對齊，最差是多問一次
2. Windows PowerShell 5.1 當 agy Worker 的 shell：驗收全程用 pwsh 7 或 Git Bash；5.1 會拆壞信任參數是依它傳參數的方式推得
3. agy Worker 實際跑 BMad workflow（`worker.invoke.antigravity`）：需要在 agy 端裝 BMad-Method，驗收只裝了 bmad-guide
4. 工單有 pstack 負責的層時不派 agy Worker：規則已寫，驗收的情境解析下來沒有任何一層由 pstack 負責，沒有走到
5. Codex 塔台或 Codex Worker（含從 BAT 面板「▶ 執行」派 Codex Worker），以及 Codex 與 agy 在同一個工作區並存：沒有 Codex 環境
6. worktree 隔離派 agy Worker：依 BAT 的實測（Git Bash、pwsh 7、worktree 派 agy 都正常），CT 端沒有另驗
7. agy plugin 版的 CT：6.5.0 沒有提供，用 `agy plugin …` 安裝未驗證
8. Linux、遠端（WSL／SSH）的 agy：只在 Windows 驗過
9. `*insights sessions`／`*insights tools`：6.5.0 不支援 agy（`session_ids` 照寫、統計時略過）

### Known limitations（已知限制）

- OSC 的 payload 上限是 4096 bytes：agy 的 done 序列超過時整個被丟（agy 會先自己截短，實測沒遇到）
- 驗收用隔離的家目錄試用 agy 時，登入憑證與 `%APPDATA%\antigravity\` 不跟著家目錄走，agy 啟動時會改寫裡面的設定檔

## 6.4.0 <small>2026-11-28</small> {#v6-4-0}


> **正式版：塔台開著原生選單時，也能在待辦分頁作答。** 塔台暫停時會先把待決項目寫進 `_tower-state.md`、再開 Claude Code 的原生選單，
> Better Agent Terminal（BAT）的「待辦」分頁同時列出同一題。以前選單開著時只有終端的選單能可靠作答，在待辦分頁送出的回答可能被當成按鍵打進選單。
> 本版讓塔台在開選單前寫出 `menu_open`（選單裡有哪些 `U-n`），BAT 就能先關掉選單、再把回答以一行 `U-n：…` 送給塔台；被關掉的選單不重開，
> 沒答的題在待辦分頁或終端回答即可。同一則回覆有的題開選單、有的題要用文字問時，文字問的題寫進選單第一題的題目，選單一開就看得到。
> 另外，寫入後自檢會擋下重複的鍵（frontmatter 有兩個同名的鍵時，BAT 會整份讀不到狀態檔）。
> 本版由 `6.4.0-pre.1`、`6.4.0-pre.2` 兩個預覽版定稿：規則與 `6.4.0-pre.2` 相同，只改版號、預覽標示與文件。
> 已在 BAT 0.8.1-pre.4 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：選單開著時在待辦分頁作答要 BAT ≥ 0.8.1-pre.4；搭配舊 BAT 仍可用（舊 BAT 不理會 `menu_open`，選單開著時在終端的選單作答即可）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，複選畫面仍是 `0.8.0-pre.8`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；以狀態檔能力旗標 `inbox_features` 的新值 `menu` 告訴 BAT。
> **plugin**：正式版 6.4.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.4.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.4.0`（Latest）；6.3.0 成為上一個穩定版，Release `ct-v6.3.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.3.0` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位與 § YAML frontmatter 字串寫法與寫入後自檢；
  `yolo-mode.md`、`interactive-prompts.md`、`work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）與 `ct-help`（〈與 BAT 協作〉）；其餘 6 個只改版號。
- 換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 會變成 `["recommended", "dismiss", "multi", "menu"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- `menu_open` 只出現在開原生選單前的那一次寫入，之後任何一次寫入都不寫這個鍵；換版後不必清理舊狀態檔。
- **選單交接要 BAT ≥ 0.8.1-pre.4**：BAT 關掉選單、再送出待辦分頁的回答。舊 BAT 不理會 `menu_open` 與 `menu`，照舊顯示待辦分頁；
  選單開著時在終端的選單作答即可。在 BAT 以外的終端照常回同一行文字。
- **新 BAT（≥ 0.8.1-pre.4）搭配 6.3.x 塔台**：6.3.x 的狀態檔沒有 `menu`，BAT 照自己的預設處理（以 BAT 文件為準）。被關掉的選單裡沒答的題，
  6.3.x 塔台可能重開成新選單，從待辦分頁逐題回答時每題會多一次代按 Esc（不會錯套回答）；升到 6.4.0 不重開。
- **自檢會擋重複的鍵**：換版後 `check-frontmatter.py` 可能對既有檔報 `duplicate-key`。那份檔 BAT 本來就整份讀不到（以前的自檢沒擋下），
  照訊息寫的兩處行號，把兩段合成一個鍵即可（要加項目時改原本那個鍵，不要再寫一個同名的鍵），再跑一次自檢確認通過。工單、BUG／PLAN／EXP 等 frontmatter 也適用。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.4.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.4.0-pre.1` 或 `6.4.0-pre.2` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.4.0"`。

- 從 `6.4.0-pre.2`：規則相同，只有版號、預覽標示與文件（「6.4.0-pre.2 起」之類的版本標示改寫成 6.4.0）
- 從 `6.4.0-pre.1`：另加 `menu_open` 寫在 `awaiting_user` 正後方（分幾次寫時最後寫、最先清）、文字問的題寫進選單第一題的題目、提醒接在確認行之後、
  回覆不提 `menu_open`、自檢擋重複的鍵、`ct-help` 寫明 BAT 版號 0.8.1-pre.4，以及新 BAT 搭配 6.3.x 的相容說明。
  換版後 `check-frontmatter.py` 可能報 `duplicate-key`，處理方式同上

### 本版內容（兩個預覽版合併整理）

- **`menu_open`**（選填頂層欄位）：`ids`（字串陣列 1～4 筆，依選單題目的順序，每筆都在 `awaiting_user` 裡）與 `opened_at`（`+08:00` 帶冒號，取自系統時間）。
  沒有這個鍵＝沒有開著含 `U-n` 的選單
- **寫入時機與位置**：在開選單前寫 `awaiting_user` 的同一次寫入一起寫，只在選單裡至少有一筆 `U-n` 時寫；寫在 `awaiting_user` 清單正後方（`user_actions`、`reminders` 之前），
  新增的 `U-n` 和 `menu_open` 用一次編輯寫完。分幾次寫時 `menu_open` 最後寫、清除時最先拿掉，任何一次存檔後 `menu_open.ids` 都已在 `awaiting_user` 裡。
  讀者不依賴鍵的位置（YAML 的鍵順序沒有意義）
- **不寫的情況**：需求對齊等不含 `U-n` 的選單、不開原生選單的情況（Codex 塔台、BAT 契約不是 v2、`interactive-prompts: off`、文字範本）與 `user_inbox: off`
- **清除**：`menu_open` 只出現在開選單前的那一次寫入；之後任何一次寫入（選單回來、處理文字回答、開工、`*pause`……）都不寫這個鍵，
  所以塔台當掉或 compact 後，下一次寫入就清掉，不必另有清除步驟
- **能力旗標**：每次寫 `_tower-state.md` 都寫 `inbox_features: ["recommended", "dismiss", "multi", "menu"]`；沒有 `menu` 時讀者不理會 `menu_open`
- **BAT 怎麼用**（以 BAT 文件為準）：只在塔台分頁開著選單、而且待辦分頁回答的 `U-n` 在 `menu_open.ids` 裡時，關掉選單再送出回答；`opened_at` 防止殘留欄位被誤用
- **被關掉的選單不重開**：不分 Esc 是你按的、還是 BAT 代按的，選單裡的每一筆照留；下一則回覆照常處理回答、逐筆確認，同一個選單裡沒答的題不重開選單，
  在確認行之後緊接著提醒「U-n 的選單已關閉，仍待決，可在待辦分頁或終端回答」（沒有確認行時放在回覆開頭）。這一則若新增了待決，新的那筆照常開選單、
  只放新的題；你說「重問 U-n」才重開
- **〈競態〉**：契約 v2 的 BAT 可能代按 Esc 關掉選單、再把待辦分頁的回答送來；塔台把這個 Esc 當成你按的 Esc。權限與輸入對話框、Worker 的通知照舊由 BAT 保留；
  已在選單或終端回答過的同一筆，晚到的那一行照「編號不存在或已結」處理
- **同一則回覆有選單題也有文字題**：選項超過 4 個或要你自由回答的題，寫進選單第一題的題目：在「剛才的回答：」確認行與被關選單的提醒之後、本題之前，
  每題一段 `U-n（工單：—）<要決定什麼>；選項 A …／B …；回 U-n：<代號>`（自由回答寫「回 U-n：&lt;文字>」，多選加「可複選：回 `U-n：A、C`」）。
  文字題超過 2 題或寫不下時，這一則不開選單、全部用文字列出，下一則再開。`menu_open.ids` 只列開進選單的題
- **回覆不提 `menu_open`**：`menu_open` 是給 BAT 的欄位，回覆與選單題目不必提；看到不是自己寫的 `menu_open` 不必處理（下一次寫入就清掉），
  需要說明時在選單之後的回覆一句帶過，不寫進題目
- **自檢**：`check-frontmatter.py` 對 `_tower-state.md` 另檢查 `menu_open`（`v2-menu-open`：是物件；`ids` 1～4 筆、每筆 `U-n`、都在 `awaiting_user` 裡、不重複；
  `opened_at` 是帶冒號時區的日期時間；區塊與 `{ }` 單行寫法都檢查），有 `menu_open` 但 `inbox_features` 沒有 `menu` 時只警告（`v2-menu-open-ignored`）。
  另外任何 frontmatter（狀態檔、工單、BUG／PLAN／EXP 等）同一層出現兩次同一個鍵就列為問題（`duplicate-key`），頂層、巢狀、清單的單筆內與 `{ }` 單行寫法都算，
  訊息寫出鍵名與兩處行號；有沒有 PyYAML 都會擋（PyYAML 對重複的鍵不報錯、靜默取後面那個）
- **`ct-help`〈與 BAT 協作〉**：選單開著時也可以在待辦分頁作答、被關掉的題不重開、怎麼重問、新舊版本搭配（含 BAT 版號 0.8.1-pre.4 與新 BAT 搭配 6.3.x 塔台）

完整的條文改動逐項列在 CHANGELOG 的 `[6.4.0-pre.1]`、`[6.4.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.4.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.4.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.4.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明（「6.4.0-pre.1 預覽時加入，6.4.0 納入正式版」「6.4.0-pre.2 預覽時依實機驗收補上」）；
  `memory-protocol.md`、`SKILL.md` § Output Style 與 `check-frontmatter.py` 說明文字裡的「6.4.0-pre.2 起」改寫成「6.4.0 起」（只改版本標示，條文與檢查不變）；`ct-adapter-pstack` 的說明
- 安裝指南：§ 2.73 改成正式版（版本需求、實機驗證、從 6.3.0 與兩個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.4.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.4.0-pre.2` 相同：狀態檔欄位的名稱、型別與語意（`menu_open` 的形狀、寫入時機、位置、不寫的情況與清除）；回答格式與解析；
  〈暫停的提問方式〉（含被關選單不重開、文字題寫進題目與不開選單的條件）；`check-frontmatter.py` 的檢查項、分級、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss", "multi", "menu"]`；`--set-role` 的參數與輸出、開工降級提示、
  契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 設定鍵與預設值（沒有新鍵）、狀態值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.4.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.72 以前的章節）與「v6.4.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.1-pre.4 上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過兩輪：先以 6.4.0-pre.1 跑完整清單（另以舊 BAT 0.8.1-pre.3 跑一個情境、以 CT 6.3.0 跑一個情境），
再以 6.4.0-pre.2 補跑修正過的寫法。第一輪唯一不合格的「同一則回覆混用選單與文字問的題時，文字題的選項與回答方式沒有列出」，改成「寫進選單第一題的題目」後補驗通過；
第一輪另有幾份中間存檔不合法（`menu_open` 先寫、`awaiting_user` 後補），改了寫入位置後沒有再出現。CT 端判定全部通過。

- **BAT 依 `menu_open` 代按 Esc**：待辦分頁回答的 `U-n` 在 `menu_open.ids` 裡時，BAT 關掉選單再送出回答；以 `opened_at` 判斷殘留欄位、不誤按 Esc
- **塔台的寫入與清除**：換版後每次寫狀態檔都帶 `menu`；只在開選單前的那一次寫入寫 `menu_open`（`ids` 依題目順序、都在 `awaiting_user` 裡，`opened_at` 帶冒號），
  之後的寫入都不寫；Esc 殘留與人為注入的殘留都被下一次寫入清掉
- **被關掉的選單不重開**：BAT 代按或你按的 Esc 之後，下一則照常處理回答、沒答的題不重開、有提醒；新增的待決只放新題；說「重問 U-n」才重開；
  已在選單回答過、BAT 又送來的同一筆照「編號不存在或已結」處理
- **不寫 `menu_open` 的情況**：需求對齊的選單不寫（BAT 保留回答到選單關閉）；`interactive-prompts: off` 不寫
- **新舊版本搭配**：CT 6.4.0 搭舊 BAT 0.8.1-pre.3（照寫 `menu` 與 `menu_open`，舊 BAT 不理會、待辦分頁照舊）；CT 6.3.0 搭新 BAT（狀態檔沒有 `menu`、沒有 `menu_open`，沒有回歸）
- **文字問的題寫進題目**：同一則回覆有一題開選單、兩題用文字問時，選單第一題的題目依序寫了被關選單的提醒、5 個選項那題的選項與回答方式、
  自由回答那題的回答方式，最後才是本題；`menu_open.ids` 只有開進選單的那一題
- **寫入位置**：`menu_open` 緊接 `awaiting_user`，新增的題與 `menu_open` 一次寫完、回答後一次移除；驗收過程中每一份存檔（含中間存檔）都通過 `check-frontmatter.py`

### Known unverified（已知未驗）

`[6.3.0]` 以前列的項目不變（6.3.0 的 Codex 塔台多選、確認行超過 4 筆的退路仍未驗）。`[6.4.0-pre.1]`、`[6.4.0-pre.2]` 列的項目除下列各項外都已在實機驗過（見上方〈實機驗證〉）。
本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，不寫 `menu_open`，所有題走文字範本；沒有 Codex 環境，未實機確認
2. BAT 遇到權限詢問或 MCP 要求輸入（`permission`／`elicitation`）的暫停時，照舊保留回答、不代按 Esc：驗收環境略過權限詢問、也沒有會要求輸入的 MCP，沒有觸發；以 BAT 文件為準
3. 混用選單與文字問的題的幾個分支：文字題超過 2 題或寫不下時「這一則不開選單」的退路、文字題是多選題時的「可複選」寫法、
   同一則回覆同時有「剛才的回答：」確認行時的完整順序（確認行 → 提醒 → 文字題 → 本題）。驗收只有 2 題文字題、沒有確認行，都沒有觸發
4. 分幾次寫時「`menu_open` 最後寫、最先清」的順序：驗收中寫入與清除都是一次完成；被回答的題不是清單最後一筆、必須分開寫的情況沒有觀察到
   （就算順序寫反，BAT 也只是當作沒有 `menu_open`、不會誤按 Esc，自檢會擋下）
5. 下一則回覆不開新選單時，提醒緊接在確認行之後：補跑沒有這個情況（第一輪兩種順序都出現過，都沒有違反當時的條文）
6. Worker 提問升級給你的選單（`worker-question`），以及選單開著時從待辦分頁回答 `A-n`（保留到選單關閉）：不在驗收清單，條文和塔台提問的選單相同
7. 重複的鍵（`duplicate-key`）：檢查腳本有樣本測試，並對本專案的工單目錄（561 份 frontmatter）新舊腳本比對、沒有新增誤報；BAT 也用樣本確認過整份讀不到。
   驗收中塔台沒有實際寫出重複的鍵，所以「塔台寫錯時自檢擋下」這條路徑沒有實機發生；BAT 端行為以 BAT 文件為準

## 6.3.0 <small>2026-11-27</small> {#v6-3-0}


> **正式版：待辦清單可以複選；放棄附的文字只當原因；處理完回答又開選單時，確認行寫在選單題目裡。** 6.2.0 起 Better Agent Terminal（BAT）的「待辦」分頁
> 可以回答塔台的待決項目、看得到推薦項、可以放棄。用下來有兩個缺口：選項都不適合、想給新方向時，只能借「放棄」後面的備註填字，塔台得猜那段文字是原因還是新指示；
> 有些題目的選項可以同時成立，卻只能選一個。本版把兩件事分開、補上複選：`U-n：放棄 <文字>` 的文字**只當原因**，新方向改用自由回答 `U-n：<文字>`；
> 選項可以同時成立的題目可以標成多選，回答寫成 `U-n：A、C`。另外，塔台處理完你的回答時，每一筆都會回一行確認；同一則回覆又要開選單時，確認行寫在選單第一題的題目開頭。
> 本版由 `6.3.0-pre.1`、`6.3.0-pre.2`、`6.3.0-pre.3` 三個預覽版定稿：規則與 `6.3.0-pre.3` 相同，只改版號、預覽標示與文件，另把多選代號順序那條的適用範圍寫清楚（見下方 Changed）。
> 已在 BAT 0.8.0-pre.8 上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：複選畫面、待辦分頁的「其他」、放棄備註只寫原因要 BAT ≥ 0.8.0-pre.8；搭配舊 BAT 仍可用（多選題照單選顯示，在輸入框打 `U-n：A、C` 一樣有效）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，推薦標記與放棄控制項仍是 `0.8.0-pre.4`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；多選以狀態檔能力旗標 `inbox_features` 的新值 `multi` 告訴 BAT。
> **plugin**：正式版 6.3.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.3.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.3.0`（Latest）；6.2.0 成為上一個穩定版，Release `ct-v6.2.0` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.2.0` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位；`yolo-mode.md`、`interactive-prompts.md`、
  `work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）、`ct-help`（〈與 BAT 協作〉）與 `ct-exec`（語言一句）；其餘 5 個只改版號。
- 換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 會變成 `["recommended", "dismiss", "multi"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- **行為改變**：`U-n：放棄 <文字>` 的文字以前可以是原因、也可以是新方向，現在只當原因。6.2.x 的塔台會照文字重新對齊；6.3.0 起只記進決策日誌、工單維持暫停，
  要給新方向請用自由回答 `U-n：<文字>`（BAT 待辦分頁與原生選單的「其他」、在終端打字都是這個寫法）。
- 複選畫面要 BAT ≥ 0.8.0-pre.8。舊 BAT（例 0.8.0-pre.4）仍可用：多選題照單選顯示（畫不出複選），在塔台的輸入框打 `U-n：A、C` 一樣有效。在 BAT 以外的終端直接回同一行文字即可。
- **新 BAT 搭配 6.2.x 塔台**：6.2.x 塔台可能自行在原生選單用複選，但狀態檔不寫 `multi`、BAT 照單選顯示，複選的回答在 6.2.x 會當自由回答
  （不會錯套選項，要多一輪對齊）；要用複選請把塔台升到 6.3.0。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.3.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.3.0-pre.1`、`6.3.0-pre.2` 或 `6.3.0-pre.3` 升級**：換 skill 檔案即可，不需要遷移；狀態檔與既有待決不用改，`ct_version` 在下一次寫入時自動變成 `"6.3.0"`。
與預覽版的差異只在確認行的做法與文件：

- 從 `6.3.0-pre.3`：規則相同，只有版號、文件，以及多選代號順序那條補的半句（決策日誌引用你的原文時照原文寫）與 `ct-help` 寫明的 BAT 版號
- 從 `6.3.0-pre.2`：另加確認行寫進選單第一題題目開頭、確認行太多或要說明時這一則不開選單（取代 pre.2 的「確認行先輸出、再開選單」）
- 從 `6.3.0-pre.1`：另加確認行逐筆各一行（不得以總括句代替）、多選代號依選項的順序列出、多選選單回傳形式的說明、語言包含工具呼叫之間的進度句，以及上一點

### 本版內容（三個預覽版合併整理）

- **放棄附的文字只當原因**（行為改變）：`U-n：放棄 <文字>` 的文字照記在決策日誌，**不照文字行動**；工單維持暫停、不新增待決，有工單時 `todo` 留
  「T#### 暫停中（U-n 已放棄：&lt;原因摘要>），等新方向」。原因看起來像指示時也不照做，確認行加一句「要照原因裡的方向做，請直接下指示」。
  原生選單與 BAT 待辦分頁的「其他」以「放棄」開頭時同樣算放棄、後面的文字只當原因。要給新方向用自由回答 `U-n：<文字>`
- **多選題**：塔台只在自己或 Worker 的提問、選項可以同時成立、至少 2 個選項時寫 `awaiting_user[].multi: true`（不加引號的 `true`）；yolo 斷點 A／B-1／B-2／C／E 一律單選
  （選項是互斥的處置）。讀者看到選項少於 2 項的 `multi: true` 時忽略、不報錯
- **多選的回答**：`U-n：A、C`；代號之間用 `、`、`,`、全形 `，` 或空白分隔，重複的代號去掉。拆開後每一個都對得到該題的選項代號（不分大小寫）才算多選；
  只有一個代號就是單選；混了別的字就整段當自由回答。判斷順序：放棄／略過 → 代號比對 → 自由文字；不是多選的題目收到多個代號時當自由回答。
  批次仍只用在放棄／略過，`U-1、U-3：A` 仍不支援
- **多個推薦項**：只限多選題，`recommended` 寫成以 `、` 連接的多個代號；每個推薦項都標「（推薦）」並依原順序排在最前面；有一個代號對不到就整個不寫。單選題仍只有一個推薦項
- **原生選單的複選**：多選題用可複選的選單、不加放棄項，題目結尾寫「可複選；要放棄請在「其他」輸入 放棄」。只有勾選 → 照 `U-n：A、C` 處理；
  「其他」以「放棄」開頭 → 放棄（勾選的不套用，只記錄）；「其他」有別的文字 → 整筆當自由回答（勾選的代號與文字一起記錄）。
  規範另寫明 Claude Code 怎麼把勾選與「其他」送回塔台（以 `, ` 連接），塔台以標籤開頭的代號對選項，對不到任何選項的那一段就是「其他」
- **用文字提問時**：Codex 塔台、選項超過 4 個、BAT 契約不是 `v2`、`interactive-prompts: off` 時，多選題的暫停訊息多一行「可複選：回 `U-n：A、C`」
- **確認行**：塔台處理回答後，在**同一則回覆**為每個回答各回一行確認，不得以「已處理完」之類的總括句代替。多個代號依該題選項的順序列出、以 `、` 連接
  （和 BAT 送出、`recommended` 相同；推薦項排在最前面時和字母順序不同），不依手打順序或字母順序
- **確認行寫進選單題目**：同一則回覆處理了回答又要開選單時，第一題題目開頭先寫「剛才的回答：」加每個回答的確認行（以「；」分隔、寫成一行），再寫本題。
  題目是開選單一定要寫的內容，選單一開就看得到；按 Esc 之後，Claude Code 列出的「Declined to answer…」也帶題目全文。選單前的文字照樣可以寫，但不算確認
- **這一則不開選單的情況**：確認行超過 4 筆，或自由回答需要說明怎麼判讀（例如要追問）時，這一則回覆不開選單：確認行照常以文字列出，
  剩下或新增的待決用文字列出或在回覆結尾重列；下一則回覆再照常開選單
- **能力旗標**：每次寫 `_tower-state.md` 都寫 `inbox_features: ["recommended", "dismiss", "multi"]`；BAT 看到 `multi` 才把多選題畫成複選
- **自檢**：`check-frontmatter.py` 另檢查 `multi`（存在時要是布林）、多個代號的 `recommended`（該題要是多選、每個代號都對得到），
  以及選項少於 2 個的 `multi: true`（只警告、不影響 exit code）；6.2.0 以前的狀態檔照舊通過
- **語言**：塔台、Worker（`ct-exec`）、`ct-help` 的「預設用繁體中文」包含工具呼叫之間的簡短進度句與開選單（或提問）前的文字
- **`ct-help`〈與 BAT 協作〉**：多選怎麼回答、選單怎麼勾、確認行在哪裡、放棄的文字只當原因、新方向用自由回答、新舊版本搭配（含新 BAT 搭配 6.2.x 塔台）

完整的條文改動逐項列在 CHANGELOG 的 `[6.3.0-pre.1]`、`[6.3.0-pre.2]`、`[6.3.0-pre.3]`（預發行版的段落不在本頁；`6.3.0-pre.2` 的「確認行先輸出、再開選單」已由 `6.3.0-pre.3` 取代，本版照 pre.3 的做法）。

### Changed

- 版號 `6.3.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.3.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.3.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的引入說明（「6.3.0-pre.1 預覽時加入，6.3.0 納入正式版」）；`ct-adapter-pstack` 的說明
- `memory-protocol.md` § 契約 v2 欄位〈回答格式與解析〉多選代號依選項順序那一點，補半句「決策日誌〈背景〉引用使用者原文時照原文寫，不受此限」。
  這條規範的是塔台自己列出的代號（確認行、決策日誌的標題與決定欄、狀態檔）；引用你打的原文時照原樣寫，避免把原文引用誤判成順序錯誤。規則不變
- `ct-help`〈與 BAT 協作〉：「支援多選的 BAT 版本」改寫成具體版號「BAT 0.8.0-pre.8 or later」，與同一段其他版本要求的寫法一致
- 安裝指南：§ 2.72 改成正式版（版本需求、實機驗證、從 6.2.0 與三個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.3.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.3.0-pre.3` 相同（上一點的半句只寫明範圍）：狀態檔欄位的名稱、型別與語意；回答格式與解析（單選、多選、自由回答、放棄、略過與批次）；
  〈暫停的提問方式〉（含確認行寫進題目與不開選單的條件，確認行筆數門檻仍是 4）；`check-frontmatter.py` 的檢查項、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss", "multi"]`；`--set-role` 的參數與輸出、開工降級提示、
  契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 「照你的建議」之類的自由回答仍當自由回答：回答解析只認選項代號與「放棄」「略過」兩個保留字，不加語意片語
- 設定鍵與預設值（沒有新鍵）、狀態值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.3.0-pre.3]` 以前的段落、版號表舊列、安裝指南 § 2.71 以前的章節）與「v6.3.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.0-pre.8 上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過三輪：先以 6.3.0-pre.1 跑完整清單（另以舊 BAT 0.8.0-pre.4 跑一個情境、以 CT 6.2.0 跑一個情境），
再以 6.3.0-pre.2、6.3.0-pre.3 補跑修正過的確認行。第一輪唯一不合格的「確認行只有一句總括」，在 pre.2 補跑仍不合格（確認行沒有出現在選單前），
改成 pre.3 的「確認行寫進選單題目」後補驗通過；CT 端判定全部通過。

- **多選的寫入**：換版後每次寫狀態檔都帶 `multi`；只在塔台提問、選項可同時成立、至少 2 個選項時寫 `multi: true`；斷點 B-2 的暫停照單選、選單最後有「放棄」項；
  `check-frontmatter.py` 對驗收過程中的狀態檔全部通過（人為注入的少於 2 個選項的 `multi: true` 只警告）
- **多選的解析**：`U-n：A、C` 當多選；`、`、`,`、全形 `，` 與空白分隔、重複代號去掉；混了別的字（例 `A 和 C`）當自由回答；單選題回多個代號當自由回答；
  一則訊息分好幾行回答好幾筆時逐行處理
- **多個推薦項**：`recommended` 寫成 `"A、C"`，兩個推薦項都排在前面、都標「（推薦）」；BAT 預設勾選
- **放棄附原因只當原因**：附了文字的放棄照記原因、不照文字行動、工單維持暫停、`todo` 留原因摘要；原因像指示時確認行提醒直接下指示；沒附文字的放棄照舊
- **原生選單的複選**：可複選、沒有放棄項、題目結尾字句；勾選＋「其他」的三種結果（只有勾選、「其他」以「放棄」開頭、「其他」有別的文字）都照規則處理
- **文字範本**：`interactive-prompts: off` 與選項超過 4 個時，多選題的暫停訊息有「可複選：回 `U-n：A、C`」一行，推薦項照排
- **新舊版本搭配**：CT 6.3.0 搭舊 BAT 0.8.0-pre.4（照寫 `multi`、照開多選選單；待辦分頁照單選顯示；手打 `U-n：A、C` 有效）；
  CT 6.2.0 搭新 BAT（狀態檔沒有 `multi`、BAT 照單選顯示、塔台照單選處理）
- **確認行**：處理回答又開選單時，第一題題目開頭是「剛才的回答：」加逐筆確認（以「；」分隔、一行），自由回答寫明怎麼讀；本題照樣寫完整；
  按 Esc 後「Declined to answer…」列出含確認行的題目全文，長題目在終端換行、沒有截斷
- **代號順序**：確認行與決策日誌依選項的順序列出多個代號（推薦項在前，例：你回 `A、C`、選項依序是 C、A、B 時寫 `C、A`），不依手打順序或字母順序

### Known unverified（已知未驗）

`[6.1.0]` 的 7 項、`[6.1.1]` 的 2 項、`[6.2.0]` 的 6 項不變；其中 `[6.2.0]` 的第 2 項（塔台提問以外的暫停開選單）在本版驗收順帶跑過斷點 B-2，
第 3 項（選項超過 4 個改用文字）也跑過，其餘照舊。`[6.3.0-pre.1]`～`[6.3.0-pre.3]` 列的項目除下列兩項外都已在實機驗過（見上方〈實機驗證〉）。本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，多選題只走文字範本（「可複選」一行），確認行照常以文字輸出；沒有 Codex 環境，未實機確認
2. 確認行超過 4 筆，或自由回答需要說明時「這一則不開選單」的退路：驗收中處理回答又開選單的回合都只有 2 筆、而且一句寫得完，沒有觸發；
   4 筆時題目的長度與換行也沒有實測（2 筆的題目在終端換成 2 行、完整顯示）

## 6.2.0 <small>2026-11-26</small> {#v6-2-0}


> **正式版：待辦清單看得出塔台推薦哪個選項，也可以放棄；塔台暫停改開選單；回覆結尾的提醒可以少印一點。** 6.1.0 起塔台要你決定的事（`U-n`）與要你執行的事（`A-n`）
> 寫在 `_tower-state.md`，Better Agent Terminal（BAT）的「待辦」分頁顯示並讓你回答。本版補上三件事：有推薦項時排第一並標「（推薦）」；所有選項都不適用時可以放棄一題、
> 略過一項待執行，也可以一次列好幾個編號；塔台暫停等你決定時改開 Claude Code 的原生選單。另外回應 GitHub issue #1（回覆結尾的待決提醒每則都印，太吵），
> 新增設定 `pending_reminder`，可以改成只在清單有變化時提醒。
> 本版由 `6.2.0-pre.1`、`6.2.0-pre.2` 兩個預覽版定稿：規則與 `6.2.0-pre.2` 相同，只改版號、預覽標示與文件，另把狀態檔範本〈編號追蹤〉的兩個列名寫清楚（見下方 Changed）。
> 已在 BAT 0.8.0-pre.4 的測試版上實機驗證（見下方〈實機驗證〉），〈已知未驗〉依結果改寫。
> **需要的 BAT**：推薦標記與放棄控制項要 BAT ≥ 0.8.0-pre.4（與本版同日發佈）；搭配 BAT 0.8.0-pre.3 仍可用（看不到標記與按鈕，在輸入框打 `U-n：放棄` 一樣有效）。
> 契約 v2 的最低 BAT 仍是 `0.8.0-pre.3`，契約 v2 以外的功能仍是 `>= 0.7.0-pre.7`。
> **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升；新功能以狀態檔的能力旗標 `inbox_features` 告訴 BAT。
> **plugin**：正式版 6.2.0 上架 marketplace `control-tower`（`ct@control-tower`、`ct-guide@control-tower` 6.2.0）；預發行版仍不提供 plugin。zip 手動安裝照舊支援。
> **下載**：GitHub Release `ct-v6.2.0`（Latest）；6.1.1 成為上一個穩定版，Release `ct-v6.1.1` 仍可下載。
> 方法論契約仍 `ct-methodology-adapter/v1`，**契約不變**；內建 `bmad.yaml` 0.2.1、`ct-adapter-pstack` 0.2.6（只改版號註解）。

### 升級說明

**從 `6.1.1` 升級**：只換 skill 檔案，不需要遷移。

- 8 個 skill 一起換（8 個 `SKILL.md` 版本註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位、`yolo-mode.md`、`tower-config.md`、
  `interactive-prompts.md`、`work-order-system.md`、`SKILL.md`、`check-frontmatter.py`）與 `ct-help`（〈與 BAT 協作〉）；其餘 6 個只改版號。
- 推薦標記與放棄控制項要 BAT ≥ 0.8.0-pre.4。舊 BAT（`0.8.0-pre.3`）仍可用：待辦分頁照常顯示，看不到推薦標記與放棄按鈕，但推薦項排第一、說明有「（推薦）」，
  在塔台的輸入框打 `U-n：放棄`、`A-n：略過` 一樣有效。在 BAT 以外的終端直接回同一行文字即可。
- 換版後塔台第一次寫 `_tower-state.md` 時加上 `inbox_features: ["recommended", "dismiss"]`，之後每次寫入都帶；既有的待決項目不會被改寫。
- `interactive-prompts` 是 `on`（預設）時，塔台暫停改開原生選單；想照舊用文字回答，設 `*config interactive-prompts off`（加 `--save project` 保存）。
- 不設 `pending_reminder` 時是 `every`，回覆結尾的提醒與 6.1.x 相同；想少一點提醒才設 `on-change`。
- 狀態檔 `## YOLO 歷程` 計數器的舊標籤 `連續 FAILED:` 照讀，下次寫入改成新標籤 `連續 FAILED／BLOCKED`。
- 新規則從換版後新開的塔台 session 起生效；已開著的 session 仍照舊版規則。
- plugin 使用者：marketplace 更新後把 `ct@control-tower`、`ct-guide@control-tower` 升到 6.2.0（安裝指南 § 4.1〈用 plugin marketplace 安裝／升級〉）。

**從 `6.2.0-pre.1` 升級**：規則與 `6.2.0-pre.2` 相同，換 skill 檔案即可，不需要遷移。相對 pre.1 的差異是暫停選單的條文修正與 `pending_reminder`（見 `[6.2.0-pre.2]`），
以及本版的版號、文件與〈編號追蹤〉列名。狀態檔的 `ct_version` 在下一次寫入時自動變成 `"6.2.0"`。

**從 `6.2.0-pre.2` 升級**：規範相同，只有版號、文件與〈編號追蹤〉列名改變；換 skill 檔案即可，沒有新設定鍵、新的 frontmatter 欄位或新命令。
8 個 `SKILL.md` 版本註解都變了；內容有改的只有 `control-tower`（版號與引入標記、`memory-protocol.md` 範本的列名與一句說明、`version-governance.md` 版號表與
`methodology-adapters.md` 版本歷史加 6.2.0 列、`bmad.yaml` 註解）。狀態檔的 `ct_version` 在下一次寫入時自動變成 `"6.2.0"`；既有狀態檔的〈編號追蹤〉列名不必改。

### 本版內容（兩個預覽版合併整理）

- **推薦項**：塔台有推薦時，那個選項排第一、說明結尾加「（推薦）」，並在同一筆寫 `recommended`（選項代號，比對不分大小寫）；暫停訊息的選項清單照同一個排法。
  沒有推薦就兩者都不寫。BAT 0.8.0-pre.4 起顯示推薦標記並預設選取
- **放棄與略過**：`U-n：放棄`（可附原因或新方向）放棄一題、`A-n：略過`（可附原因）略過一項待執行；「放棄」「略過」只有在冒號後第一個詞時才算。
  放棄後不套用任何選項，工單狀態不改、yolo 暫停也維持；沒附文字時塔台在 `todo` 留一則「暫停中，等新方向」，附了文字就照文字重新對齊（改範圍或不可逆、發布的動作照舊先問你）。
  略過不是失敗：不開 BUG、不重開工單，決策日誌記為「未驗（使用者略過）」
- **一次處理好幾題**：`U-1、U-3：放棄 <原因>`、`A-2、A-3：略過`；分隔可用 `、`、`,`、全形 `，`，同一行可以混 `U` 和 `A`。已經不在清單的編號略過、其他照做，
  確認行列出略過了哪幾個；不接受 `U-*`、`U-1～U-3` 這類萬用字元與範圍，也不接受批次選同一個選項
- **能力旗標 `inbox_features`**：塔台每次寫狀態檔都寫 `["recommended", "dismiss"]`（`user_inbox: off` 也寫），BAT 看到 `dismiss` 才顯示放棄、略過、批次勾選與「全部放棄」；
  只放在狀態檔，不加進開工宣告
- **塔台暫停改開原生選單**（沿用 `interactive-prompts`，不新增設定）：斷點、非 yolo 的合併前確認、Worker 提問升級、塔台自己的提問，都先寫待決再開選單。
  題目寫完整（`U-n`、工單、要決定什麼）、推薦項排第一、標籤開頭放選項代號；選項 1～3 個時最後一定有「放棄（停下等新方向）」，剛好 4 個時在「其他」輸入「放棄」；
  沒有選項的題目與超過 4 個選項的題目改用文字。Codex 塔台與開工時 BAT 契約不是 `v2` 的分頁自動改用文字。選單、終端打字、待辦分頁的回答都算數，
  同一筆答過兩次時後到的那行照「編號已結」處理
- **按 Esc**：等於使用者中斷，Claude Code 直接結束那一回合。該筆待決照留（不算回答、不算放棄），塔台在下一則回覆開頭提醒哪幾筆的選單被關掉並重列；之後的暫停仍開選單
- **`pending_reminder`**（`every`／`on-change`，預設 `every`；回應 GitHub issue #1）：`every` 與 6.1.x 相同，有待決時每則回覆結尾都印；`on-change` 只在本 session 第一則回覆、
  清單**新增**項目時（移除不算，已有確認行）、你問「目前有什麼待決」或下 `*sync` 時（完整列出），以及暫停選單被 Esc 關掉後的下一則回覆印整行。
  狀態檔的三個清單、BAT 待辦分頁、暫停訊息與選單、`user_inbox` 不受影響。已知限制：「已經提醒過」靠對話內容判斷，對話被壓縮後可能多提醒一次
- **措辭釐清（規則不變）**：斷點 A 的「非預期」指通知字串不合法，合法回報的「需要協助」「部分完成」不是斷點 A——Worker 合法回報 `BLOCKED`／`FAILED`、連續計數還沒到上限而
  塔台要你決定下一步時，那一筆的來源是「塔台提問」；連續失敗計數的標題與計數器標籤改成「連續 FAILED／BLOCKED」（規則一直是兩者都 +1）
- **自檢**：`check-frontmatter.py` 另檢查 `recommended`（字串、對得到同一筆的選項代號、自由回答時不應有）與 `inbox_features`（字串清單；不認得的值不報錯）
- **`ct-help`〈與 BAT 協作〉**：推薦標記、放棄與略過（含批次）、新舊版本搭配、選單的放棄項、Esc 之後怎麼辦、`pending_reminder`

完整的條文改動逐項列在 CHANGELOG 的 `[6.2.0-pre.1]`、`[6.2.0-pre.2]`（預發行版的段落不在本頁）。

### Changed

- 版號 `6.2.0`：8 個 `SKILL.md` 版本註解、`control-tower/SKILL.md` H1、`version-governance.md` 範例與版號表（加 6.2.0 列）、`methodology-adapters.md` 版本歷史（契約不變）、
  `bmad.yaml` 版號註解；`ct-adapter-pstack` 版號 6.2.0（`adapter_version` 仍 0.2.6）
- 預覽標示改成正式版：`memory-protocol.md` 範例的 `ct_version`、§ 契約 v2 欄位 開頭的兩段引入說明；`memory-protocol.md`、`yolo-mode.md`、`control-tower/SKILL.md`
  在預覽版寫成 `v6.2.0-pre.2+`、「6.2.0-pre.2 釐清」的引入標記改成 `v6.2.0+`／「v6.2.0 釐清」；`ct-adapter-pstack` 的說明
- `memory-protocol.md` 狀態檔範本 § 🔢 編號追蹤：「待你決定」「待你執行」兩列改名 `待你決定（最大編號）`、`待你執行（最大編號）`，表下加一句
  「只記用過的最大編號；未決清單只在 frontmatter（〈契約 v2 欄位〉）」。這張表記的是用過的最大編號，不是待決清單；舊列名和待辦分頁、重列行同字，實機驗收時曾被讀錯。
  只改範本文字，沒有腳本讀這張表，既有狀態檔照舊
- 安裝指南：§ 2.71 改成正式版（版本需求、實機驗證、從 6.1.1 與兩個預覽版升級、已知未驗）；§ 1 加一列；§ 1、§ 4.1、§ 4.3 版號；
  § 13、§ 14 各列的版本標示改成 `v6.2.0+`
- 本段〈已知未驗〉依實機驗收結果改寫，已驗與未驗分列

### Unchanged

- 規則與 `6.2.0-pre.2` 相同：狀態檔欄位的名稱、型別與語意；回答格式（含放棄、略過與批次）；〈暫停的提問方式〉；`pending_reminder` 的兩個值與預設；
  `check-frontmatter.py` 的檢查項、輸出與 exit code
- `bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 仍寫 `["recommended", "dismiss"]`；`--set-role` 的參數與輸出、開工降級提示、契約 v2 的最低 BAT 版號 `0.8.0-pre.3`
- 狀態值、其他設定鍵與預設值、命令、派工命令、Worker（`ct-exec`、`ct-done`）的流程與通知字串
- 方法論契約 `ct-methodology-adapter/v1`、adapter 描述檔
- 歷史段落（本檔 `[6.2.0-pre.2]` 以前的段落、版號表舊列、安裝指南 § 2.70 以前的章節）與「v6.2.0+」等引入標記不改

### 實機驗證（已驗證）

在 BAT 0.8.0-pre.4 的測試版上，用隔離的 BAT 執行環境與隔離的 claude 設定目錄實機跑過兩輪：先以 6.2.0-pre.1 跑完整清單，再以 6.2.0-pre.2 補跑修正過的部分。
第一輪唯一不合格的「3 個選項的選單沒有放棄」與沒觸發到的「Esc 後的提醒」，都在 6.2.0-pre.2 修正條文後補跑通過；CT 端判定全部通過。

- **推薦項**：有推薦時選項排第一、說明有「（推薦）」並寫 `recommended`；自由回答的題目不寫 `recommended`；BAT 顯示推薦標記並預設選取
- **`inbox_features`**：換版後第一次寫狀態檔就帶上，之後每次寫入都帶；開工宣告照舊只帶契約版本；`check-frontmatter.py` 對驗收過程中的狀態檔全部通過
- **放棄與略過**：單筆 `U-n：放棄`（沒附文字：移除、清掉工單的 `waiting_user`、工單狀態不變、`todo` 留暫停說明、決策日誌一筆；附了文字：照文字重新對齊，改範圍時先問）；
  `A-n：略過`（記為「未驗（使用者略過）」、不開 BUG、工單狀態不變）
- **批次與已結編號**：`U-1、U-3、U-4：放棄` 其中一個已結時，其他照做、確認行列出略過的編號、決策日誌只記一筆；BAT「全部放棄」送出的是明確編號
- **不支援的寫法**：`U-*`、`U-1～U-3：放棄`、批次選同一個選項，塔台都不猜、回一行說明，狀態檔不變
- **新舊版本搭配**：CT 6.2.0 搭 BAT 0.8.0-pre.3（待辦分頁照常、沒有標記與按鈕、手打 `U-n：放棄` 有效）；CT 6.1.1 搭新 BAT（沒有 `inbox_features`，沒有標記與放棄控制項，其他照舊）
- **暫停的原生選單**：先寫待決並自檢、再開選單；題目含 `U-n` 與工單；選項 1～3 個時最後一項是「放棄（停下等新方向）」，在選單選它照放棄處理；
  在「其他」輸入「放棄 …」也算放棄；自由回答的題目改用文字
- **Esc**：該筆照留、沒有記成回答；下一則回覆開頭提醒並重列；之後的暫停仍開選單
- **選單與待辦分頁的競態**：選單開著時 Worker 的完成通知被保留，沒有替你選；同一筆先在選單答、又從待辦分頁送另一個答案時，後到的那行照「編號已結」處理、不重複套用
- **自動改用文字**：`interactive-prompts: off`，以及開工時 BAT 契約不是 `v2`（舊 BAT 只重送一次宣告）的分頁，暫停都用文字範本，推薦項照排
- **`pending_reminder: on-change`**：設定可查；Esc 後那一則重列；沒有新項目的回覆不重列；新增一筆時整行重列；問「目前有什麼待決」時完整列出；移除不觸發

### Known unverified（已知未驗）

`[6.1.0]` 的 7 項、`[6.1.1]` 的 2 項不變。`[6.2.0-pre.1]`、`[6.2.0-pre.2]` 列的項目除 Codex 塔台外都已在實機驗過（見上方〈實機驗證〉）。本版仍未實機驗證的路徑：

1. Codex 塔台：沒有選單，暫停只走文字範本，放棄與略過照文字回答；沒有 Codex 環境，未實機確認
2. 塔台提問以外的暫停改開選單：斷點 A／B-1／B-2／C／E、非 yolo 的合併前確認、Worker 提問升級，實機只走過「塔台提問」這一種來源
3. 選項剛好 4 個（題目結尾提示在「其他」輸入「放棄」）與超過 4 個（改用文字）的題目：沒有出現過
4. 不在 BAT 裡的終端開選單（開工面板 `BAT 契約：略過（非 BAT）` 時照 `on`）：實機都是 BAT 內的 Claude Code 塔台
5. 連續 FAILED／BLOCKED 計數器的新標籤：驗收期間沒有連續失敗到寫出計數器
6. `pending_reminder: on-change` 在對話被壓縮之後的行為（已知限制：可能多提醒一次）：驗收回合少，沒有發生壓縮

:::

## 延伸閱讀 {#further-reading}

- CT `CHANGELOG.md`（共 86 個版本；本頁列最近 10 版）
- CT `version-governance.md` § 歷史版號表
- [演進史](./evolution)：更早的 76 版與九個世代

Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
