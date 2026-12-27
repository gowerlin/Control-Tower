# BMAD v7（`bmad7`）（v6.7.0）

> **v6.7.0 正式版**（取代 6.6.0 成為穩定版；檔名保留預覽時的 `preview-` 字首）。本章寫 CT 內建的第二份 BMAD 方法論轉接 `bmad7`：
> BMAD-METHOD v7 用它，v6 照舊用 `bmad`，**預設仍是 v6**。`bmad7` 在 6.7.0-pre.1 預覽時加入，經兩段實機驗收修正後併入正式版：
> 第一段（在暫存專案安裝 v7、量安裝標記、以腳本跑 `bmad setup`、實跑塔台回寫指令，全程不呼叫模型）讓遷移中的 repo 也不帶方法論、回寫前確認 `built`、回寫後只提交那個 plan；
> 第二段（Claude Code Worker 跑 `bmad-build-auto`、`bmad-build`、`bmad-deep-recon`，Antigravity CLI Worker 跑 `bmad-deep-recon`，塔台照常收單與回寫）讓
> `blocked` 之後重派前塔台先清掉 blocked、派工參數寫 `ticket <ref>`、Antigravity CLI 的 planning 層改成已實測（§ 已知限制）。與 `bmad7` 無關的改動見 § 6.7.0 另外的改動。
> 本章只講「為什麼這樣設計、怎麼用」；規則本身以 CT 的權威檔為準（下表），本章不複述細節。
>
> **6.14.0（正式版 MINOR，取代 6.13.0；由 6.14.0-pre.1 預覽定稿）**：`bmad7` 改成對應 BMAD-METHOD 7.3.0，執行層改派開發 agent Amelia（`bmad-agent-dev`），
> 已在 BMAD-METHOD 7.3.0 的暫存專案以真 Claude Code Worker 驗收，見 § BMAD v7.3（Amelia）；v6 的 spec 流程寫明一張執行工單可以涵蓋多個 story，見 § v6 spec 流程：一張工單多個 story。
> 下文 6.7.0 的實測紀錄是當時對 BMAD-METHOD 7.2.1 做的，保留作紀錄。

| 主題 | CT 權威定義（`BMad-Control-Tower-v6.7.0`；6.14.0 的改動在 `BMad-Control-Tower-v6.14.0` 同名檔） |
|---|---|
| v6／v7 並存規則（`auto` 不選 v7、v7 專案保護、明寫但版本不符、已派出不重算） | `control-tower/references/methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存 |
| 相加的欄位（`detection.project_markers`、`handoff.writeback.by: tower-closeout`＋`command`、`writeback.precheck`、`commit_after`、`commit_path_json`、`handoff.redispatch`、`kind: renamed`、`kind: removed`） | 同檔 § 描述檔格式 › 欄位表 |
| v7 的路由、狀態對應、CT 規則優先的地方、退役名稱、ticket 參數寫法 | `control-tower/references/adapters/bmad7.yaml` |
| 塔台收單回寫 `done`（回寫前確認、回寫後提交） | `control-tower/references/work-order-system.md` § 回報處理流程 第 2.5 步 |
| 重派前清掉 blocked | `control-tower/references/work-order-system.md` § 重派前回收舊 Worker 分頁 › 重派前的方法論準備 |
| Worker 端（`built` 不是 `done`、Worker 不回寫） | `ct-exec/SKILL.md` § Methodology › Status and writeback |
| 信任詢問、設定檔兩種寫法 | `control-tower/references/auto-session.md` § Worker 啟動確認 第 4 點；`control-tower/references/tower-config.md` § 持久化檔案格式 |
| 收尾清單的非 git 例外、專案收工流程是外層 | `control-tower/references/session-wrapup.md` § C6：專案不是 git repo、§ 專案擴充（教材：`preview-tower-wrapup-clear.md`） |
| 決策編號三位以上 | `control-tower/references/decision-log-system.md` § D### 編號規則 |
| 版本變更與已知未驗 | CT `docs/CHANGELOG.md` [6.7.0]（預覽期間的逐項改動在 [6.7.0-pre.1]～[6.7.0-pre.4]）；安裝指南 § 2.78。Amelia 與 v6 story 對應：[6.14.0]（預覽時是 [6.14.0-pre.1]）、安裝指南 § 2.88 |
| v6 spec 流程的 story 對應（6.14.0） | `control-tower/references/adapters/bmad.yaml` `workorder` 〈spec 流程的 story 對應〉（唯一權威） |
| v7 本身怎麼用（Sofia、票證樹、`tickets.py`、`built` 與 `done`） | 另一個 skill `bmad7-guide`（`references/ct-routing.md`、`ticket-tree.md`、`v6-to-v7-migration.md`） |

## 為什麼 v6 與 v7 不能共用一份 adapter

BMAD-METHOD v7 是全面重建，不是 v6 的小改版：

- **同名不同義的 skill 很多**：`bmad-build`、`bmad-build-auto`、`bmad-code-review`、`bmad-agent-dev`、`bmad-project-context`、`bmad-deep-recon` 在 v7 都還在，
  但產物、狀態、流程都變了（例：build 的產物改成 plan 檔 `<type>-<slug>-plan.md`，不是 v6 的 `spec-*.md`；7.3.0 起新的建置改叫 result 檔 `<type>-<slug>-result.md`）。
  7.3.0 又把執行主力從 `bmad-build*` 換成 Amelia `bmad-agent-dev`，同名 skill 的意思再變一次。
- **v6 的規劃 skill 不在了**：`bmad-spec`、`bmad-prd`、`bmad-ux`、`bmad-architecture` 等併進 Sofia（`bmad-agent-po`）與 `bmad-facilitate` 的範本；v7 沒有 shim，舊名直接叫不到。
- **狀態多了 `built`**：v7 的 build 最遠寫到 `built`（做完、等人驗收），`done` 只能由人或編排者寫；v6 的 spec 是 build 自己寫 `done`。
- **沒有單一追蹤檔**：v6 的 `sprint-status.yaml` 改成票證樹，狀態在每個 plan（7.3 起是 result 檔）裡。

拿 v6 的 `bmad` 去路由 v7 專案，會叫到不存在的 skill，或叫到同名但合約不同的 skill，狀態也對不上。契約裡一份 adapter 就是某個版本的快照，
所以 CT 另做一份 `bmad7`，`bmad` 一行都不用改（它的 `version_range` 本來就封頂在 `<7.0.0`）。

## 預設仍是 v6：`auto` 永遠不選 `bmad7`

`methodology` 沒設（`auto`）時的意思不變：`bmad-guide` 有裝就是 `bmad`，否則 `none`。**`auto` 永遠不會自動選 `bmad7`**——v6 使用者升級 CT 之後什麼都不用改，
也不會因為機器上多裝了 `bmad7-guide` 就被切到 v7。

可是「預設 v6」碰到 v7 專案會出事，所以加了一層保護。塔台用 `bmad7` 描述檔裡的 `project_markers`，看**這張工單的 repo**（不是塔台所在的 repo）：

| 這張工單的 repo | `auto` 的結果 | 派工摘要 |
|---|---|---|
| 有 v7 標記、沒有 v6 標記 | 這張工單**不帶方法論** | 警告一次：「這個 repo 是 BMAD v7，CT 預設仍用 v6 的 bmad；本單不帶方法論，要用 v7 請設 methodology: bmad7」 |
| v7、v6 標記都有（遷移到一半） | 這張工單**不帶方法論** | 警告一次：「v6→v7 遷移中：同名 skill 已被換成 v7 版，照 v6 路由會叫到 v7 的 skill；本單不帶方法論，要用 v7 請設 methodology: bmad7」 |
| 沒有 v7 標記 | 照 `auto` | 不提示 |

- **v7 標記**：`.claude/skills/`、`.agents/skills/`、`.agent/skills/` 任一處有 `bmod-method/bmod.toml`，或有 `_bmad/method/scripts/tickets.py`（裝了 Method 模組並跑過 `bmad setup` 才有，v6 對照的是 6.12.4，沒有這個檔）。
  `.agent/skills/` 是上游文件寫的 Antigravity 位置；Skills CLI 1.9.1／1.10.1 實際把 Antigravity 和 Codex 的 skill 都裝到 `.agents/skills/`，這條標記保留（留著不會誤判）。
- **v6 標記**：`_bmad/_config/manifest.yaml`（v7 的 `bmad setup` 清掉 v6 遺留時會刪掉它）。
- 為什麼不退成 `bmad` 硬做：寧可這張單用自由文字，也不要叫錯 skill、把 `built` 當成未完成。
- 為什麼遷移中也不帶：第一段驗收看到，在 v6 專案上疊裝 v7 之後，專案裡 `bmad-build`、`bmad-build-auto`、`bmad-code-review`、`bmad-deep-recon` 的
  `SKILL.md` 已經是 v7 版；照 v6 的路由派，實際跑的是 v7 的 skill，產物與狀態都對不上。

明寫的設定照你的意思：明寫 `bmad` 而 repo 是 v7，或明寫 `bmad7` 而 repo 是 v6，都照設定派，只在派工摘要警告一次。

## 怎麼改用 v7

1. 裝 `bmad7-guide`（BMAD v7 的中文教學與 CT 路由依據；和 v6 的 `bmad-guide` 可以同時裝）。`bmad7` 找的就是這個 skill，沒裝時該層退成自由文字。
2. 專案由你先跑過 BMAD v7 的 `bmad setup`。Worker 不在工單裡跑 setup、不跑導覽、不安裝任何東西（`npx skills add`、plugin 都不碰）。
3. `*config methodology bmad7 --save project`；`*config methodology` 看得到解析結果是 `bmad7`。只想某一層用 v7：`*config methodology_execution bmad7`。單張工單：「這張用 bmad7 做」。
4. 一個塔台管好幾個 repo、有的 v6 有的 v7：v7 的那幾張用工單覆寫；保護規則依每張單自己的 repo 判斷。

已經派出去的工單不會因為你改了設定而重算；還沒派的單（`PENDING`）派工前照當下設定重算，所以專案遷到 v7、改了設定之後，排隊中的單會自動改用 `bmad7`。

## v7 工單長什麼樣

6.14.0 起（BMAD-METHOD 7.3.0）：

| 層 | v7 入口 | 備註 |
|---|---|---|
| 規劃 | Sofia `bmad-agent-po`（研究：`bmad-deep-recon`） | 規劃 agent 是對話式、會問很多：塔台先對齊再派，或這層不用 yolo |
| 執行 | Amelia `bmad-agent-dev`（無人值守：`bmad-agent-dev auto`） | 參數寫 `ticket <ref>`，加 `commit=none`；已棄用的 `bmad-build`／`bmad-build-auto` 只在工單明寫時照跑 |
| 審查 | `bmad-code-review` | 深度 `low`／`medium`／`high`（預設 `medium`）；只讀審查用 `no-code`（`workflow.fixes=handoff`） |
| 驗證 | TEA（或 Amelia 的 `TEST`） | TEA 是外部模組；`bmad-qa-generate-e2e-tests` 7.3.0 退役 |

6.7.0～6.13.0（BMAD-METHOD 7.2.1）的執行層是 `bmad-build`（無人值守 `bmad-build-auto`），驗證層的替代是 `bmad-qa-generate-e2e-tests`。

CT 規則優先的地方（寫在 `bmad7.yaml` 的 `ct_overrides`）：

- 會讓上游停下來問人的情況（Amelia：在 `main`／`master` 而沒有明確同意、要改的檔有預期外的未提交變更；舊 build：整個 tree 不乾淨、分支不符、plan 核准選單）：yolo 下改問塔台，不停下等使用者。
  派 v7 執行層工單前，塔台先確認分支；要在 `main`／`master` 上做就在工單明寫同意。
- commit：Worker 叫 Amelia 時帶 `workflow.commit=none`，由 CT 的 commit 規則只提交 `affects_files`；舊 build 會自己 commit，回報區記 `baseline_revision..HEAD`。
- 子代理：Amelia 直接建置不需要子代理。只有舊 `bmad-build-auto` 一定要能開同步子代理（工單要有〈方法論子代理授權〉，否則停在 `blocked`（`no subagents`））。
- 撞詞：BMAD 的 **ticket** 不是 CT 工單、**plan**／**result 檔**不是 CT 的 PLAN；回報區寫「BMAD story 2.3」這類前綴。

**ticket 參數寫 `ticket <ref>`**：派工時 skill 參數寫成 `bmad-agent-dev auto ticket 2.3`（6.13.0 以前是 `bmad-build-auto ticket 2.3`），不要只寫 `2.3`。
Amelia 認得單獨的 ref，但舊 `bmad-build-auto` 只把「寫明是 ticket」的 ref 當成票證樹裡的票；只寫 `2.3` 會被當成一般描述，plan 與狀態不會回到票證樹，塔台之後也就回寫不到。
6.7.0 驗收時 Worker 只拿到 `1` 也做對了，是因為它從工單其他段落猜出那是 ticket——這不該靠猜。`ticket <ref>` 三種都認得，所以範例一律這樣寫。

## 工單停在 `blocked` 之後重派

上游 build 遇到不能繼續的狀況（6.7.0 驗收時最常見：working tree 有本單以外的檔）會停下，把票證的 plan 標成 `blocked`，Worker 照 CT 規則回報 `BLOCKED`。
麻煩在下一步：**同一張票再跑一次，舊 `bmad-build-auto` 會以 `blocked plan supplied` 立刻停下，而且什麼都不寫**——它要求先有人把 blocked 清掉。
Amelia（7.3.0）在改檔前停下時，照同樣的步驟做已實測：重派後 Amelia 沿用 draft 的 result 檔、重新取 `baseline_revision`，審查範圍只含本單的 commit。改檔之後才 `blocked` 的情況還沒實測。

| 誰 | 做什麼 |
|---|---|
| 你（或另一張工單） | 排除停下的原因，例：把 repo 裡本單以外的檔移走或加進 ignore。塔台不代刪、不代提交本單以外的檔 |
| 塔台（重派前） | 在工單 repo 的根目錄 ① 跑唯讀的 `tickets.py … find <ref>`；② 是 `blocked` 才跑 `tickets.py … mark <ref> draft`（清掉 `blocked_at`／`blocked_reason`，從規劃重來）；③ 只提交那個 plan；④ 重派。不是 `blocked` 就直接重派 |
| 任何一步失敗 | **不重派**，告訴你原因（例：票證放在外部 tracker 時 `mark` 以 exit `2` 結束，要在 tracker 上改） |

為什麼是 `draft`：上游支援的重開方式就是 `tickets.py mark <ref> <要接續的狀態>`，`draft` 從規劃重來、最保守；`ready-for-dev`、`in-review` 這類接續點要看停在哪一步，
由你和塔台另外決定。為什麼要提交：`mark` 改了已提交的 plan，不提交的話新 Worker 開工又會因為 tree 不乾淨停一次。

這段規則寫成通用的選填欄位 `handoff.redispatch`（任何 adapter 都能宣告「重派同一個工作項前要做的事」），`bmad7` 是第一個用它的。

## `built` 與 `done`：誰寫 `done`

v7 的規則是「沒有任何 skill 會把票證推過 `built`」，`done` 由人或編排者寫。在 CT 裡，**塔台就是編排者**：

| 誰 | 做什麼 |
|---|---|
| Worker | build 跑到 `built`、工單驗證閘門過了 → 回報 `DONE`；**不寫 `done`**，回報區 `### 方法論狀態回寫` 只寫「由塔台收單回寫」與票證 ref |
| 塔台 | 收單判 `DONE` 後，在工單 repo 的根目錄：① 先跑唯讀的 `tickets.py … find <ref>`，plan 是 `built` 才往下；② 跑一次 `bmad7.yaml` 寫的回寫指令（`tickets.py … mark <ref> done`）；③ 成功後只提交那個 plan（`git commit --only`，不 push）。結果寫進收單確認與工單該段末 |

為什麼不讓 Worker 寫：`built` 的意思是「做完、還沒人說它完成」，驗收在塔台；Worker 自己寫 `done` 就等於自己驗收自己。

為什麼要先確認：上游的 `mark … done` 不看前一個狀態，`in-progress` 的 plan 也會直接變 `done`。塔台判 `DONE` 時通常 plan 就是 `built`，
但多一道唯讀檢查，萬一不是就不寫，收單確認寫「未回寫（狀態是 … 不是 built）」並告訴你。

為什麼要提交：回寫後 plan（7.3 起是 result 檔）是未提交的修改，下一張舊 build 開工要求乾淨的 tree、Amelia 遇到碰到目標檔的未提交變更也會停。塔台只提交那一個檔（路徑取自回寫指令輸出的 `plan`），
本單以外的未提交檔不動；提交失敗就寫「已回寫、未提交」並告訴你。

回寫失敗怎麼辦：不重試，收單確認寫「未回寫」與原因並告訴你，**收單結果不受影響**。最常見的是專案把票證放在外部 tracker（GitHub Issues、Jira…）：
那時回寫指令會以 exit `2` 結束（外部 store 不給改），要在 tracker 上改。`PARTIAL`／`BLOCKED`／`FAILED` 的單不回寫。

方法論說「完成」但工單閘門沒過，一樣不能 `DONE`——這是 CT 一向的規則（方法論 done ≠ 工單 DONE），`built` 也不例外。

## 已知限制

- **已實測的部分**（第一段驗收，不呼叫模型）：三種安裝方式（專案範圍、`-g`、plugin）與 v6→v7 遷移的標記命中、`bmad setup` 以腳本跑完寫了哪些檔、
  塔台回寫的每一步（`built` 通過並只提交那個 plan、`in-progress` 被擋下、外部 tracker exit `2`、提交失敗）。
- **已實測的部分**（第二段驗收，真 Worker，BMAD-METHOD 7.2.1；Amelia 在 7.3.0 的實測見 § BMAD v7.3（Amelia））：Claude Code Worker 跑 `bmad-build-auto`（oneshot）、`bmad-build`（oneshot、full）、`bmad-deep-recon` 都跑完；
  `bmad-build` 的 Checkpoint 1 在 yolo 下改問塔台、答覆後繼續；tree 有本單以外的檔時 `bmad-build-auto` 在改程式之前回 `blocked`；塔台在真正的收單流程裡確認 `built`、回寫、只提交那個 plan；
  Antigravity CLI 的 planning 層（`bmad-deep-recon`）。重派前清掉 blocked 的指令與判斷，以 `tickets.py` 在暫存的票證專案逐步跑過（`blocked` → `draft` 並只提交那個 plan、
  不是 `blocked` 不處理、外部 tracker exit `2`、ref 不存在）。
- **還沒實測**（與 CT `CHANGELOG.md` [6.7.0] 的 Known unverified 同義）：Codex Worker 跑 v7 的 skill；Antigravity CLI 的 execution 與 review 層；清掉 blocked 之後重派、build 從規劃重來的整段流程；以 `-g` 或 plugin 安裝的 v7 專案實際派工（標記只在暫存專案以腳本量過，見下方〈漏報〉）；v6 沒有 `tickets.py` 只對照過 6.12.4；在 coding tool 裡由 `bmad` 帶的 `bmad setup`。不是 git repo 時的收尾清單例外見 `preview-tower-wrapup-clear.md` § 已知未驗。
- **子代理被轉成背景**：Claude Code 有時會把沒有要求背景執行的子代理改成非同步執行（驗收中 4 次裡 2 次），結果都有正常交回。Worker 等結果回來再往下做，
  不算違反上游「同步子代理」的要求。
- **漏報**：以 `-g`（使用者層）或 plugin 安裝 v7 時，專案內沒有 `bmod-*` 資料夾；跑 `bmad setup` 之前 v7 標記不命中，保護不會觸發（setup 之後由 `_bmad/method/scripts/tickets.py` 補上）。CT 不拿 `_bmad/` 或 `_bmad/config.toml` 補判斷，因為 v6.12 也有。
- **Antigravity CLI**：Skills CLI 把 Antigravity 的 skill 裝到 `.agents/skills/`（上游文件寫 `.agent/skills/`）。planning 層已實測一次：agy 自動載入工作區 `.agents/skills/`，
  讀 `SKILL.md` 照做把 `bmad-deep-recon` 跑完，沒有降級。execution 與 review 層還沒實測，所以只有這兩層派給 agy Worker 時，派工摘要才寫「bmad7 的 execution／review 層在 Antigravity CLI 上未驗證」；
  Worker 叫不到 v7 skill 時該層退成自由文字。
- **Windows 安裝**：官方安裝器 `npx bmad-method` 在 Git Bash 會被當成 WSL 而拒絕，請在 PowerShell 或 cmd 跑，或改用 `npx skills add`（`bmad7-guide` 的安裝說明）。
- **上游改版快**：v7 從 7.0.0 起 8 天出了 5 版。6.7.0～6.13.0 的 `bmad7` 是 7.2.1 的快照，6.14.0 起是 7.3.0 的快照；落後時路由以 `bmad7-guide` 為準，派工摘要提示更新 adapter。
- `ct-status sync` 對 `bmad7` 不比對追蹤檔（`tracker: {}`）：v7 的狀態在各 plan（7.3 起是 result 檔）裡，用 `tickets.py status` 看。
- **`_bmad/` 的腳本也會寫檔**：`detect_env.py write` 改專案設定，和 `bmad setup` 一樣 Worker 不跑；`tickets.py` 的 `pull`、`add`、`move` 在外部 tracker 下仍會改 repo 內的票證樹，
  Worker 用到時工單的 `affects_files` 要列輸出資料夾；`list_templates.py --merge` 寫到指定路徑，目標要在 `affects_files` 內。

## BMAD v7.3（Amelia）（6.14.0）

> **6.14.0 正式版**（由 6.14.0-pre.1 預覽定稿）。`bmad7` adapter 0.2.1 對應 BMAD-METHOD 7.3.0，已在 7.3.0 的暫存專案以真 Claude Code Worker 驗收（見本節〈驗收時跑過的〉）。規則以 `bmad7.yaml` 為準；本節只講為什麼與怎麼用。
> **6.15.0**：adapter 0.2.2 只改兩處說法（bug 修正的路由說明、臨時請求的監看檔名，都照上游 7.3.0），路由與狀態對應不變。

**上游變了什麼**：BMAD-METHOD 7.3.0 把建置、除錯、重構、測試與審查統一交給開發 agent Amelia（`bmad-agent-dev`）；無人值守寫成 `bmad-agent-dev auto`，一次跑一個 story 或請求就停。
原本的 `bmad-build`、`bmad-build-auto` 改成**已棄用、仍可叫名稱執行**（上游說之後會改成轉呼叫 Amelia，再移除）；`bmad-qa-generate-e2e-tests`（→ Amelia 的 `TEST`）、`bmad-ingest`（→ `bmad-distill`）退役。

**CT 跟著改的地方**：

| 項目 | 6.13.0（BMAD 7.2.1） | 6.14.0（BMAD 7.3.0） |
|---|---|---|
| 執行層 | `bmad-build`／無人值守 `bmad-build-auto` | Amelia `bmad-agent-dev`／無人值守 `bmad-agent-dev auto`；舊名只在工單明寫時照跑，派工摘要提示已棄用 |
| 誰 commit | 上游 build 自己本機 commit，CT 記 `baseline_revision..HEAD` | Worker 帶 `workflow.commit=none`，Amelia 不 commit，由 Worker 照 CT 規則只提交 `affects_files` |
| 監看檔 | plan 檔 `<type>-<slug>-plan.md` | result 檔 `<type>-<slug>-result.md`（不屬於票證：輸入的 spec 在 initiative 資料夾內時是旁邊的 `spec-<slug>-result.md`，不在時才是 `<initiative 資料夾>/<slug>-result.md`；6.15.0 改正說法）；同時認舊 `*-plan.md`（從 v6 遷移的專案仍寫 `story-<slug>-plan.md`）；`auto` 結尾另有五鍵 JSON 摘要 |
| `blocked` 的原因 | 17 種固定字串，分到 `BLOCKED`／`FAILED` | 自由文字 → `BLOCKED`（認不出的原因也是）；修正後檢查仍紅、根因沒解 → `FAILED`；舊 build-auto 的 17 種照舊 |
| 會停下來的情況 | 整個 tree 不乾淨、分支不符 epic | 在 `main`／`master` 而沒有明確同意、要改的檔有預期外的未提交變更、票證已 `done`、`hitl` 票證；無關的未提交檔不影響 |
| 子代理 | `bmad-build-auto` 一定要同步子代理 | 直接建置不需要；`review=medium`／`high` 開審查子代理、`ORCHESTRATE` 開工作子代理；host 不能開巢狀子代理就帶 `review=low` 或 `none` |
| 審查深度 | `quick`／`thorough` | `low`／`medium`／`high`（預設 `medium`；舊名 `quick`＝`medium`、`thorough`＝`high`）；無人值守又沒說要修時帶 `workflow.fixes=handoff` |
| 回報區多記 | `route`、`risk`、`deferred` | result 檔路徑、實際跑的 `review` 等級與 `review_model`、`unverified_risks`、標 `NOT VERIFIED` 的項目、`commit=none` 時未提交的檔 |
| 專案設定 | — | 執行層工單的專案要設 `active_initiative`（`_bmad/custom/config.user.toml`）；塔台派工前確認 |

**為什麼帶 `commit=none`**：Amelia 預設驗證完就只 stage 任務檔、本機 commit。CT 的規則是 commit 只含工單的 `affects_files`、訊息要有工單號，Worker 自己 commit 比事後列出上游的 commit 範圍乾淨，
而且上游寫明 `auto` 模式嚴格遵守 `commit=none`。驗收時 Amelia 照做，沒有 commit。

**為什麼自由文字一律 `BLOCKED`**：Amelia 停下的原因（缺重現步驟、spec 與程式矛盾、沒有票證的請求不明確……）大多要人決定，CT 沒辦法逐字串分類；
只有「修正後檢查仍紅」是方法論自己修不好，對應 `FAILED`。回報區照抄原文，塔台看了再決定。
`FAILED` 這一列要 Amelia 先動手修、修完檢查還是紅才會走到；驗收時故意給了一個在 spec 的 Boundaries 內做不到的 bug，Amelia 在改檔前就停下回 `blocked`，所以落在 `BLOCKED`，`FAILED` 那一列還沒實際觸發過。

**為什麼要設 `active_initiative`**：沒設時，BMAD 給 Amelia 的環境說明是「no active ticket tree」，result 檔與 `deferred-work.md` 會落在輸出資料夾的根，
即使 `tickets.py` 自己找得到唯一的票證容器也一樣。這是 BMAD 的個人設定（`[core] active_initiative = "<相對輸出資料夾的容器路徑>"`，檔案不進版控），
由你或設定工單設；Worker 不改設定，和不跑 `bmad setup` 是同一個理由。

**有票證的 bug 走 `BUILD`**：bug 有票證與重現步驟時，Amelia 路由到 `BUILD`（照票證重現、修、補回歸測試），不是 `DEBUG`；工單寫的 workflow 照樣是 `bmad-agent-dev auto`。`DEBUG` 給沒有票證、原因不明的 bug（6.15.0 起 `bmad7.yaml` 的 `routing.bugfix.note` 也這樣寫）。
另外，`tickets.py mark` 建 result 檔時寫的 frontmatter `ticket` 是票證的 entry id（例 `1`），不是 `1.1`；`find 1.1` 照樣找得到，回報區寫 ref 時仍寫 `1.1`。

**審查 commit 或 range 時不寫 `## Code Review`**：`bmad-code-review` 審的是票證或 result 檔時，發現寫在那個檔的 `## Code Review` 區塊；
審的是一段 commit 或 range（沒有對應的票證）時，上游不寫任何 result 檔，發現只在 Worker 的輸出裡，回報區照抄；defer 的項目一律寫在 `{initiative_folder}/deferred-work.md`。
所以判斷「審查有沒有改東西」時，看程式與測試有沒有變，不要找 `## Code Review` 區塊。

**medium／high 審查不要先讀審查協定**：Amelia 的 `review=medium`／`high` 會開全新的審查子代理，並要求父 session 不要讀交給子代理的審查協定（`review-two-pass.md`、`review-high-protocol.md`），
讓審查者不受作者的想法影響。`bmad-code-review` 的 `medium` 也有同樣的要求。Worker 要知道審查怎麼做，讀該 skill 的 `SKILL.md` 與 `review-medium.md`／`review-high.md` 就夠了。

**`ORCHESTRATE` 不要在 CT 工單裡用**：它會自己開整合分支、平行 worktree 與合併子代理，和 CT 的分支規則與 BAT 的隔離派工（`--isolation worktree`）重疊；工單沒明寫就不用。

**7.0～7.2 的專案怎麼辦**：`bmad7` 的版本範圍改成 `>=7.3.0`，因為 Amelia 的 `auto` 7.3.0 才有。專案先升到 7.3（`bmad setup`），或留在 CT 6.13.0。
CT 讀的是 `bmad7-guide` 的版號，不是專案實際裝的 BMAD 版本，所以 guide 已經是 7.3.0 而專案還在 7.2 時，**CT 不會提醒**——升級前請自己確認專案版本，並把 `bmad7-guide` 也換成 7.3.0。

**驗收時跑過的**（與 CT `CHANGELOG.md` [6.14.0] 的〈實機驗證〉同義；BMAD-METHOD 7.3.0 暫存專案、塔台以 BAT 派真的 Claude Code Worker，adapter 經 `methodology_adapters_path` 載入、派工摘要來源欄是「專案本地」）：

- Amelia `auto` 實作一個 story 跑到 `built`、五鍵 JSON 齊全，Worker 判 `DONE`；`commit=none` 被遵守，`baseline_revision..HEAD` 只有 Worker 照 CT 規則做的 commit。
- 審查 `medium` 開 1 個全新的唯讀審查子代理（Claude Code 有時轉成背景，結果正常交回）；`review=low` 在同一個 session 做兩段式審查、不開子代理。
- 監看檔與 `tickets.py find` 給的 `plan` 相同（`*-result.md`）；塔台收單 `find` 是 `built` → `mark … done` → 只提交那個檔。
- 目標檔有預期外的未提交修改 → Amelia 改檔前停下、Worker 判 `BLOCKED`、照抄原文；塔台清除（`mark … draft`）後重派 → 沿用 draft 檔、做到 `built`。
- 無人值守審查帶 `fixes=handoff` → 程式與測試沒改；明寫舊 `bmad-build-auto` 的工單照跑到收尾，收尾摘要有棄用提示。

**還沒實測**（與 CT `CHANGELOG.md` [6.14.0] 的 Known unverified 同義）：`FAILED` 那一列（見上）；改檔之後才 `blocked` 的重派；7.0～7.2 專案；Antigravity CLI 的執行與審查層、Codex Worker；
`ORCHESTRATE` 與審查深度 `high`；票證放在外部 tracker 的專案；Amelia 在 v6 遷移專案的舊 plan 上續跑（`tickets.py` 認得舊檔名已以腳本實測）；舊的互動 `bmad-build` 在 7.3.0。

## v6 spec 流程：一張工單多個 story（6.14.0）

v6（`bmad`）的 spec 流程由 `bmad-spec` 產出 `<spec-folder>/SPEC.md`、`stories.yaml` 與各 story 的規格；執行時上游一次只處理 `stories.yaml` 的一個項目（folder+ID 叫法 `bmad-build <spec-folder> <story-id>`）。
6.13.0 以前的範例寫「每個 story 再派一張執行工單」，沒寫清楚一張工單能不能做好幾個 story。6.14.0 起（規則只寫在 `adapters/bmad.yaml` `workorder` 〈spec 流程的 story 對應〉）：

- 一張執行工單可以涵蓋 1 個以上 story；Worker 對**每個 story 各叫一次** `bmad-build <spec-folder> <story-id>`，每個 story 各留一份 `<spec-folder>/stories/<id>-*.md`。
- 涵蓋哪些 story 記在工單既有的 `methodology.layers.execution.detail`（例 `stories 1, 2（<spec-folder>）`），不加新的工單欄位；狀態回寫每個 story 各自做。
- 自由描述的叫法（產出 `spec-*.md`）只用在**不屬於** `stories.yaml` 的工作，例如順手修的小問題。
- **CT 不在方法論的產出檔加自己的欄位**（`SPEC.md`、`stories.yaml`、story spec、`spec-*.md`）：追蹤資訊只放在 CT 工單。既有專案裡已經多出來的這類鍵當舊資料，不再寫、也不刪。
- **結果不同時工單怎麼判**：每個 story 先照狀態對應各自判，再彙總——全部 `done` → `DONE`；任一落在 `FAILED` → `FAILED`；其他（有 story 沒做完，包括卡住等外部條件或要人決定）→ `PARTIAL`，回報區逐 story 列狀態與阻擋原因。
- **先 commit 工單再叫 `bmad-build`**：涵蓋多個 story 時，Worker 把工單改成 `IN_PROGRESS` 後、第一次叫 `bmad-build` 之前先 commit 工單檔。`bmad-build` 開工要乾淨的 working tree、完成時自己 commit，
  不先 commit 的話第一個 story 就會停下，或把工單檔夾進上游的 commit。

為什麼這樣定：幾個相關的小 story 分成好幾張工單，塔台要多派幾次、Worker 要多讀幾次同樣的背景；放在一張工單裡、每個 story 仍照上游一次一個地做，產物與狀態都和上游一致。
不在 BMAD 的檔裡加欄位，是因為那些檔屬於方法論，下一次上游的 skill 讀它時不認得 CT 的鍵，也不該替 CT 保存它們。
為什麼彙總是「有一個沒做完就 `PARTIAL`」：這正是 CT 對 `PARTIAL` 的定義（部分閘門過、至少一個沒完成）；只有方法論自己修不好的 `FAILED` 會讓整張單 `FAILED`，因為那代表做法本身要重想。

**驗收時跑過的**（BMAD-METHOD 6.12.4 暫存專案、真的 Claude Code Worker）：一張工單涵蓋兩個 story，Worker 先 commit 工單，再依序叫 `bmad-build <spec-folder> 1`、`… 2`，
產生兩份 `stories/<id>-*.md`、各自 `done`、上游各自 commit，回報區逐 story 列項目，照彙總判 `DONE`；不屬於 `stories.yaml` 的小修正用自由描述叫法、產出 `spec-*.md`；
`SPEC.md`、`stories.yaml` 與 story spec 收單時和派工前相同（沒有 CT 的鍵）。結果不同（一個 `done`、一個沒做完）的彙總只照規則推論，沒有實際造出來。

## 6.7.0 另外的改動（與 `bmad7` 無關）

**收尾清單在不是 git repo 的專案、專案收工流程是外層。** 專案資料夾不是 git repo 時，`*clear`／收工清單的 C6 改成列出寫過的塔台檔與驗證證據（仍是擋住項）；本地規則寫的「收工」流程是外層，CT 清單放在它的最後一步。為什麼這樣設計見 `preview-tower-wrapup-clear.md` § 不是 git repo 的專案、§ 專案自己的檢查。

**決策編號超過三位數。** 決策日誌的編號是 `D` 加三位以上數字：從 001 起，超過 999 照常往上，不補到固定位數；`*insights sessions` 讀決策日誌時三位以上都認得。

**Antigravity CLI Worker 的 `agentSessionId`。** 支援判斷仍看 BAT 回傳有沒有這個鍵；鍵在不在要看原始 JSON（Worker 轉述的欄位清單常省略值為 `null` 的鍵），agy Worker 剛開工時值是 `null` 屬正常（BAT 還沒收到 agy plugin 的開工回報）。

**派工確認逾時（`--wait-started` exit `8`）的常見原因：信任詢問。** Claude Code 第一次在某個資料夾啟動時，會先問「是否信任此資料夾」，預設選項是離開。
Worker 停在這個畫面，還沒開始執行，所以 30 秒內確認不到啟動。塔台的處理不變：**不重派、不代按**，用 `bat_read_output` 看得到這個畫面，請你到那個 Worker 分頁選信任；
同一個資料夾信任一次之後就不再問。Antigravity CLI Worker 不會遇到（BAT 派工時帶信任參數）；codex Worker 的信任見 BAT 的說明（新版 BAT 也會帶）。
為什麼不代按：信任一個資料夾是你的決定，塔台替你按等於替你放行那個資料夾裡的設定與 hook。

**設定檔有兩種寫法。** `_ct-workorders/_tower-config.yaml` 與 global 設定檔可以把鍵包在 `control-tower:` 底下，也可以直接寫成頂層扁平鍵（例：第一行就是 `methodology: bmad7`），讀法相同。
**同一個檔不要混用**：同一個鍵同時出現在頂層與 `control-tower:` 底下時，讀法沒有定義。`*config --save` 寫回時保留檔案原本的寫法，新建的檔寫 `control-tower:` 格式；
其他工具直接改這些檔時也照這個規則。

## 常見誤解

| 誤解 | 實際 |
|---|---|
| 裝了 `bmad7-guide`，`auto` 就會用 v7 | 不會。`auto` 只看 v6 的 `bmad-guide`，要用 v7 一定要明寫 `methodology: bmad7` |
| v7 專案用 `auto` 會照 v6 路由硬跑 | 不會。有 v7 標記時（含遷移中）這張單不帶方法論、派工摘要警告 |
| Worker 跑完 v7 build 會把票證標成 `done` | 不會。Worker 停在 `built`，`done` 由塔台收單後回寫 |
| 回寫失敗收單會變 `PARTIAL` | 不會。收單照判，只在確認裡寫「未回寫」並告訴你 |
| 塔台回寫後會把整個 tree 提交 | 不會。只提交回寫改的那個 plan，本單以外的未提交檔不動，也不 push |
| 升級到 CT 6.7.0 之後 v6 專案要改設定 | 不用。v6 專案的解析與 6.6.0 相同 |
| 工單 `BLOCKED` 之後直接重派就好 | 不行。plan 已標成 `blocked`，上游會立刻停下；塔台重派前先清掉 blocked（原因要你先排除），做不到就不重派 |
| 派工參數寫 `2.3` 就夠了 | 範例一律寫 `ticket 2.3`：Amelia 認得單獨的 ref，但舊 `bmad-build-auto` 只寫 `2.3` 會被當成一般描述，plan 不會回到票證樹 |
| 6.14.0 起 `bmad-build-auto` 叫不到了 | 叫得到。7.3.0 只是棄用；工單明寫時照跑，派工摘要提示改用 `bmad-agent-dev auto` |
| Amelia 會自己 commit，CT 不用管 | CT 叫 Amelia 時帶 `commit=none`，commit 仍由 Worker 照 CT 規則做（驗收時 Amelia 照做、沒有 commit） |
| 7.2 的專案升級 CT 6.14.0 就能用 Amelia | 不行。Amelia 的 `auto` 7.3.0 才有；先把專案升到 7.3，或留在 CT 6.13.0（CT 不會替你檢查專案版本） |
| v6 的一張執行工單只能做一個 story | 6.14.0 起可以涵蓋多個，每個 story 仍各叫一次 folder+ID |
| 多個 story 裡有一個卡住，整張工單就是 `BLOCKED` | 是 `PARTIAL`：有 story 沒做完就 `PARTIAL`，回報區逐 story 列；只有任一落在 `FAILED` 才整張 `FAILED` |
| `methodology_adapters_path` 指錯目錄會報錯 | 不會。找不到 `<id>/adapter.yaml` 就照搜尋順序往下，最後用內建的 adapter；驗收改過的 adapter 時看派工摘要的來源欄，是「內建」就是沒讀到 |
| 審查跑完一定有 `## Code Review` 區塊 | 審票證或 result 檔時才有；審一段 commit 或 range 時上游不寫，發現只在 Worker 的輸出 |
| 派工確認逾時（exit `8`）就該重派 | 不重派。常見是 Worker 停在「是否信任此資料夾」，請你在那個分頁選信任；塔台不代按 |
