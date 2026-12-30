---
name: ct-help
description: "Control Tower help skill for explaining the Tower and Worker ecosystem, commands, prefixes, workflow, BAT and YOLO concepts, methodology adapters, state files, onboarding, and common confusion. Use when the user invokes $ct-help or /ct-help, is new to Control Tower, asks how to use ct-exec, ct-done, ct-status, ct-evolve, ct-fieldguide, or asks what a Tower command means."
---
<!-- ct-help-version: 6.16.0 -->

# ct-help

Explain Control Tower usage clearly without switching into Tower orchestration or Worker execution.

Arguments: `$ARGUMENTS`

## Response Style

- Use Traditional Chinese by default, including the short progress lines between tool calls.
- Keep command names, paths, env vars, statuses, and examples exact.
- Answer the user's immediate question first.
- Keep beginner explanations short and operational.
- Do not create or edit work orders; this is a help skill.

## Core Model

Control Tower separates coordination from execution:

- Tower session: understands goals, creates work orders, tracks state, receives reports, decides next work.
- Worker session: executes one work order, edits files, validates, commits when required, reports back.
- Files are the source of truth: work orders, Tower state, decisions, learnings, and generated indexes.

Common records:

- `_ct-workorders/T*.md`: work orders (v6.16.0+: prefixed `<PREFIX>-T*.md` too, work order bodies only; the count is defined only in `../control-tower/references/archive-system.md` § 熱區數量提醒 › `N` 怎麼數)
- `_ct-workorders/_tower-state.md`: Tower recovery state
- `_ct-workorders/_decision-log.md`: decisions
- `_ct-workorders/_learnings.md`: project learnings
- `_ct-workorders/_bug-tracker.md`: generated BUG index
- `_ct-workorders/_backlog.md`: generated PLAN index
- `~/.claude/control-tower-data/`: global Layer 2 knowledge and config

## Command Families

`/` or `$` skill commands load a dedicated skill. The call string depends on the agent and the install method (v6.0.0-beta.5+):
Claude Code uses `/ct-exec T####` for both the zip and the plugin install; Codex uses `$ct-exec T####` for the zip install and
`$ct:ct-exec T####` for the `ct` plugin install. BAT dispatch to Codex works with both installs on BAT `>= 0.7.2-pre.1` (BAT picks the
call string; v6.0.0-beta.6+), and only with the zip install on older BAT. The examples below use the
Codex zip-install form. The rule lives only in `../control-tower/references/auto-session.md` § 依安裝方式的 skill 呼叫字串; do not restate it.
Antigravity CLI (`agy`, CT 6.5.0+, as a Worker and as a Tower) uses `/ct-exec T####` and `/control-tower` like Claude Code, with the zip install in
`~/.gemini/config/skills/` (all 8 skills together; not `~/.agents/skills/`, which Codex reads too); see `../control-tower/references/auto-session.md` § Antigravity CLI Worker
and § Antigravity CLI 塔台. It needs BAT 0.8.1-pre.7 or later; dispatching an agy Worker with the BAT panel's "▶ 執行" button needs BAT 0.8.1-pre.8.
To open an agy Tower: on BAT 0.8.1-pre.7 or later, pick 「以塔台開啟 Antigravity」 in the new-tab menu (it starts `agy -i /control-tower`),
or open an Antigravity CLI tab by hand and type `/control-tower`.


- `$control-tower`: start or resume Tower.
- `$ct-exec T####`: execute one work order.
- `$ct-done T####`: remedial closeout.
- `$ct-status`: inspect work order state.
- `$ct-evolve`: distill learnings.
- `$ct-insights`: analyze usage patterns.
- `$ct-fieldguide`: generate or audit FIELDGUIDE/DESIGN guidance.
- `$ct-help`: explain usage.

`*` commands are Tower-internal:

- `*sync`: rebuild/compare Tower indexes and status.
- `*config`: view or change Tower settings.
  `auto_commit` (CT 6.9.0+): besides small direct changes it now covers the Tower's own files (state, decision log, the work
  orders it writes); `on` commits them at the end of every reply, `ask` (default) and `off` leave them for the `*clear`／收工 check
  (`../control-tower/references/tower-config.md` § `auto_commit` 與塔台檔).
- `*pause` / `*resume`: handle interruption.
- `*bug`, `*plan`, `*exp`: create structured records.
- `*archive`: move final records to cold storage. CT 6.15.0+: when the hot zone holds more than `archive_hint_threshold` work
  orders (default 300, `0` turns it off) and enough of them can be archived, the startup panel and the `*clear`／收工 check print one
  line suggesting `*archive`; it never runs it for you. This is separate from `auto_archive_prompt`, which only covers the end of `*sync`
  (`../control-tower/references/archive-system.md` § 熱區數量提醒).
- `*evolve`, `*insights`, `*fieldguide`: Tower-local lightweight operations (`*insights sessions`: see Session Usage And Evidence).
- `*import`, `*onboard`, `*rescan`: setup and maintenance.
- `*clear` (CT 6.6.0+): the wrap-up checklist before starting a new conversation; saying 「收工」 or 「收尾」 runs the same checklist
  and ends with 「可以收工」 instead of the `/clear` lines. The Tower says 「可以 clear」 only when every blocking check passed
  (`../control-tower/references/session-wrapup.md`).
  Claude Code Towers only: when your status line writes the `ctx-bridge/1` file, the Tower also suggests a new conversation
  once usage passes `clear_threshold_pct` (default 25; BAT's threshold wins when BAT reports one; `0` turns it off). It only suggests;
  you still say `*clear` (same file, § context 門檻提醒).

Explain that `*` commands only make sense inside an active Tower session.

## Typical Workflow

```text
1. Start Tower: $control-tower
2. Discuss or select work
3. Tower creates or dispatches T####
4. Worker runs: $ct-exec T#### (call string per agent and install method: see Command Families;
   an Antigravity CLI Worker runs /ct-exec T####, CT 6.5.0+)
5. Worker reports and commits when required
6. Tower receives "T#### 完成" or related status
7. Tower updates state and chooses next action
```

For interrupted work:

```text
1. Run $ct-status to inspect state
2. Use $ct-exec T#### to resume scoped work, or $ct-done T#### to repair closeout (call strings: see Command Families)
3. Return exact completion message to Tower
```

## Status Words

- `DONE`: scoped work complete.
- `FIXED`: bug implementation complete and awaiting verification.
- `PARTIAL`: some gates passed but scoped work remains incomplete.
- `BLOCKED`: needs external input or environment.
- `FAILED`: attempted path did not meet objective.
- `ABANDONED` / `DROPPED` / `WONTFIX`: intentionally retired or rejected.

Emphasize that `PARTIAL` can later be corrected when a blocker is resolved.

## BAT And YOLO

BAT can dispatch Worker terminals and notify Tower automatically.

Key concepts:

- Tower dispatch uses `BAT_TERMINAL_ID` with `bat-terminal.mjs --notify-id`.
- Worker notify receives `BAT_TOWER_TERMINAL_ID` and calls `bat-notify.mjs`.
- `CT_MODE=on` pre-fills Tower; `CT_MODE=yolo` may auto-submit with `--submit`.
- Under `CT_MODE=yolo` (v5.5.0+) a Worker asks Tower, not the user (`T#### 提問`, answered in the work order); breakpoint D tells the user when a Worker tab is `blocked` waiting for them. See `../control-tower/references/yolo-mode.md`.
- `BAT_TOWER_TERMINAL_ID` is not required in Tower before dispatch.
- If helper shells cannot see `BAT_*`, native PowerShell may still see them; avoid false non-BAT conclusions. Check names only (bash: `compgen -e | grep -E '^(BAT|CT)_' | sort`), never print the values, and read each named exception with its own command (`control-tower/references/auto-session.md` § BAT 內部終端路由 › 偵測條件).

## 與 BAT 協作（Working With BAT, v6.1.0+）

Summaries only; the CT rules live in `../control-tower/references/memory-protocol.md` § 契約 v2 欄位 (fields, answers) and
`../control-tower/references/auto-session.md` § 塔台分頁角色宣告 (startup declaration, `hooks:` hints). BAT's own install steps are in BAT's docs.

- **What contract v2 is**: an agreement between Better Agent Terminal (BAT) and CT. CT writes whatever needs the user into the frontmatter of
  `_ct-workorders/_tower-state.md`; BAT shows it read-only in its right-side 「待辦」 (inbox) tab, so a question from the Tower is not lost
  when later turns scroll it away. At startup the Tower tells BAT it speaks contract v2 (`--set-role tower --bat-contract 2`); BAT turns its new
  features on for that Tower tab only when both sides are v2.
- **What the inbox tab shows**: 「待你決定」 (decisions the Tower stopped for, numbered `U-n`, with their options), 「待你執行」 (things only you
  can do, such as an on-device check or a command to run, numbered `A-n`), reminders that are due, and the work orders marked ⏸ while they
  wait for you. BAT never edits CT files; an item that disappears is done.
- **How to answer** (type it in the Tower tab, or use BAT's answer box, which sends the same line): `U-3：B` (an option code) or
  `U-3：<your own words>`; `A-2：完成`; `A-2：失敗 <what went wrong>`. Full-width `：` and `:` both work. The Tower replies with one
  confirmation line per answer, for example 「U-3 已收到：B → 恢復 T0123」 (CT 6.3.0+: in the same reply; when that reply opens a new
  menu, the confirmations start the menu's first question, after 「剛才的回答：」).
- **Recommended option** (CT 6.2.0+): when the Tower has a recommendation it lists that option first and ends its text with 「（推薦）」,
  in the terminal and in the file; BAT 0.8.0-pre.4 or later also shows a marker and selects it by default. No recommendation, no mark.
- **Dropping items** (CT 6.2.0+): `U-3：放棄` drops a decision, `A-2：略過` drops a to-do; words after it are the reason
  (`U-3：放棄 規格還沒定`). Several at once: `U-1、U-3：放棄 <reason>`. The Tower applies no option, removes the items, keeps the
  work order paused, and logs one decision; it waits for your next instruction instead of asking again.
  CT 6.3.0+: the words after 「放棄」 are **only a reason** — the Tower logs them and does not act on them, even when they read like an
  instruction (it says so in its confirmation line). To give a new direction, answer in your own words instead: `U-3：改做 X` (BAT's
  「其他」 box, the menu's "Other", or typing in the terminal). CT 6.2.x still acted on those words. 「略過」 is not
  「失敗」: no BUG is opened and the check is logged as not verified. Wildcards and ranges (`U-*`, `U-1～U-5`) are not accepted.
  BAT 0.8.0-pre.4 or later adds buttons for this, batch ticks and 「全部放棄」.
- **Pauses as a menu** (CT 6.2.0+): when the Tower stops for your decision (a breakpoint, the merge check, a Worker question passed to you,
  or its own question) it first writes the `U-n` item and then opens Claude Code's own option menu, recommended option first. When the
  question has 1 to 3 options the menu always ends with 「放棄（停下等新方向）」; with 4 options there is no room, so type 「放棄」 in "Other".
  "Other" takes free text, and text starting with 「放棄」 drops the item. A free-answer question (no options) is asked as text, because
  the menu needs at least 2 choices. Pressing Esc closes the menu and ends the Tower's turn: the item stays open, and the Tower's next
  reply reminds you which menus were closed; the next pause still opens a menu.
  **Antigravity CLI Tower** (CT 6.5.0+): its menu is agy's own `ask_question`, opened only when BAT told the Tower at
  startup that it can hand your inbox answers over to that menu (the startup declaration printed `agent-menu: ok`); otherwise the
  pause is plain text. Esc in agy does not end the turn by itself (agy gets 「User Skipped」), so the Tower treats it as Esc: it makes no
  decision for that question, does not reopen the menu or ask again in text, and ends its turn briefly; you answer later in the inbox
  tab or the terminal. With `agent-menu: ok`, a multi-choice question is an agy multi-select menu too (no drop choice: type 「放棄」
  in "Other"); without that line it is plain text.
  The item is still in the inbox and `U-n：…` typed in the terminal or sent from BAT still counts. The same setting as requirement
  questions controls it: `*config interactive-prompts off` gives the plain text pause of 6.1.x. The Tower falls back to text by itself
  on Codex (no menu) and in a BAT tab whose startup check did not report contract v2, because only such a BAT holds a Worker's Enter
  while the menu is open (otherwise that Enter could pick an option for you). For an agy Tower the same reason means: when BAT does not
  support an agy Tower, do not run it in yolo, because a Worker's Enter could answer agy's permission prompt; the Tower prints a warning.
- **Multi-choice** (CT 6.3.0+): when several options can all be true at once, the Tower may mark a question it or a Worker asked as
  multi-choice; breakpoint pauses are always single-choice. Answer with several codes: `U-3：A、C` (`、`, `,`, `，` or a space between
  them; repeats are ignored; the Tower lists them back in the options' order, recommended first). One code is a single choice; anything that is not all codes counts as your own words. Several options may be
  marked 「（推薦）」. The menu lets you tick several and has no drop choice: type 「放棄」 in "Other" to drop it (the ticks are then not
  applied); other words in "Other" make the whole answer free text, recorded together with the ticks. As text, the pause adds the line
  「可複選：回 `U-n：A、C`」. BAT 0.8.0-pre.8 or later draws ticks in the inbox tab.
- **Answering in the inbox tab while a menu is open** (CT 6.4.0+, with BAT 0.8.1-pre.4 or later): you can answer in BAT's inbox tab
  even while the Tower's menu is open. BAT closes the menu and then sends your answer. The other questions in that closed menu are not
  asked again in a menu: they stay open, and you answer them in the inbox tab or the terminal. A new pending item still gets its own menu,
  with only the new questions. Say 「重問 U-n」 if you want the closed questions back in a menu. Before opening a menu the Tower writes
  `menu_open` (which `U-n` are in it) so BAT knows the answer belongs to that menu.
- **Mixing versions**: CT 6.2.0 with an older BAT (0.8.0-pre.3) still shows the inbox tab; there is no marker or drop button, but the
  recommended option is first with 「（推薦）」 and typing `U-n：放棄` in the free-answer box works. A newer BAT with CT 6.1.x shows neither
  feature; everything else works as before. The contract stays v2 (`bat_contract: 2`); CT 6.2.0 adds `inbox_features` to tell BAT.
  CT 6.3.0 adds `multi` to `inbox_features`: with a BAT older than 0.8.0-pre.8 the question shows as single-choice, and typing
  `U-n：A、C` in the free-answer box still works; BAT 0.8.0-pre.8 or later with CT 6.2.x shows no ticks.
  CT 6.4.0 adds `menu` to `inbox_features` and writes `menu_open`: an older BAT ignores both and keeps working as before; BAT
  0.8.1-pre.4 or later with CT 6.3.x or older falls back to its own default for answering while a menu is open.
  **A new BAT (0.8.1-pre.4 or later) with a CT 6.3.x Tower**: the questions left unanswered in a closed menu may be reopened by the 6.3.x
  Tower as a new menu, so when you answer them one by one from the inbox tab, each one costs one more Esc that BAT presses for you;
  CT 6.4.0 does not reopen them.
  **A new BAT with a CT 6.2.x Tower**: the 6.2.x Tower may decide on its own to open its native menu as multi-choice, but it does not write
  `multi` into the file, so BAT shows the question as single-choice, and 6.2.x reads a multi-choice answer as your own words (it never
  applies the wrong option; it just takes one more round to agree). To use multi-choice, upgrade the Tower to CT 6.3.0.
- **Any terminal**: while something waits for you, every Tower reply ends with one line such as
  `⏸ 待你決定：U-3（T0123）；🙋 待你執行：A-2（…）`. This works without BAT and with an old BAT. If that line feels noisy,
  `*config pending_reminder on-change` (CT 6.2.0+, add `--save project` to keep it) prints it only in the first reply of a session, when
  a new item is added, when you ask what is pending, and after you close a pause menu with Esc.
- **Not writing the lists**: `*config user_inbox off` (add `--save project` to keep it) stops CT from writing the decision and to-do lists into
  the file; the reply-end line still appears.
- **Project prefix on pending numbers** (CT 6.8.0+): with several projects open it is hard to tell whose `U-48` is
  whose. Set a project prefix (`*config project-prefix XX --save project`, 2–4 capital letters; new work order IDs then carry it too, as
  `XX-T0510`) and the Tower writes pending numbers as `XX-U-48` / `XX-A-3` in every reply-end line, pause message, menu question and
  confirmation line. Answer either way: `XX-U-48：A`, `XX-U48：A` and plain `U-48：A` all work; an answer with another project's prefix
  (`YY-U-48：A`) is not handled, and the Tower says so in one line. The file keeps the short numbers and adds one line `id_prefix: "XX"`, so
  an older BAT keeps working and shows `U-48`; BAT 0.8.2-pre.9 or later shows `XX-U-48` in the inbox tab. Decision numbers stay
  `D978`; when another project refers to them it writes `XX-D978`. Without a prefix nothing you see changes.
- **Two kinds of hooks, not the same thing**:
  - BAT's hooks report to BAT what the Tower's Claude is doing (turn ended, waiting on a dialog, the last message for the turn cards).
    BAT adds them by itself to the Claude tabs it opens. You need BAT's optional `bat-hooks` plugin only when you start `claude` by hand in a
    shell tab, put `--settings` in the agent's custom arguments, or turned off BAT MCP in BAT's Settings. At startup the Tower prints one line
    when BAT reports `hooks: none (<reason>)`, with what to do.
  - An Antigravity CLI Tower (CT 6.5.0+) gets its BAT reports from BAT's optional agy plugin instead; at startup the
    Tower prints one line when that plugin is missing or outdated, or when the BAT is too old to report agy hooks at all.
  - CT's own hooks are a separate matter and not part of contract v2.
  - CT never installs a plugin for you and never changes your claude settings.
- **New conversation for the Tower** (CT 6.6.0+, BAT 0.8.2-pre.5 or later with the feature turned on in BAT settings): when BAT supports automatic new conversations, `*clear` hands the switch to BAT
  once every check passes: BAT counts down and then starts the new conversation; typing anything in the Tower tab or pressing the cancel button on the
  countdown banner cancels it (typing after `/clear` has been sent does not).
  Otherwise the Tower prints the lines to type yourself (`/clear`, then `/control-tower`).
- **Messages between Towers**: only a Claude Code Tower can message another project's Tower across sessions. Codex and Antigravity CLI
  Towers write the reply file (`_reply-*.md`) in their own repo for you to forward, and a Claude Code Tower cannot find an agy Tower by
  name either (agy tabs have no session name), so it does the same. CT never asks you to `/rename` an agy session.
- **Versions**: both sides must be new enough — BAT 0.8.0-pre.3 or later and CT 6.1.0 or later. If either side is
  older, BAT's inbox tab says which version is needed and stays off; an old BAT simply has no inbox tab, and the Tower prints one fallback
  line at startup and keeps working. The recommended marker and the drop controls need BAT 0.8.0-pre.4 or later and CT 6.2.0 or later.
  Multi-choice ticks need BAT 0.8.0-pre.8 or later and CT 6.3.0 or later; "drop words are only a reason" is CT 6.3.0 or later.
  Answering in the inbox tab while a menu is open, with the menu's other questions not reopened, needs CT 6.4.0 or later and BAT
  0.8.1-pre.4 or later. BAT 0.8.2-pre.1 (optional): an inbox answer sent in the seconds before the Tower's menu appears is held until
  the menu opens, then sent (CT 6.5.1 documents it); with an older BAT that answer arrives as a queued message and still counts as your answer.
  BAT 0.8.2-pre.3 (CT 6.5.2 documents it): a Worker started from BAT's panel "▶ 執行" and bound to the one declared Tower gets that Tower's
  mode, so under yolo its completion message is sent to the Tower by itself (older BAT: the message is only prefilled, press Enter in the
  Tower tab); and an agy Worker can be dispatched from a Windows PowerShell 5.1 tab (older BAT: agy exits at once with
  `--settings must be a JSON object…`, so use pwsh 7 or Git Bash for that tab). After a BAT restart or upgrade that reattaches the same
  Tower (BAT 0.8.1-pre.1 or later; upgrade reattach 0.8.2-pre.2 or later), you do not need to run `/control-tower` again.
  BAT 0.8.2-pre.5 or later with CT 6.6.0 or later: after `*clear` passes, BAT can start the new conversation for a Claude Code Tower
  (turn it on in BAT settings), and BAT's context threshold setting replaces CT's `clear_threshold_pct` (except `0`). Older BAT: you type
  `/clear` and `/control-tower` yourself, and CT's own threshold is used.
  BAT 0.8.2-pre.9 or later with CT 6.8.0 or later: with a project prefix set, the inbox tab shows `XX-U-48`; an older BAT shows `U-48`
  and answering works the same (the answer BAT sends is `U-48：A` either way).

## API-Credit Workers (v6.12.0+)

Summaries only; answer details from the authority sections named here, not from memory.

- What it is: some plans come with monthly API credits that cover non-interactive `claude -p` runs but not interactive Claude Code. With a BAT
  that supports it (0.8.4-pre.6 or later), the Tower can send a small work order to an "API credit" Worker tab where BAT runs `claude -p "/ct-exec T####"` with the
  API key BAT stores (CT never stores or reads the key). Everything else stays a normal subscription Worker.
- How to turn it on: open BAT's settings and switch on its automatic API-credit option (off by default). That is the only switch to flip:
  CT's `api_credit_worker` defaults to `auto`, which follows BAT's switch. To keep one project off API credit, set
  `*config api_credit_worker off --save project`; `ask` asks once per Tower session. Values: `../control-tower/references/tower-config.md` § `api_credit_worker`.
- Which work orders: small ones only (merge chores, docs, `sizing: S` implementation or bug fixes; `sizing: M` near the end of the credit period),
  never research, verification, Workflow or Renew, and only when BAT's estimate of the remaining credit covers this work order's cap. The
  decision table and the cap per type live in `../control-tower/references/auto-session.md` § API 額度 Worker.
- If it fails: BAT refusing the dispatch, or an API Worker running out of credit, budget or turns, makes the Tower redispatch the work order
  once as a subscription Worker (automatic in yolo). Cost per work order: the Tower writes BAT's final estimate into `api_cost_usd` at closeout.
- Old BAT (no `apiCreditWorker` in `bat_whoami`): nothing changes; every Worker is a subscription Worker.

## Claude Code Workflow (v5.11.0+)

- Workflow is how a Worker may run one work order with several sub-agents; it is not CT's orchestration layer.
- Workflow exists only in Claude Code: Codex and Antigravity CLI Towers and Workers never run it, and a work order that authorizes it is
  dispatched to a Claude Code Worker (`--agent claude-cli`); `workflow_integration` does not apply to an agy Tower.
- Worried about tokens? `*config workflow_integration off` stops Tower from suggesting or authorizing Workflow for this session;
  add `--save project` or `--save global` to keep it. Values and default: `../control-tower/references/tower-config.md` § 可用選項.
- A Worker calls the Workflow tool only when its work order authorizes it, and records any sub-agents it starts itself
  (`../ct-exec/SKILL.md` § Workflow And Sub-Agents).
- `*insights workflow [T#### …]` lists exclusion-gate results and hints with evidence locations; it never marks work orders.
- Named workflows stay at 🔵 for now (gate G2 not passed); see `../control-tower/references/workflow-engine.md` § 現況：G2 未通過.

## Session Usage And Evidence (v6.0.0-beta.10+)

Summaries only; answer details from the authority sections named here, not from memory.

- `*insights sessions [T#### …]` (Tower command): how many tokens, tool calls and failures each work order used, read from Claude Code's
  local session logs; with ids it lists only those work orders. Claude Code only (no Codex, Copilot or Antigravity CLI; agy Towers and
  Workers are not counted, though their work orders still record `session_ids`). Tower usage is listed separately and
  never split across work orders. Cost is an estimate (equivalent API price), for trends and comparison, not a bill. No session logs (new
  machine, logs cleaned up, not Claude Code) → it says "資料不可用" and nothing else is blocked. Authority:
  `../ct-insights/references/analysis-rules.md` § Session 用量統計. v6.0.0-beta.12+: skill counts include slash commands, and agent types
  (`subagent_type`) are counted too.
- `*insights tools [--all-projects] [--keep …]` (Tower command, v6.0.0-beta.12+): which skills, plugins, MCP servers, agent types and built-in
  tools are always loaded but rarely used, from the same session logs. It only suggests and never changes a setting: each item says which
  layer to change it at (project, user, claude.ai account) and which key or interface, and a change takes effect in a new session. Items a
  work order type uses are not suggested; built-in tools such as `Artifact` go to a "needs your decision" list. No suggestions for
  Antigravity CLI. Authority:
  `../ct-insights/references/analysis-rules.md` § 工具清單建議.
- `/ct-evolve --facts-from <snapshot or facts file>`: feeds the candidate facts produced from those numbers into the normal learning flow.
  It only marks candidates (🔵, at most 🟡); promotion still goes through the usual gate and user approval, and it never edits work orders.
  Authority: `../ct-evolve/SKILL.md` § Session Evidence.

## Methodology Adapters (v6.0.0+)

Methodology adapters are part of the stable line since 6.0.0, which replaces 5.15.0 (they were a pre-release from 6.0.0-pre.1 through 6.0.0-rc.1). The contract is defined once in
`../control-tower/references/methodology-adapters.md`; the config keys are registered in `../control-tower/references/tower-config.md`
§ 可用選項 and § 方法論設定鍵. Answer from those files; do not restate values or rules from memory.

- What an adapter is: a YAML description file that tells Tower where a methodology (for example BMAD) lives, which of the five layers
  (`planning`, `execution`, `review`, `verification`, `delivery`) it handles, and which workflow fits each kind of request. It is data, not
  code. Tower still owns the work order lifecycle; the methodology only shapes how a Worker does the work inside one work order. BMAD is the
  built-in adapter.
- Nothing to do by default: with no `methodology*` key anywhere, `methodology` is `auto` and Tower behaves exactly as in v5.12.6.
- See the current setting: `*config methodology` inside a Tower session (value, source, and what `auto`/`inherit` resolve to); `*config`
  lists every option.
- Swap the main methodology: `*config methodology <adapter id>` for this session, plus `--save project` or `--save global` to keep it;
  `none` turns methodology routing off. `*onboard` also asks this (`../control-tower/references/onboarding.md` 主題 5).
- Mix methodologies by layer: `*config methodology_<layer> <adapter id>`; layers left at `inherit` follow the main methodology.
  Swapping the review layer loses review steps built into the other methodology's execution flow, and Tower says so when it dispatches.
- One work order only: tell Tower "use <adapter id> for this one" (every layer except delivery), or "use <adapter id> for <layer> in this
  one" (that layer only); Tower records it in that work order and does not change any config file.
- The delivery layer (PR, release, deploy) is never handed to a methodology by default, not even by "use X for this one": say it
  explicitly, for example "use <adapter id> for delivery in this one".
- Workers do not read these keys; the resolved choice is written into the work order, and the Worker carries it as
  `../ct-exec/SKILL.md` § Methodology says (CT rules first; any methodology skill a Worker calls is recorded in the report).
- A methodology that injects instructions at session start (for example pstack): Tower adds a `### 方法論邊界` section to the work
  order by default (`methodology_guard: warn`); `block` refuses to dispatch instead. See `methodology-adapters.md` § 與 hook／session 路由的相處規則.
- BMAD v7 (v6.7.0+): a second built-in adapter `bmad7` (guide skill `bmad7-guide`) sits beside the v6 `bmad`. The default
  stays v6: `auto` never picks `bmad7`, so a v7 project sets `*config methodology bmad7 --save project`. If `auto` meets a repo that looks
  like v7 (or is midway from v6 to v7), Tower warns once and runs that work order without a methodology. v7 builds stop at `built`; the Worker never writes `done`,
  and Tower writes it back after accepting the work order. Rules: `methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存.

## User Guidance Patterns

If the user asks "what should I type?", give the exact command.

If the user asks "where is the record?", name the file and its role.

If the user asks "is it done?", explain which evidence lane is proven: source, test, runtime, deploy, release, or customer confirmation.

If the user is new, explain only the next two or three actions rather than the whole ecosystem.

## Reference Routing

Use these only when needed:

- `../control-tower/SKILL.md`: current Tower startup and command routing.
- `../control-tower/references/tower-config.md`: settings and help topics.
- `../control-tower/references/work-order-system.md`: work order lifecycle.
- `../control-tower/references/auto-session.md`: terminal/BAT dispatch.
- `../control-tower/references/yolo-mode.md`: YOLO mode.
- `../control-tower/references/archive-system.md`: archive behavior.
- `../control-tower/references/bug-plan-system.md`: BUG/PLAN/EXP records.
- `../control-tower/references/methodology-adapters.md`: methodology adapters (v6.0.0+).
