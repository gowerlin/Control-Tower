# BMAD v7（`bmad7`）（v6.7.0）

> **v6.7.0 正式版**（取代 6.6.0 成為穩定版；檔名保留預覽時的 `preview-` 字首）。本章寫 CT 內建的第二份 BMAD 方法論轉接 `bmad7`：
> BMAD-METHOD v7 用它，v6 照舊用 `bmad`，**預設仍是 v6**。`bmad7` 在 6.7.0-pre.1 預覽時加入，經兩段實機驗收修正後併入正式版：
> 第一段（在暫存專案安裝 v7、量安裝標記、以腳本跑 `bmad setup`、實跑塔台回寫指令，全程不呼叫模型）讓遷移中的 repo 也不帶方法論、回寫前確認 `built`、回寫後只提交那個 plan；
> 第二段（Claude Code Worker 跑 `bmad-build-auto`、`bmad-build`、`bmad-deep-recon`，Antigravity CLI Worker 跑 `bmad-deep-recon`，塔台照常收單與回寫）讓
> `blocked` 之後重派前塔台先清掉 blocked、派工參數寫 `ticket <ref>`、Antigravity CLI 的 planning 層改成已實測（§ 已知限制）。與 `bmad7` 無關的改動見 § 6.7.0 另外的改動。
> 本章只講「為什麼這樣設計、怎麼用」；規則本身以 CT 的權威檔為準（下表），本章不複述細節。

| 主題 | CT 權威定義（`BMad-Control-Tower-v6.7.0`） |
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
| 版本變更與已知未驗 | CT `docs/CHANGELOG.md` [6.7.0]（預覽期間的逐項改動在 [6.7.0-pre.1]～[6.7.0-pre.4]）；安裝指南 § 2.78 |
| v7 本身怎麼用（Sofia、票證樹、`tickets.py`、`built` 與 `done`） | 另一個 skill `bmad7-guide`（`references/ct-routing.md`、`ticket-tree.md`、`v6-to-v7-migration.md`） |

## 為什麼 v6 與 v7 不能共用一份 adapter

BMAD-METHOD v7 是全面重建，不是 v6 的小改版：

- **同名不同義的 skill 很多**：`bmad-build`、`bmad-build-auto`、`bmad-code-review`、`bmad-agent-dev`、`bmad-project-context`、`bmad-deep-recon` 在 v7 都還在，
  但產物、狀態、流程都變了（例：build 的產物改成 plan 檔 `<type>-<slug>-plan.md`，不是 v6 的 `spec-*.md`）。
- **v6 的規劃 skill 不在了**：`bmad-spec`、`bmad-prd`、`bmad-ux`、`bmad-architecture` 等併進 Sofia（`bmad-agent-po`）與 `bmad-facilitate` 的範本；v7 沒有 shim，舊名直接叫不到。
- **狀態多了 `built`**：v7 的 build 最遠寫到 `built`（做完、等人驗收），`done` 只能由人或編排者寫；v6 的 spec 是 build 自己寫 `done`。
- **沒有單一追蹤檔**：v6 的 `sprint-status.yaml` 改成票證樹，狀態在每個 plan 裡。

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

| 層 | v7 入口 | 備註 |
|---|---|---|
| 規劃 | Sofia `bmad-agent-po`（研究：`bmad-deep-recon`） | 規劃 agent 是對話式、會問很多：塔台先對齊再派，或這層不用 yolo |
| 執行 | `bmad-build`（無人值守：`bmad-build-auto`） | 開工前 tree 要乾淨、分支要符合 epic；build 會自己做本機 commit；參數寫 `ticket <ref>` |
| 審查 | `bmad-code-review` | 只讀審查用 `no-code` 模式 |
| 驗證 | TEA（或 `bmad-qa-generate-e2e-tests`） | TEA 是外部模組 |

CT 規則優先的地方（寫在 `bmad7.yaml` 的 `ct_overrides`）：

- tree 不乾淨、分支不符、plan 核准選單：yolo 下改問塔台，不停下等使用者。派 v7 執行層工單前，塔台要先確認 tree 乾淨。
- 上游 build 自己的 commit：照 CT 的 commit 規則（只含 `affects_files`），回報區記 `baseline_revision..HEAD`。
- `bmad-build-auto` 一定要能開同步子代理：工單要有〈方法論子代理授權〉（設定 `methodology_subagent_writes: per-workorder`），否則它會停在 `blocked`（`no subagents`）。
- 撞詞：BMAD 的 **ticket** 不是 CT 工單、**plan** 不是 CT 的 PLAN；回報區寫「BMAD story 2.3」這類前綴。

**ticket 參數寫 `ticket <ref>`**：派工時 skill 參數寫成 `bmad-build-auto ticket 2.3`，不要只寫 `2.3`。上游 `bmad-build-auto` 只把「寫明是 ticket」的 ref 當成票證樹裡的票；
只寫 `2.3` 會被當成一般描述，plan 與狀態不會回到票證樹，塔台之後也就回寫不到。驗收時 Worker 只拿到 `1` 也做對了，是因為它從工單其他段落猜出那是 ticket——
這不該靠猜。`bmad-build` 接受單獨的 ref，寫 `ticket <ref>` 也認得，所以範例一律這樣寫。

## 工單停在 `blocked` 之後重派

上游 build 遇到不能繼續的狀況（最常見：working tree 有本單以外的檔）會停下，把票證的 plan 標成 `blocked`，Worker 照 CT 規則回報 `BLOCKED`。
麻煩在下一步：**同一張票再跑一次，上游會以 `blocked plan supplied` 立刻停下，而且什麼都不寫**——它要求先有人把 blocked 清掉。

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

為什麼要提交：回寫後 plan 是未提交的修改，下一張 v7 build 開工要求乾淨的 tree，會停在這裡。塔台只提交那一個檔（路徑取自回寫指令輸出的 `plan`），
本單以外的未提交檔不動；提交失敗就寫「已回寫、未提交」並告訴你。

回寫失敗怎麼辦：不重試，收單確認寫「未回寫」與原因並告訴你，**收單結果不受影響**。最常見的是專案把票證放在外部 tracker（GitHub Issues、Jira…）：
那時回寫指令會以 exit `2` 結束（外部 store 不給改），要在 tracker 上改。`PARTIAL`／`BLOCKED`／`FAILED` 的單不回寫。

方法論說「完成」但工單閘門沒過，一樣不能 `DONE`——這是 CT 一向的規則（方法論 done ≠ 工單 DONE），`built` 也不例外。

## 已知限制

- **已實測的部分**（第一段驗收，不呼叫模型）：三種安裝方式（專案範圍、`-g`、plugin）與 v6→v7 遷移的標記命中、`bmad setup` 以腳本跑完寫了哪些檔、
  塔台回寫的每一步（`built` 通過並只提交那個 plan、`in-progress` 被擋下、外部 tracker exit `2`、提交失敗）。
- **已實測的部分**（第二段驗收，真 Worker）：Claude Code Worker 跑 `bmad-build-auto`（oneshot）、`bmad-build`（oneshot、full）、`bmad-deep-recon` 都跑完；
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
- **上游改版快**：v7 從 7.0.0 起 8 天出了 5 版。`bmad7` 是 7.2.1 的快照，落後時路由以 `bmad7-guide` 為準，派工摘要提示更新 adapter。
- `ct-status sync` 對 `bmad7` 不比對追蹤檔（`tracker: {}`）：v7 的狀態在各 plan 裡，用 `tickets.py status` 看。
- **`_bmad/` 的腳本也會寫檔**：`detect_env.py write` 改專案設定，和 `bmad setup` 一樣 Worker 不跑；`tickets.py` 的 `pull`、`add`、`move` 在外部 tracker 下仍會改 repo 內的票證樹，
  Worker 用到時工單的 `affects_files` 要列輸出資料夾；`list_templates.py --merge` 寫到指定路徑，目標要在 `affects_files` 內。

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
| 派工參數寫 `2.3` 就夠了 | `bmad-build-auto` 要寫 `ticket 2.3`；只寫 `2.3` 會被當成一般描述，plan 不會回到票證樹 |
| 派工確認逾時（exit `8`）就該重派 | 不重派。常見是 Worker 停在「是否信任此資料夾」，請你在那個分頁選信任；塔台不代按 |
