<script setup lang="ts">
// 演進史的九個世代：飛行進程條造型——左格是呼號（世代與版號範圍），右格是這一代的動作。
// 版數合計 96，等於 CHANGELOG 的正式版條目數（預發行版不計入）；v1 未編號、不在 CHANGELOG 內。
// 演進史只維護在 Portal（原 EVO 文件已刪除）：之後的版本照 CT CHANGELOG 補進最後一代或新世代（CT 每次發版都要同步更新 Portal）。
// 要改內容可傳 eras 覆蓋預設值。
interface Era {
  callsign: string
  range: string
  dates: string
  count: string
  theme: string
  what: string
}

const ERAS: Era[] = [
  {
    callsign: 'v1',
    range: '未編號',
    dates: '2026-03-27 → 03-28',
    count: '未列入 CHANGELOG',
    theme: '1 個斜線指令',
    what: '塔台在對話裡產生「工作指引包」，使用者自己複製到新 session 執行，做完再把摘要貼回塔台。'
  },
  {
    callsign: 'v2',
    range: '2.1.1',
    dates: '2026-03-28',
    count: '1 版',
    theme: '檔案驅動的工單',
    what: '工作指引改寫進 .md 工單檔；/ct-exec 跑完整生命週期，/ct-done 補救收尾，/ct-status 查狀態。Debug 三層防線與 Context 衛生在這時寫下。'
  },
  {
    callsign: 'v3',
    range: '3.0.0–3.6.1',
    dates: '03-30 → 04-10',
    count: '8 版',
    theme: 'Skill 化 · 會學習',
    what: '改成 SKILL.md 加按需載入的 references；加入四級能力、自我學習、跨 session 的塔台記憶，定出三層資料與跨專案協調。'
  },
  {
    callsign: 'v4',
    range: '4.0.0–4.4.1',
    dates: '04-15 → 04-25',
    count: '11 版',
    theme: '流程平台 · BAT · YOLO',
    what: 'BUG／PLAN／EXP 單據、歸檔、決策日誌、研究型工單與 Renew；4.1 接上 BAT，4.2 加入 yolo，4.3 讓 Worker 改讀塔台傳來的 CT_MODE。'
  },
  {
    callsign: 'v5.0',
    range: '5.0.0–5.0.9',
    dates: '04-28 → 10-04',
    count: '10 版',
    theme: 'Metadata 改版 · 治理收斂',
    what: '唯一一次主版號升級：工單 metadata 改以 YAML frontmatter 為事實來源。5.0.3 把 SKILL.md 改成路由器並相容 Codex，之後把散落的規則收斂成一處權威定義。'
  },
  {
    callsign: 'v5.1–5.2',
    range: '5.1.0–5.2.3',
    dates: '10-15 → 10-16',
    count: '5 版',
    theme: '分頁生命週期',
    what: '塔台開始管理 BAT 分頁本身：收單後回收 Worker 分頁、啟動時宣告自己是塔台。'
  },
  {
    callsign: 'v5.2.4–5.9',
    range: '5.2.4–5.9.0',
    dates: '10-17 → 10-18',
    count: '17 版',
    theme: 'BAT 0.7 委派 · 隔離、觀測、對話',
    what: 'BAT 先定介面、再委派 CT 寫規則：範圍權杖、worktree 隔離與合併工單、yolo Worker 改問塔台、斷點 D、Worker 啟動確認、跨 session 認出對方的塔台。'
  },
  {
    callsign: 'v5.10–5.15',
    range: '5.10.0–5.15.0',
    dates: '10-20 → 11-01',
    count: '19 版',
    theme: 'Workflow 規則層 · 重派前回收 · 狀態衛生 · plugin · 批次提問',
    what: '替 Workflow 工具在工單裡定位置：它是單張工單內的執行方式，要明文授權才能用；閘門 G2 沒過，範圍縮小。5.12 在重派前先回收舊 Worker 分頁。5.13 讓 BAT 指揮塔面板穩定讀得到 CT 寫的檔，並讓未結清單只留真的還要做的事；5.13.1 讓 Worker 的回報一律帶完整工單 ID，BAT 才對得上分頁。5.14 另提供 plugin marketplace 安裝，Claude Code 與 Codex 可以訂閱更新；5.14.1 讓塔台也偵測得到用 plugin 安裝的 bmad-guide；5.14.2 起，接 BAT 派工的 Codex 也能用 plugin 安裝（BAT 0.7.2-pre.1 起）；5.14.3 寫明一個塔台怎麼管多個巢狀的獨立 repo；5.14.4 讓塔台先找自己所在 agent 的 bmad-guide；5.15 讓 yolo Worker 一次問多題時只叫醒塔台一次。'
  },
  {
    callsign: 'v6',
    range: '6.0.0–6.16.0',
    dates: '11-07 → 12-30',
    count: '25 版',
    theme: '方法論轉接 · 待辦分頁 · Antigravity CLI · 收尾清單 · BMAD v7 · 題號前綴 · 塔台檔 commit · 產出文件 · 熱檔預算分級 · API 額度 Worker · 計價報告 · BMAD v7.3 · 熱區數量提醒 · 塔台讀取預算',
    what: '把「只認 BMad」換成可以抽換、分層疊加的方法論 adapter：工單的規劃、執行、審查、驗證、交付各層可以交給不同的方法論，BMad 是內建、預設的 adapter，什麼都不設時與 5.x 相同。同一版讓 BUG／PLAN／EXP 預設開啟、塔台看得到每張工單用了多少 token、找得出一直載入卻很少用到的工具，也能在 Worker 執行中補充工單。這些功能在 10-25 到 11-05 的 14 個預發行版裡逐版加入與修正。6.0.1 補上 frontmatter 的字串寫法與寫入後自檢，避免一個寫壞的值讓 BAT 面板整份讀不到；同一天的 6.0.2 把長內容與含反斜線的內容改成先寫檔再執行或送入，*sync 也加上只回報的 frontmatter 自檢。6.1.0 是 v6 的第一個 MINOR：塔台把要你決定、要你執行的事寫進狀態檔，BAT 的待辦分頁讀得到，有東西在等你時每次回覆的最後一行都重列；同一天的 6.1.1 讓用量快照在設了 CLAUDE_CONFIG_DIR 時讀得到紀錄。隔天的 6.2.0 讓待辦清單看得出塔台推薦哪個選項、也可以放棄或略過，塔台暫停改開原生選單，回覆結尾的提醒可以只在清單有變化時印。再隔天的 6.3.0 讓選項可以同時成立的題目一次選好幾個，放棄附的文字只當原因，塔台處理回答時逐筆回確認、又開選單時寫進題目。又隔一天的 6.4.0 讓塔台開著原生選單時也能在待辦分頁作答：BAT 先關掉選單再送出回答，被關掉的題不重開。兩天後的 6.5.0 讓 Antigravity CLI（agy）也能當 Worker 與塔台，並讓 session id 先判定自己是哪個 runtime；同一天的 6.5.1 縮短寫好 menu_open 到選單開出來的空窗，當晚的 6.5.2 修正聯合驗收找到的兩個行為錯誤：寫入後自檢放過的縮排錯誤、Codex 塔台沒有建立決策日誌。一週後的 6.6.0 加上塔台收尾清單 *clear：換新對話或收工前逐項查、補齊、commit，擋住項全過才說可以 clear，另有選用的 context 門檻提醒與 BAT 自動換新。隔天的 6.7.0 另內建 BMAD v7 的 adapter bmad7，與 v6 的 bmad 並列、預設仍是 v6，v7 的 built 由塔台收單後才回寫成 done。同一天的 6.8.0 讓設了 project-prefix 的專案，待決與待執行的編號在給人看的文字寫成 XX-U-48，機器欄位照舊短形，舊版 BAT 照常運作。隔天的 6.9.0 讓 auto_commit 也管塔台自己寫的檔：on 時每次回覆結束前只 commit 這次寫過的塔台檔，預設 ask 平日不變。兩天後的 6.10.0 讓工單可以列出給人看的產出文件 deliverables：Worker 收尾時寫、塔台收單時核對，BAT 集中列出，沒有標記的工單零變化；隔天的 6.10.1 讓開原生選單前的待決與 menu_open 改回同一筆寫入。6.11.0 讓熱檔大小預算依 BAT 回報的讀檔上限分兩級：有回報時預算是上限 × 0.75（4 MiB → 3 MiB），沒有時與 6.10.1 相同。三天後的 6.12.0 讓塔台在 BAT 允許、額度還有剩、工單又適合時，把小工單交給 BAT 用 claude -p 執行、扣 API 附送額度，BAT 拒絕或用完時改派訂閱；隔天的 6.12.1 在 *insights sessions 的價目表補上 Claude Opus 5.6、Sonnet 5.6 等新模型；兩天後的 6.13.0 讓 *insights sessions 列出未計價的模型、Haiku 5.5 依 prompt 長度分段計價，API 額度 Worker 的模型係數補上 Fable 與 Haiku；隔天的 6.14.0 跟上 BMAD-METHOD 7.3.0，bmad7 的執行層改派 Amelia，v6 的一張執行工單可以涵蓋多個 story；兩天後的 6.15.0 依公開 issue #3 的建議，熱區工單太多時在塔台開工與收尾提醒執行 *archive，熱區工單的數法與 ABANDONED 的歸檔一併修正；三天後的 6.16.0 讓塔台的狀態檔與決策日誌另有讀取預算，〈立即待辦〉的逐筆紀錄收工時封存，Worker 常問的兩類問題改成事先寫進工單或固定題型。'
  }
]

const props = defineProps<{ eras?: Era[] }>()
const list = props.eras ?? ERAS
</script>

<template>
  <ol class="tour-generations era-timeline" aria-label="CT 的世代">
    <li v-for="(era, i) in list" :key="era.callsign" :class="{ 'is-current': i === list.length - 1 }">
      <p class="tour-gen-name">
        {{ era.callsign }}<span v-if="i === list.length - 1" class="era-tag">目前</span>
        <small>{{ era.range }} · {{ era.dates }} · {{ era.count }}</small>
      </p>
      <p class="tour-gen-line"><b>主題</b><span>{{ era.theme }}</span></p>
      <p class="tour-gen-line"><b>動作</b><span>{{ era.what }}</span></p>
    </li>
  </ol>
</template>
