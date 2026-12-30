---
title: 演進史
description: CT 從一個斜線指令長成 8 個 skill：九個世代、CHANGELOG 記錄的 96 個正式版本，每一代改了哪個機制、是哪件事逼它改的。
---

# 演進史

<p class="ct-lead">CT 一開始是一個斜線指令，塔台寫出來的工作指引要靠人手複製到別的 session。八個月後，它是 8 個 skill：能在 BAT 裡自己開 Worker 分頁、收回報、關分頁，讓 Worker 在隔離的 worktree 裡改檔，看得出 Worker 是否已啟動、是否在等人，也能回答 Worker 的提問；6.0.0 起，BMad 等開發方法論也成了可以抽換、分層疊加的 adapter；6.1.0 起，塔台要你決定或執行的事寫進檔案，BAT 的待辦分頁讀得到；6.2.0 起，清單看得出塔台推薦哪個選項，也可以放棄；6.3.0 起，可以一次選好幾個選項，放棄附的文字只當原因；6.4.0 起，塔台開著選單時也能在待辦分頁作答；6.5.0 起，Antigravity CLI（agy）也能當 Worker 與塔台；6.6.0 起，塔台換新對話或收工前照一份固定清單逐項收尾；6.7.0 起，BMAD v7 也有自己的 adapter，與 v6 並列；6.8.0 起，同時開好幾個專案時，題號帶上專案前綴；6.9.0 起，`auto_commit: on` 時塔台自己寫的檔也在每次回覆結束前 commit；6.10.0 起，工單可以列出給人看的產出文件，BAT 集中列出；6.10.1 起，開原生選單時待決與 `menu_open` 改回同一筆寫入，讓 BAT 從題目出現那一刻就能保留回答；6.11.0 起，熱檔大小預算依 BAT 回報的讀檔上限分兩級；6.12.0 起，塔台可以把小工單交給 BAT 用 API 附送額度執行；6.12.1 起，`*insights sessions` 的價目表含 Claude Opus 5.6、Sonnet 5.6 等新模型；6.13.0 起，`*insights sessions` 列出未計價的模型、Haiku 5.5 依 prompt 長度分段計價，API 額度 Worker 的模型係數補上 Fable 與 Haiku；6.14.0 起，BMAD v7 的執行層改派 Amelia（對應 BMAD-METHOD 7.3.0），v6 的一張執行工單可以涵蓋多個 story；6.15.0 起，熱區工單太多時，塔台開工與收尾會提醒你執行 `*archive`；6.16.0 起，塔台的狀態檔與決策日誌另有塔台讀取預算，〈立即待辦〉的逐筆紀錄收工時封存。</p>

| 數字 | 意思 |
|---|---|
| **96** | CHANGELOG 記錄的正式版本（v2.1.1 到 v6.16.0；v1 沒有編號，v6 的 37 個預發行版也不計入） |
| **278 天** | 從 2026-03-27 第一次啟動，到 2026-12-30 發布 v6.16.0 |
| **8** | 目前的 skill 數；v1 時只有 1 個斜線指令 |
| **4,938 → 865** | v5.0.3 把 8 個 `SKILL.md` 改成路由器時，總行數的變化 |

這一頁照九個世代整理。每一版的完整紀錄見[更版紀錄](./releases)（近 10 版）與頁尾的[96 個版本一覽](#all-versions)。

## 九個世代 {#eras}

每一列是一個世代，排版仿航管的飛行進程條：左邊是呼號（世代與版號範圍），右邊是這一代的動作。

<EraTimeline />

九個世代裡有編號的八代，版數合計 1 + 8 + 11 + 10 + 5 + 17 + 19 + 25 = **96**，等於 CHANGELOG 的正式版條目數；v1 沒有編號，v6 的 37 個預發行版（6.0.0-pre.1～6.0.0-rc.1、6.1.0-pre.1、6.2.0-pre.1、6.2.0-pre.2、6.3.0-pre.1～6.3.0-pre.3 、6.4.0-pre.1、6.4.0-pre.2、6.5.0-pre.1、6.5.0-pre.2、6.6.0-pre.1、6.6.0-pre.2、6.7.0-pre.1～6.7.0-pre.4、6.8.0-pre.1、6.9.0-pre.1、6.10.0-pre.1、6.11.0-pre.1、6.12.0-pre.1、6.12.0-pre.2 與 6.14.0-pre.1）也不在其中。

## v1 → v2：把人從傳輸線上拿掉

v1 的塔台只會說話。它把「工作指引包」印在對話裡，列出任務、BMad 工作流程、要開新 session 還是沿用原 session、需要載入哪些文件；使用者自己複製到另一個 session 執行，做完再整理摘要貼回塔台。

試用一天後，使用者提出的第一批改良就是：工作指引改寫進 `.md` 檔，子 session 只需要拿到工單號碼。實測時又發現子 session 不會自己填開始和完成時間，當天就把執行工單做成專用指令 `/ct-exec`，再補上 `/ct-done` 和 `/ct-status`。

v1 的四條資訊流（顯示指引、複製貼上、整理摘要、貼回摘要）都經過使用者的手；v2 改成都經過工單檔案。使用者只剩兩個動作：在新 session 打 `/ct-exec T0001`，回塔台說「T0001 完成」。交接漏段、排版跑掉、忘了把摘要帶回來，這幾種錯誤從此沒有地方發生。

## 塔台和 Worker 分開跑

v3.0 把所有指令包進同一個 skill，靠觸發詞切換五種模式（塔台、工單執行、補救收尾、狀態查詢、學習萃取）。問題出在子 session：Worker 打 `/ct-exec` 時載入的是整個 `control-tower` skill，連「塔台不得讀寫程式碼」的禁令也一起載入，結果 Worker 改不了程式碼。

同一天發布的 v3.1 把 `ct-exec`、`ct-done`、`ct-status`、`ct-evolve` 拆成獨立 skill，再加上 `ct-help`。從此塔台與 Worker 沒有共用的 context，只靠工單檔案交換。後面的派工、回報、Renew 機制都建立在這條邊界上。

## 派工迴路：一個旗標一個旗標長出來

v3.2 的 auto-session 只能在 Windows Terminal 或 VS Code 開新分頁，開不了就把指令放進剪貼簿。v4.1 接上 BAT 之後，派工和回報變成一個閉合的迴路：塔台用 `bat-terminal.mjs` 開 Worker 分頁，Worker 做完用 `bat-notify.mjs` 把「T#### 完成」送回塔台的輸入列。此後每一版都是替這個迴路補一個參數，而且幾乎每個參數背後都有一次派錯。

| 版本 | 補上的東西 | 逼它補的事 |
|---|---|---|
| 4.2.2 | `--workspace` | 沒指定工作區時，新分頁會落在使用者當下正在看的那個工作區 |
| 4.3.0 | `--mode`、`--interactive`；Worker 改讀 `CT_MODE` | Worker 自己讀設定檔判斷模式，可能和塔台的判斷不一致 |
| 5.0.1 | 派工成功只看 exit code 與 helper 日誌 | 有人把 stdout 的 `Terminal created: null` 當成失敗，也有人對 TLS 埠打明文的健康檢查 |
| 5.0.4 | `--cwd`、Worker 端落點檢查、「`SKILL.md` 的指令範例不得當成唯一來源」 | 另一個專案的塔台照 `SKILL.md` 的摘要派工，漏了 `--workspace` 與 `--notify-id` |
| 5.0.5 | 落點檢查改以 repo 身分（C-0）為主 | 原本靠路徑推斷的 C-3，模擬量測的偵測率從 100% 掉到 41%（見[實戰案例](/cases#measure-landing)） |
| 5.2.4 | 每分頁範圍權杖：塔台必須在非 Worker 分頁啟動 | BAT 0.7.0-pre.1 起把本機分頁的權杖改成分頁專屬，Worker 分頁只能通知綁定的塔台 |
| 5.3.0 | `--isolation worktree`、`--worktree keep｜remove`、`--worktree-status`、合併工單 | 並行、會動產品檔的工單改在各自的 worktree 分支上做，合併另開工單 |
| 5.4.0 | Worker 分頁回收後也能查 `--worktree-status` | 舊 BAT 必須在回收分頁之前就查好合併判準 |
| 5.5.0 | 「T#### 提問」：yolo Worker 改問塔台；斷點 D | BAT 開始回報分頁在等人回答 |
| 5.6.0 | `--wait-started 30000`；exit `8` 不重派 | helper exit `0` 只代表分頁建好了，不代表 Worker 起來了 |
| 5.7.0 | `bat-notify.mjs --ask`、`bat-terminal.mjs --answer`、`bat_wait_question` | 5.5.0 的提問只能靠 Worker 輪詢工單檔等答覆 |
| 5.8.0 | codex 分頁的 OSC 7501 | 之前 codex Worker 的狀態一律無法判斷，斷點 D 與啟動確認只對 Claude 有用 |
| 5.9.0 | 跨 session 選收件人 | 通知另一個專案的塔台時，不能只靠目錄名或忙碌狀態推定誰是塔台 |
| 5.12.0 | 重派前先用 `--close-worker … --delay-ms 0` 回收舊分頁 | 同一張工單派了第二個 Worker，收單回收時回 exit `5`（`AMBIGUOUS`），兩個分頁都得手動關 |
| 5.12.1–5.12.2 | 回收時機的說明改照 BAT 的實際行為 | 舊說明寫「有新輸出就取消」「N 秒後回收」，實際上分頁仍在輸出時 BAT 會等安靜、最多再等 60 秒，仍在輸出就放棄 |
| 5.12.3 | `--close-worker` 的最低 BAT 版本更正為 `>= 0.6.1-pre.4` | 原本寫 `0.6.1-pre.3`；pre.3 已有這個指令，但分頁剛有輸出就回 `BUSY`，等輸出安靜再關是 pre.4 起才有 |

v5.2.4 之後換了一種長法：BAT 先寫好介面契約（參數、exit code、JSON 欄位），以委派單交給 CT；CT 照契約寫規則，每一條都註明需要的最低 BAT 版本，也寫明 BAT 太舊時怎麼降級（見[相容版本對照](./compatibility)）。補上的東西從「派到哪裡」轉到「派出去之後看得見什麼」：Worker 在哪個 worktree、是否已啟動、是否在等人回答、有沒有問題要問塔台。

v5.10、v5.11 沒有碰這個迴路：Workflow 規則只管 Worker 在單張工單內怎麼做事，派工指令一個參數也沒變。

## 三層資料：誰可以寫哪裡

v3.0 的自我學習會把萃取出來的規則寫回 skill 原始檔，下次升級 skill 就被覆蓋掉。v3.3 把資料拆成三層：skill 本體（Layer 1）唯讀，跨專案的學習放 Global 層（Layer 2），本專案的放 Project 層（Layer 3）；啟動時依序載入，設定值後者覆蓋前者。

這條規則後來又收緊兩次。v5.0.7 規定寫入 Layer 1 的唯一例外是「工單明文授權的安裝或升級」，起因是安裝前的備份放在 `~/.claude/skills/` 底下，被 skill 掃描器當成現役 skill 註冊；備份從此改放在 `skills/` 之外。v5.0.9 再把同一套規則套用到 `~/.codex/skills/`。v5.14.0 新增 plugin marketplace 安裝，plugin 的安裝目錄（`~/.claude/plugins/`、`~/.codex/plugins/` 等）也收進同一份規則，而且更嚴：只能用 plugin 指令寫入。學習萃取只能寫進 Layer 2 或 Layer 3。

## 5.0.0：metadata 改用 frontmatter

v4 的工單狀態寫在內文的表格裡，`*sync`、`ct-status`、歸檔各自去解析那張表。5.0.0 改成在檔頭放 YAML frontmatter（`schema_version: 1`、`status`、`affects_files`、`completed_at` 等），所有讀取端都先讀 frontmatter，內文表格降為給人看的鏡像。舊工單沒有 frontmatter 時退回舊的解析方式，並輸出 `missing_frontmatter` 警告。

這是 v6 之前唯一一次主版號升級，因為事實來源換了位置。這個改動先在 BAT 專案試跑了 5 個 sprint，才回寫到 CT。

## 5.0.3：SKILL.md 改成路由器

到 v5.0.2，8 個 `SKILL.md` 合計 4,938 行，每次啟動都要整份讀進 context。5.0.3 把它們改成「角色、Hard Boundaries、路由表」三段，細節全部移到 references、按需載入，總行數降到 865 行。

同一版也拿掉 frontmatter 的 `version:` 欄位（Codex 的 skill 驗證會擋不認得的欄位），改用內文註解記版號（見[版本總覽](./#版號寫在哪裡)），並把 bmad-guide 改成外部依賴，不再內嵌 BMad 的內容。精簡時有 7 項機制被刪除、沒有搬進 reference，例如 `*help roles`、粒度分析卡、JetBrains Gateway Dev Container 偵測；之後的 v5.0.8 確認這些不恢復。

## 5.0.4 之後：一條規則只寫一處

5.0.4 到 5.2.3 的修正大多不是新功能，而是同一個病：一條規則在好幾個檔案各寫一份，改了一處、漏了另一處，Worker 讀到舊的那份就做錯。修法也一樣：選一處當權威定義，其他地方只放一句摘要加連結，並在權威小節開頭寫明「其他文件只引用這裡」。

| 版本 | 收斂成單一權威定義的規則 | 權威所在 |
|---|---|---|
| 5.0.6 | 工單 ID 格式（可選 2–4 位大寫前綴 + `T` + 數字） | `work-order-system.md` |
| 5.0.7 | Layer 1 寫入範圍與唯一例外 | `data-layer-architecture.md` |
| 5.0.8 | 15 項 drift：決策日誌檔名、status 列舉、環境快照區段等 | 各自一處 |
| 5.2.0 | `--set-role` 的呼叫條件、指令與 exit code 意義 | `auto-session.md` |
| 5.2.1 | Node 解析（`BAT_HELPER_NODE`）、塔台狀態面板欄位 | `auto-session.md`、`memory-protocol.md` |
| 5.2.2–5.2.3 | 各 reference 複述的設定預設值改為引用 | `tower-config.md` |

5.2.4 之後的新機制則是一出生就先指定權威小節，其他檔案只放摘要：範圍權杖、worktree 隔離派工、Worker 啟動確認在 `auto-session.md`，合併流程在 `merge-workorder.md`，Worker 向塔台提問、斷點 D、BAT 提問通道在 `yolo-mode.md`，Worker 在 worktree 裡的行為在 `ct-exec/SKILL.md`，跨 session 選收件人在 `cross-project-coordination.md`。v5.10 之後照舊：Workflow 的定位與設計規則在 `workflow-engine.md`，重派前回收舊分頁在 `work-order-system.md`。這套做法的理由見[治理：單一權威與「摘要不具權威」](/deep/principles/governance)。

## 6.0.0：方法論轉接，6.1.0～6.4.0：待辦分頁，6.5.0：Antigravity CLI，6.5.1：選單交接的空窗，6.5.2：聯合驗收後的修正，6.6.0：塔台收尾清單，6.7.0：BMAD v7 方法論轉接，6.8.0：待決編號的專案前綴，6.8.1：前綴的實測與提醒，6.9.0：塔台檔的 commit，6.10.0：工單的產出文件，6.10.1：選單寫入改回一步，6.11.0：熱檔預算依 BAT 回報的上限分級，6.12.0：API 額度 Worker，6.12.1：價目表補新模型，6.13.0：計價報告與模型係數，6.14.0：BMAD v7.3 的 Amelia 與 v6 多 story，6.15.0：熱區數量提醒，6.16.0：塔台讀取預算與收工封存

5.x 的塔台只認得 BMad-Method：偵測到另外安裝的 bmad-guide，就依專案階段查出該走哪一套 BMad 流程。6.0.0 把這一層換成方法論中立的「方法論轉接」：CT 管編排，方法論管一張工單裡怎麼做，兩者用 adapter 描述檔接起來；BMad 成為內建、預設的 adapter，工單的規劃、執行、審查、驗證、交付各層可以交給不同的方法論。什麼都不設時行為與 5.x 相同，但 BUG／PLAN／EXP 預設改開啟、工單模板的方法論段落改名，所以升主版號。

這一版不是一次寫成的。10-25 先出一個不發布的預覽版，10-27 到 11-05 出了 12 個 Beta 與 1 個 RC，和穩定版並行；期間逐版加進 token 用量統計、執行中補充工單、工具清單建議，也把穩定版 5.13～5.15 的規則一一移植過來。RC 期間沒有回報要修的問題，11-07 發正式版。各預發行版的改動保留在「實驗功能」的[方法論轉接](/preview/methodology-adapters)專章。

正式版之後的第一個修正是 11-25 的 6.0.1：某個工作區的塔台把 Windows 路徑寫進摘要的雙引號字串，整份 frontmatter 解析失敗，BAT 塔台面板讀不到那個工作區的待辦。6.0.1 補上字串寫法與寫入後自檢（附一支只用 Python 標準函式庫的檢查腳本），面板讀取契約本身不動（見[字串寫法與寫入後自檢](/deep/principles/files-as-truth#yaml-strings)）。

同一天的 6.0.2 處理另一種寫壞：回顧本機約 2,300 個 session 的紀錄，塔台與 Worker 把回報、腳本或 JSON 用 heredoc 塞進一個 Bash 指令時，跳脫後約 7,500 字元以上就被截斷、幾乎每次都失敗；heredoc 還可能把兩個反斜線收成一個。規則寫成「注意 X」時這些錯誤沒有減少，6.0.2 改寫成「改做 Y」：長內容先用 Write 寫檔再執行或送入，Python 一律加 `-X utf8`，`*sync` 另加只回報的 frontmatter 自檢（見[長內容先寫檔](/lifecycle#long-content)）。

同一天稍晚的 6.1.0 是 v6 的第一個 MINOR，處理的是 yolo 下「塔台問你的事被後面的回合捲走」：好幾個 Worker 同時回報時，塔台停下來問你的那一題很快被捲到好幾個畫面之外，以前只能把話說得更醒目。6.1.0 改成把要你決定（`U-n`）與要你執行（`A-n`）的事寫進 `_tower-state.md` 的 frontmatter，BAT 0.8.0-pre.3 起的「待辦」分頁唯讀顯示；塔台開工時以 `--bat-contract 2` 向 BAT 宣告契約版本，兩邊都是 v2 才啟用，舊 BAT 自動降級；不靠 BAT 的那一半也一起做了，有東西在等你時，塔台每次回覆的最後一行都重列一次。這一版先出一個不發布的預覽版 6.1.0-pre.1，和 BAT 的測試版一起實機驗收後才發正式版（見[待辦分頁（BAT ↔ CT 契約 v2）](/deep/features/bat-todo)）。

同一天的 6.1.1 是 6.1.0 的 PATCH：Claude Code 設了 `CLAUDE_CONFIG_DIR` 時，對話紀錄與設定都放在那個目錄下，用量統計腳本卻寫死讀家目錄，在隔離設定目錄裡跑的塔台每次收單寫快照都讀不到資料。6.1.1 讓預設讀取位置跟著 `CLAUDE_CONFIG_DIR` 走，另把 6.1.0 驗收時塔台已經做對、但規格沒寫明的兩件事補進規格（決策日誌還不存在時直接建立再記；`A-n：失敗` 與塔台複查不符時改發 `U-n` 請你裁示）。

隔天的 6.2.0 是 v6 的第二個 MINOR，補的是待辦清單用下來的兩個缺口：寫進檔案之後，分頁看不出塔台推薦哪個選項；所有選項都不適用時，也沒有一句話可以說，只能打一段自由文字讓塔台猜。6.2.0 讓推薦項排第一、標「（推薦）」並另寫一個欄位給 BAT 標記，加上 `U-n：放棄`、`A-n：略過` 與一次列好幾個編號的寫法；契約沒有升到 3（舊 BAT 會因此藏起整個待辦分頁），改用狀態檔的能力旗標 `inbox_features` 告訴 BAT 這個塔台多會了什麼。同一版讓塔台暫停時改開 Claude Code 的原生選單，並回應 GitHub issue #1（回覆結尾的提醒每則都印，太吵）加了 `pending_reminder`。這一版先出兩個不發布的預覽版：6.2.0-pre.1 和 BAT 0.8.0-pre.4 的測試版一起實機驗收，發現「3 個選項的選單沒有放棄」等三處，6.2.0-pre.2 修正條文後補跑通過，才發正式版（見[待辦分頁 › 推薦項](/deep/features/bat-todo#recommended)）。

隔天的 6.3.0 是 v6 的第三個 MINOR，補的是放棄與單選用下來的兩個缺口：選項都不適合、想給新方向時，只能借「放棄」後面的備註填字，塔台得猜那段文字是原因還是新指示；有些題目的選項可以同時成立，卻只能選一個。6.3.0 把兩件事分開、補上複選：`U-n：放棄 <文字>` 的文字只當原因，新方向改用自由回答 `U-n：<文字>`；選項可以同時成立的題目標成多選，回答寫成 `U-n：A、C`，契約仍是 2，以能力旗標 `inbox_features` 的新值 `multi` 告訴 BAT。這一版先出三個不發布的預覽版，和 BAT 0.8.0-pre.8 一起實機驗收，卡住的是「塔台怎麼讀了你的回答」那一行確認：pre.1 只回一句總括；pre.2 改成先輸出確認行、再開選單，補跑時確認行仍沒有出現在選單前（選單一開，前面的文字可能看不到）；pre.3 改成把確認行寫進選單第一題的題目開頭，補驗通過才發正式版（見[待辦分頁 › 多選](/deep/features/bat-todo#multi)、[確認行](/deep/features/bat-todo#confirm)）。

又隔一天的 6.4.0 是 v6 的第四個 MINOR，補的是原生選單和待辦分頁同時開著的那段空檔：塔台暫停時先寫待決、再開原生選單，BAT 的待辦分頁也列出同一題，可是選單開著時只有終端的選單能可靠作答，在待辦分頁送出的回答可能被當成按鍵打進選單。6.4.0 讓塔台開選單前在狀態檔寫出 `menu_open`（選單裡有哪些 `U-n`），BAT 0.8.1-pre.4 起就能先關掉選單、再把回答送給塔台；被關掉的選單不重開，沒答的題在待辦分頁或終端接著答，說「重問 U-n」才重開。契約仍是 2，以能力旗標 `inbox_features` 的新值 `menu` 告訴 BAT；同一版讓寫入後自檢擋下重複的鍵（BAT 遇到重複的鍵會整份讀不到狀態檔）。這一版先出兩個不發布的預覽版，和 BAT 0.8.1-pre.4 一起實機驗收：pre.1 唯一不合格的是同一則回覆混用選單與文字問的題時，文字題的選項與回答方式沒有列出；pre.2 改成把文字題寫進選單第一題的題目，並把 `menu_open` 改成緊接 `awaiting_user`、和新題一次寫完，補驗通過才發正式版（見[待辦分頁 › 選單開著時在待辦分頁作答](/deep/features/bat-todo#menu-handoff)）。

兩天後的 6.5.0 是 v6 的第五個 MINOR，補的是第三種 runtime：BAT 可以開 Google 的 Antigravity CLI（`agy`）分頁，CT 的規則卻只寫了 Claude Code 與 Codex。6.5.0 讓 BAT 工作區的預設 agent 設成 Antigravity CLI 時，塔台照原本的派工命令派工、agy Worker 照常執行與回報；在 Antigravity CLI 分頁輸入 `/control-tower`，agy 就是塔台。agy 和 Claude Code 不一樣的地方分開寫：選單被關掉時回合不會結束（塔台把 `User Skipped` 當成 Esc、簡短結束回合），沒有跨 session 訊息（塔台之間請你轉交），BAT 對不認得的 `--agent` 值一律回 exit `0`（所以看能力行、不看 exit code）。同一版修正一個三種 runtime 都會遇到的問題：在 Claude Code 底下啟動的 Codex 或 agy 會繼承父程序的 `CLAUDE_CODE_SESSION_ID`，把 Claude 的 id 寫進工單；現在先依手上的工具判定自己是誰，只讀自己那個 runtime 的變數。這一版先出兩個不發布的預覽版（pre.1 加 agy 當 Worker、pre.2 加 agy 當塔台），由 BAT 主導在 BAT 0.8.1-pre.7 上跑完五個情境，唯一不合格是派工紀錄少寫一行信任說明；BAT 0.8.1-pre.8 再重跑面板派工，補上受限 Worker 與面板「▶ 執行」的說明、宣告被拒時面板 `分頁標題` 的值，才發正式版（見 [Antigravity CLI（agy）當 Worker 與塔台](/deep/features/antigravity)）。

同一天稍晚的 6.5.1 是 6.5.0 的 PATCH，收窄 6.4.0 留下的一段空窗：塔台寫好 `menu_open` 之後如果又跑了自檢等工具呼叫，選單要等十幾秒（實例 19 秒）才開出來，這段時間從待辦分頁送出的回答 BAT 還不知道屬於選單，變成排隊訊息，選單開出來後還得再選一次。6.5.1 把建議的寫入順序改成兩步：先寫待決並自檢，再另寫 `menu_open`，下一個動作就開選單；沒照做不算違規。同一版照 BAT 的說明寫明，BAT 0.8.2-pre.1（預覽版，選用）起，選單開出來之前送出的回答在哪些條件下會先保留、等選單開出來再送。契約版本與 BAT 最低版本都不變（見[待辦分頁 › `menu_open` 分兩步寫](/deep/features/bat-todo#menu-open-two-step)）。

當晚的 6.5.2 也是 PATCH，來自 6.5.1 與 BAT 0.8.2-pre.2 的聯合驗收：在隔離的執行環境裡跑 Claude Code、Codex、agy 的塔台與 Worker，以前列為未驗的 13 項這次實機驗過，同時找到兩個行為錯誤。一個是寫入後自檢只用 Python 標準函式庫時，放過一種會讓 BAT 整份讀不到的壞 YAML（清單項目前面黏了別的字），6.5.2 新增 `bad-indent`、`plain-key-suspicious`，有沒有 PyYAML 都擋；另一個是 Codex 塔台處理回答時沒有建立決策日誌，條文只寫在參考文件裡，6.5.2 把它寫進 `SKILL.md` 的待決摘要。另外依實測改寫幾處說明：BAT 升級或「保留」接回後不必重新宣告塔台、Windows PowerShell 5.1 的實際症狀、面板派出的 Worker 在 BAT 0.8.2-pre.3 會帶塔台的模式、合併後直接手動清 worktree。之後在 BAT 0.8.2-pre.3 上小範圍聯合驗收 6.5.2 才發布；契約版本與 BAT 最低版本都不變（見[寫入後自檢](/deep/principles/files-as-truth#yaml-strings)、[BAT 重開或升級之後](/deep/features/bat-todo#redeclare)）。

一週後的 6.6.0 是 v6 的第六個 MINOR，補的是塔台換新對話這一步。塔台 session 用久了要 `/clear`，換新後新塔台只看得到檔案：剛做的決定、口頭交代的偏好、背景子代理還沒回來的結果都會不見，交接照抄上一份還會過時；以前「可以 clear」只是一句隨口的建議，有使用者的長期專案因此出過 4 次同類失誤。6.6.0 加上固定的收尾清單 `*clear`：C0～C6 擋住、W1～W4 只提示，每一項附證據，擋住項全過才說「可以 clear」；說「收工」跑同一份清單，最後是「可以收工」。同一版另有兩件選用的事：status line 把 context 用量寫成 `ctx-bridge/1` 小檔時，Claude Code 塔台超過門檻（新設定鍵 `clear_threshold_pct`，預設 25）只建議換新；BAT 0.8.2-pre.5 起，在 BAT 設定開啟後由 BAT 倒數換新對話，倒數期間打字或按「取消」都會取消。這一版由兩個只打包的預覽版（6.6.0-pre.1 加清單、pre.2 加門檻提醒）定稿；BAT 那一端以自動化測試驗過，CT 這一端還沒在塔台實機跑過。契約版本與其他功能的 BAT 最低版本都不變（見[塔台收尾清單 `*clear` 與 context 門檻提醒](/deep/features/tower-wrapup)）。

隔天的 6.7.0 是 v6 的第七個 MINOR，回到 6.0.0 開頭的方法論轉接。BMAD-METHOD 出了 v7，而 v7 是全面重建：很多 skill 名稱沒變、意思卻變了，v6 的規劃 skill 併進 Sofia（`bmad-agent-po`），`sprint-status.yaml` 改成票證樹，build 停在新的狀態 `built`，`done` 要由人或編排者寫。拿 v6 的 adapter 去路由 v7 專案會叫錯 skill、狀態也對不上，所以 6.7.0 另內建一份 `bmad7`，與 v6 的 `bmad` 並列，`bmad` 一行都沒改；預設仍是 v6，`auto` 永遠不選 `bmad7`，遇到 v7 專案（含遷移到一半的）時那張工單不帶方法論、派工摘要警告一次。在 CT 裡塔台就是編排者：Worker 跑到 `built` 就回報 `DONE`、不寫 `done`，塔台收單後先確認是 `built` 才回寫、只提交那個 plan。這一版由四個只打包的預覽版定稿，期間在 repo 外的暫存專案做了兩段實機驗收（第一段不呼叫模型，量安裝標記、跑回寫指令；第二段由真 Worker 跑 v7 的 skill、塔台照常收單回寫），依結果補上遷移中的專案也不帶方法論、回寫前先確認、`blocked` 之後重派前先清掉 blocked。同一版另有兩項小改動：收尾清單在不是 git repo 的專案改列寫過的塔台檔與驗證證據（仍是擋住項），決策編號寫成三位以上數字；6.6.0 列為未驗證的自動換新與門檻提醒，也已在塔台實機跑過。契約版本與 BAT 最低版本都不變；教 v7 的 `bmad7-guide` 同一天首次發布（見[功能總覽 › BMAD v7](/features#bmad7)、[bmad7-guide](/guide/bmad7-guide)）。

同一天稍晚的 6.8.0 是 v6 的第八個 MINOR，回到 6.1.0 起的待辦分頁。`U-n`、`A-n` 是每個專案各自從 1 開始的編號，同時開好幾個專案的塔台時，每個專案都有自己的 `U-48`，終端與 BAT 待辦分頁都看不出是哪個專案的題，回答也容易回錯分頁。6.8.0 讓設了 `project-prefix` 的專案，塔台給你看的文字寫成 `XX-U-48`、`XX-A-3`，和工單 ID 的前綴同一條規則。設計的核心是**機器欄位存短形、給人看的文字寫長形**：狀態檔的編號欄位照舊是 `U-48`，只在頂層多一行 `id_prefix`，所以舊版 BAT 照常運作、契約不必升版；回答長形短形都收，別的專案的前綴不處理、不猜。BAT 0.8.2-pre.9 起待辦分頁也顯示長形，送出的回答仍是短形。這一版由一個只打包的預覽版定稿，期間與 BAT 做了聯合驗收（Claude Code 塔台、Codex 塔台實跑，BAT 新舊兩版讀實際寫出的狀態檔），依驗收中看到的現象另加空清單 `[]` 的自檢提示。沒設前綴的專案什麼都不變（見[待辦分頁 › 題號前綴](/deep/features/bat-todo#prefix)）。

隔天的 6.8.1 是 PATCH，行為不變。6.8.0 留下的三項已知未驗都在發佈後實測：Antigravity CLI 塔台由 BAT 自動化跑兩輪，`ask_question` 的題目、確認行與決策日誌記回答的那一筆都寫長形；量同一則回覆的混用，Claude Code 塔台 7 回合沒有意外混用，Codex 塔台 2 回合都在最終回覆、工具呼叫之間的進度文字或決策日誌漏寫了前綴；空清單 9 次都沒有寫成 `[]`。6.8.1 只依結果改寫已知未驗，並針對 Codex 漏寫的地方補一句提醒，規則與格式都沒有改（見[待辦分頁 › 題號前綴 › 已經驗過的](/deep/features/bat-todo#prefix-verified)）。

同一天稍晚的 6.9.0 是 v6 的第九個 MINOR，補的是塔台自己寫的檔什麼時候 commit。`auto_commit` 原本只管塔台直接處理的小變動，塔台每次寫狀態檔、決策日誌、工單之後要不要 commit 沒有寫，只有收尾清單的 C6 明寫；6.8.1 實測時 Antigravity CLI 與 Codex 塔台在 `auto_commit: on` 的專案都沒有 commit，三種塔台各做各的。6.9.0 讓 `auto_commit` 也管塔台檔：`on` 時每次回覆結束前，只把這次寫過的塔台檔 commit 成一個 commit，與產品小變動分開、產品先；預設 `ask` 與 `off` 平日不變，照舊在收尾時處理；不是 git repo 就略過，commit 失敗一行照實回報、不重試。它先以預覽版 6.9.0-pre.1 打包，讓三種塔台在暫存專案自動跑了 16 次，依結果補了三處措辭才定稿（見[塔台收尾清單 › 塔台檔的 commit](/deep/features/tower-wrapup#auto-commit)）。

兩天後的 6.10.0 是 v6 的第十個 MINOR，處理的是工單產出的文件不好找：報告、規格、試算表只寫在各工單的回報區，要找某份文件得一張張翻。6.10.0 讓塔台在〈預期產出〉把要給人看的文件標成「（給人看）」，Worker 收尾時寫進工單 frontmatter 的選填鍵 `deliverables`，塔台收單時核對；BAT `0.8.3-pre.2` 起在待辦分頁與指揮塔集中列出，舊 BAT 直接忽略；沒有標記的工單零變化。它先以預覽版 6.10.0-pre.1 打包，Worker 實寫、`ct-done` 補寫、塔台收單核對與 BAT 讀取端的原始碼測試聯合驗收後，依結果修正五處才定稿，其中一處是把「BAT 讀到超長的欄位會丟掉」改成 BAT 實際的截斷行為（見[工單系統 › 工單的產出文件](/deep/features/work-orders#deliverables)）。

隔天的 6.10.1 是 PATCH，改回開原生選單前的寫入順序。BAT 實際觀察到，6.5.1 起的兩步寫法在兩步之間有一段空窗：待辦分頁已經顯示題目，狀態檔還沒有 `menu_open`，這時作答的回答直接送進塔台終端，幾秒後選單才開、卡住要手動關。6.10.1 建議 `auto_commit: on` 時先 commit，再用一個 Edit 同時寫待決與 `menu_open`、自檢後立刻開選單，讓 BAT 從題目出現那一刻就能保留回答；Claude Code 選單每題的 `header` 也寫題號，給 BAT 辨識。同一版把 6.10.0 與 6.9.0 留下的四項已知未驗改成已驗證：BAT 安裝版的產出文件畫面，以及塔台檔 commit 的三種情境（見[待辦分頁 › `menu_open` 的寫入順序](/deep/features/bat-todo#menu-open-two-step)）。

六天後的 6.11.0 是 v6 的第十一個 MINOR，處理的是決策日誌越長越大：索引表保留全部決策、只會越來越大，長期在用的專案光是索引就快超過 400 KB 預算，收斂再也壓不回去。BAT 實測讀幾 MB 的檔不是瓶頸，於是 BAT `0.8.4-pre.1` 起對 CT 熱檔放寬讀檔上限，並在塔台分頁的 `bat_whoami` 回報 `ctReadLimitBytes`；6.11.0 讓塔台開工時讀到就用「上限 × 0.75」當預算（4 MiB → 3 MiB），決策日誌收斂的目標改成生效預算的一半以下，讀不到就和 6.10.1 完全相同。CT 只看欄位在不在、不比 BAT 版號，因為上限由回答塔台分頁的那台主機決定，版號看不出遠端 bat-server 的上限。同一版另寫明 Worker 用 BAT 通道提問時，題目是一個 JSON 物件。它先以預覽版 6.11.0-pre.1 打包，塔台取值、兩級門檻、`*sync` 沿用、收斂與 BAT 決策頁聯合驗收後，依驗收與 BAT 的確認釐清五處條文才定稿（見[觀測與改進 › 兩級預算](/deep/features/observability#budget-tiers)）。

三天後的 6.12.0 是 v6 的第十二個 MINOR，處理的是附送的 API 額度用不到：有些方案每月附送 API 額度，但只涵蓋 `claude -p` 這類非互動執行，塔台平常派的互動 Worker 用不到它。於是 BAT `0.8.4-pre.6` 起多了「API 額度」分頁，用 `claude -p "/ct-exec <工單>"` 跑 Worker、扣附送額度，並在 `bat_whoami` 回報 `apiCreditWorker`；6.12.0 讓塔台在 BAT 的開關打開、key 已存、額度還有剩、工單又是合併、docs 或小型的實作／修正時改派這種 Worker，BAT 拒絕或額度、預算用完時自動改派訂閱一次，收單時記下花費。Worker 看到 BAT 設的 `CT_RUN_MODE=print` 就不等待、不問人，有疑問寫進工單、標 `BLOCKED` 再通知塔台。CT 只看這個鍵在不在，沒有就與 6.11.0 完全相同；BAT 的開關預設停用，裝了新 BAT 也是零變化。同一版另修 `*insights sessions` 漏算隔離派工的 session。它先以 6.12.0-pre.1（Worker 端）與 6.12.0-pre.2（塔台端）兩個預覽版打包，在 BAT 實機用真的 API key 驗收後，依驗收結果補了五處說明才定稿（見 [API 額度 Worker](/deep/features/api-credit-worker)）。

隔天的 6.12.1 是 PATCH，只更新 `*insights sessions` 的價目資料。Claude Opus 5.6、Sonnet 5.6 上市、Claude Code 的 `opus`／`sonnet` 別名也指向它們之後，6.12.0 的價目表沒有這些模型，它們的 token 都記成未計價，整段未計價時估算花費顯示 0。6.12.1 補上 Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5 四個模型，規則、契約、設定鍵與命令都不變；API 額度 Worker 的預算表與模型係數也不用改，因為 Sonnet 5.6 正好是 Opus 5.6 的半價、Opus 5.6 與 5.5 同價。

兩天後的 6.13.0 是 v6 的第十三個 MINOR，補的是 6.12.x 計價留下的三個缺口。價目表沒有的模型只算進 `unpriced_tokens`，整段都是這種模型時估算花費顯示 0，塔台與其他 session 的合計又沒有這個欄位，只看合計的人會以為沒有花費；6.13.0 讓報告列出是哪些模型、各多少 token，合計也帶 `unpriced_tokens`。Claude Haiku 5.5 的官方價格依 prompt 長度分兩段，之前一律用低價估算，現在逐 request 判定，prompt 超過 100,000 token 的 request 全部用較高的價。API 額度 Worker 的模型係數原本只分 Sonnet 0.5、其他 1，塔台指定 Fable 時預算少給一半、指定 Haiku 時多給約 40 倍；6.13.0 依各模型對 Opus 的價格比改成 Fable 2、Haiku 0.025、Sonnet 0.5、其他 1，下限 USD 1 適用所有模型，並照「每次發 MINOR 前重算」的規定用新一期的使用資料重算預算表。這是本版唯一的規則變更：沒有個別指定模型的塔台只看到預算值微調，契約、設定鍵與命令都不變，BAT 不必升級。6.12.1 留下的未驗（5.6 的模型字串）這一版實測過，Haiku 分段也拿本機真實的長 prompt 紀錄比對過兩版的差額。這一版沒有預覽版，直接發正式版（見 [API 額度 Worker › 預算表](/deep/features/api-credit-worker#budget)、[觀測與改進 › `ct-insights`](/deep/features/observability#insights)）。

隔天的 6.14.0 是 v6 的第十四個 MINOR，跟上 BMAD-METHOD 7.3.0。上游把建置、除錯、重構、測試與審查統一交給開發 agent Amelia（`bmad-agent-dev`），原本的 `bmad-build`、`bmad-build-auto` 改成已棄用，建置紀錄改寫成 result 檔，停下的原因改成自由文字，Amelia 預設還會自己 commit。`bmad7` 照這些改了路由、監看檔、狀態對應與退役名單：Worker 叫 Amelia 時帶 `commit=none`，commit 仍照 CT 的規則只含工單範圍內的檔；自由文字的停下原因一律是 `BLOCKED`，只有修正後檢查仍紅才是 `FAILED`；v7 專案要 BMAD-METHOD 7.3.0 並設 `active_initiative`。v6 這邊沒有改路由，只寫清楚一張執行工單可以涵蓋 `stories.yaml` 的多個 story、結果不同時怎麼彙總，以及 Worker 第一次叫 `bmad-build` 前要先 commit 工單。這一版先出預覽版 6.14.0-pre.1，在 BMAD-METHOD 7.3.0 與 6.12.4 的暫存專案以真的 Claude Code Worker 驗收後，補了幾處說明與一個被 YAML 註解截斷的值，同一天定稿；契約、設定鍵與命令都不變，BAT 不必升級（見[功能總覽 › BMAD v7](/features#bmad7)、[v6 spec 流程](/features#bmad-v6-stories)）。

兩天後的 6.15.0 是 v6 的第十五個 MINOR，起因是公開 issue #3：日常以派工、收單為主、很少跑 `*sync` 的專案，`_ct-workorders/` 在沒有提醒的情況下累積到兩千多張，`_archive/` 卻是空的，塔台、Worker 與 BAT 面板讀取都變慢。之前只有 `*sync` 結束時會提示歸檔候選，而且 `auto_archive_prompt` 預設關閉。6.15.0 讓塔台在開工面板與 `*clear`／收工 清單各印一行建議：熱區工單多於新設定鍵 `archive_hint_threshold`（預設 300）、其中可歸檔的也有門檻的三分之一以上時才印，只建議、不自動執行。數熱區工單的方法一併改正（帶前綴的工單算進去、報告附檔不算），`ABANDONED` 的工單也補進最終態、可以歸檔了；另有四項小修：`RECOVERY_PENDING` 回答後重派仍被擋就停下、`bmad7` adapter 兩處說法照上游改正、pstack adapter 一個被 YAML 截斷的值、`*insights sessions` 報告範本補「未計價」一行。契約與命令不變，BAT 不必升級（見[指令參考大全 › `*archive`](/reference/commands#archive)）。

三天後的 6.16.0 是 v6 的第十六個 MINOR，依每月使用紀錄分析的結果。大小預算之前只看 BAT 讀得到多大；BAT 能讀 4 MiB 之後，`_tower-state.md` 長到塔台一次讀不完（Claude Code 的 Read 一次最多 256 KB）也不會提示，塔台只好分段讀、用臨時腳本改檔，常常出錯，最大的一段是〈立即待辦〉裡逐筆累積的派工、收單紀錄。6.16.0 讓兩個熱檔另有塔台讀取預算（`_tower-state.md` 200 KB、`_decision-log.md` 400 KB，與兩級預算取小），〈立即待辦〉只留本 session 的紀錄與過去 session 的一行摘要，逐筆紀錄由收尾清單的新項 S1 在收工時原文封存。Worker 最常問塔台的兩類問題也改成事先寫好：範圍外的檔要不要一起改，塔台開單時寫〈允許的連帶修改〉；要你登入、填金鑰或實測的，改用「需要使用者動手」題型，轉成待你執行的 `A-n`。另有自檢指令可以照抄、時間一律帶冒號的時區、commit 的完整指令形、探測寫法、`*insights tools` 認得同步副本等小修。契約、設定鍵與命令都不變，BAT 不必升級（見[觀測與改進 › 塔台讀取預算](/deep/features/observability#tower-read-budget)）。

## 版本密度與發行檔大小

**發版的節奏很不平均。** 以每 7 天為一格、從 2026-03-28 起算：96 版裡有 21 版落在頭五週；5.0.x 的十個版本拖了五個月，6 到 8 月只有兩版；10-17 起的一週發了 25 版，其中 10-17、10-18 兩天就有 17 版（第七世代），10-20 到 10-23 再 8 版（第八世代）；下一週的 10-25、10-27 又發了 v5.12.6、v5.12.7、v5.12.8，10-29 發 v5.13.0，10-30 發 v5.13.1、v5.14.0、v5.14.1、v5.14.2、v5.14.3 與 v5.14.4，11-01 發 v5.15.0，11-07 發 v6.0.0（v6 的 14 個預發行版在 10-25 到 11-05 之間，不計入），11-25 發 v6.0.1、v6.0.2、v6.1.0 與 v6.1.1（同一天的預覽版 6.1.0-pre.1、6.2.0-pre.1、6.2.0-pre.2 不計入），11-26 發 v6.2.0，11-27 發 v6.3.0（同一天的預覽版 6.3.0-pre.1～pre.3 不計入），11-28 發 v6.4.0（同一天的預覽版 6.4.0-pre.1、pre.2 不計入），11-30 發 v6.5.0、v6.5.1 與 v6.5.2（6.5.0 的預覽版 6.5.0-pre.1、pre.2 在 11-29，不計入），12-07 發 v6.6.0（預覽版 6.6.0-pre.1、pre.2 在 12-06，不計入），12-08 發 v6.7.0 與 v6.8.0（同一天的預覽版 6.7.0-pre.1～pre.4、6.8.0-pre.1 不計入），12-09 發 v6.8.1 與 v6.9.0（同一天的預覽版 6.9.0-pre.1 不計入），12-11 發 v6.10.0（預覽版 6.10.0-pre.1 在 12-10，不計入），12-12 發 v6.10.1，12-18 發 v6.11.0（同一天的預覽版 6.11.0-pre.1 不計入），12-21 發 v6.12.0（同一天的預覽版 6.12.0-pre.1、pre.2 不計入），12-22 發 v6.12.1，12-24 發 v6.13.0，12-25 發 v6.14.0（同一天的預覽版 6.14.0-pre.1 不計入），12-27 發 v6.15.0，12-30 發 v6.16.0。

| 期間 | 版數 | 內容 |
|---|---|---|
| 頭五週（03-28 起） | 21 | v2.1.1 ～ v5.0.0：Skill 化、自我學習、流程平台、BAT、YOLO、frontmatter |
| 5 月到 10 月初 | 9 | v5.0.1 ～ v5.0.9：治理收斂 |
| 10-15 → 10-16 | 5 | v5.1.0 ～ v5.2.3：分頁生命週期 |
| 10-17 → 11-01 | 36 | v5.2.4 ～ v5.15.0：BAT 0.7 委派、Workflow 規則層、重派前回收、狀態衛生、plugin marketplace、巢狀獨立 repo 配置、bmad-guide 偵測依 runtime、一批提問只叫醒塔台一次 |
| 11-07 | 1 | v6.0.0：方法論轉接（預發行版 10-25 → 11-05 共 14 個，不計入） |
| 11-25 | 4 | v6.0.1：YAML frontmatter 字串寫法與寫入後自檢；v6.0.2：長內容先寫檔、`*sync` frontmatter 自檢；v6.1.0：BAT ↔ CT 契約 v2（待辦分頁）；v6.1.1：用量快照跟隨 `CLAUDE_CONFIG_DIR` |
| 11-26 | 1 | v6.2.0：待辦清單的推薦項與放棄、暫停改開原生選單、`pending_reminder`（預覽版 6.2.0-pre.1、pre.2 在 11-25，不計入） |
| 11-27 | 1 | v6.3.0：待辦清單的多選、放棄附的文字只當原因、確認行寫進選單題目（同一天的預覽版 6.3.0-pre.1～pre.3 不計入） |
| 11-28 | 1 | v6.4.0：選單開著時待辦分頁也能作答（`menu_open`）、被關掉的選單不重開、文字問的題寫進選單題目、自檢擋重複的鍵（同一天的預覽版 6.4.0-pre.1、pre.2 不計入） |
| 11-30 | 3 | v6.5.0：Antigravity CLI（agy）當 Worker 與塔台、session id 先判定 runtime（預覽版 6.5.0-pre.1、pre.2 在 11-29，不計入）；v6.5.1：`menu_open` 建議分兩步寫、選單開出來之前送出的回答；v6.5.2：自檢擋縮排錯誤、Codex 塔台建決策日誌、BAT 接回不必重新宣告 |
| 12-07 | 1 | v6.6.0：塔台收尾清單 `*clear`、選用的 context 門檻提醒、BAT 自動換新（預覽版 6.6.0-pre.1、pre.2 在 12-06，不計入） |
| 12-08 | 2 | v6.7.0：BMAD v7 方法論轉接 `bmad7`（與 v6 並列，預設仍 v6）、收尾清單的非 git 例外、決策編號三位以上；v6.8.0：待決、待執行編號顯示專案前綴（同一天的預覽版 6.7.0-pre.1～pre.4、6.8.0-pre.1 不計入） |
| 12-09 | 2 | v6.8.1：依實測改寫 6.8.0 的已知未驗（Antigravity CLI 塔台也寫長形）、補一句長形提醒，行為不變；v6.9.0：`auto_commit` 也管塔台檔（`on` 每次回覆結束前 commit，預設 `ask` 不變）（同一天的預覽版 6.9.0-pre.1 不計入） |
| 12-11 | 1 | v6.10.0：工單的產出文件 `deliverables`（Worker 收尾寫入、塔台收單核對、BAT `0.8.3-pre.2` 起集中列出）（預覽版 6.10.0-pre.1 在 12-10，不計入） |
| 12-12 | 1 | v6.10.1：開原生選單時待決與 `menu_open` 改回同一筆寫入、選單 `header` 寫題號，契約不變 |
| 12-18 | 1 | v6.11.0：熱檔大小預算依 BAT 回報的 `ctReadLimitBytes` 分兩級（BAT `0.8.4-pre.1` 起回報；沒有時與 6.10.1 相同），契約不變（同一天的預覽版 6.11.0-pre.1 不計入） |
| 12-21 | 1 | v6.12.0：API 額度 Worker（BAT `0.8.4-pre.6` 起回報 `apiCreditWorker`；沒有時與 6.11.0 相同）、`*insights sessions` 納入 worktree，契約不變（同一天的預覽版 6.12.0-pre.1、pre.2 不計入） |
| 12-22 | 1 | v6.12.1：`*insights sessions` 的價目表補 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5，契約不變 |
| 12-24 | 1 | v6.13.0：`*insights sessions` 列出未計價模型、Haiku 5.5 長 prompt 分段計價，API 額度 Worker 的模型係數補 Fable 與 Haiku（預算表依規則重算），契約不變 |
| 12-25 | 1 | v6.14.0：BMAD-METHOD 7.3.0 對應（`bmad7` 的執行層改派 Amelia、`commit=none`、監看 result 檔）、v6 spec 流程一張工單多個 story，契約不變（同一天的預覽版 6.14.0-pre.1 不計入） |
| 12-27 | 1 | v6.15.0：熱區數量提醒（新設定鍵 `archive_hint_threshold`）、熱區工單的數法與 `ABANDONED` 的歸檔修正、`RECOVERY_PENDING` 重派仍被擋就停與三項小修，契約不變 |
| 12-30 | 1 | v6.16.0：兩個熱檔的塔台讀取預算、〈立即待辦〉收工封存（S1）、〈允許的連帶修改〉與「需要使用者動手」題型、自檢指令與 commit 指令等小修，契約不變 |

**發行 zip 的大小**（v4.3.2 以前沒有 zip）：

| 版本 | 大小（bytes） | 說明 |
|---|---|---|
| v4.3.2 | 352,098 | 第一個有 zip 的版本 |
| v4.4.1 | 435,591 | v5.0.3 之前最大 |
| v5.0.2 → v5.0.3 | 428,530 → 216,120 | 路由器化；同一版也從發行樹移除了 CHANGELOG、安裝指南與 `docs/`，落差不全來自 `SKILL.md` 精簡 |
| v5.2.3 → v5.9.0 | 240,217 → 307,157 | 第七世代共增加 66,940；最大的三次是 v5.3.0（+15,991，新增 `merge-workorder.md`）、v5.5.0（+9,478，提問通道與斷點 D）、v5.7.0（+8,782，BAT 提問通道） |
| v5.9.0 → v5.15.0 | 307,157 → 389,657 | 第八世代共增加 82,500，大部分在兩個 Workflow 版本：v5.11.0 +26,351（隨 `ct-insights` 發行的預篩腳本），v5.10.0 +14,507（新增 `workflow-engine.md` 與適配度規則）；v5.12.4 退役 `references/ct-exec.md`，−1,504；v5.12.5 退役其餘三份 Worker 命令長版說明，−4,720；v5.12.6 改寫範例字句，+37；v5.12.7 偵測寫法改成只列名稱，+1,175；v5.12.8 BMad 舊名改成現行名稱，+607；v5.13.0 狀態衛生與 BAT 塔台面板讀取契約，+14,661；v5.13.1 通知用完整工單 ID 與面板契約對齊新版 BAT，+3,376；v5.14.0 plugin marketplace 安裝方式，+5,236；v5.14.1 塔台偵測 plugin 版 bmad-guide 與塔台端範本用完整工單 ID，+2,614；v5.14.2 Codex 搭配 BAT 派工改成依 BAT 版本與工單 ID 範例更正，+894；v5.14.3 一個塔台管多個巢狀獨立 repo 的配置文件，+5,522；v5.14.4 bmad-guide 偵測依 runtime 分開與 Claude plugin 位置只算一處，+908；v5.15.0 一批提問只叫醒塔台一次、多題逐題等待與斷點 A 看結尾，+8,258 |
| v5.15.0 → v6.0.0 | 389,657 → 547,166 | 第九世代 +157,509：方法論轉接的契約、內建 `bmad` adapter 與檢查腳本，`*insights sessions` 的統計腳本與價格表，`*insights tools` 的規則，執行中補充工單；都在預發行期間逐版加入（`ct-adapter-pstack` 另出 zip，不算在內） |
| v6.0.0 → v6.0.1 | 547,166 → 558,500 | +11,334：frontmatter 字串寫法的權威節與引用處、檢查腳本 `check-frontmatter.py` |
| v6.0.1 → v6.0.2 | 558,500 → 561,781 | +3,281：`ct-exec` 的〈長內容先寫檔〉權威節與各處引用、`*sync` 第 6 步、python 範例加 `-X utf8 -I -B` |
| v6.0.2 → v6.1.0 | 561,781 → 579,091 | +17,310：契約 v2 的欄位與寫入規則、開工宣告與降級、斷點與收單寫待決／待執行、回覆結尾重列、`user_inbox`、`check-frontmatter.py` 的 v2 檢查、`ct-help`〈與 BAT 協作〉 |
| v6.1.0 → v6.1.1 | 579,091 → 580,142 | +1,051：`ct-session-stats.py` 的預設讀取位置跟隨 `CLAUDE_CONFIG_DIR` 與參數說明、`decision-log-system.md`、`memory-protocol.md` 各補一句 |
| v6.1.1 → v6.2.0 | 580,142 → 589,764 | +9,622：推薦項、放棄與略過、批次、`inbox_features` 的欄位與回答規則，〈暫停的提問方式〉，`pending_reminder`，斷點 A 與 B-2 的措辭釐清，`check-frontmatter.py` 的兩項新檢查，`ct-help`〈與 BAT 協作〉的補充 |
| v6.2.0 → v6.3.0 | 589,764 → 596,923 | +7,159：多選題（`multi`）與多選回答、多個推薦項、放棄附的文字只當原因、原生選單的複選、確認行逐筆與寫進選單題目，`inbox_features` 加 `multi`，`check-frontmatter.py` 的新檢查，`ct-help`〈與 BAT 協作〉的補充 |
| v6.3.0 → v6.4.0 | 596,923 → 605,760 | +8,837：`menu_open` 的形狀、寫入時機與位置、清除，被關掉的選單不重開、文字問的題寫進選單題目，〈競態〉改寫，`inbox_features` 加 `menu`，`check-frontmatter.py` 的 `menu_open` 與重複的鍵檢查，`ct-help`〈與 BAT 協作〉的補充 |
| v6.4.0 → v6.5.0 | 605,760 → 626,704 | +20,944：`auto-session.md` 的 § Antigravity CLI Worker、§ Antigravity CLI 塔台、受限 Worker 與面板「▶ 執行」，`memory-protocol.md` 的 agy 塔台選單與塔台 session id，`ct-exec` 的 session id 先判定 runtime 與時間值取自系統，`data-layer-architecture.md` 的 agy 安裝位置，方法論的 `antigravity` runtime，`ct-help` 的 agy 說明 |
| v6.5.0 → v6.5.1 | 626,704 → 629,014 | +2,310：`memory-protocol.md` 的 `menu_open` 兩步寫入、自檢的例外與〈競態〉的選單開出來之前送出的回答，`yolo-mode.md`、`SKILL.md` 的暫停說明，`ct-help` 的 BAT 版本一句，各處版號 |
| v6.5.1 → v6.5.2 | 629,014 → 634,844 | +5,830：`check-frontmatter.py` 的 `bad-indent`、`plain-key-suspicious` 與說明，`SKILL.md` 待決摘要的決策日誌，`auto-session.md` 的接回不必重新宣告、PowerShell 5.1 症狀、面板 Worker 的模式、Codex 信任資料夾，`merge-workorder.md` 的手動清 worktree，`memory-protocol.md` 的選單細節，`ct-exec`、`ct-help`，各處版號 |
| v6.5.2 → v6.6.0 | 634,844 → 654,528 | +19,684：新檔 `session-wrapup.md`（收尾清單、context 門檻提醒、`ctx-bridge/1`）與讀用量的腳本 `context-usage.py`，`auto-session.md` 的〈塔台換新對話〉，`SKILL.md`、`memory-protocol.md`、`context-hygiene.md`、`tower-config.md`、`work-order-system.md` 的引用與設定鍵，`ct-help` 的說明，各處版號 |
| v6.6.0 → v6.7.0 | 654,528 → 681,104 | +26,576：新檔 `adapters/bmad7.yaml`（v7 的路由、狀態對應、退役名稱、CT 規則優先、回寫與重派前的處理），`methodology-adapters.md` 的 v6／v7 並存與相加的選填欄位，`work-order-system.md` 的塔台回寫與重派前的方法論準備，`validate-adapter.py` 的新欄位檢查，`session-wrapup.md` 的非 git 例外，`decision-log-system.md` 與 `ct-insights` 的決策編號，`ct-help`、`ct-exec`，各處版號 |
| v6.7.0 → v6.8.0 | 681,104 → 688,512 | +7,408：`memory-protocol.md` 的〈專案前綴〉與〈回答格式與解析〉的〈前綴〉，`check-frontmatter.py` 的 `v2-id-prefix*` 與空清單提示 `v2-empty-list`，`cross-project-coordination.md` 的跨專案引用寫法，`yolo-mode.md`、`session-wrapup.md`、`decision-log-system.md` 等處的長形摘要，`auto-session.md` 的 BAT 版號，`ct-help`，各處版號 |
| v6.8.0 → v6.8.1 | 688,512 → 688,930 | +418：`memory-protocol.md`〈專案前綴〉第 9 點的長形提醒、`SKILL.md` § Output Style 的半句，`version-governance.md` 的版號表，各處版號 |
| v6.8.1 → v6.9.0 | 688,930 → 693,233 | +4,303：`tower-config.md` 的〈`auto_commit` 與塔台檔〉，`work-order-system.md`、`session-wrapup.md`、`yolo-mode.md`、`memory-protocol.md`、`SKILL.md` 指回它的摘要，`ct-help` 的 `*config` 一句，`version-governance.md` 的版號表，各處版號 |
| v6.9.0 → v6.10.0 | 693,233 → 700,572 | +7,339：`work-order-template.md` 的 § `deliverables`，`check-frontmatter.py` 的 `deliverables` 檢查，`work-order-system.md` 的收單核對，`memory-protocol.md`、`archive-system.md`、`SKILL.md` 指回它的摘要，`ct-exec`、`ct-done` 的收尾與補寫，`version-governance.md` 的版號表，各處版號 |
| v6.10.0 → v6.10.1 | 700,572 → 702,289 | +1,717：`memory-protocol.md` 的 `menu_open` 寫入順序（〈誰寫、誰清〉第 1 點）與選單 `header` 題號（〈暫停的提問方式〉第 2 點），`tower-config.md`、`yolo-mode.md`、`SKILL.md` 的摘要，`version-governance.md` 的版號表，各處版號 |
| v6.10.1 → v6.11.0 | 702,289 → 706,414 | +4,125：`memory-protocol.md` 的 § 大小預算（兩級、怎麼取、讀取契約表），`decision-log-system.md` § 收斂的切點目標與邊界，`SKILL.md`、`work-order-system.md`、`auto-session.md` 指回它的摘要，`ct-exec` 的 BAT 提問通道摘要，`version-governance.md` 的版號表，各處版號 |
| v6.11.0 → v6.12.0 | 706,414 → 725,837 | +19,423：`auto-session.md` 的 § API 額度 Worker（能力偵測、判斷表、預算表、派工參數、exit `14` 與舊 helper、記憶旗標），`work-order-system.md` 的 API Worker 未收尾與收單補記花費，`work-order-template.md` 的 `credit` 與 API 額度欄位，`tower-config.md` 的 `api_credit_worker`，`check-frontmatter.py` 的 `api-credit` 檢查，`ct-exec` 的 § Run mode，`ct-insights` 的 worktree 統計，`yolo-mode.md`、`merge-workorder.md`、`memory-protocol.md`、`version-governance.md` 與各處版號 |
| v6.12.0 → v6.12.1 | 725,837 → 726,404 | +567：`ct-insights` 的 `pricing.json` 補 4 個模型與價目說明、`analysis-rules.md`〈已知限制〉一句，`version-governance.md` 的版號表，各處版號 |
| v6.12.1 → v6.13.0 | 726,404 → 730,170 | +3,766：`ct-insights` 的 `ct-session-stats.py`（未計價模型清單、`tower_usage`／`other_usage` 的 `unpriced_tokens`、長 prompt 分段）、`pricing.json`（`schema` 0.2、Haiku 5.5 的 `long_context`）、`analysis-rules.md` 兩段，`auto-session.md` § API 額度 Worker 的模型係數、下限與重算後的預算表，`version-governance.md` 的版號表，各處版號 |
| v6.13.0 → v6.14.0 | 730,170 → 740,285 | +10,115：`adapters/bmad7.yaml`（Amelia 的路由、result 檔監看、自由文字的 `blocked`、`commit=none`、停止條件、退役與棄用名單）、`adapters/bmad.yaml`（spec 流程的 story 對應、多個 story 的彙總與先 commit 工單），`methodology-adapters.md`、`work-order-system.md`、`work-order-template.md`、`auto-session.md`、`SKILL.md` 的對應段落，`version-governance.md` 的版號表，各處版號 |
| v6.14.0 → v6.15.0 | 740,285 → 749,444 | +9,159：`archive-system.md`（熱區數量提醒、`ABANDONED` 列入最終態）、`session-wrapup.md`（W5）、`tower-config.md`（新設定鍵）、`memory-protocol.md`（面板提示行）、`auto-session.md`（`RECOVERY_PENDING` 重派仍被擋就停）、`adapters/bmad7.yaml`（0.2.2）、`validate-adapter.py`（截斷警告）、`methodology-adapters.md`、`work-order-system.md`（`*sync` 第 1 步的數法）、`ct-insights` 的 `report-template.md`、`SKILL.md` 的對應段落，`version-governance.md` 的版號表，各處版號 |
| v6.15.0 → v6.16.0 | 749,444 → 763,891 | +14,447：`memory-protocol.md`（塔台讀取預算、〈立即待辦〉的寫法與段落上限、收工封存、面板改取 `todo`）、`session-wrapup.md`（S1、C4）、`decision-log-system.md`（收斂的切點）、`work-order-template.md`（〈允許的連帶修改〉）、`yolo-mode.md`（「需要使用者動手」題型）、`ct-exec/SKILL.md`（照抄的自檢指令、commit 指令形、探測寫法）、`archive-system.md`（帶前綴工單的歸檔位置、刪掉 `pinned_items`）、`analysis-rules.md` 與 `ct-session-stats.py`（同步副本）、`check-frontmatter.py`（`v2-menu-open` 訊息）、`data-layer-architecture.md` 等的對應段落，`version-governance.md` 的版號表，各處版號 |

## 96 個版本一覽 {#all-versions}

年份皆為 2026，日期為月-日。CHANGELOG 沒有 4.3.1 的段落，不計入。最新 10 版的完整內容見[更版紀錄](./releases)。

::: details 第九世代 v6：方法論轉接、待辦分頁、Antigravity CLI、收尾清單、BMAD v7、題號前綴、塔台檔的 commit、工單的產出文件、熱檔預算分級、API 額度 Worker、計價報告、BMAD v7.3、熱區數量提醒與塔台讀取預算（25 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 6.16.0 MINOR | 12-30 | 依每月使用紀錄分析：`_tower-state.md`、`_decision-log.md` 另有塔台讀取預算（200 KB、400 KB），開工與 `*sync` 量檔時與兩級預算取小；〈立即待辦〉只留本 session 的紀錄與過去 session 的一行摘要（最多 30 行），收尾清單加不擋的 S1 把逐筆紀錄原文封存到 `_archive/tower-state/`，開工面板的「立即待辦」改從 `todo` 取，近期完成、進度快照、本 Session 決策日誌另有上限；決策日誌收斂目標一律約 200 KB；工單選填〈允許的連帶修改〉；yolo Worker 的「需要使用者動手」題型轉成 `A-n`；自檢指令可照抄、取時間一律 `%:z`、commit 的完整指令形（含可執行位元）、探測寫法、`*insights tools` 的同步副本只列重複；帶前綴工單歸檔到 `_archive/workorders/`、刪掉沒有定義的 `pinned_items` 豁免。收工封存以合成狀態檔實跑；真實塔台的收工封存、「需要使用者動手」與〈允許的連帶修改〉沒有實機驗過 |
| 6.15.0 MINOR | 12-27 | 熱區數量提醒（依公開 issue #3 的建議）：熱區工單多於新設定鍵 `archive_hint_threshold`（`0`～`10000`、預設 `300`、`0` 關閉）、其中可歸檔的 ≥ 門檻的三分之一時，開工面板在「立即待辦」之前與 `*clear`／收工 的 W5 各印一行建議 `*archive`，不自動執行、不寫待辦清單，與 `auto_archive_prompt` 互不影響；熱區工單的數法（開工第 4 步、`*sync` 第 1 步）加帶前綴的工單、不算報告附檔；`ABANDONED` 列入工單最終態；`RECOVERY_PENDING` 回答後只重派一次、仍被擋就停下；`bmad7` adapter 0.2.2 的 bug 路由與臨時請求監看檔名照上游 7.3.0 改正；`ct-adapter-pstack` 0.2.7 修正被截斷的 `ct_guard`，`validate-adapter.py` 加截斷警告；`*insights sessions` 範本補「未計價」一行。數法以合成熱區在 bash、pwsh 7、Windows PowerShell 5.1 實跑；真的大熱區開工與 `RECOVERY_PENDING` 的新處理沒有實機驗過 |
| 6.14.0 MINOR | 12-25 | BMAD-METHOD 7.3.0 對應與 v6 多 story：`bmad7` adapter 0.2.1 的執行層改派 Amelia（無人值守 `bmad-agent-dev auto`），Worker 帶 `workflow.commit=none`、commit 照 CT 規則；監看 result 檔（同時認舊 `*-plan.md`）；自由文字的 `blocked_reason` → `BLOCKED`、修正後檢查仍紅 → `FAILED`；無人值守審查帶 `workflow.fixes=handoff`、深度 `low`／`medium`／`high`；舊 `bmad-build`、`bmad-build-auto` 已棄用，只在工單明寫時照跑；`version_range` `>=7.3.0`，v7 專案要設 `active_initiative`。`bmad` adapter 0.2.4：一張執行工單可以涵蓋 `stories.yaml` 的多個 story（每個各叫一次、結果不同時全部 `done` → `DONE`、任一 `FAILED` → `FAILED`、其他 → `PARTIAL`，第一次叫 `bmad-build` 前先 commit 工單），CT 不在方法論的檔加欄位。契約、設定鍵與命令都不變，BAT 不必升級。由預覽版 6.14.0-pre.1 定稿；實測：Amelia `auto`、`commit=none`、審查 `medium`／`low`、塔台回寫、改檔前 `blocked` 與重派、`fixes=handoff`、舊 `bmad-build-auto`、v6 兩個 story。未驗：`FAILED` 列、改檔後才 `blocked` 的重派、7.0～7.2 專案、agy／Codex、`ORCHESTRATE` 與 `high`、外部 tracker、多 story 結果不同時的彙總等 |
| 6.13.0 MINOR | 12-24 | `*insights sessions` 的計價報告與 API 額度 Worker 的模型係數：報告加 `source.unpriced_models`（價目表沒有的模型 id 與 token 數，多的在前；沒有時空清單、價目表讀不到時 `null`），`tower_usage`、`other_usage` 加 `unpriced_tokens`，文字輸出有未計價時多一行提示；只新增欄位，報告與快照的格式版本不變。Claude Haiku 5.5 長 prompt 分段：prompt（input＋快取讀取＋快取寫入）超過 100,000 的 request 全部用長 prompt 價，逐 request 判定；價目表 `schema` 0.2（選用的 `long_context`），0.1 仍可讀、不分段。API 額度 Worker 的模型係數依序 `fable` 2、`haiku` 0.025、`sonnet` 0.5、其他 1，下限 USD 1 適用所有模型；預算表依規則重算（bugfix 11.27、implementation 15.21，合併 3.27、docs 3.92 不變）。沒有指定模型時以 Opus 計。契約、設定鍵與命令都不變，BAT 不必升級。實測：5.6 的模型字串（6.12.1 的未驗）、Haiku 分段。未驗：Fable、Haiku 係數沒有實機派過 |
| 6.12.1 | 12-22 | PATCH，契約不變：`*insights sessions` 的價目表（`ct-insights/scripts/pricing.json`）補 Claude Opus 5.6、Sonnet 5.6、Fable 5.2、Sonnet 5.5（6.12.0 沒有這些模型，它們的 token 記成未計價）；模型仍要與價目表的 id 完全相同才計價；API 額度 Worker 的預算表與模型係數不變。未驗：5.6 的 session 紀錄實際寫入的模型字串 |
| 6.12.0 MINOR | 12-21 | API 額度 Worker：派工前判斷表全部成立（`api_credit_worker` 不是 `off`；`bat_whoami` 的 `apiCreditWorker` 開關開著、key 已存；合併、docs 或 `sizing: S` 的 implementation／bugfix；剩餘 ≥ 本單預算）→ `--agent claude-cli --credit api --max-budget-usd <預算>` 派，BAT 用 `claude -p` 執行、扣 API 附送額度；預算表寫死、是軟上限。BAT 拒絕（exit `14`）或 helper 太舊時改派訂閱一次；包裝程式代送 `需要協助` 時依原因自動 Renew 改派訂閱；收單記 `api_cost_usd`。Worker 看到 `CT_RUN_MODE=print` 就不等待、不問人。新設定鍵 `api_credit_worker`（預設 `auto`）、工單欄位 `credit` 等、自檢代碼 `api-credit`；`*insights sessions` 納入 worktree。沒有 `apiCreditWorker` 鍵時與 6.11.0 相同；BAT `0.8.4-pre.6` 起。契約不變。由 6.12.0-pre.2 定稿：實機驗收後補五處說明 |
| 6.11.0 MINOR | 12-18 | 熱檔大小預算分兩級：塔台開工時從 `bat_whoami` 讀 `ctReadLimitBytes`（不另呼叫；`*sync` 沿用），是正整數且不小於 524,288 → 上限 = 該值、預算 = 該值 × 0.75（4 MiB → 3 MiB）；其他情況（舊 BAT、舊 bat-server、沒有 BAT MCP、值不合格）→ 400 KB／512 KiB，與 6.10.1 相同。只看欄位、不比 BAT 版號；提示行帶出級別。決策日誌收斂目標改成生效預算的一半以下，索引表照舊保留全部決策。Worker 用 BAT 通道提問的題目寫明是一個 JSON 物件（`q-n.json`、位置參數不能少）。BAT `0.8.4-pre.1` 起回報（遠端 bat-server 也要同版）。契約、設定鍵與命令都不變。由 6.11.0-pre.1 定稿：聯合驗收後釐清五處 |
| 6.10.1 | 12-12 | PATCH，契約不變：開原生選單時建議 `auto_commit: on` 先 commit，再用一個 Edit 同時寫待決（`awaiting_user`）與 `menu_open`、自檢後立刻開選單（6.5.1～6.10.0 是兩步：在兩步之間作答時 BAT 看不到 `menu_open`，回答直接送進終端、選單卡住）；「加 `menu_open` 之後不自檢」的例外拿掉；Claude Code 選單每題的 `header` 寫題號（`U-n`，設了前綴寫 `XX-U-n`）。已驗證：BAT 安裝版的產出文件畫面、塔台檔 commit 的三種情境（6.9.0 的已知未驗 4～6）。未驗：新順序在真實 BAT 上的效果、Antigravity CLI `ask_question` 的題號欄位 |
| 6.10.0 MINOR | 12-11 | 工單的產出文件：工單 frontmatter 多一個選填鍵 `deliverables`，列出這張工單產出、要給人看的文件（`path` 必填；`summary`、`categories`、`series`、`version` 選填；每張最多 20 筆）；塔台在〈預期產出〉標「（給人看）」，Worker 收尾時只列有標記、存在的文件，照抄不自己加、每筆一句 `summary`；`ct-done` 補寫；塔台收單核對；歸檔原樣保留。`check-frontmatter.py` 加 `deliverables` 與提示 `deliverables-empty-list`。BAT 0.8.3-pre.2 起待辦分頁與指揮塔集中列出，舊 BAT 忽略。契約、設定鍵與命令都不變；沒有標記的工單零變化。由 6.10.0-pre.1 定稿：聯合驗收後修正五處 |
| 6.9.0 MINOR | 12-09 | `auto_commit` 也管塔台檔：`on` 時每次回覆結束前把這次寫過的塔台檔（狀態檔、決策日誌、塔台寫的工單等）commit 成一個 commit，只列這些路徑、不夾帶別人的變更，與產品小變動分成兩個 commit（產品先）；開原生選單的回覆在加 `menu_open` 之前 commit；`ask`（預設）、`off` 平日不逐次 commit，照收尾清單 C6；不是 git repo 略過，commit 失敗不重試、一行照實回報（產品檔與塔台檔各一行）；Codex 塔台 `on` 時小變動也要 commit。設定鍵、預設值、契約、命令都不變。由 6.9.0-pre.1 定稿：三種塔台自動驗收 16 次 |
| 6.8.1 | 12-09 | PATCH，行為不變：依實測改寫 6.8.0 的已知未驗——Antigravity CLI 塔台寫長形已實測通過（BAT 自動化兩輪）；同一則回覆混用改成「Codex 塔台偶爾漏寫前綴」；空清單 `[]` 實測 0／9。針對 Codex 漏寫的地方，`memory-protocol.md`〈專案前綴〉與 `SKILL.md` 補一句：工具呼叫之間的進度文字、收尾或總結句、決策日誌記回答的那一筆也寫長形。另記錄兩項 agy 塔台的觀察（沙箱可能擋 `--set-role`、`auto_commit: on` 時沒有 commit）。從 6.8.0 只換 skill 檔 |
| 6.8.0 MINOR | 12-08 | 待決、待執行編號顯示專案前綴：設了 `project-prefix`（例 `XX`）時，塔台給你看的文字寫 `XX-U-48`、`XX-A-3`（回覆最後一行、暫停訊息、選單題目、確認行、決策日誌記回答的那一筆、收尾清單）；狀態檔頂層多一行 `id_prefix`、`inbox_features` 多一個值 `prefix`，編號欄位照舊短形；回答長形（容錯 `XX-U48`、不分大小寫）與短形都收，別的專案的前綴不處理；跨專案引用寫 `XX-D<n>`、`XX-U-48`。`check-frontmatter.py` 加 `v2-id-prefix`、`v2-id-prefix-misplaced`、提示 `v2-id-prefix-ignored` 與空清單提示 `v2-empty-list`。BAT 0.8.2-pre.9 起待辦分頁也顯示長形，舊 BAT 顯示短形、照常能回答；已與 BAT 實機聯合驗收。契約 v2、設定鍵與命令都不變；沒設前綴的專案沒有任何變化。預覽版 6.8.0-pre.1 不計入 |
| 6.7.0 MINOR | 12-08 | BMAD v7 方法論轉接：內建 adapter `bmad7`（BMAD-METHOD v7，以 7.2.1 核對），與 v6 的 `bmad` 並列，預設仍 v6（`auto` 永遠不選 `bmad7`，要明寫 `methodology: bmad7`）；`auto` 遇到 v7 專案（含 v6→v7 遷移中）時該工單不帶方法論、警告一次；v7 的 build 停在 `built`，Worker 不寫 `done`，塔台收單後確認是 `built` 才回寫並只提交那個 plan；`blocked` 之後重派前塔台先清掉 blocked；派工的 ticket 參數寫 `ticket <ref>`；方法論契約仍 v1，只加選填欄位。收尾清單在不是 git repo 的專案改列寫過的塔台檔與驗證證據（仍擋住），專案收工流程是外層；決策編號三位以上。6.6.0 的自動換新與門檻提醒已實機驗證。契約 v2、`inbox_features`、BAT 最低版本、設定鍵與命令都不變。預覽版 6.7.0-pre.1～pre.4 不計入 |
| 6.6.0 MINOR | 12-07 | 塔台收尾清單 `*clear`：換新對話（`*clear`、「準備 clear」）或收工（「收工」「收尾」）前跑同一份清單，C0～C6 擋住（前置條件、子代理、決策與待決、交接回查正本、口頭偏好、狀態檔自檢、commit）、W1～W4 只提示，每項附證據，擋住項全過才說「可以 clear」「可以收工」；專案可在本地規則加「收尾檢查」項目。選用的 context 門檻提醒：讀 status line 寫的 `ctx-bridge/1` 用量檔，超過 `clear_threshold_pct`（預設 25）只建議換新（只有 Claude Code 塔台）。BAT 0.8.2-pre.5 起在 BAT 設定開啟時由 BAT 倒數換新，BAT 的門檻設定優先。契約 v2、`inbox_features`、其他功能的 BAT 最低版本都不變。預覽版 6.6.0-pre.1、pre.2 不計入 |
| 6.5.2 | 11-30 | 修兩個行為錯誤：寫入後自檢新增 `bad-indent`、`plain-key-suspicious`（只用標準函式庫時也擋得下 BAT 讀不到的壞 YAML）；Codex 塔台處理回答時建立決策日誌（寫進 `SKILL.md` 待決摘要）。依實測改寫：BAT 升級或「保留」接回後不必重新宣告塔台、Windows PowerShell 5.1 的實際症狀（BAT 0.8.2-pre.3 起修正）、面板派出的 Worker 帶塔台的模式（BAT 0.8.2-pre.3）、沒有模式時照 `ask` 預填通知、合併後直接手動清 worktree、派 yolo agy Worker 的權限提醒改成條件句、幾個選單細節。契約 v2、`inbox_features`、BAT 最低版本、設定鍵與命令都不變 |
| 6.5.1 | 11-30 | `menu_open` 的建議寫入順序改成兩步：先寫 `awaiting_user` 並自檢，再另寫 `menu_open`，下一個動作就開選單（寫完 `menu_open` 不再自檢；沒照做不算違規）；「同一次寫入」改說「最後一次寫入」；〈競態〉寫明 BAT 0.8.2-pre.1（預覽版，選用）起，選單開出來之前送出的回答在條件內先保留、等選單開出來再送。契約 v2、`inbox_features`、BAT 最低版本、設定鍵與命令都不變 |
| 6.5.0 MINOR | 11-30 | Antigravity CLI（`agy`）當 Worker 與塔台：塔台照舊 `--agent default` 派工，BAT 以 `agy --settings … -i "/ct-exec T####"` 開 Worker（信任只放命令列）；在 Antigravity CLI 分頁輸入 `/control-tower`（或 BAT「以塔台開啟 Antigravity」）就是 agy 塔台，宣告帶 `--agent antigravity`，有 `agent-menu: ok` 能力行才開 agy 的 `ask_question`，`User Skipped` 當成 Esc，塔台之間請你轉交；agy 端的 CT 裝在 `~/.gemini/config/skills/`；session id 先判定 runtime（Codex 也開始寫自己的 id）；受限 Worker 與面板「▶ 執行」、面板 `分頁標題` 的值。agy 要 BAT 0.8.1-pre.7 以上、面板派工要 0.8.1-pre.8；只用 Claude Code、Codex 時 BAT 需求不變，契約仍是 2。預覽版 6.5.0-pre.1、pre.2 不計入 |
| 6.4.0 MINOR | 11-28 | 選單開著時待辦分頁也能作答：塔台開暫停選單前在狀態檔寫 `menu_open`（選單裡的 `U-n`，緊接 `awaiting_user`，之後每次寫入都不寫），BAT 先關掉選單再送出回答；被 Esc 關掉的選單不重開、確認行之後提醒一次，新的待決只放新題，說「重問 U-n」才重開；同一則回覆混用選單與文字問的題時，文字題寫進選單第一題的題目；狀態檔能力旗標加 `menu`（契約仍是 2）；寫入後自檢另擋重複的鍵（`duplicate-key`）。選單交接要 BAT 0.8.1-pre.4 以上，複選畫面仍 0.8.0-pre.8、推薦標記與放棄控制項仍 0.8.0-pre.4、契約 v2 最低仍 0.8.0-pre.3。預覽版 6.4.0-pre.1、pre.2 不計入 |
| 6.3.0 MINOR | 11-27 | 待辦清單的多選與放棄只當原因：選項可以同時成立的塔台或 Worker 提問寫 `multi: true`，回答 `U-n：A、C`，多選題可以有多個推薦項；`U-n：放棄 <文字>` 的文字只當原因，新方向用自由回答；原生選單可複選；確認行逐筆、多個代號依選項順序，又開選單時寫進第一題題目開頭；狀態檔能力旗標加 `multi`（契約仍是 2）。複選畫面與待辦分頁的「其他」要 BAT 0.8.0-pre.8 以上，推薦標記與放棄控制項仍 0.8.0-pre.4、契約 v2 最低仍 0.8.0-pre.3。預覽版 6.3.0-pre.1～pre.3 不計入 |
| 6.2.0 MINOR | 11-26 | 待辦清單的推薦項與放棄：有推薦時選項排第一、標「（推薦）」並寫 `recommended`；`U-n：放棄`、`A-n：略過`（略過不是失敗）與一次列好幾個編號；狀態檔能力旗標 `inbox_features`（契約仍是 2）；塔台暫停改開原生選單（沿用 `interactive-prompts`）；新設定 `pending_reminder`（回應 GitHub issue #1）；斷點 A 與連續 FAILED／BLOCKED 的措辭釐清。推薦標記與放棄控制項要 BAT 0.8.0-pre.4 以上，契約 v2 最低仍 0.8.0-pre.3。預覽版 6.2.0-pre.1、pre.2 不計入 |
| 6.1.1 | 11-25 | 修正：設了 `CLAUDE_CONFIG_DIR` 時，收單的用量快照與 `*insights sessions`／`*insights tools` 的預設讀取位置改讀該目錄（沒設時不變，命令列給的位置優先）；契約 v2 規格補兩句（決策日誌還不存在時直接建立再記、`A-n：失敗` 與塔台複查不符時改發 `U-n`）。契約 v2 欄位、BAT 最低版本、設定鍵與命令都不變 |
| 6.1.0 MINOR | 11-25 | BAT ↔ CT 契約 v2：塔台把待你決定（`U-n`）、待你執行（`A-n`）、提醒寫進 `_tower-state.md` frontmatter，BAT 的「待辦」分頁唯讀顯示；一行回答（`U-3：B`、`A-2：完成`）、有項目時每次回覆的最後一行重列；開工時 `--set-role tower --bat-contract 2` 宣告，舊 BAT 只重送一次並印降級提示；新設定鍵 `user_inbox`。待辦分頁要 BAT 0.8.0-pre.3 以上，其他功能的 BAT 最低版本不變。預覽版 6.1.0-pre.1 不計入 |
| 6.0.2 | 11-25 | 長內容與含反斜線的內容改成先寫檔：回報用 Edit／Write 寫進工單，腳本、JSON、要送 stdin 的內容先寫檔再執行或以 `<` 送入（BAT `--ask`／`--answer` 也一樣），Python 一律 `python -X utf8 -I -B`；`*sync` 加第 6 步 frontmatter 自檢（只回報、不修、不阻擋）。BAT 塔台面板讀取契約 v1 不變，沒有新設定鍵或命令，BAT 最低版本不變 |
| 6.0.1 | 11-25 | 修正 CT 寫的 YAML frontmatter 可能讓外部讀者整份讀不到：含反斜線的值用單引號或正斜線、自由文字加引號，寫完用新的檢查腳本 `check-frontmatter.py` 自檢，解析失敗不 commit；能解析的舊檔不追改。BAT 塔台面板讀取契約 v1 不變，沒有新設定鍵或命令，BAT 最低版本不變 |
| 6.0.0 MAJOR | 11-07 | v6 第一個正式版，取代 5.15.0 成為穩定版：方法論轉接——工單的規劃、執行、審查、驗證、交付各層可以交給方法論 adapter（內建 `bmad`，官方外部 `ct-adapter-pstack` 選用），什麼都不設時與 5.x 相同；新增 9 個方法論設定鍵；BUG／PLAN／EXP 預設改開啟；`*insights sessions`（依工單彙總 token 用量）與 `*insights tools`（找出很少用到的工具，只建議）；塔台可以在 Worker 執行中補充工單；ECC Level 1 退場、mem0 要有例外紀錄才啟用；CT plugin 6.0.0 上架。BAT 最低版本不變。預發行版 6.0.0-pre.1～rc.1（14 個）不計入 |

:::

::: details 第八世代 v5.10–5.15：Workflow 規則層、重派前回收、狀態衛生、plugin marketplace 與批次提問（19 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 5.15.0 MINOR | 11-01 | yolo Worker 一次問多題時只叫醒塔台一次：前幾題 `--ask --no-pty-write` 只登記、只顯示提示，最後一題 `--ask --submit` 才叫醒塔台；塔台收到同一批的重複通知只做最少的檢查，已請你決定的題不重複提醒。一併修正兩個原本就有的問題：多題等待的租約逐題計算，斷點 A 改看通知字串結尾。BAT 最低版本不變（`--no-pty-write` 自 BAT 0.7.2-pre.4 列為正式契約），Worker 與塔台都更新才完全生效 |
| 5.14.4 | 10-30 | 規則修正：塔台找 bmad-guide 時先找自己所在 runtime 的安裝——本 runtime 的手動安裝 → 本 runtime 的 plugin → 另一個 runtime 的安裝（只拿來讀檔，第一次用到時註明一次），修正 Claude Code 與 Codex 裝法不同時讀到另一份的問題；Claude Code 的 plugin 位置只算一處（設了 `CLAUDE_CONFIG_DIR`／`CLAUDE_CODE_PLUGIN_CACHE_DIR` 時跟著搬）。BAT 介面不變，升級只換 skill 檔案 |
| 5.14.3 | 10-30 | 文件：寫明一個塔台管多個巢狀獨立 repo 的配置——工單集中在上層的個人塔台 repo，Worker 在上層執行，子 repo 用 `git -C` commit，不能用 worktree 隔離；附拋棄式目錄的實機驗證結果。落點檢查、派工命令與 BAT 介面不變，升級只換 skill 檔案 |
| 5.14.2 | 10-30 | 文件修正：Codex 搭配 BAT 派工改成依 BAT 版本——BAT 0.7.2-pre.1 起依 Codex 端的安裝方式送 `$ct-exec` 或 `$ct:ct-exec`，zip 與 plugin 都能接 BAT 派工，更舊的 BAT 仍用 zip；工單 ID 格式的範例表更正（前綴 4 字元是上限、合法）。派工命令不變，升級只換 skill 檔案 |
| 5.14.1 | 10-30 | 文件修正：塔台偵測得到 plugin 安裝的 bmad-guide（依序找手動安裝、Claude Code plugin、Codex plugin，並存時用手動那份），已安裝卻讀不到時提示一次；安裝說明補同一個 marketplace 的 `bmad-guide`；塔台端派工與回收範本改用完整工單 ID。BAT 介面不變，升級只換 skill 檔案 |
| 5.14.0 MINOR | 10-30 | 另提供 plugin marketplace 安裝（Claude Code、Codex），zip 手動安裝照舊：marketplace `control-tower`、plugin `ct`（8 個 skill）與 `ct-guide`，beta 不上架；從 zip 改用 plugin 要先移除手動安裝；Codex 搭配 BAT 派工繼續用 zip；plugin 安裝目錄也算 Layer 1。BAT 介面不變，升級只換 skill 檔案 |
| 5.13.1 | 10-30 | 文件修正：Worker 回報、通知與提問一律用含前綴的完整工單 ID，送出前和工單 `id` 比對；塔台收到漏了前綴的回報時能對到唯一一張；BAT 塔台面板讀取契約對齊 BAT 0.7.1-pre.9（讀不到時顯示「無法讀取」），400 KB 預算保留，升級只換 skill 檔案 |
| 5.13.0 MINOR | 10-29 | 狀態衛生與 BAT 塔台面板：BUG 結案判準與 `closed_reason`、`PARTIAL` 在塔台裁示當下收尾、`_tower-state.md` 機器可讀摘要、熱檔 400 KB 大小預算與決策日誌收斂；新增 3 個設定，升級無需遷移 |
| 5.12.8 | 10-27 | 文件修正：BMad 路由與工單規則裡 BMad-Method v6.11 前的舊名改成現行名稱；「用了 `bmad-create-story` 就不必另外審查」的說法改成看 `bmad-build` 的 Review Triage 有沒有跑，升級無需額外動作 |
| 5.12.7 | 10-27 | 文件修正：BAT／CT 環境偵測改成只列變數名稱、不輸出值，避免把範圍權杖印進對話紀錄；判讀邏輯不變，升級無需額外動作 |
| 5.12.6 | 10-25 | 文件修正：說明文字裡的範例名稱與路徑換成中性寫法，規則與行為不變，升級無需額外動作 |
| 5.12.5 | 10-23 | 文件補完：退役 `references/` 其餘三份 Worker 命令長版說明（`ct-done`、`ct-status`、`ct-evolve`），仍有效的規則補進各自的 `SKILL.md` 與 `self-learning-core.md`；`ct-status` 的 `INTERRUPTED` 歸「需要塔台判斷」 |
| 5.12.4 | 10-23 | 文件與發行物：退役 `references/ct-exec.md`（Worker 規則只以 `ct-exec/SKILL.md` 為準）；YOLO 計數器位置統一為 `## YOLO 歷程` › `### 計數器`；另出 8 個單一 skill zip，Guide zip 改成資料夾版面 |
| 5.12.3 | 10-23 | 文件修正：`--close-worker` 的最低 BAT 版本更正為 `>= 0.6.1-pre.4`；學習的置信度條件分成專案層與全域層 |
| 5.12.2 | 10-22 | 文件修正：收單回收的提示改成「約 N 秒後回收」，不寫成確定時間或「已關閉」 |
| 5.12.1 | 10-22 | 文件修正：`worker_close_delay` 的取消條件對齊 BAT，延遲期間的輸出不取消、只有使用者輸入會取消 |
| 5.12.0 MINOR | 10-22 | 重派前回收舊 Worker 分頁（`--close-worker … --delay-ms 0`），不論 exit code 都照常派工 |
| 5.11.0 MINOR | 10-20 | Workflow 精簡版：`workflow_integration` 設定、Worker 只在工單授權時呼叫 Workflow、預篩腳本與 `*insights workflow` |
| 5.10.0 MINOR | 10-20 | Workflow 規則層：`workflow-engine.md`、Workflow 適配度規則組、`ct-evolve --workflow` |

:::

::: details 第七世代 v5.2.4–5.9：BAT 0.7 委派——隔離、觀測、對話（17 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 5.9.0 MINOR | 10-18 | 跨 session 選收件人；MCP 加 `claudeSessionName`、`scope: towers`（BAT ≥ 0.7.1-pre.1） |
| 5.8.1 | 10-18 | BAT 版本佔位換成 `>= 0.7.0-pre.9`；yolo 提問的「提問時間」取自系統 |
| 5.8.0 MINOR | 10-18 | codex 分頁 OSC 7501：斷點 D 接受 `input`，`--wait-started` 對 codex 生效（BAT ≥ 0.7.0-pre.9） |
| 5.7.2 | 10-18 | 晚退回的題也加「通道」標記，塔台不再依賴 BAT 已結束題目的保留期 |
| 5.7.1 | 10-18 | 提問通道補洞六項：多題逐題判斷、「通道」標記、通知前自檢 |
| 5.7.0 MINOR | 10-18 | Worker 問塔台的 BAT 結構化通道：`--ask`／`--answer`、`bat_wait_question`（BAT ≥ 0.7.0-pre.7） |
| 5.6.1 | 10-18 | 實機驗收表外六項：答覆行比對、先 commit 後通知、分段工單的狀態判定 |
| 5.6.0 MINOR | 10-18 | Worker 啟動確認：`--wait-started`、exit `8` 不重派（BAT ≥ 0.7.0-pre.6） |
| 5.5.1 | 10-18 | 補上 BAT 版號 0.7.0-pre.5；yolo 下 Worker 的防護機制不再向使用者提問 |
| 5.5.0 MINOR | 10-18 | yolo 提問通道（Worker 問塔台、塔台代決）、斷點 D、`worker_question_timeout` |
| 5.4.0 MINOR | 10-18 | Worker 分頁回收後也能查 `--worktree-status`（BAT ≥ 0.7.0-pre.4） |
| 5.3.2 | 10-18 | `BAT_HELPER_LOG_DIR` 必須是絕對路徑；MCP 錯誤取不到 code 時改用 helper |
| 5.3.1 | 10-18 | helper 日誌的檔案位置；合併後整合 worktree 改用 `switch --detach` |
| 5.3.0 MINOR | 10-17 | worktree 隔離派工、合併工單、斷點 E、BAT MCP 唯讀通道（BAT ≥ 0.7.0-pre.2） |
| 5.2.6 | 10-17 | 安裝流程安全化：先暫存、複驗再替換，不先刪除已安裝的 skill |
| 5.2.5 | 10-17 | 對使用者用分頁標題描述分頁；Worker 分頁的面板顯示「不可派發」 |
| 5.2.4 | 10-17 | BAT 每分頁範圍權杖：塔台必須在非 Worker 分頁啟動（BAT ≥ 0.7.0-pre.1） |

:::

::: details 第六世代 v5.1–5.2：分頁生命週期（5 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 5.2.3 | 10-16 | 文件修正：`SKILL.md` 不再複述 `worker_auto_close` 的預設值 |
| 5.2.2 | 10-16 | 文件修正：路徑分隔符號、設定預設值改引用 `tower-config.md` |
| 5.2.1 | 10-16 | 所有 helper 改用 `BAT_HELPER_NODE`；塔台狀態面板定義 |
| 5.2.0 MINOR | 10-16 | 啟動時以 `--set-role tower` 宣告塔台分頁（BAT ≥ 0.6.1-pre.6） |
| 5.1.0 MINOR | 10-15 | `worker_auto_close`：收單後以 `--close-worker` 回收 Worker 分頁 |

:::

::: details 第五世代 v5.0：metadata 改版與治理收斂（10 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 5.0.9 | 10-04 | Layer 1 寫入規則擴及 `~/.codex/skills/` |
| 5.0.8 | 10-04 | 修正 15 項 drift，確認 5.0.3 刪除的機制不恢復 |
| 5.0.7 | 09-02 | Layer 1 寫入規則單一權威；安裝流程：備份、逐檔複驗、回退 |
| 5.0.6 | 09-02 | 工單 ID 格式單一權威，放行帶前綴的 ID；舊版 BAT 降級規則 |
| 5.0.5 | 09-01 | 落點檢查以 C-0 repo 身分為主；工單模板加 `repo` |
| 5.0.4 | 09-01 | `--cwd`、落點檢查、HANDOVER／ADVISORY 協調類型 |
| 5.0.3 | 07-04 | `SKILL.md` 路由器化（4,938 → 865 行）、Codex 相容、bmad-guide 外部化、證據分道 |
| 5.0.2 | 06-05 | `PARTIAL` 解除後補正為 `DONE`；派工與通知的環境變數需求拆開 |
| 5.0.1 | 05-07 | BAT 派工成功判讀規則（只信 exit code 與日誌） |
| 5.0.0 MAJOR | 04-28 | YAML frontmatter 成為工單 metadata 的事實來源 |

:::

::: details 第四世代 v4：流程平台、BAT、YOLO（11 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 4.4.1 | 04-25 | 文件化 Claude／Codex 雙 agent 支援 |
| 4.4.0 | 04-23 | `intervention_type`、`affects_files`、`memory_overrides`；`*evolve` 三區；`doctrine.md` |
| 4.3.3 | 04-22 | JetBrains Gateway Dev Container 偵測 |
| 4.3.2 | 04-20 | 終端偵測擴展：20 個環境變數、17 種開分頁指令、OSC 52 |
| 4.3.0 | 04-18 | Worker 無狀態化：改讀 `CT_MODE`／`CT_INTERACTIVE`；版號治理 |
| 4.2.2 | 04-18 | 派工加 `--workspace` |
| 4.2.1 | 04-18 | 區分 YOLO 斷點 C 與使用者中斷 |
| 4.2.0 | 04-18 | YOLO 自主模式：auto-session 第四階、3 個自動暫停斷點 |
| 4.1.0 | 04-17 | BAT 整合：跨分頁派工與 Worker 自動回報 |
| 4.0.1 | 04-15 | 啟動 Fast Path（約 20 次 → 約 3 次 tool call）、`*rescan` |
| 4.0.0 | 04-15 | 24 項功能：BUG／PLAN／EXP、歸檔、決策日誌、遷移引擎、研究型工單、Renew、Worker 護欄、Playbook |

:::

::: details 第三世代 v3：Skill 化與自我學習（8 版）

| 版本 | 日期 | 重點 |
|---|---|---|
| 3.6.1 | 04-10 | mem0 偵測改走 memsync CLI；Level 3 降為單向寫入同步 |
| 3.6.0 | 04-10 | DESIGN.md 視覺規範擷取（程式碼、URL 靜態、Chrome MCP） |
| 3.5.0 | 04-06 | `ct-fieldguide`：FIELDGUIDE 教戰手冊自動化 |
| 3.4.0 | 04-02 | 新手村教學模式、`ct-insights` 使用模式分析 |
| 3.3.0 | 03-31 | 三層資料架構；跨專案協調 LOCAL／COORDINATED／DELEGATE |
| 3.2.0 | 03-31 | `*config`、`*sync`、`*pause`、auto-session、選項式提問 |
| 3.1.0 | 03-30 | Worker 指令拆成獨立 skill，恢復 session 隔離；新增 `ct-help` |
| 3.0.0 | 03-30 | Skill 2.0 格式、四級能力、自我學習、`_tower-state.md`、多塔台 |

:::

::: details 第二世代 v2：工單指令集（1 版）與 v1

| 版本 | 日期 | 重點 |
|---|---|---|
| 2.1.1 | 03-28 | 檔案驅動工單、`/ct-exec`、`/ct-done`、`/ct-status`、Debug 三層防線 |
| v1（未列入 CHANGELOG） | 03-27 | `/control-tower` 斜線指令，在對話中產生工作指引包；當晚補上 mono-repo 多微應用模式 |

:::

## 延伸閱讀

- CT `CHANGELOG.md`（v2.1.1 至 v6.16.0；5.12.7～5.15.0 在 5.15.0 的 CHANGELOG）
- CT `version-governance.md` § 歷史版號表

資料來源：CT CHANGELOG 與開發紀錄。Portal 是摘要，不具權威；與 CT reference 有出入時，以 reference 為準。
