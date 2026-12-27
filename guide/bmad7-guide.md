---
title: bmad7-guide（BMad-Method v7）
description: BMad-Method v7 的繁體中文學習指南 bmad7-guide：它是什麼、和 v6 的 bmad-guide 怎麼分工、和 CT 6.7.0 內建 adapter bmad7 的關係、7.3.0 的重點（Amelia、result 檔、審查深度）、什麼時候問它、啟動版本檢查與 *update、怎麼安裝（zip 或 plugin marketplace），以及版號為什麼跟 BMad-Method v7 走。
---

<script setup>
import { useData } from 'vitepress'
import bmad7Guide from '../data/bmad7-guide.json'

const { theme } = useData()
const mkt = theme.value.marketplaceRepo

const lineRows = [
  ['v6（6.12 以前，用 npx bmad-method install 裝的）', 'bmad-guide', '/guide/bmad-guide', 'bmad（methodology 沒設時的預設）'],
  ['v7（用 npx skills add、npx bmad-method 或 plugin 裝的，有 bmod-* 資料夾）', 'bmad7-guide', '本頁', 'bmad7（要明寫 methodology: bmad7）']
]

const refRows = [
  ['workflow-map.md', '四種活動、依情境的路線、角色與選單代碼、Amelia 的動作（BUILD、ORCHESTRATE、DEBUG、REFACTOR、SIMPLIFY、TEST）與 auto 模式、審查深度、result 檔、狀態（built 與 done）、產出物、v7.0～v7.3.0 的重點變更'],
  ['ticket-tree.md', '四個層級、資料夾結構、tickets.toml、result 檔與狀態、什麼叫 ready、tickets.py 的子命令、鎖與結束碼、repo 內票證與外部 tracker、EARS 編號、tickets.py trace'],
  ['v6-to-v7-migration.md', '你說出 v6 的 skill、檔案、設定鍵或選單代碼，或 7.3.0 退役的名稱時；五份 retired.toml；已棄用的 build skill；bmad migrate method；YAML 設定改 TOML；sprint-status.yaml、stories.yaml 改成票證樹；搬了位置的自訂設定鍵（含 7.2 → 7.3 的審查設定）'],
  ['supplementary-workflows.md', 'bmad-facilitate 的範本（PRD、brief、PRFAQ、UX、architecture…）、bmad-forge-idea、bmad-brainstorming、bmad-deep-recon、bmad-distill、bmad-review、bmad-code-review、bmad-walkthrough、bmad-retrospective、Amelia 的 TEST、Party Mode、Advanced Elicitation（AE）、bmad-shard-pro'],
  ['ecosystem-modules.md', '各模組、三種安裝管道（安裝器、Skills CLI、plugin）、skill 裝在哪裡、設定的層次、rules.toml、bmad-customize'],
  ['brownfield.md', '既有程式碼的專案、bmad-project-context 與精簡的 AGENTS.md、對 repo 跑 bmad-deep-recon、Amelia 的 DEBUG／REFACTOR、worktree 與多 repo 工作區'],
  ['tea-module.md', '測試：Amelia 的 TEST 與 TEA 的差別、ATDD、追溯'],
  ['ct-routing.md', 'CT 的 bmad7 adapter 怎麼路由：每一層對到哪個 skill、章節錨點、狀態對應、CT 專屬的注意事項'],
  ['diagrams.md', '畫任何 SVG 圖之前'],
  ['update-protocol.md', '你輸入 *update、要求更新知識庫，或啟動版本檢查發現版本不同']
]
</script>

# bmad7-guide（BMad-Method v7）

<p class="ct-lead">bmad7-guide（skill 名稱 <code>bmad7-guide</code>）是 BMad-Method <b>v7</b> 的繁體中文學習指南：解釋 v7 的四種活動、四個層級與票證樹、Amelia（<code>bmad-agent-dev</code>）怎麼建置與測試、審查深度與 result 檔、<code>built</code> 與 <code>done</code> 的差別、從 v6 遷移時每個舊名稱對到什麼，也是 CT 6.7.0 內建 adapter <code>bmad7</code> 的路由依據。</p>

本站內容以 **bmad7-guide v{{ bmad7Guide.version }}**（BMad-Method v{{ bmad7Guide.bmadMethodVersion }}）為準。

::: tip v6 專案看哪一頁、v7 專案看哪一頁
BMad-Method v7 是全面重建，不是 v6 的小改版，所以 v6 與 v7 各有一個 guide，可以同時安裝：

- **專案用 v6（6.12 以前）**：看 [BMad Guide Skill（`bmad-guide`）](./bmad-guide)，CT 用 v6 的 adapter `bmad`。
- **專案用 v7**：看本頁，CT 用 adapter `bmad7`（CT 6.7.0 起，要明寫才用，見[和 CT 的關係](#ct)）。
- 不確定是哪一版：專案的 skill 目錄裡有 `bmod-method`、`bmod-core-tools` 資料夾（或 `bmod.toml`）就是 v7；有 `_bmad/_config/manifest.yaml` 而沒有 `bmod-*` 就是 v6。兩種都有，表示遷移到一半。
:::

<CardTable
  :columns="['專案用的 BMad-Method', '學習指南', '本站頁面', 'CT 的 adapter']"
  :rows="lineRows"
  caption="v6 與 v7 的對照"
/>

## 它是什麼 {#what}

- **解釋 v7，不代替 v7 判斷**：它教你 v7 怎麼運作（四種活動 Clarify、Plan、Build and verify、Learn and adjust；四個層級 story、epic、initiative、program；票證樹、result 檔與狀態），比較 v7 與 v6，並把 v6 的舊名稱對到 v7 的替代者。回答用繁體中文，skill ID、檔案路徑、狀態值、指令保留上游原文（上游 v7 文件只有英文，它不替 skill 或範本另取中文名）。
- **不是第二個路由器**：在裝了 v7 的專案裡，上游的 `bmad` skill（BMad Agent）讀得到真正的專案狀態（裝了哪些模組、`_bmad/`、透過 `tickets.py` 讀票證樹），所以 setup、狀態、更新、修復、遷移、模組增減、「現在該跑什麼」這類問題，它會請你改問已安裝的 `bmad`（例如 `/bmad setup`、`/bmad status`、`bmad migrate method`），只在你問概念時解釋，不模擬 `bmad` 的結果。
- **圖可以點**：需要流程圖時，它依 `references/diagrams.md` 畫 SVG，節點點下去就等於再問一句「介紹 ……」。配色有固定意義：四種活動是青綠、藍、珊瑚、紫；票證樹的層級由靛藍到綠；狀態值用琥珀色；退役的 v6 名稱畫成淡色虛線，箭頭指向 v7 的替代者。

## 和 v6 的 `bmad-guide` 怎麼分工 {#v6}

v7 有很多 skill 名稱沒變、意思卻變了（`bmad-build`、`bmad-build-auto`、`bmad-code-review` 等），v6 的規劃 skill（`bmad-spec`、`bmad-prd`、`bmad-ux`、`bmad-architecture`…）併進 Sofia（`bmad-agent-po`）與 `bmad-facilitate` 的範本，`sprint-status.yaml` 改成票證樹，而且 **v7 沒有轉接用的 shim：舊名稱叫不動**。所以兩個 guide 不合併：

- **bmad7-guide 偵測到專案是 v6**：說一次「本 guide 講 v7；v6.12 請用 `bmad-guide`」，v6 的問題只拿來和 v7 對照，不會把 v7 的 skill 說成這個專案可以用。想升級時，指向 `references/v6-to-v7-migration.md`，並建議先備份 `_bmad/` 與 `_bmad-output/`。
- **兩種標記都有（遷移到一半）**：它會說專案看起來遷移到一半，`bmad setup` 有「Clean up v6」，`bmad migrate method` 會搬產出物。
- **`bmad-guide`（6.12.4）偵測到上游已經是 v7**：版本檢查只比對最新的 6.x，另外提示一次「v7 教學請用 bmad7-guide」，不會叫你用 `*update` 升到 v7（見 [BMad Guide Skill › 啟動版本檢查](./bmad-guide#update)）。

## 7.3.0 的重點 {#v730}

BMad-Method 7.3.0 把建置交給 Amelia，並退役兩個名稱；bmad7-guide v7.3.0 依這一版改寫（摘自 `references/workflow-map.md` § 6、§ 7、§ 11）：

- **Amelia（`bmad-agent-dev`）接手建置與測試**：互動的 `BUILD`（預設）、無人值守的 `auto` 模式（`bmad-agent-dev auto`，一次只做一個 story 或一個請求，不會自己挑下一張票）、給大型 story 或整個 epic 用的 `ORCHESTRATE`，以及 `DEBUG`、`REFACTOR`、`SIMPLIFY`、`TEST`。`BUILD` 沒有事先的程式計畫與路線選擇；7.2.1 的 `oneshot`／`full` 與 Checkpoint 1 只留在已棄用的 `bmad-build`。
- **`bmad-build`、`bmad-build-auto` 已棄用，但還沒退役**：叫名字仍照 7.2 的流程執行，只是不會再被自動選到；上游打算之後改成轉給 Amelia 的 shim，再移除。舊設定不會帶過去：Amelia 不讀 `_bmad/custom/bmad-build*.toml`，要請 `bmad-customize` 搬到 `bmad-agent-dev.toml`。新的工作建議直接用 `bmad-agent-dev`。
- **退役兩個名稱**：`bmad-qa-generate-e2e-tests`（改用 Amelia 的 `TEST`）、`bmad-ingest`（改用新增的 `bmad-distill`：把逐字稿、討論串、報告等整份來源濃縮成附出處的筆記，結論在前）。v7 沒有 shim，退役的名稱叫不動。
- **result 檔**：對票證、`spec-*.md` 或 intent 檔建置，都會寫一份精簡的 `<slug>-result.md`：frontmatter 的 `status` 是 `built`（或 `blocked` 加 `blocked_reason`），本文的 `## Verification & AC Proof` 表每條需求與驗收條件一列，沒跑的寫 `NOT VERIFIED`。既有的舊 `*-plan.md` 就地更新，不另寫。
- **審查深度改成 `none`／`low`／`medium`／`high`，預設 `medium`**：Amelia 內建的審查與獨立的 `bmad-code-review` 各自選。`bmad-code-review` 改寫過（7.2.1 的預設是 `thorough`），`quick`／`thorough` 仍可用（等於 `medium`／`high`）；舊的 `quick_lenses`／`thorough_lenses` 自訂表現在會擋住啟動。
- **從 v6.12.4 可以直接升到 7.3**：上游這一版新增「Upgrade from BMad v6」頁；`bmad migrate method` 多了檢查，沒做完的遷移可以從第一個沒完成的步驟續做。
- **其他**：`tickets.py` 加了同一台機器上的鎖與 `mark --baseline`；`spec_lint.py` 移除（EARS 規則保留）；Advanced Elicitation 有了選單代碼 `AE`；腦力激盪的記錄改成 `ideas.md`；Deep Recon 可以用本機語料與混合來源；`bmad-project-context` 直接寫精簡的 `AGENTS.md`；retrospective 可以涵蓋一個 session、story、branch 或整個專案。票證的狀態值不變，build 仍停在 `built`、不寫 `done`。

## 和 CT 的關係 {#ct}

CT 6.7.0 起內建第二份 BMAD 方法論轉接 `bmad7`，與 v6 的 `bmad` 並列；`bmad7` 找的就是 `bmad7-guide`，每一層的入口說明指向它的 `references/ct-routing.md`。重點：

- **預設仍是 v6**：`methodology` 沒設（`auto`）時只會選 `bmad`，**永遠不會因為你裝了 `bmad7-guide` 就切到 v7**。要用 v7，專案設定 `*config methodology bmad7 --save project`，或對單張工單說「這張用 bmad7 做」。
- **沒裝 `bmad7-guide` 時**：`bmad7` 的那一層退成自由文字，塔台照常運作。
- **CT 6.14.0 起，`bmad7` 的執行層是 Amelia**：`bmad7` adapter 0.2.1（6.15.0 是 0.2.2，只改說法）對應 BMAD-METHOD 7.3.0，無人值守派 `bmad-agent-dev auto ticket <ref> commit=none`（Amelia 不 commit，由 Worker 照 CT 的規則提交）、監看 result 檔（`*-result.md`）、Amelia 用自由文字寫的 `blocked` 對應工單 `BLOCKED`，已在 7.3.0 的暫存專案以真的 Claude Code Worker 驗收。舊的 `bmad-build`／`bmad-build-auto` 只在工單明寫時照跑，派工摘要提示已棄用；驗證層的替代改成 Amelia 的 `TEST`。專案要 BMAD-METHOD 7.3.0 以上：還在 7.0～7.2 的先升級（`bmad setup`），或留在 CT 6.13.0（CT 讀的是 bmad7-guide 的版號，不會替你檢查專案版本）；v7 專案另要設 `active_initiative`（見[安裝 › 從 6.13.0 升級到 6.14.0](/install#upgrade-6140)）。CT 6.7.0～6.13.0 的 `bmad7` 以 7.2.1 測試，派的是 `bmad-build`／`bmad-build-auto`（見[7.3.0 的重點](#v730)）。
- **v7 專案保護、`built` 與 `done`、重派前清掉 blocked**：見[功能總覽 › BMAD v7（`bmad7`）](/features#bmad7)。

塔台讀它（你不用做任何事），和你自己直接問它，讀的是同一份 skill。

## 什麼時候問它 {#when}

下面這些情況，它會接手（摘自 `SKILL.md` § When To Use）：

- 想學 v7 怎麼運作：四種活動、四個層級與票證樹、result 檔、狀態。
- 提到 v7 的角色或 skill：BMad Agent（`bmad`）、Mary（`bmad-agent-analyst`）、John（`bmad-agent-pm`）、Sofia（`bmad-agent-po`）、Sally（`bmad-agent-ux-designer`）、Winston（`bmad-agent-architect`）、Amelia（`bmad-agent-dev`），以及選用模組的角色、TEA。
- 問 Amelia 怎麼建置（`BUILD`、`ORCHESTRATE`、`DEBUG`、`REFACTOR`、`SIMPLIFY`、`TEST`）、`auto` 模式做什麼、`review=none|low|medium|high` 各跑什麼、`*-result.md` 裡有什麼。
- 問 `built` 是什麼、為什麼 build 從不寫 `done`、`tickets.py` 的 `next`／`status`／`trace`／`mark` 做什麼，或 EARS 編號。
- 提到 `bmad-build` 或 `bmad-build-auto`：7.3.0 起已棄用，但叫名字仍可執行；它會說明並指向 Amelia。
- 說出 v6 的 skill 或檔案（`bmad-help`、`bmad-spec`、`bmad-prd`、`bmad-sprint-planning`、`bmad-create-story`、`sprint-status.yaml`、`stories.yaml`…），或 7.3.0 退役的名稱（`bmad-qa-generate-e2e-tests`、`bmad-ingest`），想知道 v7 對到什麼。
- 問 CT 怎麼把 v7 的工作分到規劃、執行、審查、驗證四層。

v7 的前置條件它也會先講：支援 skill 的 AI coding tool、`uv`（跑所有內附的 Python 腳本）、Node.js 22 以上、npm、Git；裝好 skill 之後**每個專案都要先跑一次 `bmad setup`**（寫出 `_bmad/` 的設定與腳本），沒跑過的話大多數 skill 會停下。

## 啟動版本檢查與 `*update` {#update}

**每次啟動先比對版本**，只在同一個主版號（7.x）裡比：

- 讀 `SKILL.md` 的 `current_version`，再查上游最新的 **7.x**：先看 GitHub release（`v7.*`、不是草稿或預發行），查不到改看 npm registry 的 7.x（npm 套件是安裝器，版號通常但不一定對得上，只當參考）。
- 版本相同：不出聲。有較新的 7.x：提示一次「bmad7-guide 知識庫版本 v{local}，上游 7.x 最新 v{remote}。輸入 \*update 可更新知識庫。」
- 上游已經是 8.x 以上，或只查到 6.x：這裡不提，也不會用 `*update` 換到別的主版號。查不到：不出聲，照常回答。

版本檢查**絕不擋住回答**。

**`*update`** 是 bmad7-guide 自己的指令（不是 CT 塔台的 `*` 命令）：照 `references/update-protocol.md` 把知識庫更新到上游最新的 7.x；`*update --force` 是版本相同也重新讀一次上游、重新產生 references。**用 plugin 安裝時，`*update` 只比對、不寫檔**：plugin 的安裝目錄由 Agent CLI 管理，改了會在下次 plugin 更新時被蓋掉，所以它只回報差異並告訴你改用 plugin 指令更新。

## 安裝 {#install}

發行檔是 <code>{{ bmad7Guide.zip }}</code>（GitHub Release `bmad7-guide-v{{ bmad7Guide.version }}`，下載見[安裝](/install#bmad7-guide)），裡面只有一個 skill：

```
bmad7-guide-v<版號>/
├── SKILL.md
└── references/      ← 10 份：workflow-map、ticket-tree、v6-to-v7-migration、supplementary-workflows、
                        ecosystem-modules、brownfield、tea-module、ct-routing、diagrams、update-protocol
```

zip 的最上層是帶版號的資料夾 `bmad7-guide-v<版號>/`，和 skill 名稱 `bmad7-guide` 不同（同 `bmad-guide`）。安裝目錄要用 skill 名稱，所以解壓後把那個資料夾的**內容**放進：

| Agent | 安裝路徑 |
|---|---|
| Claude Code | `~/.claude/skills/bmad7-guide/` |
| Codex | `~/.codex/skills/bmad7-guide/` |
| Antigravity CLI（agy） | `~/.gemini/config/skills/bmad7-guide/` |

和 v6 的 `bmad-guide` 可以同時裝（目錄名不同）。升級照 CT 的做法：先備份到 `skills/` 之外、複驗後再替換，最後逐檔比對（見[安裝 › 升級](/install#upgrade)）。各端是各自獨立的安裝。

::: tip 專案裡也要裝 BMAD v7
bmad7-guide 只是教學與路由依據，**不是 BMAD v7 本身**。BMAD v7 的 skill 要照上游的方式另外裝進專案，並由你先跑過 `bmad setup`；CT 的 Worker 不會在工單裡替你安裝或跑 setup。Windows 上的官方安裝器 `npx bmad-method` 請在 PowerShell 或 cmd 執行（在 Git Bash 會被當成 WSL 而拒絕），或改用 `npx skills add`。
:::

### 用 plugin 安裝 {#install-plugin}

bmad7-guide 也放在 CT 的 plugin marketplace `control-tower`（本站的公開 repo <code>{{ mkt }}</code>），plugin 名稱是 `bmad7-guide`。plugin 裡的 skill 和發行 zip 的內容相同，另附 BMad-Method 的授權聲明（`THIRD-PARTY-NOTICES.md`）；版號跟 BMad-Method v7 走。

<div class="language-bash"><span class="lang">bash</span><pre><code># Claude Code
claude plugin marketplace add {{ mkt }}
claude plugin install bmad7-guide@control-tower
# Codex
codex plugin marketplace add {{ mkt }}
codex plugin add bmad7-guide@control-tower</code></pre></div>

- **zip 與 plugin 擇一**：同一個 agent 裡兩種並存時，`skills/bmad7-guide/` 裡手動安裝的那份會生效，plugin 版不生效，而且看不出差別。
- **呼叫寫法**：Claude Code 照常用 `/bmad7-guide`（完整寫法 `/bmad7-guide:bmad7-guide`）；Codex 一律帶前綴 `$bmad7-guide:bmad7-guide`，從 shell 帶參數時用單引號包住。
- **更新交給 plugin 指令**：`claude plugin marketplace update control-tower` 再 `claude plugin update bmad7-guide@control-tower`；Codex 啟動時自動升級 marketplace。
- **CT 塔台偵測得到 plugin 版**：`bmad7` 偵測 Claude Code、Codex、Antigravity CLI 的手動安裝與 plugin 安裝。agy 沒有 plugin 版，用 zip 手動安裝。
- 其他指令（確認版號、移除）和 CT 的 plugin 相同，見[安裝 › 用 plugin marketplace 安裝](/install#plugin)。

**在 claude.ai 使用**：claude.ai 一次只接受一個 skill 的 zip，而且 zip 的最上層必須是和 `SKILL.md` 的 `name` 同名的資料夾（見[安裝 › 打包](/install#claude-ai-zip)）。發行 zip 的最上層是 `bmad7-guide-v<版號>/`，名稱不符，所以要先把資料夾改名為 `bmad7-guide/` 再壓一次，壓完用 `unzip -l` 檢查每一行都以 `bmad7-guide/` 開頭。

## 版本 {#version}

| 項目 | 值 |
|---|---|
| bmad7-guide 版本 | v{{ bmad7Guide.version }} |
| 對應的 BMad-Method 版本 | v{{ bmad7Guide.bmadMethodVersion }} |
| 發布日 | {{ bmad7Guide.releasedAt }} |
| 發行檔 | <code>{{ bmad7Guide.zip }}</code> |

- **版號跟 BMad-Method v7 走，不跟 CT。** CT 發版時它不會跟著出新版；上游出新的 7.x 後才用 `*update` 更新。
- 版號寫在 `SKILL.md` 正文的 `current_version` 標記；啟動版本檢查比對的就是這個標記。
- bmad7-guide 每發一版，本頁的版本資料同一輪更新。plugin `bmad7-guide@control-tower` 的版號由同一份版本資料產生，公開站重推時跟著更新。
- 上游 v7 改版很快，CT 6.14.0 起內建的 `bmad7` 是 7.3.0 的快照（6.7.0～6.13.0 是 7.2.1，見[和 CT 的關係](#ct)）；兩者落後時，路由以 `bmad7-guide` 為準。

## 延伸閱讀 {#further}

- bmad7-guide `SKILL.md` § When To Use、§ Startup Version Check、§ Response Flow、§ Prerequisites Pointer、§ Diagram Conventions、§ Reference File Routing、§ Built-In Commands
- `references/ct-routing.md`（CT 的 `bmad7` 路由）、`references/v6-to-v7-migration.md`（v6 → v7 對照）、`references/update-protocol.md`（`*update` 與 plugin 安裝）
- CT `control-tower/references/methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存；`control-tower/references/adapters/bmad7.yaml`

bmad7-guide 的 10 份 references 各管什麼（摘自 `SKILL.md` § Reference File Routing）：

<CardTable
  :columns="['檔案', '什麼時候讀']"
  :rows="refRows"
  caption="bmad7-guide 的 references"
/>

摘要不具權威；與 bmad7-guide `SKILL.md`／references 有出入時，以 skill 為準。
