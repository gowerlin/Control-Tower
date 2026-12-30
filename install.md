---
title: 安裝
description: 在 Claude Code、Codex 或 Antigravity CLI（agy）安裝與升級 CT 的 8 個 skill：zip 手動安裝（備份、暫存複驗、替換、逐檔比對）與 plugin marketplace 安裝、回退方式，以及在 claude.ai 能用到什麼程度。
---

<script setup>
import { useData } from 'vitepress'
import bmadGuide from './data/bmad-guide.json'
import bmad7Guide from './data/bmad7-guide.json'

const { theme } = useData()
const mkt = theme.value.marketplaceRepo
</script>

# 安裝

CT 是 8 個 skill，裝在你電腦上 Agent CLI 的 skill 目錄裡：可以下載 zip 手動安裝，v5.14.0 起也可以用 plugin marketplace 安裝。目前版本 <VersionBadge />。 {.ct-lead}

## 你需要什麼 {#requirements}

- **一個 Agent CLI**：Claude Code 或 Codex，擇一或兩個都裝；6.5.0 起也可以用 Antigravity CLI（agy，只能 zip 手動安裝，見[用 Antigravity CLI（agy）](#agy)）。塔台和 Worker 可以用同一種，也可以不同。
- **一個 git repo**：工單、塔台狀態與決策日誌都寫在專案的 `_ct-workorders/` 底下，和程式碼一起進版控。
- **可選：BAT**。有 <BatLink>Better Agent Terminal</BatLink> 時，塔台可以直接開 Worker 分頁、Worker 做完自動通知塔台；沒有也能用，塔台改給你剪貼簿或一行指令。
- **可選：BMad Guide Skill**。`bmad-guide` 是 BMad-Method 的互動式學習指南，有兩種用法：當 CT 的外部依賴，塔台偵測到它就啟用 Level 2，依專案階段查出該走哪一套 BMad 流程；也可以單獨裝，當作學 BMad-Method 的指南。見 [BMad Guide Skill](/guide/bmad-guide)。專案用 BMad-Method **v7** 的，改裝 `bmad7-guide`（6.7.0 起 CT 內建的 `bmad7` adapter 用它，要明寫 `methodology: bmad7`），見 [bmad7-guide](/guide/bmad7-guide)；兩個可以同時裝。
- **可選：其他增強**。mem0，偵測到而且專案的本地規則記了例外才啟用（6.0.0 起；ECC 的整合在 6.0.0 退場），見[功能總覽的能力等級](/features#levels)。

## 兩種安裝方式 {#methods}

| | zip 手動安裝 | plugin marketplace（v5.14.0 起） |
|---|---|---|
| 適用 | Claude Code、Codex、Antigravity CLI（agy，6.5.0 起）；**Codex 搭配 BAT 派工只能用這種** | Claude Code；不用 BAT 派工的 Codex |
| 怎麼裝 | 下載下面的 zip，照[第一次安裝](#first-install) | 一行 `marketplace add` 再裝 plugin，見[用 plugin marketplace 安裝](#plugin) |
| 怎麼更新 | 每次照[升級：四步](#upgrade)手動替換 | 交給 Agent CLI（Claude Code 要先開 auto-update；Codex 啟動時自動升級） |
| 呼叫寫法 | Claude Code `/ct-exec`；Codex `$ct-exec` | Claude Code `/ct-exec`（完整寫法 `/ct:ct-exec`）；Codex `$ct:ct-exec` |
| beta | 可以 | 不上架 |

同一個 Agent 上只留一種：兩種並存時手動安裝那份會蓋過 plugin 版，而且看不出差別。

<CtDownload />

## 發行物長什麼樣子 {#layout}

| 發行物 | 內容 |
|---|---|
| `BMad-Control-Tower-v<版號>/` | `skills/` 底下 8 個 skill 目錄，加上 `docs/`（安裝與使用指南、`CHANGELOG.md` 等） |
| `BMad-Control-Tower-v<版號>.zip` | 根層直接是 8 個 skill 目錄，不含 `docs/` |
| `BMad-Control-Tower-v<版號>-skills/`（v5.12.4 起） | 8 個單一 skill zip `<skill>-v<版號>.zip`，每個 zip 根層只有一個資料夾 `<skill>/`。給 claude.ai 上傳用（見 [claude.ai](#claude-ai-zip)），不用來安裝到 `~/.claude/skills/` |
| `bmad-guide-v<版號>.zip` | BMad Guide Skill，只有一個 skill。最上層是帶版號的資料夾 `bmad-guide-v<版號>/`，裡面是 `SKILL.md` 和 `references/`。版號跟 BMad-Method 走，不跟 CT |
| `bmad7-guide-v<版號>.zip`（6.7.0 起） | bmad7-guide（BMad-Method v7 的學習指南），版面同上：最上層是 `bmad7-guide-v<版號>/`。版號跟 BMad-Method v7 走 |

8 個 skill 是 `control-tower`、`ct-exec`、`ct-done`、`ct-status`、`ct-evolve`、`ct-help`、`ct-insights`、`ct-fieldguide`。**全部都要裝，而且塔台與 Worker 必須同一批升級**：塔台與 Worker 之間的協定會隨版本調整，混用新舊版時兩邊對不上。例如 v4.3 起模式由塔台在派工時以旗標傳給 Worker，舊塔台配新 Worker 時 yolo 就會失效、退回 ask。

## 安裝位置 {#paths}

| Agent | 安裝路徑 | 備份放哪裡 | 指令前綴 |
|---|---|---|---|
| Claude Code（zip 手動安裝） | `~/.claude/skills/<skill>/` | `~/.claude/skill-backups/` | `/`（例：`/ct-exec T0001`） |
| Codex（zip 手動安裝） | `~/.codex/skills/<skill>/` | `~/.codex/skill-backups/` | `$`（例：`$ct-exec T0001`） |
| Claude Code（plugin） | `~/.claude/plugins/` 底下（設了 `CLAUDE_CONFIG_DIR` 或 `CLAUDE_CODE_PLUGIN_CACHE_DIR` 時跟著搬，只算一處），由 Claude Code 管理 | 不備份 | `/`（例：`/ct-exec T0001`，完整寫法 `/ct:ct-exec T0001`） |
| Codex（plugin） | `~/.codex/plugins/` 底下，由 Codex 管理 | 不備份 | `$ct:`（例：`$ct:ct-exec T0001`） |
| Antigravity CLI（agy，zip 手動安裝，6.5.0 起） | `~/.gemini/config/skills/<skill>/`（**不是** `~/.agents/skills/`，見[用 Antigravity CLI（agy）](#agy)） | `~/.gemini/config/skill-backups/` | `/`（例：`/ct-exec T0001`） |

各端是**各自獨立的安裝**：升級其中一端不會更新其他端，請分別確認版號。plugin 的安裝目錄只能用 plugin 指令安裝、更新或移除，不要手動複製或修改裡面的檔案。

BMad Guide 裝在同一層：Claude Code 是 `~/.claude/skills/bmad-guide/`，Codex 是 `~/.codex/skills/bmad-guide/`，見[安裝 BMad Guide Skill](#bmad-guide)。bmad7-guide 也一樣，目錄名是 `bmad7-guide`（agy 端另有 `~/.gemini/config/skills/bmad7-guide/`），見[安裝 bmad7-guide](#bmad7-guide)。

::: warning 備份不要放在 skills/ 底下
`~/.claude/skills/` 第一層的每個子目錄都會被 skill 掃描器當成一個 skill 註冊。一份根層帶 `SKILL.md` 的備份會以舊版的說明進入路由候選，之後可能**靜默地**載入舊版、答出已經被新版推翻的內容。所以備份、暫存目錄、`.bak` 這類東西一律放在 `skills/` 之外。Codex 端的掃描器行為未經實測，規則比照辦理。
:::

## 第一次安裝（zip 手動安裝） {#first-install}

用 plugin 安裝的，見[用 plugin marketplace 安裝](#plugin)。

1. 取得發行物並解壓縮。
2. 把 8 個 skill 目錄複製到上表的安裝路徑，每個 skill 一個目錄（例如 `~/.claude/skills/control-tower/`）。不要帶 `.` 開頭的隱藏目錄。
3. 確認版號（見下一節），8 個都要是同一版。
4. **開一個新的 session**，在專案目錄輸入 `/control-tower`（Codex：`$control-tower`）。塔台會先顯示狀態面板，第一次使用時會建立 `_ct-workorders/`。

第一次安裝沒有東西要備份，下面升級流程的 Step 1 會自動略過還沒安裝的 skill；照升級流程跑一遍也可以。

## 確認現行版號 {#check-version}

版號寫在每個 `SKILL.md` 正文的第一個註解（例如 `<!-- control-tower-version: 6.16.0 -->`），frontmatter 不放版號。下面是 zip 手動安裝的查法；用 plugin 安裝的看 `plugin list --json`，見[確認 plugin 版號](#plugin-version)。

::: code-group

```bash [Claude Code]
grep -h -o "[a-z-]*-version: [0-9.]*" ~/.claude/skills/{control-tower,ct-*}/SKILL.md
```

```bash [Codex]
grep -h -o "[a-z-]*-version: [0-9.]*" ~/.codex/skills/{control-tower,ct-*}/SKILL.md
```

```bash [Antigravity CLI（agy）]
grep -h -o "[a-z-]*-version: [0-9.]*" ~/.gemini/config/skills/{control-tower,ct-*}/SKILL.md
```

:::

8 行的版號應該一致。v5.0.2 以前的舊版把版號放在 frontmatter 的 `version:`。

## 從 6.15.0 升級到 6.16.0 {#upgrade-6160}

6.16.0 是 v6 的第十六個 MINOR：**塔台的兩個熱檔另有「塔台讀取預算」（`_tower-state.md` 200 KB、`_decision-log.md` 400 KB），〈立即待辦〉只留本 session 的紀錄、收工時封存；工單可以事先寫〈允許的連帶修改〉，Worker 要你動手時改用固定的「需要使用者動手」題型；另有自檢指令、時區、commit 指令、探測寫法、工具清單建議等小修**。這一版依每月使用紀錄分析的結果：BAT 能讀 4 MiB 之後，狀態檔長到塔台一次讀不完也不會提示，塔台只好分段讀、用臨時腳本改檔，常常出錯；Worker 最常問塔台的兩類問題，一類塔台開單時就看得出來，另一類其實是要你做事。這一版沒有預覽版。6.15.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.15.0`（見[更版紀錄 v6.15.0](/versions/releases#v6-15-0)）。

- **只換 skill 檔，不需要遷移**：命令、設定鍵、狀態檔與工單的 frontmatter 欄位都和 6.15.0 相同，**沒有新設定鍵**；已經很長的〈立即待辦〉在第一次收工時才封存，不必先整理。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.15.0`、`VER=6.16.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.16.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。內容有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/decision-log-system.md`、`references/session-wrapup.md`、`references/work-order-template.md`、`references/work-order-system.md`、`references/yolo-mode.md`、`references/tower-config.md`、`references/archive-system.md`、`references/data-layer-architecture.md`、`references/context-hygiene.md`、`references/fieldguide-commands.md`、`scripts/check-frontmatter.py`；另有版號：`references/version-governance.md`、`references/methodology-adapters.md`、`references/adapters/bmad.yaml`）、`ct-exec`（`SKILL.md`）、`ct-insights`（`references/analysis-rules.md`、`scripts/ct-session-stats.py`）與 `ct-help`（`SKILL.md`）；其餘只改版號註解。有用 `ct-adapter-pstack` 的一併換成 6.16.0 的 zip（`adapter_version` 仍是 0.2.7，只改版號），沒裝的不必裝。
- **塔台讀取預算**：開工與 `*sync` 量檔時，`_tower-state.md` 另與 200 KB、`_decision-log.md` 另與 400 KB 取小，所以不論 BAT 回報多大的上限，超過就印一行收斂提示（例「⚠️ _decision-log.md 711,376 bytes，超過塔台讀取預算 400 KB，建議收斂」）。BAT 讀不到的 🔴 門檻不變（見[觀測與改進 › 塔台讀取預算](/deep/features/observability#tower-read-budget)）。
- **升級後可能多一行提示**：狀態檔超過 200 KB 或決策日誌超過 400 KB 的專案，即使在 BAT 回報 4 MiB 的環境，升級後開工也會看到這一行。狀態檔收工一次就會變小（下一點）；決策日誌照提示收斂，收斂目標一律約 200 KB。
- **〈立即待辦〉與收工封存**：〈立即待辦〉只放本 session 的紀錄與過去每個 session 一行摘要（最多 30 行），未完成的事寫在 frontmatter `todo` 與 § ⏳ 待處理事項；開工面板的「立即待辦」改從 `todo` 取（〈立即待辦〉還是舊寫法的檔照舊顯示，第一次收工時才改）。`*clear`／收工 的清單多一項不擋的 **S1**：本 session 的逐筆紀錄原文搬到 `_ct-workorders/_archive/tower-state/`、原處折成一行摘要（見[塔台收尾清單 › 〈立即待辦〉與收工封存](/deep/features/tower-wrapup#s1)）。近期完成摘要、進度快照、本 Session 決策日誌另有上限（20 列、40 行、30 行）。
- **工單的〈允許的連帶修改〉**（選填）：塔台開單時看得出本單會牽動 `affects_files` 以外的哪些檔，就事先寫出檔類、可以改的條件與限度；Worker 只在條件內改、在回報列「連帶修改」，不必再問（見[工單系統 › 允許的連帶修改](/deep/features/work-orders#allowed-edits)）。
- **「需要使用者動手」題型**（yolo）：Worker 要你登入、填金鑰、開裝置或實機實測才能繼續時，題目標題以 `[需要使用者動手]` 開頭、不給選項；塔台不代決，轉成「待你執行」的 `A-n` 並顯示「⏸ YOLO PAUSED — Worker 需要你動手」，你回 `A-n：完成`／`A-n：失敗 <說明>`／`A-n：略過` 即可（見[Worker 向塔台提問 › 需要你動手的題](/deep/features/worker-questions#user-action)）。
- **小修**：自檢等 CT 腳本寫出可以照抄的指令（Windows 上不能把寫成 `~/…` 或 `/c/…` 的路徑直接交給 python，見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）；取時間一律 `date "+%Y-%m-%dT%H:%M:%S%:z"`（輸出 `+08:00`）；commit 的完整指令形（選項寫在 `--` 前、新檔先 `git add`、沒有變更不 commit、Windows 上新檔的可執行位元）；讀 `AGENTS.md`、`CLAUDE.md` 改用 Glob／Read，不再顯示「1 failed」；`*insights tools` 不再把 CT skill 的同步副本列成建議停用（見[指令參考大全 › `*insights tools`](/reference/commands#insights-tools)）。
- **修正**：帶前綴的工單（例 `XX-T####-*.md`）歸檔時也放 `_archive/workorders/`；刪掉歸檔豁免裡從來沒有定義的 `pinned_items`，要留在熱區的單據寫進 § ⏳ 待處理事項或 § 📊 進度快照（原本就豁免，見[指令參考大全 › `*archive`](/reference/commands#archive)）。
- **BAT 不必升級**：需要的 BAT 與 6.15.0 相同（見[相容版本對照](/versions/compatibility)）；「需要使用者動手」沿用既有的提問通道與 `A-n` 回答格式。
- **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.15.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.16.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台照舊用 6.15.0 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.15.0 升到 6.16.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.16.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **已經驗過的**：用合成的狀態檔（315,729 bytes，〈立即待辦〉36 個 session）照規則跑一次第一次收工封存，狀態檔變成 7,738 bytes、逐筆紀錄分成 2 個封存檔（各 ≤ 200 KB、每段逐位元組相同），封存前量檔會印塔台讀取預算的提示、封存後不印；照抄的自檢指令在 Windows 的 Claude Code（Git Bash、PowerShell 7）、Codex、Antigravity CLI 都 exit 0；commit 的指令形在暫存 repo 實跑；`*insights tools` 在一台開發機實跑，建議停用從 62 項降到 52 項，CT skill 的副本沒有一項留在建議表；刪掉 `pinned_items` 後的熱區數法在 bash、pwsh 7、Windows PowerShell 5.1 都和預期相同。
- **還沒驗的**：收工封存沒有在真實塔台跑過；「需要使用者動手」題型沒有在真實 Worker 實跑；〈允許的連帶修改〉沒有在真實工單用過；塔台讀取預算的提示沒有在真實塔台開工時印過；照抄的自檢指令的 macOS／Linux 寫法沒有實跑。6.15.0 的兩項已知未驗照舊（見[從 6.14.0 升級到 6.15.0](#upgrade-6150)）。
- **要退回 6.15.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.15.0 的發行檔仍在 Release `ct-v6.15.0`。狀態檔與工單的 frontmatter 欄位沒有改；已經封存到 `_archive/tower-state/` 的紀錄留在原處（6.15.0 不讀它），開工面板的「立即待辦」又改回取〈立即待辦〉這一段。

## 從 6.14.0 升級到 6.15.0 {#upgrade-6150}

6.15.0 是 v6 的第十五個 MINOR：**熱區工單太多時，塔台開工與收尾會提醒你執行 `*archive`（新設定鍵 `archive_hint_threshold`，預設 300）；熱區工單的數法與 `ABANDONED` 的歸檔一併修正，另有四項小修**。之前只有 `*sync` 結束時會提示歸檔候選，而且 `auto_archive_prompt` 預設關閉；日常以派工、收單為主、很少跑 `*sync` 的專案，`_ct-workorders/` 會在沒有提醒的情況下累積到上千張，塔台、Worker 與 BAT 面板讀取都變慢。這一版依公開 issue #3 的建議加上提醒，只建議、不自動執行（見[指令參考大全 › `*archive`](/reference/commands#archive)）。這一版沒有預覽版。6.14.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.14.0`（見[更版紀錄 v6.14.0](/versions/releases#v6-14-0)）。

- **只換 skill 檔，不需要遷移**：命令、狀態檔與工單的格式都和 6.14.0 相同；新設定鍵不寫就用預設 `300`。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.14.0`、`VER=6.15.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.15.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。內容有改的是 `control-tower`（`references/archive-system.md`、`references/memory-protocol.md`、`references/session-wrapup.md`、`references/tower-config.md`、`references/auto-session.md`、`references/methodology-adapters.md`、`references/adapters/bmad7.yaml`（0.2.2）、`scripts/validate-adapter.py`、`SKILL.md`；另有範例與版號：`references/work-order-system.md`、`references/work-order-template.md`、`references/version-governance.md`、`references/adapters/bmad.yaml`）、`ct-insights`（`references/report-template.md`）與 `ct-help`（`SKILL.md`）；其餘 5 個只改版號註解。有用 `ct-adapter-pstack` 的一併換成 6.15.0 的 zip（`adapter_version` 0.2.7），沒裝的不必裝。
- **熱區數量提醒**：熱區工單多於 `archive_hint_threshold`（預設 `300`），而且其中可歸檔的有門檻的三分之一以上（預設 `100` 張）時，開工的塔台狀態面板在「立即待辦」之前印一行「📦 熱區已有 N 張工單，其中 M 張可歸檔；建議執行 *archive，減少掃描範圍與 token 消耗。」；`*clear`／收工 清單也多一個只提示的項目 W5（收尾時重新數），不影響「可以 clear」「可以收工」。只提醒：不自動執行 `*archive`、不開選單、不寫進待辦清單；確切的候選清單以 `*archive --dry-run` 為準（怎麼數見[指令參考大全 › `*archive`](/reference/commands#archive)）。
- **不想要提醒**：設 `archive_hint_threshold: 0`（例 `*config archive_hint_threshold 0 --save project`）。它和 `auto_archive_prompt` 是兩個獨立的鍵：已經用 `auto_archive_prompt: off`（預設）關掉 `*sync` 提示的專案，新提醒仍會出現。
- **熱區本來就超過門檻的專案**：升級後第一次開工就會看到提醒；執行 `*archive`（可先 `*archive --dry-run` 看清單）後熱區變小，提醒就不再出現。
- **數到的工單數可能變**：開工與 `*sync` 數熱區工單時，帶前綴的工單（`<前綴>-T*.md`）算進去，報告附檔（frontmatter `schema_kind` 不是 `workorder`、或沒有 frontmatter 的 `T*.md`）不算；之前只列 `T*.md`。
- **`ABANDONED` 的工單可以歸檔了**：之前歸檔規則的工單最終態沒有列它，這類工單永遠不會成為候選；升級後的下一次 `*archive` 會照 `archive_days` 列出來。
- **四項小修**：BAT 的 Recovery 提示（`RECOVERY_PENDING`）回報已回答之後，塔台只重派一次，那一次仍被擋就停下並說明怎麼做（見[派工 › 降級鏈](/deep/features/dispatch#fallback)）；`bmad7` adapter 0.2.2 的兩處說法照上游 7.3.0 改正（有票證的 bug 走 Amelia 的 `BUILD`、沒有票證的未知 bug 才走 `DEBUG`；臨時請求的監看檔名，見[功能總覽 › BMAD v7](/features#bmad7)），路由與狀態對應不變；`ct-adapter-pstack` 0.2.7 修正一個被 YAML 截斷的值（`ct_guard`），`validate-adapter.py` 多一個截斷警告；`*insights sessions` 的報告範本補「未計價」一行。
- **BAT 不必升級**：需要的 BAT 與 6.14.0 相同（見[相容版本對照](/versions/compatibility)）。BAT 0.8.5-pre.5 起，`RECOVERY_PENDING` 的錯誤訊息會指出提示在第一個 BAT 視窗；「找不到提示時結束 BAT 再重開」適用所有 BAT 版本。
- **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.14.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.15.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台不會印提醒，照舊用 6.14.0 的數法。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.14.0 升到 6.15.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.15.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **已經驗過的**：數法用合成熱區照規則檔的兩段指令（bash 版與 PowerShell 版；PowerShell 在 pwsh 7 與 Windows PowerShell 5.1 都跑）實際數過：356 張工單的觸發組（含帶前綴的、`ABANDONED`、只有 `created_at` 的、CRLF 的）數出 N=356、M=134，250 張與「400 張但只有 99 張可歸檔」兩組不觸發，三種 shell 都和預期相同；adapter 截斷警告在內建的 `bmad`、`bmad7` 與 `ct-adapter-pstack` 0.2.7 是 0 個，pstack 0.2.6 與一個合成的壞檔會出警告並指出行號。
- **還沒驗的**：熱區數量提醒沒有在真的大熱區（上千張工單）專案開工時實跑，上千張時的讀取時間沒有量過；`RECOVERY_PENDING`「回答後只重派一次、仍被擋就停下」沒有實機遇過。6.14.0 的已知未驗照舊（見[功能總覽 › BMAD v7 › 已知未驗](/features#unverified)）。
- **要退回 6.14.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.14.0 的發行檔仍在 Release `ct-v6.14.0`。狀態檔與工單的格式沒有改；退回後不再有熱區數量提醒（寫了 `archive_hint_threshold` 也不讀），`ABANDONED` 的工單又不會成為歸檔候選。

從 6.14.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.13.0 升級到 6.14.0 {#upgrade-6140}

6.14.0 是 v6 的第十四個 MINOR：**對應 BMAD-METHOD v7.3.0，`bmad7` 的執行層改派 Amelia（`bmad-agent-dev`）；v6 的 spec 流程一張執行工單可以涵蓋多個 story**。BMAD-METHOD 7.3.0 把建置、除錯、重構、測試與審查統一交給開發 agent Amelia，無人值守寫成 `bmad-agent-dev auto`；原本的 `bmad-build`、`bmad-build-auto` 改成已棄用、叫名字仍可執行，建置紀錄改寫成 result 檔（`*-result.md`），停下的原因（`blocked_reason`）改成自由文字，Amelia 預設還會自己 commit。6.14.0 的 `bmad7` 照 7.3.0 改了路由、監看檔、狀態對應與退役名單，Worker 叫 Amelia 時帶 `workflow.commit=none`，commit 仍由 CT 的規則負責；這些已在 BMAD-METHOD 7.3.0 的暫存專案以真的 Claude Code Worker 驗收（見[功能總覽 › BMAD v7](/features#bmad7)）。**只影響用方法論轉接的專案**：沒用方法論的專案沒有差別。這一版先出過預覽版 6.14.0-pre.1（沒有發布），驗收後定稿。6.13.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.13.0`（見[更版紀錄 v6.13.0](/versions/releases#v6-13-0)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：設定鍵、命令、狀態檔與工單的格式都和 6.13.0 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.13.0`、`VER=6.14.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.14.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。內容有改的只有 `control-tower`：`references/adapters/bmad7.yaml`（0.2.1）、`references/adapters/bmad.yaml`（0.2.4）、`references/methodology-adapters.md`、`references/work-order-template.md`、`references/work-order-system.md`、`references/auto-session.md`、`SKILL.md`（另有版號：`references/version-governance.md`、`references/memory-protocol.md` 的範例值）；其餘 7 個只改版號註解。`ct-adapter-pstack` 只改版號（`adapter_version` 仍是 0.2.6），沒裝的不必裝。
- **用 BMAD v7 的專案（`methodology: bmad7`）要 BMAD-METHOD 7.3.0 以上**：Amelia 的 `auto` 7.3.0 才有。還在 7.0～7.2 的專案，先把專案升到 7.3（`bmad setup`），或留在 CT 6.13.0。CT 讀的是 `bmad7-guide` 的版號，不是專案實際裝的版本，所以專案停在舊版時 CT 不會自動提醒；請同時把 [bmad7-guide](#bmad7-guide) 換成 7.3.0。
- **v7 專案要設 `active_initiative`**：在 `_bmad/custom/config.user.toml` 的 `[core]` 寫 `active_initiative = "<相對輸出資料夾的容器路徑>"`（BMAD 的個人設定檔，不進版控）。沒設時 Amelia 看到的是「no active ticket tree」，result 檔與 `deferred-work.md` 會落在輸出資料夾的根。由你或設定工單設，Worker 不改這個設定；塔台派 v7 執行層工單前會先確認。
- **v7 工單的變化**：執行層是 Amelia，無人值守派 `bmad-agent-dev auto ticket <ref> commit=none`（Amelia 不 commit，Worker 照 CT 規則只提交工單範圍內的檔）；舊的 `bmad-build`、`bmad-build-auto` 只在工單明寫時照跑，派工摘要提示已棄用與替代。監看檔改成 result 檔（同時認舊的 `*-plan.md`）；自由文字的 `blocked_reason` 一律對應工單 `BLOCKED`，修正後檢查仍紅、根因沒解才是 `FAILED`。無人值守的 `bmad-code-review` 沒有明說要修時帶 `workflow.fixes=handoff`（只報告、不改程式），審查深度改成 `low`／`medium`／`high`（預設 `medium`）。
- **用 v6 的專案**：不必做什麼，路由與狀態對應不變；已經開好、一張工單一個 story 的執行工單照常可用。新寫法是一張執行工單涵蓋 `stories.yaml` 的多個 story：每個 story 各叫一次 `bmad-build <spec-folder> <story-id>`，Worker 第一次叫 `bmad-build` 之前先 commit 工單，結果不同時照彙總規則判工單狀態（見[功能總覽 › v6 spec 流程](/features#bmad-v6-stories)）。
- **BAT 不必升級**：需要的 BAT 與 6.13.0 相同（見[相容版本對照](/versions/compatibility)）。
- **文件小修**：`control-tower/SKILL.md` 的 `--close-worker` 與 `--answer` 摘要寫全 `--notify-id "$BAT_TERMINAL_ID"` 等必帶參數，不再用「…」省略；BAT 的版號改寫成讀 BAT 安裝目錄 `resources/package.json` 的 `version`，或執行 `bat-terminal.mjs --version`（`BetterAgentTerminal.exe --version` 不印版號），只給人看，CT 不據此改變派工。
- **契約版本不變**：方法論轉接仍是 `ct-methodology-adapter/v1`、沒有新欄位；`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.13.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.14.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker 仍照 6.13.0 的 `bmad7` 路由。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.13.0 升到 6.14.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.14.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **已經驗過的**：在 BMAD-METHOD 7.3.0 與 6.12.4 的暫存專案，由塔台以 BAT 派真的 Claude Code Worker：Amelia `auto` 跑到 `built`、`commit=none` 被遵守、審查 `medium`／`low`、result 檔監看、塔台回寫 `done`、改檔前 `blocked` 判 `BLOCKED` 與清除後重派、審查 `fixes=handoff` 不改程式、明寫的舊 `bmad-build-auto` 照跑，以及 v6 一張工單兩個 story（先 commit 工單、兩個 story 各自 `done`、工單判 `DONE`）。
- **還沒驗的**：`FAILED` 那一列沒有實際觸發過；Amelia 改檔之後才 `blocked` 的重派、7.0～7.2 的專案、Antigravity CLI 與 Codex Worker、`ORCHESTRATE` 與審查深度 `high`、票證在外部 tracker 的專案、從 v6 遷移的舊 plan 由 Amelia 續跑、舊的互動 `bmad-build`，以及 v6 多個 story 結果不同時的彙總，都沒有以真 Worker 跑過（見[功能總覽 › BMAD v7 › 已知未驗](/features#unverified)）。6.13.0 的已知未驗照舊。
- **要退回 6.13.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.13.0 的發行檔仍在 Release `ct-v6.13.0`。狀態檔與工單的格式沒有改；退回後 `bmad7` 又照 7.2.1 的路由派 `bmad-build`／`bmad-build-auto`（在 7.3.0 的專案上已棄用、仍可執行）。

從 6.13.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.12.1 升級到 6.13.0 {#upgrade-6130}

6.13.0 是 v6 的第十三個 MINOR：**`*insights sessions` 的計價報告更清楚、Haiku 5.5 依 prompt 長度分段計價，API 額度 Worker 的模型係數補上 Fable 與 Haiku**。之前價目表沒有的模型只會算進 `unpriced_tokens`，整段都是這種模型時估算花費顯示 `0.0`，塔台與其他 session 的合計也沒有 `unpriced_tokens`，看起來像沒有花費；6.13.0 在報告裡列出是哪些模型、各多少 token（見[觀測與改進 › `ct-insights`](/deep/features/observability#insights)）。Claude Haiku 5.5 的官方價格依 prompt 長度分兩段，之前一律用低價估算，現在逐 request 判定。API 額度 Worker 的模型係數之前只分 Sonnet 0.5、其他 1，塔台指定 Fable 時預算少給一半、指定 Haiku 時多給約 40 倍，現在分成四級（見[API 額度 Worker › 預算](/deep/features/api-credit-worker#budget)）。這一版沒有預覽版。6.12.1 成為上一個穩定版，發行檔仍在 Release `ct-v6.12.1`（見[更版紀錄 v6.12.1](/versions/releases#v6-12-1)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：設定鍵、命令、狀態檔與工單的格式都和 6.12.1 相同；規則變更只有 API 額度 Worker 的模型係數（以及依規則重算的預算表）。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.12.1`、`VER=6.13.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.13.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。內容有改的是 `ct-insights`（`scripts/ct-session-stats.py`、`scripts/pricing.json`、`references/analysis-rules.md`）與 `control-tower`（`references/auto-session.md` § API 額度 Worker；另有版號：`SKILL.md`、`references/version-governance.md`、`references/memory-protocol.md` 的範例值、`adapters/bmad.yaml` 的註解），其餘 6 個只改版號註解。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **未計價模型清單**：`*insights sessions` 的報告加 `source.unpriced_models`，列出價目表沒有的模型 id 與各自的 token 數（多的在前；沒有未計價時是空清單，價目表讀不到時是 `null`）；`tower_usage`、`other_usage` 也加 `unpriced_tokens`（每張工單與每個 session 本來就有）；文字輸出有未計價時多一行「N tokens 未計價（模型：…），est_usd 不含這部分」。只新增欄位，既有欄位的名稱與意思、報告與快照的格式版本都不變。
- **Haiku 5.5 長 prompt 分段計價**：prompt（input＋快取讀取＋快取寫入，不含 output）超過 100,000 token 的 request，那個 request 的全部 token 用長 prompt 價 0.50、2.50、0.05、0.625、1（USD／百萬 token，依序 input、output、快取讀取、快取寫入 5 分鐘、快取寫入 1 小時），否則照舊 0.10、0.50、0.01、0.125、0.20；逐 request 判定，剛好 100,000 不算超過。價目表 `pricing.json` 的 `schema` 改成 `ct-session-stats-pricing/0.2`（多了選用的 `long_context`），`as_of` 是 2026-12-24；其他模型的價格不變。自己用 `--pricing` 指定的舊價目檔（`0.1`）照樣可以讀，只是不分段。
- **換版後，已經存在的 session 也照新規則計價**：有 Haiku 5.5 長 prompt request 的 session 估算花費會變高，其他 session 的數字不變。
- **API 額度 Worker 的模型係數與預算表**：塔台個別指定模型（工單寫 `api_model`）時，依序看模型 id：含 `fable` → 2、含 `haiku` → 0.025、含 `sonnet` → 0.5、其他（含 Opus、沒有指定）→ 1；本單預算低於 USD 1 時一律用 USD 1（所有模型同一個下限，Haiku 的四個類型都是 1）。沒有指定模型時照舊以 Opus 計，所以沒有個別指定模型的塔台只會看到預算值的微調：預算表依「每次發 MINOR 前重算」的規定重算，合併工單 3.27、docs 3.92 不變，bugfix 11.39 → 11.27、implementation 14.97 → 15.21（見[API 額度 Worker › 預算](/deep/features/api-credit-worker#budget)）。
- **BAT 不必升級**：需要的 BAT 與 6.12.1 相同（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.12.1 相同。`ct_version` 在下一次寫入時自動變成 `"6.13.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.12.1 的係數與預算表。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.12.1 升到 6.13.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.13.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **已經驗過的**：6.12.1 列為未驗的 5.6 模型字串已實測，本機 session 紀錄寫的是不帶日期的 `claude-opus-5-6`，`unpriced_tokens` 是 0；Sonnet 5.6 的字串本機還沒出現，照同一個規則推論是 `claude-sonnet-5-6`。Haiku 5.5 分段拿本機真實紀錄（48 個 prompt 超過 100,000 的 request）用 6.12.1 與 6.13.0 各跑一次，估算花費的差額與逐 request 另外手算的結果相同。
- **還沒驗的**：Fable、Haiku 的 API 額度 Worker 係數只依官方價格比與紙上核對，沒有實機派過 Fable 或 Haiku 的 API Worker，實際花費與預算的比例（尤其 Haiku 長 prompt 時）沒有量過。6.12.0 的已知未驗照舊（見[API 額度 Worker › 已知未驗](/deep/features/api-credit-worker#unverified)）。
- **要退回 6.12.1**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.12.1 的發行檔仍在 Release `ct-v6.12.1`。狀態檔與工單的格式沒有改；退回後報告不再列出未計價模型、Haiku 5.5 長 prompt 又照低價估算，API 額度 Worker 回到 Sonnet 0.5、其他 1 的係數與舊預算表。

從 6.12.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.12.0 升級到 6.12.1 {#upgrade-6121}

6.12.1 是 6.12.0 的 PATCH：**`*insights sessions` 的價目表補上 Claude Opus 5.6、Sonnet 5.6 等 4 個模型**。Claude Opus 5.6、Sonnet 5.6 已經上市，Claude Code 的 `opus`／`sonnet` 別名也已指向它們；6.12.0 的價目表沒有這些模型，`*insights sessions` 會把它們的 token 記成未計價（`unpriced_tokens`），整段都未計價時估算花費顯示 `0.0`。6.12.1 補上 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5，價格取自 Anthropic 官方 pricing 頁（見[觀測與改進 › `ct-insights`](/deep/features/observability#insights)）。6.12.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.12.0`（見[更版紀錄 v6.12.0](/versions/releases#v6-12-0)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：規則、契約、設定鍵、命令都和 6.12.0 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.12.0`、`VER=6.12.1`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.12.1（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。內容有改的只有 `ct-insights`（`scripts/pricing.json`、`references/analysis-rules.md`）；`control-tower` 只改版號（`SKILL.md`、`references/version-governance.md`、`references/memory-protocol.md` 的範例值、`adapters/bmad.yaml` 的註解），其餘 6 個只改版號註解。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **價目表加的 4 個模型**（USD／百萬 token，依序 input、output、快取讀取、快取寫入 5 分鐘、快取寫入 1 小時；查證日 2026-12-22）：Claude Opus 5.6 是 4、20、0.20、5、8（與 Opus 5.5 同價）；Claude Sonnet 5.6 是 2、10、0.10、2.50、4；Claude Fable 5.2 是 8、40、0.20、10、16；Claude Sonnet 5.5 是 2、10、0.10、2.50、4（之前也沒有列）。原有的 Opus 5.5、Fable 5.1、Haiku 5.5 不變。
- **換版後，已經存在的 session 也會重新計價**：之前算成未計價的 Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5 session 會有估算花費。模型比對仍是完全比對：session 紀錄裡的模型字串要與價目表的 id 完全相同才計價，不在價目表的模型照舊計入 `unpriced_tokens`。
- **API 額度 Worker 的預算表與模型係數不變**：Sonnet 5.6 的五項價格正好都是 Opus 5.6 的一半，「Opus 1、Sonnet 0.5」的係數照樣成立；Opus 5.6 與 Opus 5.5 同價，以 Opus 等價 USD 訂的預算表不用重算（見[API 額度 Worker › 預算](/deep/features/api-credit-worker#budget)）。
- **BAT 不必升級**：需要的 BAT 與 6.12.0 相同（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.12.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.12.1"`。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.12.0 升到 6.12.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.12.1`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **還沒驗的**：本機還沒有 Opus 5.6、Sonnet 5.6 的 session，session 紀錄實際寫入的模型字串沒有實測；依官方文件推論是不帶日期的 `claude-opus-5-6`、`claude-sonnet-5-6`，若出現其他寫法，那些 token 會計入 `unpriced_tokens`。6.12.0 的已知未驗照舊（見[API 額度 Worker › 已知未驗](/deep/features/api-credit-worker#unverified)）。
- **要退回 6.12.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.12.0 的發行檔仍在 Release `ct-v6.12.0`。狀態檔與工單的格式沒有改；退回後 Opus 5.6 等模型的 session 又會記成未計價。

從 6.12.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.11.0 升級到 6.12.0 {#upgrade-6120}

6.12.0 是 v6 的第十二個 MINOR：**API 額度 Worker**。有些方案每月附送 API 額度，但只涵蓋 `claude -p` 這類非互動執行；6.12.0 讓塔台在 BAT 允許、額度還有剩、工單又適合（合併、docs，或 `sizing: S` 的 implementation／bugfix）時，把這張單交給 BAT 的「API 額度」分頁用 `claude -p "/ct-exec <工單>"` 執行、扣附送額度，其餘照舊是訂閱 Worker（見[API 額度 Worker](/deep/features/api-credit-worker)）。Worker 看到 BAT 設的 `CT_RUN_MODE=print` 就不等待、不問人；BAT 拒絕、額度或預算用完時，塔台自動改派訂閱一次。同一版另修 `*insights sessions` 漏算隔離派工（worktree）的 session。由預覽版 6.12.0-pre.2 定稿：已在 BAT `0.8.4-pre.6` 用真的 API key 實機驗收，並依驗收結果補了五處說明。6.11.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.11.0`（見[更版紀錄 v6.11.0](/versions/releases#v6-11-0)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：狀態檔格式與命令不變；新設定鍵 `api_credit_worker` 不寫就是 `auto`，新工單欄位 `credit` 等只在派 API 額度 Worker 時由塔台寫。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.11.0`、`VER=6.12.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.12.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`references/auto-session.md`、`references/work-order-system.md`、`references/yolo-mode.md`、`references/work-order-template.md`、`references/tower-config.md`、`references/memory-protocol.md`、`references/merge-workorder.md`、`references/version-governance.md`、`scripts/check-frontmatter.py`，以及 `SKILL.md` 的摘要、`adapters/bmad.yaml` 的註解）、`ct-exec`、`ct-done`、`ct-insights` 與 `ct-help`（新增一段說明），其餘 3 個只改版號。**`control-tower`、`ct-exec`、`ct-done`、`ct-insights` 要一起換**：塔台端的判斷與派工在 `control-tower`，`CT_RUN_MODE=print` 在 `ct-exec`、`ct-done`，worktree 統計在 `ct-insights`；一起換，塔台與 Worker 才是同一版規則。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **沒有 `apiCreditWorker` 鍵的 BAT，行為與 6.11.0 相同**：所有 Worker 照舊是訂閱 Worker，派工命令、輸出與 exit code 判讀都不變；舊 BAT 不會設 `CT_RUN_MODE`，Worker 也照舊執行。BAT 的開關預設停用，所以裝了新 BAT 也是零變化，直到你自己打開。
- **要用 API 額度 Worker**：需要 BAT `0.8.4-pre.6` 以上（含正式版 0.8.4），並在 BAT 設定打開「自動判斷使用 API 額度」、存好 API key、設好本期預算。CT 這邊不用設定（`api_credit_worker` 預設 `auto`，跟著 BAT 的開關）；某個專案不想用時設 `api_credit_worker: off`。CT 只看 `apiCreditWorker` 鍵在不在、不比 BAT 版號；其他功能需要的 BAT 與 6.11.0 相同（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.11.0 相同；`_tower-state.md` 不加欄位。`ct_version` 在下一次寫入時自動變成 `"6.12.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker 仍照 6.11.0。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.11.0 升到 6.12.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.12.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.12.0 的預覽版升級**：6.12.0-pre.1、pre.2 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.2 多了兩點：BAT 版號寫成 `0.8.4-pre.6`（pre.2 時 BAT 還沒發版）；依實機驗收補的五處說明（`--max-budget-usd` 是軟上限、塔台個別覆寫預算不低於 USD 1、BAT 派工時不檢查剩餘額度、`auth-token` 只看會傳進 Worker 分頁的變數、Worker 沒有 commit 的隔離工單免合併）。判斷表、預算、派工與處置的做法不變，用 pre.2 跑過的專案不必改什麼；從 pre.1 升級另加 pre.2 的塔台端。
- **要退回 6.11.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.11.0 的發行檔仍在 Release `ct-v6.11.0`。工單上的 `credit` 等欄位留著沒關係（舊版不讀）；退回後塔台一律派訂閱 Worker。

從 6.11.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.10.1 升級到 6.11.0 {#upgrade-6110}

6.11.0 是 v6 的第十一個 MINOR：**熱檔大小預算依 BAT 回報的讀檔上限分兩級**。決策日誌的索引表保留全部決策、只會越來越大，長期在用的專案光是索引就快超過 400 KB 預算，收斂再也壓不回去。BAT `0.8.4-pre.1` 起在塔台分頁的 `bat_whoami` 回報 `ctReadLimitBytes`（BAT 指揮塔面板讀 CT 熱檔的上限，目前 4 MiB），塔台開工時讀到就用「上限 × 0.75」當預算（4 MiB → 3 MiB）；**讀不到就和 6.10.1 完全相同**（見[觀測與改進 › 兩級預算](/deep/features/observability#budget-tiers)）。同一版另寫明 Worker 用 BAT 通道提問時，題目是一個 JSON 物件（見[Worker 向塔台提問](/deep/features/worker-questions#channels)）。由預覽版 6.11.0-pre.1 定稿：塔台取值、兩級門檻、`*sync` 沿用、收斂與 BAT 決策頁已聯合驗收，並依驗收與 BAT 的確認釐清五處條文。6.10.1 成為上一個穩定版，發行檔仍在 Release `ct-v6.10.1`（見[更版紀錄 v6.10.1](/versions/releases#v6-10-1)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：契約欄位、狀態檔格式、設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都和 6.10.1 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.10.1`、`VER=6.11.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.11.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`references/memory-protocol.md`、`references/decision-log-system.md`、`references/work-order-system.md`、`references/auto-session.md`、`references/version-governance.md`、`SKILL.md`、`adapters/bmad.yaml` 的註解）與 `ct-exec`（BAT 提問通道的摘要），其他 6 個只改版號。**`control-tower`、`ct-exec` 要一起換**：預算分級與收斂在 `control-tower`，提問題目寫成 JSON 的修正在 `ct-exec`，兩個一起換，塔台與 Worker 才是同一版規則。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **沒有 `ctReadLimitBytes` 的環境，行為與 6.10.1 相同**：舊 BAT、舊 bat-server、不在 BAT 裡、Codex 或 Antigravity CLI 塔台沒有 BAT MCP 時，照舊用 400 KB 預算與 512 KiB 上限（超過時的提示行多標明「BAT 未回報上限」）。
- **BAT**：要用 3 MiB 預算，需要 BAT `0.8.4-pre.1` 以上（預覽版）；**遠端視窗的 bat-server 也要升到同一版**，沒升的那台不回報上限，從那個視窗開的塔台照 400 KB 級。CT 只看欄位在不在、不比 BAT 版號，舊 BAT 不必升級也不會出錯；其他功能需要的 BAT 與 6.10.1 相同（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.10.1 相同；狀態檔不加預算欄位。`ct_version` 在下一次寫入時自動變成 `"6.11.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker 仍照 6.10.1。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.10.1 升到 6.11.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.11.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.11.0 的預覽版升級**：6.11.0-pre.1 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.1 多了兩點：BAT 版號寫成 `0.8.4-pre.1`；五處條文釐清（讀取契約表「總覽」列、「無法讀取」附的上限數字隨 BAT、宣告還原的範圍、400 KB 級的收斂範圍可以延伸到最新的決策、封存檔名寫整段範圍）。取值、門檻與收斂的做法不變，用 pre.1 跑過的專案不必改什麼。
- **要退回 6.10.1**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.10.1 的發行檔仍在 Release `ct-v6.10.1`。狀態檔與決策日誌的格式沒有改；退回後塔台照 6.10.1 的 400 KB 預算量檔，超過的熱檔照舊印收斂提示。

從 6.10.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.10.0 升級到 6.10.1 {#upgrade-6101}

6.10.1 是 6.10.0 的 PATCH：**開原生選單時，待決與 `menu_open` 同一筆寫入；選單題目的 `header` 寫題號**。BAT 的選單交接（塔台開著原生選單時，你在待辦分頁作答，BAT 代按 Esc 關掉選單再送出回答）靠狀態檔的 `menu_open` 判斷選單會不會開。6.5.1～6.10.0 建議分兩步寫，待辦分頁在第一步存檔時就顯示題目；你在兩步之間作答時，BAT 看不到 `menu_open`，直接把回答送進塔台終端，幾秒後選單才開，選單卡住要手動關。6.10.1 起建議改成一步，Claude Code 選單每題的 `header` 也寫題號（見[待辦分頁 › `menu_open` 的寫入順序](/deep/features/bat-todo#menu-open-two-step)）。6.10.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.10.0`（見[更版紀錄 v6.10.0](/versions/releases#v6-10-0)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：契約欄位、狀態檔格式、設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都和 6.10.0 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.10.0`、`VER=6.10.1`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.10.1（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。條文有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/tower-config.md`、`references/yolo-mode.md`、`references/version-governance.md`、`adapters/bmad.yaml` 的註解），其他 7 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **BAT 不必升級**：需要的 BAT 與 6.10.0 相同。BAT `0.8.2-pre.1` 起（已含在 `0.8.2` 正式版）就會在 `menu_open` 存在時保留選單開出來之前送出的回答，新順序讓這個保護從題目出現那一刻就生效（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 `menu_open` 的形狀都與 6.10.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.10.1"`。
- **Codex 塔台、`interactive-prompts: off`、沒有用 BAT 的人**：沒有差別。
- **新順序從換版後新開的 session 起生效**：已經開著的塔台照舊版的兩步寫，不算違規；兩種寫法 BAT 都讀得懂。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.10.0 升到 6.10.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.10.1`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **要退回 6.10.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.10.0 的發行檔仍在 Release `ct-v6.10.0`。狀態檔與決策日誌的格式沒有改。

從 6.10.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.9.0 升級到 6.10.0 {#upgrade-6100}

6.10.0 是 v6 的第十個 MINOR：**工單可以列出給人看的產出文件**。工單產出、要給人閱讀或對外交付的文件（報告、規格、試算表……），由 Worker 在收尾時寫進工單 frontmatter 的選填鍵 `deliverables`；塔台開單時在〈預期產出〉把這類文件標成「（給人看）」，收單時核對；BAT `0.8.3-pre.2` 以上把各工單的產出文件集中列出（見[工單系統 › 工單的產出文件](/deep/features/work-orders#deliverables)）。由預覽版 6.10.0-pre.1 定稿：Worker 實寫、`ct-done` 補寫、塔台收單核對與 BAT 讀取端已聯合驗收，並依驗收結果修正五處。6.9.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.9.0`（見[更版紀錄 v6.9.0](/versions/releases#v6-9-0)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：設定鍵、狀態檔格式、命令都和 6.9.0 相同；`check-frontmatter.py` 既有的檢查與代碼不變，只新增 `deliverables` 與 `deliverables-empty-list` 兩個代碼。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.9.0`、`VER=6.10.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.10.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`references/work-order-template.md`、`references/work-order-system.md`、`references/memory-protocol.md`、`references/archive-system.md`、`references/version-governance.md`、`SKILL.md`、`scripts/check-frontmatter.py`、`adapters/bmad.yaml` 的註解）、`ct-exec` 與 `ct-done`，其他 5 個只改版號。**`ct-exec`、`ct-done` 要和 `control-tower` 一起換**：收尾寫 `deliverables` 的規則在 Worker 端，自檢用的 `check-frontmatter.py` 在 `control-tower`。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **沒有在〈預期產出〉標「（給人看）」的專案零變化**：Worker 不寫這個鍵，收單、歸檔照舊。
- **BAT**：要在 BAT 看到產出文件，需要 BAT `0.8.3-pre.2` 以上（預覽版）。舊 BAT 不認得這個鍵、直接忽略，工單卡片與其他功能照舊，不必和 CT 同時升級；其他功能需要的 BAT 與 6.9.0 相同（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.9.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.10.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker 仍照 6.9.0。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.9.0 升到 6.10.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.10.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.10.0 的預覽版升級**：6.10.0-pre.1 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.1 多了五處修正：BAT 讀到超長或格式不符欄位的行為改成實際行為（截斷，不是丟掉）；`series` 同一路徑要一致；`..`／`~` 只擋路徑段（放寬，`a..b.md` 這類檔名現在可以）；`ct-exec` 英文摘要補「沒給的 `series`／分類／版次不自己加、每筆寫一句 `summary`」；`ct-exec` Commit rules 補「commit 沒成功前不寫成已提交」。用 pre.1 寫好的工單不必改。
- **要退回 6.9.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.9.0 的發行檔仍在 Release `ct-v6.9.0`。已寫進工單的 `deliverables` 不必刪，6.9.0 不讀它。

從 6.9.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.8.1 升級到 6.9.0 {#upgrade-690}

6.9.0 是 v6 的第九個 MINOR：**`auto_commit` 也管塔台自己寫的檔**。6.8.1 以前 `auto_commit` 只管塔台直接處理的小變動，塔台寫狀態檔、決策日誌、工單之後要不要 commit 沒有寫；6.9.0 起，`auto_commit: on` 時塔台每次回覆結束前，把這次寫過的塔台檔 commit 成一個 commit（只列這些路徑，與產品小變動分開兩個 commit，產品先），預設 `ask` 與 `off` 平日不逐次 commit、照收尾清單 C6 處理（見[塔台收尾清單 › 塔台檔的 commit](/deep/features/tower-wrapup#auto-commit)）。由預覽版 6.9.0-pre.1 定稿，Claude Code、Codex、Antigravity CLI 三種塔台已自動驗收。6.8.1 成為上一個穩定版，發行檔仍在 Release `ct-v6.8.1`（見[演進史 › 版本一覽 v6.8.1](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移、不需要改設定**：設定鍵與預設值（`auto_commit` 仍是 `ask`）、狀態檔與工單格式、命令、`check-frontmatter.py` 的檢查與代碼都和 6.8.1 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.8.1`、`VER=6.9.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.9.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`references/tower-config.md`、`SKILL.md`、`references/work-order-system.md`、`references/session-wrapup.md`、`references/yolo-mode.md`、`references/memory-protocol.md`、`references/version-governance.md`、`adapters/bmad.yaml` 的註解）與 `ct-help`，其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **`auto_commit: on` 的專案 commit 會變多**：每則寫了塔台檔的回覆多一個 `chore: … (control-tower)` 的 commit；同一則回覆也改了產品小變動時是兩個 commit（產品檔先、塔台檔後）。
- **預設 `ask` 與 `off` 的專案平日不變**：塔台檔照舊在 `*clear`／收工時處理。不想讓塔台檔進 commit 歷史的，維持 `ask` 或改 `off`。
- **不升級 BAT 也能用**：需要的 BAT 與 6.8.1 相同，BAT `0.8.2` 正式版已包含所有門檻（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.8.1 相同。`ct_version` 在下一次寫入時自動變成 `"6.9.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.8.1。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.8.1 升到 6.9.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.9.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.9.0 的預覽版升級**：6.9.0-pre.1 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.1 只多了三處措辭（commit 失敗時產品檔與塔台檔各寫一行、不是 git repo 時順帶一句「略過 commit」可以接受、`SKILL.md` 摘要補上「產品先、塔台檔後、不合併」），行為相同。
- **要退回 6.8.1**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.8.1 的發行檔仍在 Release `ct-v6.8.1`。狀態檔與決策日誌的格式沒有改；已經產生的 commit 留在歷史裡。

從 6.8.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.8.0 升級到 6.8.1 {#upgrade-681}

6.8.1 是 6.8.0 的 PATCH，**行為不變**：依實測改寫 6.8.0 的〈已知未驗〉，並加一句長形提醒。6.8.0 留下的三項都已實測：Antigravity CLI 塔台的 `ask_question` 題目寫長形（通過）、同一則回覆混用短形與長形（Claude Code 塔台沒有意外混用，Codex 塔台偶爾漏寫前綴）、空清單寫成 `[]`（實測 0 次）。針對 Codex 塔台漏寫的地方補一句：工具呼叫之間的進度文字、收尾或總結句、決策日誌記回答的那一筆也寫長形（見[待辦分頁 › 題號前綴](/deep/features/bat-todo#prefix-storage)）。6.8.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.8.0`（見[演進史 › 版本一覽 v6.8.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，行為不變**：不需要遷移、不需要改設定；狀態檔格式、設定鍵、命令、`check-frontmatter.py` 的檢查與代碼都和 6.8.0 相同。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.8.0`、`VER=6.8.1`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.8.1（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。措辭有改的是 `control-tower`（`SKILL.md`、`references/memory-protocol.md`、`references/version-governance.md`、`adapters/bmad.yaml` 的註解），其他 7 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **沒設 `project-prefix` 的專案**：和 6.8.0 完全相同。
- **不升級 BAT 也能用**：需要的 BAT 與 6.8.0 相同，BAT `0.8.2` 正式版已包含所有門檻（待辦分頁顯示長形 `XX-U-48` 仍要 `0.8.2-pre.9` 以上；契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`、自動換新仍是 `0.8.2-pre.5`；見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`、`inbox_features` 的值與 6.8.0 相同。`ct_version` 在下一次寫入時自動變成 `"6.8.1"`。
- **新的提醒從換版後新開的 session 起生效**：已經開著的塔台照舊，規則本身沒有變。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.8.0 升到 6.8.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.8.1`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **要退回 6.8.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.8.0 的發行檔仍在 Release `ct-v6.8.0`。狀態檔與決策日誌的格式沒有改。

從 6.8.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.7.0 升級到 6.8.0 {#upgrade-680}

6.8.0 是 v6 的第八個 MINOR：**待決、待執行編號顯示專案前綴**。同時開好幾個專案的塔台時，每個專案都有自己的 `U-48`，看不出是哪個專案的題；專案設了 `project-prefix`（例 `XX`）之後，塔台給你看的文字寫成 `XX-U-48`、`XX-A-3`。狀態檔的編號欄位照舊存短形，只在頂層多一行 `id_prefix`，所以舊版 BAT 照常運作；回答寫長形或短形都收，別的專案的前綴不處理（見[待辦分頁 › 題號前綴](/deep/features/bat-todo#prefix)）。另加 `check-frontmatter.py` 的空清單提示 `v2-empty-list`（只提示、不擋）。6.7.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.7.0`（見[演進史 › 版本一覽 v6.7.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移、不需要改設定**。**沒設 `project-prefix` 的專案沒有任何變化**：給你看的文字和 6.7.0 一字不差，狀態檔只多了 `inbox_features` 的值 `prefix`（讀者不必處理）。沒有新設定鍵、新命令或新的工單欄位。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.7.0`、`VER=6.8.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.8.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md`、`SKILL.md`、`yolo-mode.md`、`tower-config.md`、`cross-project-coordination.md`、`session-wrapup.md`、`decision-log-system.md`、`work-order-template.md`、`work-order-system.md`、`auto-session.md`、`version-governance.md`、`adapters/bmad.yaml` 的註解、`scripts/check-frontmatter.py`）與 `ct-help`，其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **要用題號前綴**：`*config project-prefix XX --save project`（2～4 個大寫英文字母）。注意：`project-prefix` 原本就是工單 ID 的前綴，**設了之後新工單 ID 也會帶前綴**（`XX-T0001`），已經有的工單不改名；只讓題號帶前綴、工單不帶目前做不到。清單裡的舊題從下一次寫入起也顯示成長形（編號不變、不重編），之前寫進決策日誌的紀錄不改。
- **BAT**：待辦分頁顯示長形 `XX-U-48` 要 BAT `>= 0.8.2-pre.9`（已含在 BAT `0.8.2` 正式版）；**更舊的 BAT 顯示短形 `U-48`、照常能回答**，塔台的回覆文字仍是長形，兩邊指同一題。BAT 送出的回答新舊版都是短形，塔台照收。CT 不看 BAT 的版號，先升哪一邊都不會壞。其他最低版本都不變（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`、自動換新仍是 `0.8.2-pre.5`；見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 仍是 `1`，`menu_open`、`next_ids` 與各編號欄位的格式不變。`ct_version` 在下一次寫入時自動變成 `"6.8.0"`。
- **換版後自檢可能多一行提示**：狀態檔把沒有項目的清單寫成 `[]` 時，`check-frontmatter.py` 提示 `v2-empty-list`（規則是沒有項目就不寫這個鍵）；只是提示，不影響結果，讀者也當成沒有項目。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.7.0。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.7.0 升到 6.8.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.8.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.8.0 的預覽版升級**：6.8.0-pre.1 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.1 只多了空清單提示與 BAT 版號的說明，前綴的規則與 pre.1 相同。
- **要退回 6.7.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.7.0 的發行檔仍在 Release `ct-v6.7.0`。`_tower-state.md` 與決策日誌的格式沒有改；6.7.0 的塔台不認得頂層 `id_prefix`，下一次寫入時就不再寫，文字回到短形。

從 6.7.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.6.0 升級到 6.7.0 {#upgrade-670}

6.7.0 是 v6 的第七個 MINOR：CT 內建第二份 BMAD 方法論轉接 `bmad7`，給 BMAD-METHOD v7 用，與 v6 的 `bmad` 並列，**預設仍是 v6**（`methodology` 沒設時永遠不會自動選 `bmad7`）。v7 的 build 停在 `built`，Worker 不寫 `done`，由塔台收單後回寫；`auto` 遇到 v7 專案（含 v6→v7 遷移中）時這張工單不帶方法論、派工摘要警告一次（見[功能總覽 › BMAD v7（`bmad7`）](/features#bmad7)）。另有兩項小改動：收尾清單在**不是 git repo 的專案**改成列出寫過的塔台檔與驗證證據（仍是擋住項，見[塔台收尾清單 › 不是 git repo 的專案](/deep/features/tower-wrapup#non-git)），決策編號超過三位數的寫法寫明。6.6.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.6.0`（見[演進史 › 版本一覽 v6.6.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移、不需要改設定**。**沒有用 BMAD v7 的專案，行為和 6.6.0 相同**，什麼都不用改。沒有新設定鍵、新命令或新的 frontmatter 欄位。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.6.0`、`VER=6.7.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.7.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（新檔 `references/adapters/bmad7.yaml`，以及 `methodology-adapters.md`、`work-order-system.md`、`work-order-template.md`、`tower-config.md`、`onboarding.md`、`enhancement-integration.md`、`auto-session.md`、`session-wrapup.md`、`decision-log-system.md`、`SKILL.md`、`scripts/validate-adapter.py`）、`ct-help`、`ct-exec`（一句）、`ct-insights`（讀決策編號的正則），其他 4 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **要用 BMAD v7**（四步，不用 v7 的跳過）：
  1. 安裝 BMAD v7，並由你先在專案跑過 `bmad setup`；Worker 不會在工單裡替你跑 setup 或安裝任何東西。Windows 上的官方安裝器 `npx bmad-method` 請在 PowerShell 或 cmd 執行（在 Git Bash 會被當成 WSL 而拒絕），或改用 `npx skills add`。
  2. 另外安裝 [`bmad7-guide`](#bmad7-guide)（v{{ bmad7Guide.version }}；BMAD v7 的中文教學與 CT 路由依據，和 v6 的 `bmad-guide` 可以同時裝）。`bmad7` 找不到 `bmad7-guide` 時，那一層退成自由文字。
  3. 專案設定 `*config methodology bmad7 --save project`（或只在某一層用：`*config methodology_execution bmad7`；或對單張工單說「這張用 bmad7 做」），用 `*config methodology` 確認解析結果是 `bmad7`。
  4. 派工前確認 working tree 乾淨（上游 build 遇到本單以外的未提交檔會停下）；`bmad-build-auto` 要能開子代理，工單要有〈方法論子代理授權〉（設定 `methodology_subagent_writes: per-workorder`）；工單停在 `BLOCKED` 之後，先排除原因再請塔台重派（塔台會先清掉 plan 的 blocked）。
- **一個塔台管好幾個 repo、有 v6 也有 v7**：v7 的那幾張用工單覆寫（「這張用 bmad7 做」）；保護規則依每張工單自己的 repo 判斷。
- **不升級 BAT 也能用**：需要的 BAT 與 6.6.0 相同（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`、自動換新仍是 `0.8.2-pre.5`；見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：方法論契約仍是 `ct-methodology-adapter/v1`（只有相加的選填欄位，自己寫的 adapter 不必改）；`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變。`ct_version` 在下一次寫入時自動變成 `"6.7.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.6.0。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.6.0 升到 6.7.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.7.0`（見[確認 plugin 版號](#plugin-version)）。要用 BMAD v7 的，同一個 marketplace 另裝 `bmad7-guide@control-tower`。agy 沒有 plugin 版，用 zip 換。
- **從 6.7.0 的預覽版升級**：6.7.0-pre.1～pre.4 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。相對 pre.4 只多了收尾清單的非 git 例外、專案收工流程是外層、決策編號的寫法。用 `methodology_adapters_path` 載入了自己的 `bmad7` 副本的，放法是 `<路徑>/bmad7/adapter.yaml`、`maintainer.kind: project-local`，並把本版 `bmad7.yaml` 合進副本（`adapter_version` 0.1.2）。
- **要退回 6.6.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.6.0 的發行檔仍在 Release `ct-v6.6.0`。`_tower-state.md` 與決策日誌的格式沒有改；設了 `methodology: bmad7` 的專案，退回前先改回 `auto` 或 `none`（6.6.0 沒有 `bmad7`）。

從 6.6.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.5.2 升級到 6.6.0 {#upgrade-660}

6.6.0 是 v6 的第六個 MINOR：塔台多了收尾清單 `*clear`（說「收工」「收尾」「準備 clear」也會跑），換新對話或收工前逐項查、補齊、commit，每一項附證據，擋住的項目全過才說「可以 clear」或「可以收工」。另外兩件事是選用的：status line 把用量寫成小檔案時的 context 門檻提醒，以及 BAT `0.8.2-pre.5` 起的自動換新對話（見[塔台收尾清單 `*clear` 與 context 門檻提醒](/deep/features/tower-wrapup)）。6.5.2 成為上一個穩定版，發行檔仍在 Release `ct-v6.5.2`（見[演進史 › 版本一覽 v6.5.2](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移、不需要改設定**。新設定鍵 `clear_threshold_pct` 不寫就是預設 25，新命令 `*clear` 換版後就能用，舊工單與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.5.2`、`VER=6.6.0`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.6.0（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（新檔 `references/session-wrapup.md`、新腳本 `scripts/context-usage.py`，以及 `SKILL.md`、`auto-session.md`、`memory-protocol.md`、`context-hygiene.md`、`tower-config.md`、`work-order-system.md`）與 `ct-help`，其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **要用 context 門檻提醒**：你的 status line 要把用量寫成 `ctx-bridge/1` 檔（作業系統暫存目錄下的 `claude-ctx-<session_id>.json`），十行的範例見[讓 status line 寫用量檔](/deep/features/tower-wrapup#statusline)。只有 Claude Code 塔台會提醒；CT 不提供、不安裝 status line，沒寫這個檔就沒有提醒，其他照舊。不想要提醒：`*config clear_threshold_pct 0 --save global`。
- **要用自動換新**：BAT 升到 `0.8.2-pre.5` 以上，並在 BAT 設定開啟塔台自動換新（預設關）；只有 Claude Code 塔台。倒數期間在塔台分頁打任何字，或按倒數橫幅的「取消」，都會取消換新。BAT 有門檻設定時以 BAT 為準（`clear_threshold_pct: 0` 仍是關閉）。
- **不升級 BAT 也能用**：收尾清單與門檻提醒不需要 BAT。BAT 比 `0.8.2-pre.5` 舊、或沒開自動換新時，`*clear` 全過後照舊印手動兩行（`/clear`、`/control-tower`），門檻用 CT 的 `clear_threshold_pct`。其他最低版本都不變（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`；見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變。`ct_version` 在下一次寫入時自動變成 `"6.6.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.5.2，沒有 `*clear`。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.5.2 升到 6.6.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.6.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **從 6.6.0 的預覽版升級**：6.6.0-pre.1、pre.2 只打包、沒有發布；裝過的一樣只換 skill 檔，`OLD` 寫已裝的版號。規則與 pre.2 相同，從 pre.1 升級時多了門檻提醒。
- **要退回 6.5.2**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.5.2 的發行檔仍在 Release `ct-v6.5.2`。`_tower-state.md` 與決策日誌的格式沒有改。

從 6.5.2 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.5.1 升級到 6.5.2 {#upgrade-652}

6.5.2 是 6.5.1 的 PATCH，修兩個行為錯誤：寫入後自檢只用 Python 標準函式庫時，放過一種會讓 BAT 整份讀不到的壞 YAML（新增 `bad-indent`、`plain-key-suspicious`，見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）；Codex 塔台處理你的回答時沒有建立決策日誌。另外依實測改寫幾處說明：BAT 升級或「保留」接回後[不必重新宣告塔台](/deep/features/bat-todo#redeclare)、Windows PowerShell 5.1 的實際症狀、從 BAT 面板派出的 Worker 在新版 BAT 會帶塔台的模式、合併後清 worktree 的做法，以及幾個選單細節。6.5.1 成為上一個穩定版，發行檔仍在 Release `ct-v6.5.1`（見[演進史 › 版本一覽 v6.5.1](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。沒有新設定鍵、新命令或新的 frontmatter 欄位，舊工單與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.5.1`、`VER=6.5.2`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.5.2（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（含 `scripts/check-frontmatter.py`）、`ct-exec` 與 `ct-help`，其他 5 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **換版後自檢可能報出舊檔本來就有的錯**：對舊檔跑自檢，出現新的 `bad-indent` 或 `plain-key-suspicious` 時，那份 frontmatter 本來就有問題（PyYAML 也讀不懂，或鍵名前面黏了別的字），照訊息的行號修正即可。
- **不升級 BAT 也能用**：最低版本都不變（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）。BAT `0.8.2-pre.3`（選用，已含在 `0.8.2` 正式版）多三件事：面板「▶ 執行」派出的 Worker 帶塔台的模式、Windows PowerShell 5.1 分頁可以派 agy Worker、塔台派出的 Codex Worker 不再停在「Trust this folder?」。BAT 比 `0.8.2-pre.3` 舊時，面板派出的 Worker 照舊沒有模式（完成訊息預填在塔台輸入框，要你按 Enter 送出），5.1 分頁照舊派不了 agy Worker（改用 pwsh 7 或 Git Bash）（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變。`ct_version` 在下一次寫入時自動變成 `"6.5.2"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker 仍照 6.5.1。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.5.1 升到 6.5.2，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.5.2`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **要退回 6.5.1**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.5.1 的發行檔仍在 Release `ct-v6.5.1`。

從 6.5.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.5.0 升級到 6.5.1 {#upgrade-651}

6.5.1 是 6.5.0 的 PATCH：塔台暫停開原生選單前寫 `menu_open` 的建議順序改成兩步（先寫待決並自檢，再另寫 `menu_open`，下一個動作就開選單），縮短「寫好 `menu_open` 到選單開出來」的空窗；並寫明 BAT `0.8.2-pre.1`（已含在 `0.8.2` 正式版）起，選單開出來之前從待辦分頁送出的回答在哪些條件下會先保留（見[待辦分頁 › 選單開出來之前送出的回答](/deep/features/bat-todo#menu-early)）。6.5.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.5.0`（見[演進史 › 版本一覽 v6.5.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。沒有新設定鍵、新命令或新的 frontmatter 欄位，舊工單與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.5.0`、`VER=6.5.1`），**三端各做一次**：Claude Code、Codex，以及有裝 agy 端的 Antigravity CLI（`~/.gemini/config/skills/`，見[用 Antigravity CLI（agy）](#agy)）；有裝 CT Guide 的，一併換成 Guide 6.5.1（agy 端沒有 Guide）。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md`、`yolo-mode.md`、`SKILL.md`）與 `ct-help`（BAT 版本說明加一句），其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **不升級 BAT 也能用**：最低版本都不變（契約 v2 仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、agy Worker 與 agy 塔台仍是 `0.8.1-pre.7`）。選單開出來之前送出的回答要先保留，才需要 BAT `0.8.2-pre.1`（選用，已含在 `0.8.2` 正式版）；較舊的 BAT 照舊運作，那一行回答會變成排隊訊息，塔台收到時當成一般回答處理（見[相容版本對照](/versions/compatibility)）。
- **契約版本不變**：`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變，`menu_open` 的格式與意思不變。`ct_version` 在下一次寫入時自動變成 `"6.5.1"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台仍照 6.5.0 的寫法，兩種寫法 BAT 都讀得懂。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.5.0 升到 6.5.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.5.1`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 換。
- **要退回 6.5.0**：zip 手動安裝照[回退](#rollback)還原備份（三端各做一次）；6.5.0 的發行檔仍在 Release `ct-v6.5.0`。

從 6.5.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.4.0 升級到 6.5.0 {#upgrade-650}

6.5.0 是 v6 的第五個 MINOR：Google 的 Antigravity CLI（指令 `agy`）可以在 BAT 裡當 Worker，也可以當塔台（見 [Antigravity CLI（agy）當 Worker 與塔台](/deep/features/antigravity)）；同時修正在 Claude Code 底下啟動的 Codex 或 agy 會把父程序的 Claude session id 寫進工單的問題。只用 Claude Code 的人行為沒有差別。6.4.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.4.0`（見[演進史 › 版本一覽 v6.4.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.4.0`、`VER=6.5.0`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.5.0。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`auto-session.md` 的 agy Worker、agy 塔台、範圍權杖與分頁角色；`memory-protocol.md` 的暫停選單、塔台 session id、狀態面板；`data-layer-architecture.md` 的 agy 安裝位置；`methodology-adapters.md` 等）、`ct-exec`（session id 先判定 runtime、時間值取自系統）、`ct-help` 與 `ct-insights`，其他 4 個只改版號。`ct-adapter-pstack` 只改版號與一行註解，沒裝的不必裝。
- **用 Codex 的看得到一個變化**：工單的 `session_ids` 從 `unavailable` 變成 Codex 自己的 session id，Codex 塔台開工條目的 session id 也從「session id 未知」變成自己的 id（見 [session id 先判定 runtime](/deep/features/antigravity#session-id)）。
- **要用 agy，另裝第三份**：把 8 個 skill 整組裝到 `~/.gemini/config/skills/`，**不要**裝到 `~/.agents/skills/`（Codex 也讀那裡，會看到兩份 CT）。步驟見[用 Antigravity CLI（agy）](#agy)。agy 不讀 `CLAUDE.md`，需要的使用者層規則自己放到 `~/.gemini/GEMINI.md`。
- **BAT 版本**：agy Worker 與 agy 塔台要 BAT `>= 0.8.1-pre.7`；面板「▶ 執行」開的 Worker 分頁（Claude Code、Codex、agy）和塔台派工一致、受限 Worker，以及從面板一鍵派 agy Worker，要 BAT `0.8.1-pre.8`（見[派工 › 面板「▶ 執行」與受限 Worker](/deep/features/dispatch#panel-run)）。只用 Claude Code、Codex 的話 BAT 需求不變：契約 v2 最低仍是 `0.8.0-pre.3`、選單交接仍是 `0.8.1-pre.4`、複選畫面仍是 `0.8.0-pre.8`、推薦標記與放棄控制項仍是 `0.8.0-pre.4`（見[相容版本對照](/versions/compatibility)）。
- **面板 `分頁標題` 的值變了**：宣告被拒時顯示 `未設定（宣告失敗）`，在 Worker 分頁（含受限 Worker 分頁）開塔台時顯示 `未設定（Worker 分頁）`，不再顯示 `不支援（BAT 太舊）`；這個值只留在 `BAT 契約` 欄（見[待辦分頁 › 開工宣告](/deep/features/bat-todo#declare)）。
- **有 Workflow 授權工單的塔台**：派工的 `--agent` 改成 `claude-cli`（Workflow 只有 Claude Code 有，`default` 可能解析成 Codex 或 agy）。
- **沒有新設定鍵、新命令**：契約版本不變（`bat_contract` 仍是 `2`、`summary_version` 不升、`inbox_features` 不變），狀態檔與既有待決不用改；`ct_version` 在下一次寫入時自動變成 `"6.5.0"`。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker session 仍照 6.4.0 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.4.0 升到 6.5.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.5.0`（見[確認 plugin 版號](#plugin-version)）。agy 沒有 plugin 版，用 zip 另裝。
- **要退回 6.4.0**：zip 手動安裝照[回退](#rollback)還原備份；6.4.0 的發行檔仍在 Release `ct-v6.4.0`。agy 端之前沒有 CT 的，回退就是刪掉 `~/.gemini/config/skills/` 底下的 8 個 CT 目錄。工單裡已寫的 Codex、agy session id 不影響 6.4.0。

從 6.4.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.3.0 升級到 6.4.0 {#upgrade-640}

6.4.0 是 v6 的第四個 MINOR，再補強[待辦分頁](/deep/features/bat-todo)：塔台開著原生選單時，你也能在待辦分頁作答，BAT 先關掉選單、再把回答送給塔台；被關掉的選單不重開，沒答的題在待辦分頁或終端接著答；同一則回覆有選單題也有文字題時，文字題寫進選單第一題的題目。另外，寫入後自檢會擋下重複的鍵。6.3.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.3.0`（見[演進史 › 版本一覽 v6.3.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.3.0`、`VER=6.4.0`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.4.0。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位與 § YAML frontmatter 字串寫法與寫入後自檢；`yolo-mode.md`、`interactive-prompts.md`、`work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）與 `ct-help`（〈與 BAT 協作〉），其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **選單開著時在待辦分頁作答要 BAT `>= 0.8.1-pre.4`**。舊 BAT（例 `0.8.1-pre.3`）不理會 `menu_open`，待辦分頁照舊，選單開著時在終端的選單作答即可；不在 BAT 裡的終端照常回同一行文字。複選畫面仍要 `0.8.0-pre.8`、推薦標記與放棄控制項仍要 `0.8.0-pre.4`，契約 v2 最低仍是 `0.8.0-pre.3`（見[待辦分頁 › CT 6.4.0 與 BAT 0.8.1-pre.4](/deep/features/bat-todo#versions-640)）。
- **狀態檔的能力旗標多一個值**：換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 變成 `["recommended", "dismiss", "multi", "menu"]`，之後每次寫入都帶；既有的待決項目不會被改寫。`ct_version` 在下一次寫入時自動變成 `"6.4.0"`。開選單前塔台另寫的 `menu_open` 是給 BAT 的內部欄位，之後任何一次寫入都不寫，換版後不必清理。
- **新 BAT 搭 6.3.x 塔台**：狀態檔沒有 `menu`，BAT 照自己的預設處理。被關掉的選單裡沒答的題，6.3.x 塔台可能重開成新選單，從待辦分頁逐題回答時每題會多一次代按 Esc（不會錯套回答）；升到 6.4.0 不重開。
- **自檢會擋重複的鍵**：換版後 `check-frontmatter.py` 可能對既有檔報 `duplicate-key`。那份檔 BAT 本來就整份讀不到（以前的自檢沒擋下），照訊息寫的兩處行號把兩段合成一個鍵（要加項目時改原本那個鍵，不要再寫一個同名的鍵），再跑一次自檢確認通過；工單、BUG／PLAN／EXP 等 frontmatter 也適用（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **沒有新設定鍵**：`interactive-prompts`、`user_inbox`、`pending_reminder` 照舊；選單開著時作答、被關掉的選單不重開、文字問的題寫進選單題目，都跟著 `interactive-prompts` 走（見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)）。
- **新規則從換版後新開的塔台 session 起生效**：已經開著的塔台與 Worker session 仍照 6.3.0 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.3.0 升到 6.4.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.4.0`（見[確認 plugin 版號](#plugin-version)）。
- **要退回 6.3.0**：zip 手動安裝照[回退](#rollback)還原備份；6.3.0 的發行檔仍在 Release `ct-v6.3.0`。`_tower-state.md` 多出的 `menu` 與 `menu_open` 不影響 6.3.0（讀者會忽略不認得的值），6.3.0 的塔台下一次寫入就不再寫 `menu_open`。

從 6.3.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.2.0 升級到 6.3.0 {#upgrade-630}

6.3.0 是 v6 的第三個 MINOR，再補強[待辦分頁](/deep/features/bat-todo)：選項可以同時成立的題目可以一次選好幾個（`U-n：A、C`）；`U-n：放棄 <文字>` 的文字從此只當原因，要給新方向改用自由回答 `U-n：<文字>`；塔台處理你的回答時每一筆都回一行確認，同一則回覆又要開選單時，確認行寫在選單第一題的題目開頭。6.2.0 成為上一個穩定版，發行檔仍在 Release `ct-v6.2.0`（見[演進史 › 版本一覽 v6.2.0](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.2.0`、`VER=6.3.0`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.3.0。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位；`yolo-mode.md`、`interactive-prompts.md`、`work-order-system.md`、`SKILL.md` 各加引用；`check-frontmatter.py` 新檢查）、`ct-help`（〈與 BAT 協作〉）與 `ct-exec`（語言一句），其他 5 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **行為改變：放棄附的文字只當原因**。6.2.x 的塔台會照 `U-n：放棄 <文字>` 的文字重新對齊；6.3.0 起只把文字記進決策日誌、工單維持暫停。要塔台照新方向做，請回 `U-n：<文字>`（BAT 待辦分頁與原生選單的「其他」、在終端打字都是這個寫法）。見[待辦分頁 › 放棄與略過](/deep/features/bat-todo#dismiss)。
- **複選畫面與待辦分頁的「其他」要 BAT `>= 0.8.0-pre.8`**。舊 BAT（例 `0.8.0-pre.4`）仍可用：多選題照單選顯示，在塔台的輸入框打 `U-n：A、C` 一樣有效；不在 BAT 裡的終端直接回同一行文字即可。推薦標記與放棄控制項仍要 `0.8.0-pre.4`，契約 v2 最低仍是 `0.8.0-pre.3`（見[待辦分頁 › CT 6.3.0 與 BAT 0.8.0-pre.8](/deep/features/bat-todo#versions-630)）。
- **狀態檔的能力旗標多一個值**：換版後塔台第一次寫 `_tower-state.md` 時，`inbox_features` 變成 `["recommended", "dismiss", "multi"]`，之後每次寫入都帶；既有的待決項目不會被改寫。`ct_version` 在下一次寫入時自動變成 `"6.3.0"`。
- **新 BAT 搭 6.2.x 塔台**：6.2.x 塔台可能自行在原生選單用複選，但狀態檔不寫 `multi`、BAT 照單選顯示，複選的回答在 6.2.x 會當自由回答（不會錯套選項，要多一輪對齊）。要用複選請把塔台升到 6.3.0。
- **沒有新設定鍵**：`interactive-prompts`、`user_inbox`、`pending_reminder` 照舊；多選題的選單與確認行跟著 `interactive-prompts` 走（見[待辦分頁 › 多選](/deep/features/bat-todo#multi)、[確認行](/deep/features/bat-todo#confirm)）。
- **新規則從換版後新開的塔台 session 起生效**：已經開著的塔台與 Worker session 仍照 6.2.0 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.2.0 升到 6.3.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.3.0`（見[確認 plugin 版號](#plugin-version)）。
- **要退回 6.2.0**：zip 手動安裝照[回退](#rollback)還原備份；6.2.0 的發行檔仍在 Release `ct-v6.2.0`。`_tower-state.md` 多出的 `multi` 不影響 6.2.0（讀者會忽略不認得的值），但 6.2.0 的塔台會照文字處理放棄附的文字。

從 6.2.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.1.1 升級到 6.2.0 {#upgrade-620}

6.2.0 是 v6 的第二個 MINOR，補強[待辦分頁](/deep/features/bat-todo)：塔台有推薦時，那個選項排第一、標「（推薦）」；所有選項都不適用時可以放棄一題（`U-n：放棄`）、略過一項待執行（`A-n：略過`），也可以一次列好幾個編號；塔台暫停等你決定時改開 Claude Code 的原生選單。另外回應 GitHub issue #1，新增設定 `pending_reminder`，讓回覆結尾的待決提醒可以只在清單有變化時印。6.1.1 成為上一個穩定版，發行檔仍在 Release `ct-v6.1.1`（見[演進史 › 版本一覽 v6.1.1](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.1.1`、`VER=6.2.0`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.2.0。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（`memory-protocol.md` § 契約 v2 欄位、`yolo-mode.md`、`tower-config.md`、`interactive-prompts.md`、`work-order-system.md`、`SKILL.md`、`check-frontmatter.py`）與 `ct-help`（〈與 BAT 協作〉），其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **推薦標記與放棄控制項要 BAT `>= 0.8.0-pre.4`**（與 CT 6.2.0 同日發佈）。舊 BAT（`0.8.0-pre.3`）仍可用：待辦分頁照常，看不到推薦標記與放棄按鈕，但推薦項排第一、說明有「（推薦）」，在塔台的輸入框打 `U-n：放棄`、`A-n：略過` 一樣有效；不在 BAT 裡的終端直接回同一行文字即可（見[待辦分頁 › 新舊版本搭配](/deep/features/bat-todo#versions)）。
- **狀態檔多一個欄位**：換版後塔台第一次寫 `_tower-state.md` 時加上 `inbox_features: ["recommended", "dismiss"]`，之後每次寫入都帶；既有的待決項目不會被改寫。`ct_version` 在下一次寫入時自動變成 `"6.2.0"`。
- **塔台暫停改開原生選單**：`interactive-prompts` 是 `on`（預設）時，塔台先把題目寫進待決，再開選單讓你點；想照舊用文字回答，設 `*config interactive-prompts off`（加 `--save project` 保存）。見[待辦分頁 › 暫停改開原生選單](/deep/features/bat-todo#menu)。
- **回覆結尾的提醒照舊**：不設 `pending_reminder` 時是 `every`，和 6.1.x 相同；想少一點提醒才設 `*config pending_reminder on-change --save project`（見[待辦分頁 › 提醒頻率](/deep/features/bat-todo#pending-reminder)）。
- **計數器的舊標籤照讀**：狀態檔 `## YOLO 歷程` 計數器的舊標籤 `連續 FAILED:` 照讀，下次寫入改成 `連續 FAILED／BLOCKED`（計數規則沒變）。
- **新規則從換版後新開的塔台 session 起生效**：已經開著的塔台與 Worker session 仍照 6.1.1 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.1.1 升到 6.2.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.2.0`（見[確認 plugin 版號](#plugin-version)）。
- **要退回 6.1.1**：zip 手動安裝照[回退](#rollback)還原備份；6.1.1 的發行檔仍在 Release `ct-v6.1.1`。`_tower-state.md` 多出的 `inbox_features`、`recommended` 不影響 6.1.1。

從 6.1.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.1.0 升級到 6.1.1 {#upgrade-611}

6.1.1 是 6.1.0 的 PATCH：設了 `CLAUDE_CONFIG_DIR` 時，塔台收單寫的用量快照與 `*insights sessions`、`*insights tools` 改讀那個目錄，在隔離設定目錄裡跑的塔台不再回「資料不可用」；另把 6.1.0 實機驗收時塔台已經做對、但規格沒寫明的兩件事補進規格（見[待辦分頁 › 什麼時候寫、什麼時候清](/deep/features/bat-todo#lifecycle)）。6.1.0 的發行檔仍在 Release `ct-v6.1.0`（見[演進史 › 版本一覽 v6.1.0](/versions/evolution#all-versions)）。

- **只換 skill 檔**。沒有新設定鍵、新命令或新的 frontmatter 欄位，舊工單、舊快照與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.1.0`、`VER=6.1.1`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.1.1。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。程式有改的是 `ct-insights`（`ct-session-stats.py` 的預設讀取位置），規則有改的是 `control-tower`（`decision-log-system.md`、`memory-protocol.md` 各補一句），其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **沒設 `CLAUDE_CONFIG_DIR` 的不受影響**：預設仍讀 `~/.claude/projects`、`~/.claude`、`~/.claude.json`，快照結果與 6.1.0 相同。設了的，改讀 `$CLAUDE_CONFIG_DIR/projects`、`$CLAUDE_CONFIG_DIR`、`$CLAUDE_CONFIG_DIR/.claude.json`；命令列明確給的位置一律優先（見[觀測與改進 › ct-insights](/deep/features/observability#insights)）。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker session 仍照 6.1.0 的規則。`_tower-state.md` 的 `ct_version` 在下一次寫入時自動變成 `"6.1.1"`。
- **BAT 不必升級**：契約 v2 的欄位不變，待辦分頁仍要 BAT `>= 0.8.0-pre.3`，其他功能仍是 `>= 0.7.0-pre.7`（見[相容版本對照](/versions/compatibility)）。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.1.0 升到 6.1.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.1.1`（見[確認 plugin 版號](#plugin-version)）。
- **要退回 6.1.0**：zip 手動安裝照[回退](#rollback)還原備份；6.1.0 的發行檔仍在 Release `ct-v6.1.0`。

從 6.1.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.1.1 升級到 6.2.0](#upgrade-620)、[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.0.2 升級到 6.1.0 {#upgrade-610}

6.1.0 是 v6 的第一個 MINOR，主軸是 [BAT ↔ CT 契約 v2](/deep/features/bat-todo)：塔台把要你決定的事（`U-n`）與要你自己執行的事（`A-n`）寫進 `_tower-state.md` 的 frontmatter，Better Agent Terminal（BAT）的「待辦」分頁唯讀顯示；有東西在等你時，塔台每次回覆的最後一行都重列一次。6.0.2 的發行檔仍在 Release `ct-v6.0.2`（見[演進史 › 版本一覽 v6.0.2](/versions/evolution#all-versions)）。

- **只換 skill 檔，不需要遷移**。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.0.2`、`VER=6.1.0`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.1.0。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `control-tower`（契約 v2、開工宣告、斷點、派工與收單、回覆結尾、`user_inbox`、`check-frontmatter.py`）與 `ct-help`（〈與 BAT 協作〉），其他 6 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **待辦分頁要 BAT `>= 0.8.0-pre.3`**：待辦分頁、通知保護、回合訊息卡都要這一版以上。更舊的 BAT 自動降級：塔台不帶新參數重送一次宣告，分頁標題與模式照舊，開工面板多一行說明哪些功能不可用；待決事項仍列在每次回覆的結尾。不在 BAT 裡的終端也能用（見[相容版本對照](/versions/compatibility)）。
- **第一次開工會補兩個欄位**：換版後第一次啟動塔台，會先在 `_tower-state.md` frontmatter 加上 `bat_contract: 2` 與 `ct_version`，再向 BAT 宣告；之後每次寫入都帶這兩個欄位。
- **不自動遷移**：既有 `todo` 裡「等你決定」「等你實機驗收」的項目不會被批次改寫，塔台下次處理到時再搬到新清單。
- **不想把待決與待執行寫進檔案**：`*config user_inbox off`（加 `--save project` 保存），塔台就不寫這兩個清單，回覆結尾照樣重列（見[待辦分頁 › 不想寫進檔案](/deep/features/bat-todo#user-inbox)）。
- **BAT 的 hooks**：回合訊息卡、對話框保護靠 BAT 自己的 claude hooks；什麼時候要另裝 BAT 的 `bat-hooks` plugin，在塔台問 `/ct-help`〈與 BAT 協作〉。CT 不替你安裝 plugin，也不改 claude 設定。
- **新規則從換版後新開的塔台 session 起生效**：已經開著的塔台與 Worker session 仍照 6.0.2 的規則。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 6.0.2 升到 6.1.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.1.0`（見[確認 plugin 版號](#plugin-version)）。
- **要退回 6.0.2**：zip 手動安裝照[回退](#rollback)還原備份；6.0.2 的發行檔仍在 Release `ct-v6.0.2`。`_tower-state.md` 多出的 v2 欄位不影響 6.0.2。

從 6.0.2 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.1.0 升級到 6.1.1](#upgrade-611)、[從 6.1.1 升級到 6.2.0](#upgrade-620)、[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.0.1 升級到 6.0.2 {#upgrade-602}

6.0.2 是 6.0.1 的 PATCH：塔台與 Worker 把長內容或含反斜線的內容（回報、腳本、JSON、要送 stdin 的題目與答覆）塞進一個 shell 指令時常常寫壞，這一版把做法改成「先用 Write 寫檔，再執行或送入」，Python 一律 `python -X utf8 -I -B`，`*sync` 另加一步只回報的 frontmatter 自檢。6.0.1 的發行檔仍在 Release `ct-v6.0.1`（見[演進史 › 版本一覽 v6.0.1](/versions/evolution#all-versions)）。

- **只換 skill 檔**。沒有新設定鍵、新命令或新的 frontmatter 欄位，舊工單、舊快照與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.0.1`、`VER=6.0.2`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.0.2。
- **8 個 skill 一起換**（8 個 `SKILL.md` 的版號註解都變了）。規則有改的是 `ct-exec`（新的權威節〈長內容先寫檔〉）、`control-tower`（引用、BAT 提問與答覆的 stdin 寫法、`*sync` 自檢、python 範例）、`ct-done`、`ct-evolve`、`ct-insights`，其他 3 個只改版號。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **新規則從換版後新開的 session 起生效**：已經開著的塔台與 Worker session 仍照 6.0.1 的規則。
- **第一次 `*sync` 可能多列幾行**：新的第 6 步列出熱區裡解析失敗的 frontmatter（檔名、行號、問題類型），只回報、不修、不阻擋；要修就把該值整個加引號（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）升到 6.0.2，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.0.2`（見[確認 plugin 版號](#plugin-version)）。
- **請 agent 代為執行下面的安裝指令時**：先把整段用 Write 寫成檔，再用 `bash <檔>` 執行，不要整段塞進一個指令（見[長內容先寫檔](/lifecycle#long-content)）。人在終端機裡貼上執行照舊。
- **BAT 不必升級**：塔台面板讀取契約 v1 與 BAT helper 的參數都不變，最低版本仍是 `>= 0.7.0-pre.7`（見[相容版本對照](/versions/compatibility)）。
- **要退回 6.0.1**：zip 手動安裝照[回退](#rollback)還原備份；6.0.1 的發行檔仍在 Release `ct-v6.0.1`。

從 6.0.1 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.0.2 升級到 6.1.0](#upgrade-610)、[從 6.1.0 升級到 6.1.1](#upgrade-611)、[從 6.1.1 升級到 6.2.0](#upgrade-620)、[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 6.0.0 升級到 6.0.1 {#upgrade-601}

6.0.1 是 6.0.0 的 PATCH：修正 CT 寫的 YAML frontmatter 可能讓外部讀者整份讀不到的問題（含 Windows 路徑的值寫進雙引號字串時，`\U` 這類組合會被 YAML 當成跳脫）。6.0.0 的發行檔仍在 Release `ct-v6.0.0`（見[演進史 › 版本一覽 v6.0.0](/versions/evolution#all-versions)）。

- **只換 skill 檔**。沒有新設定鍵、新命令或新的 frontmatter 欄位，舊工單與 `_tower-state.md` 照常。zip 手動安裝照下面的[四步](#upgrade)（`OLD=6.0.0`、`VER=6.0.1`），Claude Code 與 Codex 各做一次；有裝 CT Guide 的，一併換成 Guide 6.0.1。
- **8 個 skill 一起換，塔台與 Worker 同一批**。規則有改的是 `control-tower`（字串寫法的新規則與檢查腳本 `check-frontmatter.py`）、`ct-exec`、`ct-done`（寫完 frontmatter 自檢），其他 5 個只改版號註解；Worker 要找得到 `control-tower` 裡的檢查腳本。`ct-adapter-pstack` 只改版號，沒裝的不必裝。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）升到 6.0.1，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；開新 session 後用 `plugin list --json` 確認 `version` 是 `6.0.1`（見[確認 plugin 版號](#plugin-version)）。
- **既有檔不必改**：能正確解析的舊 frontmatter 不改寫，解析失敗的由塔台在下一次寫入時修。想一次盤點，可以跑 `python -X utf8 -I -B <control-tower>/scripts/check-frontmatter.py _ct-workorders/`（加 `-r` 含子目錄）。規則見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)。
- **BAT 不必升級**：塔台面板讀取契約 v1 不變，最低版本仍是 `>= 0.7.0-pre.7`（見[相容版本對照](/versions/compatibility)）。
- **要退回 6.0.0**：zip 手動安裝照[回退](#rollback)還原備份；6.0.0 的發行檔仍在 Release `ct-v6.0.0`。

從 6.0.0 直接升到 6.16.0 也照這一節（`VER=6.16.0`），再加上[從 6.0.1 升級到 6.0.2](#upgrade-602)、[從 6.0.2 升級到 6.1.0](#upgrade-610)、[從 6.1.0 升級到 6.1.1](#upgrade-611)、[從 6.1.1 升級到 6.2.0](#upgrade-620)、[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

## 從 5.15.0 升級到 6.0.0 {#upgrade-600}

6.0.0 是 v6 系列的第一個正式版，取代 5.15.0 成為穩定版；5.15.0 成為上一個穩定版，發行檔仍在 Release `ct-v5.15.0`（見[演進史 › 版本一覽 v5.15.0](/versions/evolution#all-versions)）。升級的做法和平常一樣：zip 手動安裝照下一節的四步，plugin 照[用 plugin marketplace 安裝](#plugin)更新。從 5.15.0 升上來，先知道這幾件事：

- **BUG／PLAN／EXP 預設改成開啟**。`enable_bug_tracking`、`enable_plan_tracking`、`enable_experiments` 的預設由 `false` 改 `true`，塔台啟用時就產生空的 `_bug-tracker.md`、`_backlog.md`。設定明寫 `false` 的照舊；不想啟用的專案，升級前先在設定明寫 `false`（見 [BUG／PLAN／EXP 與研究型工單](/deep/features/record-types)）。
- **新增 9 個方法論設定鍵，不用改設定檔**。`methodology` 等 9 個鍵缺省就是 5.x 的行為（`methodology: auto`）。升級後在塔台輸入 `*config methodology` 看每一層的解析結果（見[功能總覽 › 方法論轉接](/features#methodology)）。
- **塔台與 Worker 同一批換**。6.0.0 的塔台可以在 Worker 執行中補充工單，舊版 Worker 讀不到這種段落；8 個 skill 照常一起升級。
- **用 plugin 的**：marketplace 更新後，把 `ct@control-tower`（有裝的話連同 `ct-guide@control-tower`）從 5.15.0 升到 6.0.0，指令見 [Claude Code](#plugin-claude)、[Codex](#plugin-codex)；升級後開新 session，用 `plugin list --json` 確認 `version` 是 `6.0.0`（見[確認 plugin 版號](#plugin-version)）。
- **已經在用 pstack 的**：另外下載 Release 的 `ct-adapter-pstack` zip，和 8 個 skill 一樣放進 `skills/`；沒用 pstack 就不用裝。plugin 不含它。
- **用過 ECC 或 mem0 的**：CT 不再寫 ECC 的 observation（Level 1 退場）；mem0 Level 3 要在專案的本地規則記錄例外才啟用。沒用過的不受影響。
- **BAT 不必升級**：最低版本仍是 `>= 0.7.0-pre.7`，派工命令不變（見[相容版本對照](/versions/compatibility)）。
- **要退回 5.15.0**：zip 手動安裝照[回退](#rollback)還原備份；5.15.0 的發行檔仍在 Release `ct-v5.15.0`。

從 5.15.0 直接升到 6.16.0 也照這一節，再加上[從 6.0.0 升級到 6.0.1](#upgrade-601)、[從 6.0.1 升級到 6.0.2](#upgrade-602)、[從 6.0.2 升級到 6.1.0](#upgrade-610)、[從 6.1.0 升級到 6.1.1](#upgrade-611)、[從 6.1.1 升級到 6.2.0](#upgrade-620)、[從 6.2.0 升級到 6.3.0](#upgrade-630) 、[從 6.3.0 升級到 6.4.0](#upgrade-640) 、[從 6.4.0 升級到 6.5.0](#upgrade-650)、[從 6.5.0 升級到 6.5.1](#upgrade-651)、[從 6.5.1 升級到 6.5.2](#upgrade-652)、[從 6.5.2 升級到 6.6.0](#upgrade-660)、[從 6.6.0 升級到 6.7.0](#upgrade-670)、[從 6.7.0 升級到 6.8.0](#upgrade-680)、[從 6.8.0 升級到 6.8.1](#upgrade-681)、[從 6.8.1 升級到 6.9.0](#upgrade-690) 、[從 6.9.0 升級到 6.10.0](#upgrade-6100) 、[從 6.10.0 升級到 6.10.1](#upgrade-6101)、[從 6.10.1 升級到 6.11.0](#upgrade-6110)、[從 6.11.0 升級到 6.12.0](#upgrade-6120)、[從 6.12.0 升級到 6.12.1](#upgrade-6121)、[從 6.12.1 升級到 6.13.0](#upgrade-6130)、[從 6.13.0 升級到 6.14.0](#upgrade-6140)、[從 6.14.0 升級到 6.15.0](#upgrade-6150) 與[從 6.15.0 升級到 6.16.0](#upgrade-6160) 的幾點。

試用過預發行版（Beta、RC）的：從 6.0.0-rc.1 升級只換 skill 檔案，規則與設定都沒變。各預發行版的改動保留在「實驗功能」的[方法論轉接](/preview/methodology-adapters)專章。

## 升級：四步（zip 手動安裝） {#upgrade}

升級的原則是**任何一步失敗都不會讓你少掉一個能用的 skill**：先備份並確認備份完整，再把新版複製到暫存區驗證，驗證過了才替換，替換後逐檔比對。

1. **查版號**：用上一節的指令記下目前的版號，後面命名備份目錄要用。
2. **備份**：把目前的 8 個 skill 複製到 `skill-backups/`（**不放在 `skills/` 底下**），時間戳一律取自系統、不要手打。任何一個 skill 備份失敗就停；全部備份完，逐檔確認備份和現行安裝品相同，不同也停。這時已安裝的目錄完全沒動。
3. **先複製到暫存區驗證，再替換**：把新版複製到 `skills/` 之外的暫存目錄，逐檔確認和來源一致後，才一個一個替換。替換時先把舊目錄**移**到暫存目錄，再把新目錄移進來，**不先刪除**已安裝的目錄。
4. **逐檔比對 IDENTICAL**：替換完，用 `diff -r` 或 SHA-256 比對來源和安裝品，8 個都要 IDENTICAL 才算完成；任何一個不一致就視為安裝失敗，照下方回退。最後確認 `skills/` 底下沒有 `_backup-*`、`_staging-*` 或隱藏目錄。

::: tip 新版從下一個 session 才生效
正在跑的 session 已經載入舊版的 skill。升級完要開新的 session，新版才會生效。
:::

::: details 完整指令（bash，以 Claude Code 為例；摘自 CT 安裝與使用指南 § 4.1）

由 AI agent 代為執行時（v6.0.2+）：把下面整段先用 Write 工具寫成 scratchpad 裡的檔，再用 `bash <檔>` 執行，不要整段貼進一個 Bash 指令（太長會被截斷，見[長內容先寫檔](/lifecycle#long-content)）。人在終端機裡貼上執行照舊。

```bash
NEW=BMad-Control-Tower-v<新版號>/skills # 或 zip 解壓後的根目錄
OLD=<目前的版號>                         # 第 1 步查得
VER=<新版號>                             # 暫存目錄命名用
SKILLS="control-tower ct-done ct-evolve ct-exec ct-fieldguide ct-help ct-insights ct-status"

# Step 1：備份現行安裝品（timestamp 必須取自系統，不得手打）
#   任一 skill 備份失敗就停止；全部備份完成後逐檔複驗備份與現行安裝品相同，不通過也停止 —— 兩者都不得進 Step 2
TS=$(date "+%Y%m%d-%H%M%S")
BK=~/.claude/skill-backups/_backup-ct-v$OLD-$TS
ct_backup() (   # 用法：ct_backup <備份目錄>；在子 shell 執行，失敗時印 STOP 並回傳非 0
  bk=$1
  mkdir -p "$bk" || { echo "STOP: 備份目錄建立失敗，已安裝目錄未變動"; exit 1; }
  for s in $SKILLS; do   # (1) 逐一備份；尚未安裝的 skill（首次安裝）略過
    [ -e ~/.claude/skills/$s ] || { echo "$s 尚未安裝，略過備份"; continue; }
    cp -r ~/.claude/skills/$s "$bk/$s" || { echo "STOP: $s 備份失敗，已安裝目錄未變動"; exit 1; }
  done
  for s in $SKILLS; do   # (2) 進 Step 2 前逐檔複驗：每個備份都必須與現行安裝品相同
    [ -e ~/.claude/skills/$s ] || continue
    diff -r ~/.claude/skills/$s "$bk/$s" >/dev/null || { echo "STOP: $s 備份與現行安裝品不同，已安裝目錄未變動"; exit 1; }
  done
)
if ct_backup "$BK"; then STEP1=OK; echo "Step 1 OK"; else STEP1=STOP; echo "Step 1 STOP —— 不進 Step 2，依訊息處理"; fi

# Step 2：安裝 —— 先複製到 skills/ 之外的暫存目錄、複驗全部 IDENTICAL 後才逐一替換；任一步失敗就停止
#   不先刪除已安裝目錄（舊目錄移到暫存目錄，不刪除）；不帶 . 開頭的隱藏目錄
#   Windows／Git Bash：Windows Python 讀不到 POSIX 形式的磁碟路徑，傳給它的路徑先經 wp（cygpath -w）轉換
#   （Git Bash 可能設有 MSYS_NO_PATHCONV=1，POSIX 形式的路徑不會自動轉換；v6.0.2+）
wp() { if command -v cygpath >/dev/null 2>&1; then cygpath -w "$1"; else printf '%s\n' "$1"; fi; }
ct_swap() (   # 用法：ct_swap <來源根目錄> <暫存目錄>；在子 shell 執行，失敗時印 STOP 並回傳非 0
  src=$1; st=$2
  mkdir -p "$st/new" "$st/old" || exit 1
  for s in $SKILLS; do   # (1) 全部複製到暫存並複驗 —— 這一階段完全不碰已安裝目錄
    python -X utf8 -I -B -c "import shutil,sys; shutil.copytree(sys.argv[1], sys.argv[2], ignore=shutil.ignore_patterns('.*'))" "$(wp "$src/$s")" "$(wp "$st/new/$s")" &&
      diff -r -x '.*' "$src/$s" "$st/new/$s" >/dev/null ||
      { echo "STOP: $s 複製或暫存複驗失敗，已安裝目錄未變動"; exit 1; }
  done
  for s in $SKILLS; do   # (2) 逐一替換 —— 舊目錄移到暫存目錄，再移入已複驗的新目錄
    if [ -e ~/.claude/skills/$s ]; then
      mv ~/.claude/skills/$s "$st/old/$s" || { echo "STOP: $s 舊目錄移出失敗"; exit 1; }
    fi
    mv "$st/new/$s" ~/.claude/skills/$s ||
      { mv "$st/old/$s" ~/.claude/skills/$s; echo "STOP: $s 移入失敗，已放回舊目錄；先前已替換的 skill 依「回退」復原"; exit 1; }
  done
)
ST=~/.claude/skill-backups/_staging-ct-v$VER-$TS     # 與備份同層，不在 skills/ 之下
if [ "$STEP1" = OK ]; then
  if ct_swap "$NEW" "$ST"; then STEP2=OK; echo "Step 2 OK"; else STEP2=STOP; echo "Step 2 STOP —— 依訊息處理，不要往下執行"; fi
else
  STEP2=SKIP; echo "Step 2 未執行：Step 1 未通過"
fi

# Step 3：逐檔複驗 —— 必須全部 IDENTICAL，任一不一致即視為安裝失敗、回退
#   Step 1 未通過時沒有替換任何東西，不做複驗也不回退
if [ "$STEP2" != SKIP ]; then
  OK=1
  for s in $SKILLS; do
    diff -r -x '.*' "$NEW/$s" ~/.claude/skills/$s >/dev/null && echo "$s IDENTICAL" || { echo "$s MISMATCH"; OK=0; }
  done
  [ $OK = 1 ] && rm -rf "$ST"    # 全部 IDENTICAL 才刪暫存目錄（裡面只剩移出的舊目錄，Step 1 已有備份）
fi

# 附帶檢查：skills/ 下不得出現備份、暫存或隱藏目錄
ls ~/.claude/skills | grep -E '^_(backup|staging)'   # 須無輸出
find ~/.claude/skills -name '.sonar'                 # 須無輸出
```

PowerShell 取時間戳與建立備份目錄：

```powershell
$TS = Get-Date -Format "yyyyMMdd-HHmmss"
$BK = "$env:USERPROFILE\.claude\skill-backups\_backup-ct-v<目前的版號>-$TS"
New-Item -ItemType Directory -Path $BK -Force
```

Codex 端把 `~/.claude/skills` 換成 `~/.codex/skills`、`~/.claude/skill-backups` 換成 `~/.codex/skill-backups` 即可。
:::

升級完記下四件事：備份的完整路徑、每個 skill 的比對結果、回退方式、從下一個 session 生效。

## 回退 {#rollback}

用同一套「暫存驗證再替換」的流程，把備份裝回去，一樣不先刪除已安裝的目錄。沿用上面同一個 shell 裡的 `SKILLS`、`BK`、`wp`、`ct_swap`：

```bash
RB=~/.claude/skill-backups/_staging-rollback-$(date "+%Y%m%d-%H%M%S")
ct_swap "$BK" "$RB" && echo "回退 OK" || echo "回退 STOP —— 依訊息處理"
OK=1
for s in $SKILLS; do
  diff -r -x '.*' "$BK/$s" ~/.claude/skills/$s >/dev/null && echo "$s IDENTICAL" || { echo "$s MISMATCH"; OK=0; }
done
[ $OK = 1 ] && rm -rf "$RB"
```

## 用 plugin marketplace 安裝（v5.14.0 起） {#plugin}

v5.14.0 起，CT 也可以用 Claude Code 與 Codex 的 plugin marketplace 安裝，之後的更新交給 Agent CLI。zip 手動安裝照舊支援，同一個 Agent 上兩種擇一。v6 系列從正式版 6.0.0 起上架；從 5.15.0 升到 6.0.0 的注意事項見[從 5.15.0 升級到 6.0.0](#upgrade-600)，從 6.0.0 升到 6.0.1 見[從 6.0.0 升級到 6.0.1](#upgrade-601)，從 6.0.1 升到 6.0.2 見[從 6.0.1 升級到 6.0.2](#upgrade-602)，從 6.0.2 升到 6.1.0 見[從 6.0.2 升級到 6.1.0](#upgrade-610)，從 6.1.0 升到 6.1.1 見[從 6.1.0 升級到 6.1.1](#upgrade-611)，從 6.1.1 升到 6.2.0 見[從 6.1.1 升級到 6.2.0](#upgrade-620)，從 6.2.0 升到 6.3.0 見[從 6.2.0 升級到 6.3.0](#upgrade-630)，從 6.3.0 升到 6.4.0 見[從 6.3.0 升級到 6.4.0](#upgrade-640)，從 6.4.0 升到 6.5.0 見[從 6.4.0 升級到 6.5.0](#upgrade-650)，從 6.5.0 升到 6.5.1 見[從 6.5.0 升級到 6.5.1](#upgrade-651)，從 6.5.1 升到 6.5.2 見[從 6.5.1 升級到 6.5.2](#upgrade-652)，從 6.5.2 升到 6.6.0 見[從 6.5.2 升級到 6.6.0](#upgrade-660)，從 6.6.0 升到 6.7.0 見[從 6.6.0 升級到 6.7.0](#upgrade-670)，從 6.7.0 升到 6.8.0 見[從 6.7.0 升級到 6.8.0](#upgrade-680)，從 6.8.0 升到 6.8.1 見[從 6.8.0 升級到 6.8.1](#upgrade-681)，從 6.8.1 升到 6.9.0 見[從 6.8.1 升級到 6.9.0](#upgrade-690)，從 6.9.0 升到 6.10.0 見[從 6.9.0 升級到 6.10.0](#upgrade-6100)，從 6.10.0 升到 6.10.1 見[從 6.10.0 升級到 6.10.1](#upgrade-6101)，從 6.10.1 升到 6.11.0 見[從 6.10.1 升級到 6.11.0](#upgrade-6110)，從 6.11.0 升到 6.12.0 見[從 6.11.0 升級到 6.12.0](#upgrade-6120)，從 6.12.0 升到 6.12.1 見[從 6.12.0 升級到 6.12.1](#upgrade-6121)，從 6.12.1 升到 6.13.0 見[從 6.12.1 升級到 6.13.0](#upgrade-6130)，從 6.13.0 升到 6.14.0 見[從 6.13.0 升級到 6.14.0](#upgrade-6140)，從 6.14.0 升到 6.15.0 見[從 6.14.0 升級到 6.15.0](#upgrade-6150)，從 6.15.0 升到 6.16.0 見[從 6.15.0 升級到 6.16.0](#upgrade-6160)。

| 項目 | 內容 |
|---|---|
| marketplace | `control-tower`，放在本站的公開 repo <code>{{ mkt }}</code> |
| plugin | `ct`：CT 的 8 個 skill，一定一起裝；`ct-guide`：CT Guide，可不裝；`bmad-guide`：[BMad Guide Skill](/guide/bmad-guide)（BMad-Method v6），可不裝；`bmad7-guide`：[bmad7-guide](/guide/bmad7-guide)（BMad-Method v7，6.7.0 起），可不裝 |
| 版號 | `ct` 的版號 = CT 版號，`ct-guide` 的版號 = CT Guide 版號；`bmad-guide`、`bmad7-guide` 的版號跟 BMad-Method 走（例如 6.12.4、7.3.0），不跟 CT。內容就地補正而版號沒變時，plugin 版號另加後綴（例如 `bmad-guide` 目前是 `6.12.4{{ bmadGuide.pluginVersionSuffix }}`） |
| 預發行版 | 不上架：v6 的 beta、rc 照舊用 zip 手動安裝；v6 從正式版 6.0.0 起上架（目前 `ct`、`ct-guide` 6.16.0；agy 沒有 plugin 版，用 zip 手動安裝） |

::: warning 從 zip 手動安裝改用 plugin：先移除手動安裝
同名的手動安裝還留在 `skills/` 裡時，`/ct-exec`、`$ct-exec` 都會用手動那份，plugin 版不生效，而且看不出差別。所以先照[升級：四步](#upgrade)的 Step 1 把 8 個 skill（有裝 CT Guide、BMad Guide、bmad7-guide 的話加上 `control-tower-guide`、`bmad-guide`、`bmad7-guide`）備份到 `skill-backups/`、逐檔確認備份完整，再把它們從 `~/.claude/skills/`（Codex：`~/.codex/skills/`）**移**到備份目錄，不要直接刪除。之後才裝 plugin。
:::

::: warning Codex 搭配 BAT 派工：看 BAT 版本
BAT `0.7.2-pre.1` 起會看 Codex 那一端怎麼裝：有手動安裝就送 `$ct-exec T####`，只裝 plugin 就送 `$ct:ct-exec T####`，所以 zip 和 plugin 都能接 BAT 派工（CT v5.14.2 起；這條路徑的端到端派工還沒實機驗證過）。兩種都裝時 BAT 送手動那份，所以從 zip 改用 plugin 照樣要先移除手動安裝。更舊的 BAT 一律送 `$ct-exec`，plugin 版在 Codex 一定帶前綴、叫不到，接這種 BAT 派工的 Codex 就繼續用 zip 手動安裝，或先把 BAT 升級。Claude Code 不受影響：plugin 版用不帶前綴的 `/ct-exec` 也叫得到。
:::

### Claude Code {#plugin-claude}

<div class="language-bash"><span class="lang">bash</span><pre><code>claude plugin marketplace add {{ mkt }}
claude plugin install ct@control-tower
claude plugin install ct-guide@control-tower      # 可選：CT Guide
claude plugin install bmad-guide@control-tower    # 可選：BMad Guide（v6）
claude plugin install bmad7-guide@control-tower   # 可選：bmad7-guide（v7）</code></pre></div>

- 開新 session 後照常用 `/control-tower`、`/ct-exec T0001`、`/bmad-guide`、`/bmad7-guide`。要確定叫到的是 plugin 版，用完整寫法 `/ct:ct-exec T0001`、`/bmad-guide:bmad-guide`、`/bmad7-guide:bmad7-guide`。
- **自動更新**：第三方 marketplace 預設關閉。在 session 裡輸入 `/plugin`，到 Marketplaces 對 `control-tower` 開啟 auto-update。
- **手動更新**：`claude plugin marketplace update control-tower`，再 `claude plugin update ct@control-tower`（有裝 CT Guide、BMad Guide、bmad7-guide 再 `claude plugin update ct-guide@control-tower`、`claude plugin update bmad-guide@control-tower`、`claude plugin update bmad7-guide@control-tower`）。Claude Code 看 plugin 的版號判斷有沒有新版。
- 新版從下一個 session 生效。

### Codex {#plugin-codex}

<div class="language-bash"><span class="lang">bash</span><pre><code>codex plugin marketplace add {{ mkt }}
codex plugin add ct@control-tower
codex plugin add ct-guide@control-tower           # 可選：CT Guide
codex plugin add bmad-guide@control-tower         # 可選：BMad Guide（v6）
codex plugin add bmad7-guide@control-tower        # 可選：bmad7-guide（v7）</code></pre></div>

- 呼叫一律帶前綴：`$ct:control-tower`、`$ct:ct-exec T0001`、`$ct-guide:control-tower-guide`、`$bmad-guide:bmad-guide`、`$bmad7-guide:bmad7-guide`。不帶前綴的 `$ct-exec` 叫不到 plugin 版。
- 從 shell 帶參數啟動 Codex 時，用單引號包住（例如 `codex '$ct:ct-exec T0001'`），否則 bash 和 PowerShell 會把 `$ct` 當成變數。
- **自動更新**：Codex 每次啟動會自動升級 git 型的 marketplace。手動升級：`codex plugin marketplace upgrade control-tower`。
- 新版從下一個 session 生效。

### 確認 plugin 版號 {#plugin-version}

```bash
claude plugin list --json        # ct@control-tower 的 version
codex plugin list --json         # ct@control-tower 的 version
```

`version` 應該等於 CT 版號（目前 <VersionBadge />）。`ct-guide@control-tower` 等於 CT Guide 版號；`bmad-guide@control-tower` 等於 bmad-guide 的版號，也就是它所教的 BMad-Method 版號（目前 v{{ bmadGuide.version }}，就地補正後 plugin 版號是 `{{ bmadGuide.version }}{{ bmadGuide.pluginVersionSuffix }}`）；`bmad7-guide@control-tower` 等於 bmad7-guide 的版號（目前 v{{ bmad7Guide.version }}）。

### 移除與回退 {#plugin-rollback}

plugin 安裝不另做備份，回退就是用 plugin 指令移除：`claude plugin uninstall ct@control-tower`、`codex plugin remove ct@control-tower`（`ct-guide`、`bmad-guide`、`bmad7-guide` 同樣寫法）。要回到 zip 手動安裝，照[回退](#rollback)把遷移前的備份裝回 `skills/`。plugin 的安裝目錄由 Agent CLI 管理，不要手動複製、修改或刪除裡面的檔案。

## 讓 CT Worker 代為安裝 {#worker-install}

塔台與 Worker 預設**不得**寫入 `~/.claude/skills/`、`~/.codex/skills/` 或 `~/.gemini/config/skills/`。要讓 Worker 替你安裝，必須在**工單裡明文授權**，指名具體版本、具體 skill 與目標路徑；只指名 `~/.claude/skills/` 的工單不能拿來寫 `~/.codex/skills/`，agy 的 `~/.gemini/config/skills/` 也要另外指名（6.5.0 起）。Worker 不會自己認定已經取得授權，沒有授權就停下來回報。

plugin 安裝也一樣要授權，工單要指名 Agent（Claude Code 或 Codex）、plugin 與 marketplace（例如 `ct@control-tower`）；有授權也只能用 plugin 指令安裝，不會直接動 plugin 的安裝目錄。

## 用 Codex 當 Worker 或塔台 {#codex}

- zip 手動安裝時 skill 裝在 `~/.codex/skills/<skill>/`，指令前綴是 `$`：`$control-tower`、`$ct-exec T0001`。用 plugin 安裝時一律帶前綴：`$ct:control-tower`、`$ct:ct-exec T0001`（見 [plugin 安裝的 Codex 段](#plugin-codex)）。
- 在 BAT 裡，塔台派工用 `--agent default`，由 BAT 依你在 BAT 設定的預設 Agent 決定開 Claude Code 還是 Codex，也由 BAT 決定送 `/ct-exec`、`$ct-exec` 還是 `$ct:ct-exec`。想讓 Worker 用 Codex，改 BAT 的預設 Agent，不要把 `codex` 寫死在工單裡。BAT `>= 0.7.2-pre.1` 依 Codex 端的安裝方式送 `$ct-exec` 或 `$ct:ct-exec`，zip 和 plugin 都能接 BAT 派工；更舊的 BAT 只送不帶前綴的 `$ct-exec`，接它派工的 Codex 要用 zip 手動安裝（見[用 plugin marketplace 安裝](#plugin)）。
- 不在 BAT 裡時，用環境變數 `CT_AGENT_CMD=claude` 或 `CT_AGENT_CMD=codex` 指定（6.5.0 起也可以 `CT_AGENT_CMD=agy`）；兩者都裝了又沒指定時，塔台不猜，改給你剪貼簿或文字提示。

如果你想在 `~/.codex/AGENTS.md` 放一段給 Codex 看的 BAT 派工說明，可以參考下面這段。它**是範例，不是權威定義**：派工指令以 `control-tower/references/auto-session.md` 為準，兩者不一致時照 reference 改這段，不要反過來。

````markdown
## BAT (BetterAgentTerminal) — Control Tower 派工（範例；權威為 control-tower/references/auto-session.md）

**塔台派發 Worker**（helper 優先用 `BAT_HELPER_DIR`）：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR\\bat-terminal.mjs" \
  --notify-id "$BAT_TERMINAL_ID" --workspace "$BAT_WORKSPACE_ID" \
  --cwd "<專案根目錄>" \
  --mode <yolo|ask|off|on> [--interactive|--no-interactive] \
  --agent default --skill <ct-exec|ct-done> --workorder <工單 ID> \
  [--wait-started 30000]
```

**Worker 通知塔台**（`--submit` 僅限 `CT_MODE=yolo`；`on` 不加，僅預填）：

```bash
"${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR\\bat-notify.mjs" \
  --source "<工單 ID>" --target "$BAT_TOWER_TERMINAL_ID" [--submit] "<工單 ID> 完成"
```

- `<工單 ID>` 是完整工單 ID，等於工單 frontmatter 的 `id`：設了前綴就含前綴（例 `--workorder CP-T0113`、`CP-T0113 完成`），不能截成 `T` 加數字，否則 BAT 對不上 Worker 分頁、無法標成 Done（Worker 回報 v5.13.1 起；塔台派工範本 v5.14.1 起）
- 路徑用 Windows 形式；不要改成 POSIX 形式，Node 會誤判為相對路徑
- 塔台派工必要的環境變數：`BAT_SESSION=1`、`BAT_REMOTE_PORT`、`BAT_REMOTE_TOKEN`、`BAT_TERMINAL_ID`、`BAT_WORKSPACE_ID`
- `--workspace` 與 `--cwd` 都要傳，兩者修的是不同的事，不能互相取代
- bash 看不到 `BAT_*` 時，Windows 上用 PowerShell `Get-ChildItem Env:BAT* | Select-Object -ExpandProperty Name | Sort-Object` 複查（只列名稱、不輸出值；`BAT_REMOTE_TOKEN` 只記「已設定」），不得直接判定為非 BAT
````

## 用 Antigravity CLI（agy）當 Worker 或塔台 {#agy}

6.5.0 起，Google 的 Antigravity CLI（指令 `agy`）可以在 BAT 裡當 Worker，也可以當塔台。規則與差別見 [Antigravity CLI（agy）當 Worker 與塔台](/deep/features/antigravity)；這一節只寫怎麼裝。

| 項目 | 值 |
|---|---|
| 安裝位置 | `~/.gemini/config/skills/<skill>/`，**8 個 skill 整組裝在同一層**（skill 之間以 `../control-tower/…` 互相參照，只裝幾個會找不到其他 skill 的檔） |
| 備份放哪裡 | `~/.gemini/config/skill-backups/`（`skills/` 的同層兄弟目錄，不在其下） |
| plugin | 6.5.0 沒有 agy 的 plugin 版 CT，用 `agy plugin …` 安裝未驗證；請用 zip 手動安裝 |
| 呼叫寫法 | `/control-tower`、`/ct-exec T0001`（同 Claude Code）；BAT 派工時由 BAT 放在 `-i` 之後 |
| CT Guide | 可不裝（BAT 派工與塔台都不需要） |

::: warning 不要裝到 ~/.agents/skills/
agy 讀這裡，Codex 也讀這裡。你已經在 `~/.codex/skills/` 裝了 CT 的話，再裝一份到 `~/.agents/skills/`，Codex 會看到兩份同名的 CT skill（舊的那份可能被選中）。`~/.gemini/config/skills/` 只有 agy 讀。
:::

**步驟**：照上面的[升級：四步](#upgrade)，把 `~/.claude/skills` 換成 `~/.gemini/config/skills`、`~/.claude/skill-backups` 換成 `~/.gemini/config/skill-backups`（之前沒裝過 CT 時 Step 1 會略過備份）。裝好後用[確認現行版號](#check-version)的 agy 指令看 8 行版號一致，再在 agy 送 `/skills`，應該看到 8 個 CT skill 各一次。三端（Claude Code、Codex、agy）是各自獨立的安裝，請分別確認版號。

**提醒**：

- **agy 不讀 `CLAUDE.md`**：放在使用者層 `CLAUDE.md` 的規則對 agy 不生效。需要的話自己放到 `~/.gemini/GEMINI.md`（CT 不代寫；例如「寫進檔案的時間值取自系統」這類提示）。CT 自己需要的規則已寫在 `ct-exec` 裡。
- **BAT 版本**：agy Worker 與 agy 塔台要 BAT `>= 0.8.1-pre.7`（塔台看 BAT 的 MCP 回傳有沒有 `agentSessionId` 鍵判斷，舊 BAT 不派 agy Worker）；從 BAT 面板「▶ 執行」一鍵派 agy Worker 要 BAT `0.8.1-pre.8`，在那之前請讓塔台派工。
- **自訂參數不要放 `--settings`**：BAT 派工時用 `--settings` 帶「只信任這次的工作目錄」；你的 agy 自訂參數已有 `--settings` 時，agy 只取最後一個，BAT 就不帶信任參數，新資料夾會跳信任對話框，Worker 停下等你。
- **yolo 不會自動加 `--dangerously-skip-permissions`**：要不要加是你對 BAT 裡 agy 自訂參數的決定。沒加時，需要核准的指令會讓 Worker 停下等你（塔台告訴你是哪個分頁，不代按）。6.5.2 起塔台派 yolo 的 agy Worker 時，提醒寫成「自訂參數沒有加時，權限詢問會讓 Worker 停下等你」。
- **Windows 的 shell**：BAT `0.8.2-pre.3`（選用，已含在 `0.8.2` 正式版）起，Windows PowerShell 5.1（沒有 pwsh 7 時的預設 shell）分頁也能派 agy Worker，已在 CT 6.5.2 × BAT 0.8.2-pre.3 以真 agy 實機驗過（工作目錄含空白與不含空白各一次）。更舊的 BAT 在 5.1 下不支援：5.1 會拆掉 BAT 信任參數的雙引號，agy 印出 `--settings must be a JSON object…` 後立即結束、派工 exit `8`，請把那個分頁的 shell 改成 pwsh 7 或 Git Bash（見 [agy › 已知限制](/deep/features/antigravity#limitations)）。
- **BAT 認得 agy 端的安裝**：支援 agy 的 BAT 會讀 `~/.gemini/config/skills/control-tower/references/tower-config.md` 當設定的預設層、把 agy 端列為手動安裝，工作區預設 agent 是 agy 時面板一鍵派工也走 `agy -i`（以 BAT 文件為準）。
- **開 agy 塔台**：BAT `>= 0.8.1-pre.7` 用新分頁選單「以塔台開啟 Antigravity」，或手動開 Antigravity CLI 分頁輸入 `/control-tower`。🔴 BAT 不支援 agy 塔台時，不要在 yolo 下用 agy 當塔台（見 [agy 當塔台](/deep/features/antigravity#tower)）。
- **先試用**：agy 跟著家目錄走（Windows 是 `USERPROFILE`），把 `USERPROFILE`／`HOME` 指到新資料夾再啟動 agy，就能裝在那裡試用、不動你自己的 `~/.gemini`。但登入憑證是共用的，`%APPDATA%\antigravity\` 也不跟著家目錄走，agy 啟動時會改寫裡面的設定檔；agy 底下的 git、node、python 也會改看新家目錄（例如讀不到 `~/.gitconfig`），要另外設定。

## 在 claude.ai 使用 {#claude-ai}

claude.ai 可以上傳自訂 skill，但 CT 的核心工作（讀寫工單檔、派工給 Worker、改程式碼、commit）都發生在你電腦上的專案 repo 裡。claude.ai 的程式碼執行環境是與你的電腦隔開的沙箱，碰不到你的 repo，所以能做的事不一樣：

| Skill | 在 claude.ai 對話中 | 建議 |
|---|---|---|
| CT Guide（`control-tower-guide`） | 可以用：概念教學、設計理由、比較說明。網頁版與桌面版會畫出可點擊的流程圖，手機 app 不會顯示圖表 | 推薦上傳 |
| `ct-help` | 可以用：指令與概念說明 | 可上傳 |
| `control-tower` 與其他 `ct-*` | 只能當諮詢：可以討論規則、草擬一張工單讓你下載。塔台狀態、工單目錄、派工、Worker 執行都無法運作 | 正式使用請裝到 Claude Code 或 Codex |

::: warning 未實測的兩件事
- **塔台在 claude.ai 遇到「沒有 repo」時會怎麼反應**：可能說明它需要本機 repo、無法運作，也可能在沙箱裡自己建一個 `_ct-workorders/`。**未實測**。
- **檔案會不會跨對話保留**：官方文件沒有說沙箱裡寫的檔案會保留到下一個對話，預期不會。**未實測**。就算塔台在某次對話裡建了工單檔，也不要當成它記得。
:::

### 事前準備 {#claude-ai-prepare}

1. **開啟程式碼執行**：skill 需要程式碼執行環境。個人帳號在設定的「Capabilities」裡開啟「Code execution and file creation」；組織帳號由管理員在組織設定開啟 skill 與程式碼執行。
2. **取得 skill 檔案**：見本頁上方的「取得方式」。目前版本：<VersionBadge />。

### 打包：一個 zip 只能放一個 skill {#claude-ai-zip}

claude.ai 一次只接受一個 skill 的 zip，而且 zip 的最上層必須是 skill 資料夾本身，資料夾名稱要和 `SKILL.md` 裡的 `name` 相同：

```
control-tower-guide.zip
└── control-tower-guide/
    ├── SKILL.md
    └── references/
```

- **v5.12.4 起直接用現成的單一 skill zip**：發行物另附 `BMad-Control-Tower-v<版號>-skills/`，裡面是 8 個 `<skill>-v<版號>.zip`，每個 zip 的根層是唯一資料夾 `<skill>/`，可以直接上傳。CT Guide 的 `control-tower-guide-v<版號>.zip` 根層也是唯一資料夾 `control-tower-guide/`，同樣可以直接上傳。
- **CT 的全量 zip（`BMad-Control-Tower-v<版號>.zip`）一次包含 8 個 skill，不能直接上傳**，會被拒絕。要自己打包的話，解壓後對每個 skill 資料夾各壓一個 zip（壓「資料夾本身」，不是資料夾裡的檔案）。
- 不論現成或自己壓，都可以用 `unzip -l <檔名>.zip` 檢查：每一行都應該以 `<skill 名稱>/` 開頭。

### 上傳 {#claude-ai-upload}

1. 開啟 claude.ai 的 **Customize › Skills**。
2. 按「+」→「Create skill」→「Upload a skill」，選擇 zip。
3. 上傳後確認該 skill 已開啟。
4. 更新版本時，上傳同名 skill 即可取代舊版。

介面名稱與路徑以 claude.ai 當下為準；這個功能還在 beta，畫面可能調整。

### 確認可以用 {#claude-ai-verify}

開新對話，輸入「用 Control Tower Guide 說明一張工單從建立到收單的流程，並畫一張圖」。回覆應該引用 Guide 的內容，網頁版會出現可點擊的流程圖。

### 同時使用 Claude Code 時：擇一安裝來源 {#claude-ai-sync}

claude.ai 上開啟的 skill 會自動同步到以同一帳號登入的 Claude Code，名稱會帶 `anthropic-skills:` 前綴。如果你也照本頁的步驟在本機裝了 CT，Claude Code 就會同時看到兩份；本機用 plugin 安裝、`~/.claude/skills/` 又留著手動安裝的話，會是三份。版號不同時可能載入舊的那份。**建議擇一**：

- **以本機安裝為主**（建議）：本機只留 zip 手動安裝或 plugin 其中一種；claude.ai 只上傳 Guide，或在 Claude Code 設定裡把 `syncClaudeAiSkills` 設為 `false`。用 plugin 安裝時，`/ct:ct-exec` 這種完整寫法一定叫到 plugin 版。
- **以 claude.ai 為主**：不要在本機另裝同名 skill，並且每次 CT 更版都重新上傳全部 9 個 zip（CT 8 個加 Guide）。

## 安裝 CT Guide Skill {#guide}

CT Guide 是 CT 的互動式教科書，用問的，它會解釋設計理由並畫可點擊的圖。它和 CT 同版號發行，安裝方式與 CT 相同：zip 手動安裝的目錄名是 `control-tower-guide`；用 plugin 安裝時裝 `ct-guide@control-tower`（見[用 plugin marketplace 安裝](#plugin)）。怎麼安裝、怎麼問，見 [CT Guide Skill](/guide/ct-guide)。

## 安裝 BMad Guide Skill {#bmad-guide}

BMad Guide（`bmad-guide`）是 BMad-Method 的互動式學習指南，也是 CT 的可選搭配：裝了它，塔台會依專案階段查出該走哪一套 BMad 流程（Level 2）；不用 CT 也可以單獨裝，當作學 BMad-Method 的指南。

- **版號跟 BMad-Method 走，不跟 CT**：bmad-guide 的版號就是它所教的 BMad-Method 版號（例如 v6.12.4）。CT 發版時它不會跟著出新版，所以兩者不必同一批升級。
- **zip 的版面**：發行檔是 `bmad-guide-v<版號>.zip`，裡面只有一個 skill。最上層是帶版號的資料夾 `bmad-guide-v<版號>/`（裡面是 `SKILL.md` 和 `references/`）。CT Guide 的 zip（v5.12.4 起）最上層也是一個資料夾，但名稱是不帶版號的 `control-tower-guide/`；bmad-guide 的資料夾名帶版號，和 skill 名稱 `bmad-guide` 不同。
- **安裝路徑**：目錄名用 skill 名稱 `bmad-guide`，解壓後把 `bmad-guide-v<版號>/` 的**內容**放進 Claude Code 的 `~/.claude/skills/bmad-guide/` 或 Codex 的 `~/.codex/skills/bmad-guide/`。不要把帶版號的資料夾原封不動放進 `skills/`。兩端是各自獨立的安裝。
- **升級**：沿用 CT 的同一套流程：先備份到 `skills/` 之外、複製到暫存區複驗後才替換、替換時不先刪除舊目錄，最後逐檔比對 IDENTICAL（見[升級：四步](#upgrade)、[回退](#rollback)）。套用上面那份完整指令時，`SKILLS` 只放 `bmad-guide`；指令是以 skill 名稱找來源目錄，所以先把解壓出來的 `bmad-guide-v<版號>/` 改名為 `bmad-guide/`，`NEW` 指向它的上一層。現行版號看 `SKILL.md` 裡的 `current_version`。
- **新版從下一個 session 才生效**：和 CT 一樣，正在跑的 session 已經載入舊版。
- **也可以用 plugin 安裝**：`bmad-guide@control-tower`，和 CT 放在同一個 marketplace（見[用 plugin marketplace 安裝](#plugin)）。zip 與 plugin 擇一；Codex 用 plugin 時呼叫寫法是 `$bmad-guide:bmad-guide`。CT 5.14.1 起塔台的 Level 2 偵測得到 plugin 版，5.14.4 起先找塔台所在 agent 自己的安裝；搭配 CT 5.14.0 或 6.0.0-beta.5 以前的 beta 時仍建議用 zip 手動安裝（beta.6 起 adapter 也偵測得到，beta.7 實機驗證過），見 [BMad Guide Skill › 用 plugin 安裝](/guide/bmad-guide#install-plugin)。

詳細步驟、claude.ai 的打包方式與 `*update` 怎麼用，見 [BMad Guide Skill](/guide/bmad-guide#install)。

## 安裝 bmad7-guide（BMad-Method v7） {#bmad7-guide}

bmad7-guide（`bmad7-guide`）是 BMad-Method **v7** 的繁體中文學習指南，也是 CT 6.7.0 起內建 adapter `bmad7` 的路由依據。專案用 v6 的不必裝；用 v7 的，連同專案設定 `methodology: bmad7` 一起看[從 6.6.0 升級到 6.7.0](#upgrade-670) 的「要用 BMAD v7」四步。CT 6.14.0 起 `bmad7` 的執行層是 Amelia，專案要 BMAD-METHOD 7.3.0 以上並設 `active_initiative`，bmad7-guide 也要是 v7.3.0（見[從 6.13.0 升級到 6.14.0](#upgrade-6140)）。

- **發行檔**：GitHub Release `bmad7-guide-v{{ bmad7Guide.version }}` 的 <code>{{ bmad7Guide.zip }}</code>（下載見本頁上方）。版號跟 BMad-Method v7 走，不跟 CT。
- **zip 的版面與安裝路徑**：同 `bmad-guide`：最上層是帶版號的資料夾 `bmad7-guide-v<版號>/`，把它的**內容**放進 Claude Code 的 `~/.claude/skills/bmad7-guide/`、Codex 的 `~/.codex/skills/bmad7-guide/`，或 Antigravity CLI 的 `~/.gemini/config/skills/bmad7-guide/`。和 `bmad-guide` 目錄名不同，可以同時裝。
- **升級**：同 `bmad-guide`（`SKILLS` 只放 `bmad7-guide`；先把解壓出來的 `bmad7-guide-v<版號>/` 改名為 `bmad7-guide/`）。現行版號看 `SKILL.md` 裡的 `current_version`。
- **也可以用 plugin 安裝**：`bmad7-guide@control-tower`，和 CT 放在同一個 marketplace（見[用 plugin marketplace 安裝](#plugin)）。zip 與 plugin 擇一；Codex 用 plugin 時呼叫寫法是 `$bmad7-guide:bmad7-guide`。用 plugin 安裝時，它的 `*update` 只比對、不寫檔。
- **bmad7-guide 不是 BMAD v7 本身**：v7 的 skill 要照上游的方式裝進專案，並由你先跑過 `bmad setup`。

詳細說明見 [bmad7-guide](/guide/bmad7-guide)。

## 搭配 BAT {#bat}

CT 不預先判斷你的 BAT 是哪一版：照常呼叫，失敗時依結束碼降級。各項功能需要的 BAT 最低版本見[相容版本對照](/versions/compatibility)；BAT 本身的安裝與版本見 <BatLink path="install">BAT 站：安裝</BatLink>、<BatLink path="compatibility">BAT 站：版本對照</BatLink>。

## 延伸閱讀 {#further}

- CT 安裝與使用指南 § 4. 安裝（4.1 安裝／升級（現行流程，含〈用 plugin marketplace 安裝／升級〉）、4.2 Agent CLI 選擇、4.3 Skill 架構（v6.16.0）；〈Antigravity CLI（agy）端〉）、§ 2.56、§ 2.57、§ 2.65、§ 2.66、§ 2.67、§ 2.69、§ 2.70、§ 2.71、§ 2.72、§ 2.73、§ 2.74、§ 2.75、§ 2.76、§ 2.77、§ 2.78、§ 2.79、§ 2.80、§ 2.81、§ 2.82、§ 2.83、§ 2.84、§ 2.85、§ 2.86、§ 2.87、§ 2.88、§ 2.89、§ 2.90
- `control-tower/references/version-governance.md` § 安裝／升級流程（含 plugin 安裝／升級）、§ 版號事實來源
- `control-tower/references/data-layer-architecture.md` § 寫入規則（Q1～Q4：Layer 1 路徑（含 plugin 安裝路徑）、備份落點、唯一例外）
- `control-tower/references/auto-session.md` § BAT 內部終端路由（Better Agent Terminal），派工指令的權威；§ 依安裝方式的 skill 呼叫字串
- claude.ai 段：CT 開發紀錄中的 claude.ai 安裝調查（官方 Help Center〈Use skills in Claude〉、〈Create custom skills〉，2026-10-23 擷取）

Portal 是摘要，不具權威；與 reference 有出入時，以 reference 為準。
