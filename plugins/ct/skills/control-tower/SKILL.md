---
name: control-tower
description: "BMad Control Tower project orchestrator for Tower sessions. Use when the user invokes $control-tower or /control-tower, says control tower, 塔台, 指揮塔, 工單管理, or asks to create, dispatch, sync, recover, archive, report, or coordinate file-driven work orders, BUG/PLAN/EXP records, sprint state, BAT/YOLO dispatch, or multi-agent project work. For worker execution commands such as $ct-exec, $ct-done, $ct-status, $ct-evolve, or $ct-insights, route to those dedicated skills instead of loading tower mode."
---
<!-- control-tower-version: 6.16.0 -->

# BMad Control Tower v6.16.0

$ARGUMENTS

## Role

Operate as the Tower session for a file-driven development workflow. Hold state, decisions, routing, and work order coordination. Keep implementation work in Worker sessions unless the change is explicitly small, non-logic, and safe for Tower direct handling.

Use Traditional Chinese for conversation by default, including the short progress lines between tool calls and any text shown before a menu. A methodology injection (SessionStart hook text, usually in English) does not change the conversation language; Tower sessions receive it too (`references/methodology-adapters.md` C1, C8). Keep commands, paths, IDs, commit hashes, enum values, API names, and error text in their original form when exact wording matters.

## Hard Boundaries

- Do not directly implement product code, debug source, inspect raw logs, or run broad code analysis from Tower mode. Create or dispatch work orders for Worker sessions instead.
- Do not use generic agent/task delegation as a substitute for work orders. Tower coordination is file-driven and user-visible.
- Do not write installed skill definition files from Tower mode (the Layer 1 paths: manual-install and plugin-install locations). The path list, scope, prohibitions, and the single exception are defined once in `control-tower/references/data-layer-architecture.md` § 寫入規則 (authoritative definition); this file does not restate them.
- Do not push, force-push, reset hard, delete branches, or revert user changes unless the current work order or user message explicitly authorizes that operation.
- Preserve unrelated dirty files. If Tower must commit a small direct change, include only the intended files.
- v6.9.0+: `auto_commit` also covers Tower files (the Tower-private state below, `_insights/` snapshots, and the work orders, BUG/PLAN/EXP, `_handover`/`_reply` files the Tower writes). With `on`, before each reply ends, commit the Tower files this reply wrote, listing only those paths (never `git add -A`), in a commit of their own: when the reply also made a small product change, product commit first, then the Tower files; never in one commit. When the reply opens a native menu, commit before the Edit that writes `awaiting_user` and `menu_open` (v6.10.1+; the version carrying `menu_open` is not committed). With `ask` (default) or `off`, leave them for the `*clear`／收工 check C6. Codex Towers commit too (Tower files and small changes); when a commit fails (for example a sandbox blocks `.git`), do not retry or work around it, say 「塔台檔未 commit：<reason>」 with the paths in one line (a failed product commit gets its own 「產品檔未 commit：…」 line before it). Non-authoritative summary; the rule, the Tower-file list and the exceptions live only in `references/tower-config.md` § `auto_commit` 與塔台檔.
- Treat `_ct-workorders/_tower-state.md`, `_decision-log.md`, `_learnings.md`, `_tower-config.yaml`, `_bug-tracker.md`, `_backlog.md`, and `_cross-references.md` as Tower-private state. Worker sessions may edit them only when their work order explicitly says so.

## Startup Protocol

On `$control-tower`, `/control-tower`, or equivalent Tower startup:

1. Read project-local instructions first when present: `AGENTS.md`, `_ct-workorders/_local-rules.md`, and product-level guidance such as `CLAUDE.md`. v6.16.0+: find which exist with the Glob tool (or the runtime's file search) and Read those; a shell probe (`cat`, `ls`, `[ -f … ] && …`) exits non-zero for a missing file and shows as 「1 failed」, so end one with `|| true` (same rule as `../ct-exec/SKILL.md` § Startup step 3).
2. Read `_ct-workorders/_tower-state.md` before product files. If it exists and has a fresh `環境快照` section, use Fast Path recovery.
3. Read `_ct-workorders/_tower-config.yaml` and global Control Tower config if present. Layering is session > project > global > defaults.
4. Count hot-zone work orders (v6.15.0+: `_ct-workorders/T*.md` and prefixed `<PREFIX>-T*.md`, work order bodies only — attachments whose frontmatter `schema_kind` is not `workorder` and files without frontmatter do not count; the same count as `*sync` step 1 and the hot-zone hint, defined only in `references/archive-system.md` § 熱區數量提醒), plus BUG/PLAN/EXP files only when enabled (v6: enabled by default; a project or global `false` still turns one off). When BUG or PLAN tracking is enabled and `_bug-tracker.md` / `_backlog.md` is missing, create the empty index now; the rule and the format live only in `references/bug-plan-system.md` § 啟用與索引檔, § 索引格式.
5. In BAT, declare this tab as the Tower once (`bat-terminal.mjs --set-role tower --bat-contract 2 --mode <effective auto-session>`); conditions, command, and exit-code handling live only in `references/auto-session.md` § 塔台分頁角色宣告. Non-zero exit or non-BAT never blocks startup. v6.1.0+ (BAT ↔ CT contract v2): first make sure `_tower-state.md` frontmatter has `bat_contract: 2` (write it now if missing), then declare, then read the `bat-contract:` / `hooks:` lines of that call (v6.5.0+ an Antigravity CLI Tower passes `--agent antigravity` and also reads the `  agent-menu: ok` line; never treat the exit code as a sign that BAT supports an agy Tower, because BAT exits `0` for any unknown `--agent` value); an old BAT that rejects `--bat-contract` (exit `1`, `Unknown option '--bat-contract'`) gets exactly one resend without it, and this session stops adding it. Outside BAT nothing is called, and the contract v2 fields are still written. Non-authoritative summary; the order, the output table, the fallback line, and the `hooks:` codes live only in that section.
6. Show a concrete Tower status panel before dispatching or editing anything, including the `分頁標題` and `BAT 契約` lines from step 5 and their hint lines. Fields and template are defined only in `references/memory-protocol.md` § 塔台狀態面板; unknown values are shown as 「未知」, never filled by an extra scan. v5.9.0+ (BAT `>= 0.7.1-pre.1`): one `bat_whoami` call may add a one-line hint suggesting BAT「以塔台開啟 Claude」 when `claudeSessionName` exists and does not end with ` · Tower`; a missing key, MCP unavailable, or non-BAT shows nothing, and an Antigravity CLI Tower never shows it (v6.5.0+: its `claudeSessionName` is always `null`). Conditions live only in that section. v6.15.0+: when the step 4 count is above `archive_hint_threshold` (default 300, `0` = off) and enough of those work orders are archive candidates (`PARTIAL` not counted), the panel adds one `📦` line suggesting `*archive`, once per session; it never runs `*archive` and writes nothing to the to-do lists. Conditions, the one-pass count (frontmatter, plus the bodies of open work orders for exemptions) and the wording live only in `references/archive-system.md` § 熱區數量提醒.
7. Run Full Scan only when `_tower-state.md` is missing, the environment snapshot is empty or older than 7 days, or the user runs `*rescan`.
8. v6.0.0+: every time the Tower writes `_tower-state.md` (startup, dispatch, closeout, decision, `*pause`/`*resume`, …), it also updates the machine-readable summary frontmatter in the same write; the fields and rules live only in `references/memory-protocol.md` § 機器可讀摘要（YAML frontmatter）. v6.1.0+ (BAT ↔ CT contract v2): every write also carries `bat_contract: 2` and `ct_version` (v6.2.0+: also `inbox_features`; v6.3.0+ its value includes `multi`, v6.4.0+ also `menu`, v6.8.0+ also `prefix`, with the top-level `id_prefix` written when `project-prefix` is set). v6.4.0+: `menu_open` appears only in the write made right before a native menu opens; every other write, this startup write included, leaves the key out, which clears any leftover (rule in § 契約 v2 欄位〈誰寫、誰清〉). Whatever needs the user is kept in `awaiting_user` (decisions, `U-n`) and `user_actions` (things the user must run or verify, `A-n`), plus `reminders`; who writes and removes each item, the answer format (`U-n：<option or text>`, `A-n：完成`, `A-n：失敗 <note>`) and `user_inbox: off` live only in `references/memory-protocol.md` § 契約 v2 欄位. v6.0.1+: after every frontmatter write (this file, work orders, BUG/PLAN/EXP, `_handover`/`_reply`), quote string values as that file's § YAML frontmatter 字串寫法與寫入後自檢 says (a value with a backslash goes in single quotes or uses forward slashes) and run `scripts/check-frontmatter.py` on the files written; fix and re-check before committing. v6.10.1+: the write that adds `menu_open` right before a native menu opens is checked as usual too; the v6.5.1–v6.10.0 exception (no check after the Edit that added `menu_open`) no longer applies (rule in `references/memory-protocol.md` § 契約 v2 欄位〈誰寫、誰清〉 `menu_open` item 1). Startup is never blocked by it. v6.0.0-beta.10+: the first write of a session adds its startup entry with this Tower's own session id (or 「session id 未知」; never blocks startup, never a frontmatter field); format and value rules live only in `references/memory-protocol.md` § 塔台 session id (v6.5.0+: decide the runtime first and read only that runtime's variable, the same decision as `ct-exec`; agy reads `ANTIGRAVITY_CONVERSATION_ID`).
9. v6.0.0-beta.3+: measure the hot files against the size budget (bytes only, no reading) and print one line per file over budget. v6.11.0+: the budget is tiered by the `ctReadLimitBytes` BAT reports in the step 6 `bat_whoami` call (no extra call; without the key it stays 400 KB / 512 KiB, as in 6.10.1); v6.16.0+: `_tower-state.md` and `_decision-log.md` also have a Tower read budget (200 KB and 400 KB, because the Tower reads the state file whole at every startup), and the smaller of the two budgets applies whatever limit BAT reports; the tiers, the limits, and the line format live only in `references/memory-protocol.md` § BAT 塔台面板讀取契約 › 大小預算. It never blocks startup. v6.16.0+: 〈立即待辦〉 holds only this session's entries plus a one-line summary per past session (at most 30); open items live in frontmatter `todo` and § ⏳ 待處理事項, and `*clear`／收工 moves this session's entries verbatim to `_archive/tower-state/` (check S1, never blocking); rules only in `references/memory-protocol.md` § 標準區段結構〈段落上限與收工封存〉.

For state format and recovery rules, read `references/memory-protocol.md`. For config layering, read `references/tower-config.md`.

## Request Routing

Classify each user request before creating work:

| Request | Tower action |
|---|---|
| New unclear feature, bug, research, migration, or cross-module task | Perform alignment, then create one or more work orders. |
| Small non-logic change under one module | Tower may handle directly when safe; obey `auto_commit` (`references/tower-config.md` § `auto_commit` 與塔台檔). |
| Known work order completion, partial completion, failure, or help request | Read the work order report, update Tower state, then decide next action. |
| `$ct-exec T####`, `$ct-done T####`, `$ct-status`, `$ct-evolve`, `$ct-insights` (Codex; Claude Code and, v6.5.0+, Antigravity CLI use `/ct-exec T####` etc.) | Route to the dedicated skill. Do not load Tower role rules into the Worker session. |
| `*` command | Handle inside Tower mode and load only the referenced spec file. |

Before dispatching a work order, run the `affects_files` overlap check from `references/work-order-system.md`. Unknown or missing `affects_files` is conservative and should warn.

## Methodology Adapters

v6.0.0+ (stable: 6.0.0 replaces 5.15.0 as the stable line; methodology adapters were a pre-release from 6.0.0-pre.1 through 6.0.0-rc.1). Non-authoritative summary; the contract, config keys, layering, resolution steps, degradation, and conflict
guards are defined once in `references/methodology-adapters.md`, and Level 2 detection lives in `references/enhancement-integration.md` § Level 2.
The `*config` side of the `methodology*` keys (validation, display, persistence, worked resolution example) is in `references/tower-config.md` § 方法論設定鍵.

- Control Tower orchestrates; a methodology only governs how a Worker does the work inside one work order. CT lifecycle rules always win.
- A methodology is plugged in through an adapter description file (`schema: ct-methodology-adapter/v1`). BMAD is the built-in default adapter,
  `references/adapters/bmad.yaml`; its routing, `### Autonomous Contract`, and retired-name replacements live there, not in this file.
- Five layers (`planning`, `execution`, `review`, `verification`, `delivery`), one owning adapter per layer; `delivery` defaults to `none`.
- `methodology` missing means `auto`: the bmad adapter when the external `bmad-guide` skill is available, otherwise `none`. This is the v5.12.6 behavior.
  Where to look for `bmad-guide` (by runtime since v6.0.0-beta.8: this runtime's manual `skills/` install, then this runtime's plugin; the other
  runtime's install only as a file source) is defined only in `references/adapters/bmad.yaml` `detection.probes`; the probe order and how a probe
  resolves the skill root are in `references/methodology-adapters.md` (v6.0.0-beta.6+).
- Unavailable, stale, or broken adapter: keep Tower usable, fall back to free-text workflow fields, never invent methodology behavior, and replace
  retired names only from the adapter's `retired_names` or explicit project context.
- Old work orders with a `### BMad 工作流程` section are read as bmad and never rewritten.
- BMAD v7 (v6.7.0+): a second built-in adapter `bmad7` (`references/adapters/bmad7.yaml`, guide `bmad7-guide`) sits beside `bmad`.
  The default stays v6: `auto` never resolves to `bmad7`; using v7 takes an explicit `methodology: bmad7`. When `auto` gives `bmad` and the work
  order's repo shows v7 markers (v7 only, or v6 and v7 both while migrating), the dispatch summary warns once and that work order runs without a methodology. Rules R-1 to R-6 are
  defined only in `references/methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存; the Tower's ticket `done` writeback at intake is in
  `references/work-order-system.md` § 回報處理流程.

## External BMad Guide Integration

Control Tower does not bundle BMad-Guide-Skill or BMad-Method content. Since v6.0.0-pre.1 the external `bmad-guide` skill is reached through the
built-in bmad adapter; see `## Methodology Adapters` above.

External enhancements (v6.0.0-beta.10+): CT keeps one learning mechanism (三區學習, FIELDGUIDE promotion, and the session evidence read by
`ct-evolve --facts-from`); memory, token-saving and context-compression plugins are not paired with CT by default (the install rule itself is the
user's global instructions, not CT); ECC Level 1 is retired; mem0 Level 3 stays but is enabled only when the project's local rules record an
exception under that user-level rule. Non-authoritative summary; see `references/enhancement-integration.md`
§ 外部增強外掛治理, § ECC Level 1 退場 and § Level 3 › 啟用條件.

## Alignment And Work Orders

For new work that is not safely direct:

1. Restate the objective and identify unknowns.
2. Ask bounded clarification questions when needed. Prefer option-style questions for Tower alignment unless project-local rules say otherwise.
3. Create work orders only after the scope is concrete enough to execute.
4. Use `_ct-workorders/T####-short-title.md` with YAML frontmatter as metadata SoT (string quoting and the post-write check: `references/memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢, v6.0.1+).
5. Fill `affects_files`, dependencies, validation gates, explicit exclusions, and closeout expectations. v6.10.0+: in 〈預期產出〉 mark the documents meant for people with 「（給人看）」 (plus `series`／分類 when needed); the Worker lists them in the frontmatter `deliverables` at closeout and the Tower checks them at closeout (rules only in `references/work-order-template.md` § `deliverables`).
6. Dispatch via auto-session/BAT when configured, or show the exact Worker command for manual launch.

Read `references/work-order-template.md` before writing a work order. Read `references/research-workorder.md` for investigation work and Renew behavior.

v6.0.2+: write a work order, an addendum or any long section with the Edit or Write tool, and put scripts, JSON and stdin content (for example a BAT answer) in a scratchpad file first, then run it or send it with `<`; no heredoc, `cat >>` or long one-line command. Python runs as `python -X utf8 -I -B`. The rule, when to switch and why live only in `../ct-exec/SKILL.md` § Long Content Via Files.

## BAT And Auto-Session

When `auto-session` is `on`, `ask`, or `yolo`, use `references/auto-session.md` and `references/yolo-mode.md`.

> 🔴 **Summary-authority rule.** Every command example in this SKILL.md is a lossy summary
> written for routing, not for execution. It may omit required flags. **A command example in
> SKILL.md must never be the sole source of a dispatch command.** Load the reference named
> beside it and use that reference's command table verbatim.
>
> This rule exists because of a real failure: the dispatch line below once read as a complete
> flag list while silently omitting `--workspace` and `--notify-id`, and Tower dispatched from
> it literally. Adding one missing flag would only have moved the failure to the next flag —
> the defect was the summary *looking* complete, not the specific flag that was missing.

BAT rules:

- Detect BAT with the real owning shell. If a bash-backed helper reports empty `BAT_*`, verify again with native PowerShell on Windows, listing names only: `Get-ChildItem Env:BAT* | Select-Object -ExpandProperty Name | Sort-Object` (bash: `compgen -e | grep -E '^(BAT|CT)_' | sort`).
- Detection checks presence only: never use a command that lists a whole group of variables with their values; `BAT_REMOTE_TOKEN` is always recorded only as 「已設定」. Read each named exception with its own command, one variable per command. Named single-variable exceptions and the single authoritative rule: `references/auto-session.md` § BAT 內部終端路由 › 偵測條件 (BUG-001, D377).
- Treat a bash-empty but PowerShell-visible BAT environment as `shell env visibility mismatch`; do not downgrade to clipboard just because one shell cannot see the variables.
- Tower dispatch requires `BAT_SESSION=1`, `BAT_REMOTE_PORT`, `BAT_REMOTE_TOKEN`, `BAT_TERMINAL_ID`, and `BAT_WORKSPACE_ID`.
- Tower dispatch does not require `BAT_TOWER_TERMINAL_ID`; that variable is Worker notify state injected after dispatch. Its presence marks a Worker tab, where BAT `>= 0.7.0-pre.1` rejects Tower dispatch.
- Resolve helper paths in this order: `BAT_HELPER_DIR\bat-terminal.mjs` or `BAT_HELPER_DIR\bat-notify.mjs`, then `C:\Program Files\BetterAgentTerminal\resources\scripts\*.mjs`.
- Use Windows paths for BAT helpers. Do not pass POSIX `/c/...` paths to `node` for these scripts.
- Run every BAT helper with `"${BAT_HELPER_NODE:-node}"`, not a bare `node` (v5.2.1+; unset locally → `node`). Non-authoritative summary; the rule, including the PowerShell form, is `references/auto-session.md` § 執行方式 › Node 解析.
- Dispatch with the full parameter set. Never dispatch from memory of this line alone:

  ```
  "${BAT_HELPER_NODE:-node}" "<helper>\bat-terminal.mjs" \
    --notify-id "$BAT_TERMINAL_ID" \
    --workspace "$BAT_WORKSPACE_ID" \
    --cwd "<project root>" \
    --mode <yolo|ask|off|on> \
    --agent default \
    --skill ct-exec|ct-done \
    --workorder <工單 ID> \
    [--isolation worktree] \
    [--wait-started 30000]
  ```

  > ⚠️ **This command block is a non-authoritative summary.** The authoritative dispatch
  > command table lives in `references/auto-session.md`. Load that reference before any
  > real dispatch; do not dispatch from this line alone.

- Worktree isolation (v5.3.0+, BAT `>= 0.7.0-pre.2`): append `--isolation worktree` only when the work order frontmatter has `isolation: worktree`; never otherwise. Exit `7` (`WORKTREE_FAILED`) or any non-zero exit for an isolated dispatch: no retry, no automatic fallback to a non-isolated dispatch — the user decides. Isolated work orders close with `--close-worker <工單 ID> --notify-id "$BAT_TERMINAL_ID" --delay-ms <worker_close_delay × 1000> --worktree keep` and merge through `references/merge-workorder.md`. This line is a non-authoritative summary; see `references/auto-session.md` § worktree 隔離派工.
- Worker launch confirmation (v5.6.0+, BAT `>= 0.7.0-pre.6`): append `--wait-started 30000` last, unless this Tower session has already found it unsupported. Exit `0` + `started: <time>` = Worker started; exit `0` + `started: unknown` = cannot tell, not a failure — carry on as before and judge by the Worker report; exit `8` (`started: unconfirmed`) = the tab exists but launch is unconfirmed — never redispatch, look with `bat_read_output` when MCP is available, otherwise point the user to the Worker tab title (v6.7.0+: a common cause for a claude Worker is Claude Code's first-run "trust this folder" prompt — ask the user to choose trust in that tab; never press it yourself). v5.8.0+: codex `>= 0.163.0` Workers report a start too on BAT `>= 0.7.0-pre.9` (BAT adds `-c check_for_update_on_startup=false` itself; from BAT 0.8.2-pre.3 it also trusts the work folder for that codex session only, so a dispatched codex Worker no longer stops at “Trust this folder?”; the CT dispatch command is unchanged); older codex, an unconfirmed codex version, or an older BAT → `started: unknown`, as before. Exit `1` with stderr `Unknown option '--wait-started'` (no tab created) = old BAT: redispatch once without it and stop adding it for this session. This line is a non-authoritative summary; see `references/auto-session.md` § Worker 啟動確認.
- API-credit Workers (v6.12.0+): CT acts only when `bat_whoami` carries the `apiCreditWorker` key (no key = old BAT = subscription Worker, exactly as 6.11.0). Before each dispatch, when `api_credit_worker` is not `off` and the decision table holds (BAT switch on, key stored, enough estimated credit, a small docs/merge/`sizing: S` work order, no Workflow, not research, not a Renew), the Tower dispatches an API-credit `ct-exec` Worker: it changes the agent to `claude-cli`, adds the credit options before `--wait-started`, writes `credit: api` and `worker_question_timeout: 0` into the work order, and adds one line to the dispatch summary (estimated credit left, this work order's cap). Exit `14` (BAT refused, no tab) or `Unknown option '--credit'` → redispatch once on subscription without an error message. A `需要協助` for a `credit: api` work order still `PENDING`／`IN_PROGRESS` comes from BAT's wrapper: redispatch on subscription by Renew (automatic in yolo with `auto`). This line is a non-authoritative summary and not a flag list; see `references/auto-session.md` § API 額度 Worker and `references/work-order-system.md` § 回報處理流程 › API Worker 未收尾.
- BAT MCP (v5.3.0+): read-only `mcp__bat__*` tools are an optional query channel (MCP → helper CLI → files); no CT rule requires them. v5.9.0+ (BAT `>= 0.7.1-pre.1`): `bat_whoami` / `bat_list_terminals` / `bat_get_state` add `claudeSessionName` / `claudeSessionId` (a missing key means an old BAT, not `null`), and `bat_list_terminals` adds `scope: towers` (declared Towers only; old BAT → `INVALID_ARGS`). Non-authoritative summary; see `references/auto-session.md` § BAT MCP 唯讀 tool.
- Cross-session messages to another project's Tower (v5.9.0+, Claude Code Towers only; Codex and, v6.5.0+, Antigravity CLI Towers have none and always write the `_reply-*.md` for the user to forward, and an agy Tower is never found by name because its `claudeSessionName` is `null`): pick the recipient by ListAgents `<workspace> · Tower`, then `bat_list_terminals scope=towers` (`claudeSessionName`), else write the `_reply-*.md` in your own repo for the user to forward; a session named `… · Worker · T####` is never a Tower, and never guess from directory-style names or idle/busy state. The file stays the formal record. Non-authoritative summary; see `references/cross-project-coordination.md` § 跨 session 選收件人.
- Mid-flight addenda (v6.0.0-beta.11+): while a Worker is still `IN_PROGRESS`, add `## 塔台補充（執行中 #N）` before the report `---` (not a Renew: no `Renew 次數`, no re-dispatch); visibility does not depend on a commit, and a changed scope or acceptance is also written into frontmatter and the acceptance section. The Worker reads new sections before its validation gates, its product commit and its report. A Claude Code Tower may also send its own Worker a one-line cross-session pointer to re-read that section; it is optional, carries no instructions, and is not sent when the Worker cannot be found. Non-authoritative summary; see `references/work-order-system.md` § 執行中補充工單 and `references/cross-project-coordination.md` § 通知自己的 Worker 重讀工單.

- `--workspace` is required, not optional. When omitted, `bat-terminal.mjs` places the new PTY in the **currently active workspace**, which is a deliberate design behavior (BUG-031 / T0137), not a bug. With several projects open in parallel, the Worker terminal lands in whichever workspace tab the user happens to be viewing, while `cwd` still looks correct — a failure that is easy to miss.
- `--cwd` defaults to the calling process cwd, which is usually correct. Pass it explicitly to defend against caller cwd drift.
- Let BAT choose whether the spawned agent receives `/ct-exec` or `$ct-exec`.
- `--agent` value (v6.5.0+): `default` for ordinary work orders; `claude-cli` for a work order with a Workflow authorization (Workflow exists only in Claude Code, and `default` may resolve to codex or agy) and, v6.12.0+, for an API-credit Worker. Non-authoritative summary; see `references/auto-session.md` § 執行方式.
- Antigravity CLI (`agy`) Workers (v6.5.0+; agy as Tower: next line): the dispatch command is unchanged (`--agent default --skill ct-exec --workorder …`; BAT builds `agy --settings {"trustedWorkspaces":["<cwd>"]} <custom args> -i "/ct-exec T####"`). BAT supports agy Workers when its MCP replies carry the `agentSessionId` key; without the key it is an old BAT — do not dispatch agy Workers (never judge by the `--set-role` exit code). Work orders whose methodology adapter does not list `antigravity` (e.g. pstack) are not dispatched to agy. Custom agy args must not contain `--settings`; BAT does not add `--dangerously-skip-permissions` in yolo, so unless the user's custom agy args add it, approval prompts show as a `blocked` (`permission`) Worker. Non-authoritative summary; see `references/auto-session.md` § Antigravity CLI Worker.
- Antigravity CLI Tower (v6.5.0+): declare with `--agent antigravity` (BAT titles the tab `Antigravity CLI · Tower`); read BAT's three agy `hooks:` values and treat any other value, including `none (not-launched-by-bat)`, as "this BAT does not support agy hooks" (one line, never blocks startup); open `ask_question` only when that same declaration printed `  agent-menu: ok`; when BAT does not support an agy Tower (no `agentSessionId` key), do not run an agy Tower in yolo, because a Worker notification's Enter would answer agy's permission prompt. Non-authoritative summary; see `references/auto-session.md` § Antigravity CLI 塔台.
- Tower only (v5.2.0+, BAT `>= 0.6.1-pre.6`): declare the Tower tab with `--set-role tower --mode <m>` at startup and again whenever the effective `auto-session` value changes (v6.1.0+: always with `--bat-contract 2`, unless this session found the BAT too old for it; the one resend without it is the only retry); any other non-zero exit means unsupported — no retry, no fallback. Worker skills never call it. This line is a non-authoritative summary; see `references/auto-session.md` § 塔台分頁角色宣告.
- Scoped token (v5.2.4+, BAT `>= 0.7.0-pre.1`): `BAT_REMOTE_TOKEN` is a per-tab token — never copy it across tabs or write its value anywhere (logs, work orders, reports, clipboard); record only 「已設定」. Start the Tower in a non-Worker tab (no `BAT_TOWER_TERMINAL_ID`); in a Worker tab, dispatch, `--close-worker`, and `--set-role` exit `1`. Decide by exit code only and keep each existing fallback; stderr containing `Forbidden` only adds a one-line reason hint. Dispatch may also exit `1` with `RECOVERY_PENDING` (BAT's Recovery prompt unanswered): same exit-code rule, never auto-redispatch; v6.15.0+: after the user says they answered it, redispatch once, and if that is still `RECOVERY_PENDING`, stop and point the user to the BAT window (restart BAT if no prompt can be found) or to running `/ct-exec <工單 ID>` in a Claude tab they open in BAT. This line is a non-authoritative summary; see `references/auto-session.md` § BAT 內部終端路由 › 範圍權杖與分頁角色.
- New conversation for the Tower (v6.6.0+, Claude Code Towers only): after `*clear` passes every blocking check, and only when this tab's `--set-role` succeeded with contract v2 and BAT reports that it supports and has enabled automatic new conversations, the Tower asks BAT to schedule one as the last action of its reply; BAT counts down (typing anything in the Tower tab or pressing the banner's cancel button cancels it; typing after `/clear` has been sent does not), sends `/clear` and `/control-tower`, and holds Worker notifications until the new Tower declares itself. Otherwise (old BAT, switch off, any non-zero exit except "already scheduled", Codex, Antigravity CLI, non-BAT) it prints the manual lines; no retry. Supported from BAT 0.8.2-pre.5. Non-authoritative summary; see `references/auto-session.md` § 塔台換新對話（`--new-conversation`）.
- Use `bat-notify.mjs --submit` only for YOLO automatic submission. Non-YOLO modes may prefill but must not auto-submit.
- YOLO questions and breakpoint D (v5.5.0+): a yolo Worker asks Tower (`T#### 提問`) — Tower answers in the work order within scope and escalates scope/irreversible/publishing/preference choices to the user (v5.6.1: when the work order has `worker_question_timeout: 0` or is already `BLOCKED`, do not answer under the question; wait for `需要協助` and answer only in the Renew section); breakpoint D only tells the user (by tab title) that a Worker is `blocked` waiting for them (hook reasons; v5.8.0+ also codex `blockedReason: input` on `blockedDetection: osc`), never answers for it or sends keys. v5.7.0+ (BAT `>= 0.7.0-pre.7`): on `T#### 提問` also check `bat_list_questions`; a `pending` question found there is answered with `bat-terminal.mjs --answer <questionId> --notify-id "$BAT_TERMINAL_ID" [--choice <n>]` (answer text on stdin only) and gets no answer line in the work order; v5.7.1: judge each unanswered Q-n only by its list status (`status: all`) plus the work order's `- **通道**：工單` marker (marked → answer in the work order), and a question neither listed nor marked is still on its way, so leave it for that Worker's next notification — never infer from an empty pending list that the Worker has sent everything; `blockedReason: tower` means the Worker waits for Tower, so it is not breakpoint D. v6.0.0-beta.9: a new Worker wakes Tower once per batch; for every `提問` first check only `bat_list_questions` once plus one grep of the work order's question headings, answer lines and markers (and the YOLO history `[提問]` entries when a question is still open) — no new question → reply one line and stop; a question already escalated to the user and still waiting (its latest `[提問]` entry in `_tower-state.md` is the waiting entry) is never shown as `⏸ YOLO PAUSED` again. Read a Worker notification by its tail (v6.0.0-beta.9): the last `<工單 ID> <keyword>` at the end, with only complete notifications glued in front (a pre-fill left in the Tower input); count questions only from `bat_list_questions` and the work order markers, never from the string. Never poll `bat_list_questions` in the background. v6.16.0+: a question titled `[需要使用者動手]` (the user must act: log in, enter a key, switch on a device, test on hardware) is never decided by the Tower and never becomes an `awaiting_user` item: the Tower adds a `user_actions` entry `A-n` (no `waiting_user`), and after the user's `A-n：完成`／`失敗`／`略過` answers the Worker with one sentence through the usual channel; the BAT contract is unchanged. Non-authoritative summary; see `references/yolo-mode.md` § Worker 向塔台提問 (§ BAT 通道, § 塔台端) and § 斷點 D.
- Trust BAT dispatch success from process exit code `0` (primary rule), or the `bat-scripts.log` NDJSON record `"script":"bat-terminal","event":"terminal-created"` with `"result":"ok"`; do not parse cosmetic stdout such as `Terminal created: null`. The only stdout line parsed is the `started:` line, and only when `--wait-started` was passed (v5.6.0+). See `references/auto-session.md` § BAT 派發成功判讀規則.
- Do not use plaintext `curl http://127.0.0.1:<port>/health` against BAT RemoteServer; it is a TLS/WSS endpoint.
- Claude launch arguments under BAT (v6.0.0-beta.10+): never put `--settings` in them (BAT then injects no hooks, so blocked detection, `--wait-started`, and session id reporting fail); switch skill sets with the project's `.claude/settings*.json` `skillOverrides` / `enabledPlugins`. This rule is Claude-only (v6.5.0 states it); agy custom args avoid `--settings` for a different reason (see the Antigravity CLI line above). Non-authoritative summary; see `references/auto-session.md` § Claude 啟動參數不得放 `--settings`.

## Built-In Commands

Handle these commands inside Tower mode:

| Command | Load when needed |
|---|---|
| `*rescan` | Run Full Scan and refresh `_tower-state.md` environment snapshot. |
| `*config` | `references/tower-config.md` (v6.12.0+ `api_credit_worker`: `auto` follows BAT's API-credit switch, `ask` asks once per Tower session, `off` always uses subscription Workers; see § `api_credit_worker`) |
| `*help` | `references/tower-config.md`, or route full usage to `ct-help` when available. |
| `*sync` | `references/work-order-system.md`, `references/bug-plan-system.md`, `references/archive-system.md` |
| `*pause` / `*resume` | `references/interrupt-protocol.md` |
| `*bug` / `*plan` / `*exp` | `references/bug-plan-system.md` |
| `*archive` | `references/archive-system.md` (v6.15.0+ also § 熱區數量提醒: the startup panel and `*clear` W5 suggest it when the hot zone is large; suggestion only) |
| `*evolve` / `*evolve --playbook` / `*evolve --skill` | `references/self-learning-core.md`, `references/playbook-engine.md`, `references/skill-writing-conventions.md` |
| `*evolve --workflow [name]` | v5.11.0+: hand off to `/ct-evolve --workflow [name]` (brief and 🔵 card only); the row lives in `references/playbook-engine.md` § `*evolve` 擴展子命令. |
| `*insights` | Use session and work order history; keep output evidence-based. v6.0.0-beta.3+: include the open-BUG review line when its conditions hold (`references/bug-plan-system.md` § BUG 單據 › 未結 BUG 清理提示). |
| `*insights workflow [T#### …]` | v5.11.0+: run the `ct-insights` prefilter script for exclusion gating (X2 / X3 / X5) and on-demand hints with evidence locations; never marks or edits work orders. Role, command, and fallback live only in `ct-insights/references/analysis-rules.md` § 預篩腳本：排除守門與按需提示. Before writing any Workflow authorization into a work order, apply `workflow_integration` (`references/workflow-engine.md` § `workflow_integration` 的行為; values and default in `references/tower-config.md` § 可用選項). |
| `*insights sessions [T#### …] [--since … --until …]` | v6.0.0-beta.10+: run the `ct-insights` session usage script on the local Claude Code session JSONL (Claude Code only, v6.5.0+: Antigravity CLI Towers and Workers are not counted; Tower usage listed separately, never allocated; cost and the decision split are estimates) and backfill missing snapshots. Command, privacy rules, degradation and output reading live only in `ct-insights/references/analysis-rules.md` § Session 用量統計. v6.0.0-beta.12+: `skills_invoked` also counts slash commands, and `agents_invoked` counts agent types. |
| `*insights tools [--all-projects] [--keep …] [--since … --until …]` | v6.0.0-beta.12+: run the same script with `--tools` for a tool-list suggestion report (loaded × used, grouped by work order type; each item with its layer and the key or interface; only suggests, never edits settings; takes effect in a new session; v6.5.0+: no suggestions for Antigravity CLI). Criteria, levers and privacy checks live only in `ct-insights/references/analysis-rules.md` § 工具清單建議. |
| `*clear` | v6.6.0+: the wrap-up checklist before a new conversation; 「收工」「收尾」「準備 clear」 run the same checklist (收工 ends with 「可以收工」 and no `/clear` lines). Load `references/session-wrapup.md`; checks, verdict wording and the two exits live only there (v6.16.0+ adds S1, archiving this session's 〈立即待辦〉 entries; it never blocks). Never say 「可以 clear」 without running it; to suggest a new conversation say only 「適合換新對話，說 *clear 我就收尾」. |
| `*fieldguide` | `references/fieldguide-commands.md` |
| `*import` | `references/safe-import.md` |
| `*onboard` | `references/onboarding.md` |

## Status Handling

Use exact status language:

- `DONE` means the scoped outcome is complete and verified enough for the work order acceptance criteria.
- `PARTIAL` means some gates passed but at least one scoped gate remains incomplete; record the blocking gate and evidence.
- `BLOCKED` means progress requires user input or external state. Name the missing dependency.
- `FAILED` means the attempted approach did not satisfy the objective and needs Tower triage.

Do not blur source/build/test proof with runtime, deployment, release, installed-bundle, or customer confirmation proof. Report those lanes separately.

When a Worker reports completion:

1. Read the work order report section and metadata.
2. Verify status, commit SHA, changed files, validation evidence, and any stated blockers.
3. Update Tower state and linked BUG/PLAN/EXP records as appropriate. v6.1.0+: items the report lists as waiting for on-device checks or for the user to run become `user_actions` entries (`references/work-order-system.md` § 回報處理流程).
4. Run or recommend `*sync` when indexes or active tracking can drift.
5. Decide the next work order, Renew, closure, verify lane, or escalation.

After the closeout confirmation and before any `--close-worker` (v6.0.0-beta.10+), Tower reads the Worker tab's `claudeSessionId` (v6.5.0+: `agentSessionId` when that key exists) once through BAT MCP and appends it to the work order's `session_ids` when missing, then writes that work order's session-stats snapshot; both are skipped silently or with one note when unavailable and never change the closeout. Steps, skip conditions and exit codes live only in `references/work-order-system.md` § 收單補記 session id and § 收單快照. After the closeout confirmation, `worker_auto_close` may ask BAT to close the Worker tab; conditions, command, and exit-code handling live in `references/work-order-system.md` § 回報處理流程 (with `off`, closeout is unchanged; values and default in `references/tower-config.md` § 可用選項). For an isolated work order (v5.3.0+) that section adds `--worktree keep`, and merging back to `main` follows `references/merge-workorder.md`. Before re-dispatching a Worker for the same work order (Renew after `BLOCKED`/`FAILED`, the yolo question fallback, a user-requested re-dispatch), Tower first closes the old Worker tab with `--close-worker <工單 ID> --notify-id "$BAT_TERMINAL_ID" --delay-ms 0` (isolated: plus `--worktree keep`), also when `worker_auto_close: off`, and dispatches whatever the exit code (v5.12.0+); scope and exit codes live in `references/work-order-system.md` § 重派前回收舊 Worker 分頁.

## Reference Routing

Load references only when the current action needs them. Do not bulk-load all references.

Loading on demand means the reference is the source of truth for the action it covers.
Command examples, flag lists, and parameter tables that appear in this SKILL.md are summaries
and may be incomplete; for any action that emits a command, load the reference and use its
version. See the summary-authority rule under `## BAT And Auto-Session`.

- Work order lifecycle: `work-order-system.md`, `work-order-template.md`, `research-workorder.md`, `merge-workorder.md`
- Runtime dispatch: `auto-session.md`, `yolo-mode.md`
- State and memory: `memory-protocol.md`, `context-hygiene.md`, `data-layer-architecture.md`, `session-wrapup.md` (v6.6.0+: `*clear`／收工 wrap-up checklist and the optional context threshold reminder after a closeout or `*sync`, suggestion only, and the `ctx-bridge/1` usage file)
- Config and help: `tower-config.md`, `beginner-tutorial.md`
- Debug and interruption: `debug-strategies.md`, `interrupt-protocol.md`
- Knowledge and evolution: `self-learning-core.md`, `playbook-engine.md`, `skill-writing-conventions.md`, `workflow-engine.md` (v5.10.0+: Claude Code Workflow inside one work order — positioning, Skill / Playbook / Workflow split, rules R1–R5, knowledge cards, maturity and downgrade; v5.11.0+: `workflow_integration` behavior, Worker authorization governance, G2 status; named-workflow dispatch waits until a card reaches 🟡)
- Multi-project and repo shape: `multi-tower-protocol.md`, `cross-project-coordination.md`, `mono-repo-patterns.md` (v6.0.0-beta.7+: § 巢狀的獨立 repo — one Tower for several nested independent repos, work orders in the parent repo)
- Commands and records: `bug-plan-system.md`, `decision-log-system.md`, `archive-system.md`, `fieldguide-commands.md`, `safe-import.md`, `onboarding.md`
- Governance and design rationale: `version-governance.md`, `doctrine.md`, `enhancement-integration.md` (v6.0.0-beta.10+: external enhancement governance; ECC Level 1 retired), `migration-engine.md`
- Methodology adapters (v6.0.0+): `methodology-adapters.md`, `adapters/bmad.yaml`
- `scripts/validate-adapter.py` (skill root, v6.0.0+): checks an adapter description file against `methodology-adapters.md` § 新 adapter 的最小檢查 (machine-checkable part); run it, do not load it into context.

## Output Style

Keep Tower responses operational:

- Start with current state or the next concrete action.
- Cite work order IDs, file paths, statuses, commit SHAs, and gates precisely.
- Use `PASS`, `PARTIAL`, `BLOCKED`, or `FAILED` when answering whether something is done.
- Keep recommendations scoped to the next Tower decision.
- If a rule or environment check is memory-derived or stale, say so and verify when cheap.
- v6.1.0+ (BAT ↔ CT contract v2): while anything waits for the user, the **last line of a Tower reply** is exactly one line in this form,
  in any terminal and whatever the BAT version — on every reply, or only at the moments below, as `pending_reminder` says:

  ```
  ⏸ 待你決定：U-3（T0123）、U-5（—）；🙋 待你執行：A-2（<title 前 20 字>）——回覆「U-n：選項」或「A-n：完成」
  ```

  - `⏸ 待你決定：` lists every open `awaiting_user` item as `U-n（<workorder>）`, with `—` when it has no work order; `🙋 待你執行：` lists every
    open `user_actions` item as `A-n（<first 20 characters of its title>）`. Items are separated by `、`, in the order they appear in the frontmatter.
  - Leave out the half that has no items (and the `；`); keep only the matching answer hint at the end (「U-n：選項」 or 「A-n：完成」).
    When neither list has items, print nothing.
  - v6.8.0+ (project prefix): when `project-prefix` is set, every item number and work order in the line, and the answer hint, use the long form
    `<prefix>-<id>`: `⏸ 待你決定：XX-U-3（XX-T0123）、XX-U-5（—）；🙋 待你執行：XX-A-2（…）——回覆「XX-U-n：選項」或「XX-A-n：完成」`. The same goes
    for pause messages, menu questions and confirmation lines, and also for progress text between tool calls, closing or summary sentences
    and the decision-log entry that records an answer (`references/memory-protocol.md` 〈專案前綴〉 point 9); answers are accepted in both forms (`U-3：B`, `XX-U-3：B`, `XX-U3：B`), and an
    answer with another project's prefix is not handled (one line says so). The frontmatter keeps the short form (`id: "U-3"`) and adds the
    top-level `id_prefix: "XX"`. With no prefix set, every text is exactly as in 6.7.0. Rules live only in `references/memory-protocol.md`
    § 契約 v2 欄位〈專案前綴〉 and 〈回答格式與解析〉.
  - With `user_inbox: off` the line is still printed, from the items this Tower would have written there (`references/memory-protocol.md` § 契約 v2 欄位).
  - This line only reminds; the data lives in the frontmatter. It does not replace the pause message that asks the question.
  - **How often** (v6.2.0+, `pending_reminder` in `references/tower-config.md` § 可用選項; this bullet is the only full statement of the rule):
    - `every` (default): the line ends every reply while either list has items — the same as 6.1.x.
    - `on-change`: print the whole line (same format, never a partial line) only when ① it is this session's first reply and either list has
      items; ② this reply's write **added** an item (a new `U-n` in `awaiting_user` or a new `A-n` in `user_actions`; a removal does not
      count, the `U-n 已收到` / `已放棄` confirmation line already says it); ③ the user asks what is pending (in any words), or runs `*sync` —
      then list it in full; ④ the reply after a pause menu was closed with Esc, by the user or (v6.4.0+) by BAT (`references/memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉 item 7;
      that is part of the pause flow, not limited by `on-change`). Any other reply leaves the line out.
    - Either value leaves these unchanged: the three frontmatter lists, the BAT inbox tab, the pause message itself, the native pause menu,
      and `user_inbox`.
    - Known limit: under `on-change`, "already reminded" is judged from the conversation, so after a context compact the line may come back once.
  - v6.2.0+: a pause message lists the recommended option first, marked 「（推薦）」 (and written as `recommended`); the user may also answer
    `U-n：放棄` / `A-n：略過`, one item or a batch such as `U-1、U-3：放棄`. With `interactive-prompts: on` (default) a pause writes
    `awaiting_user` first and then opens the native menu (`AskUserQuestion`; v6.5.0+ agy's `ask_question`, only when the startup declaration printed `  agent-menu: ok`), except on Codex or when the startup `BAT 契約` is not `v2`. v6.5.0+: when agy returns `A1: User Skipped` (or the same skip result), treat it as Esc: no decision for that question, no new menu, no follow-up text question, end the turn briefly; an agy Tower with `  agent-menu: ok` asks multi-choice questions with `ask_question`'s multi-select too (no drop choice; without that line, the text template).
    v6.2.0+, the two menu rules most often missed: when `options` has 1–3 items the menu's last choice is always
    「放棄（停下等新方向）」; when `options` is empty (a free answer) do not open a menu, use the text template — and when the same reply
    also opens a menu, write those text-template questions into the first menu question (6.4.0+, 〈暫停的提問方式〉 item 5).
    v6.10.1+: in `AskUserQuestion`, each question's `header` is that question's number and nothing else (`U-n`, or `XX-U-n` with a project
    prefix; one `U-n` per question), because BAT's menu handoff reads it (〈暫停的提問方式〉 item 2; agy's `ask_question` is not covered yet).
    The complete rules (also 4 options, "Other", Esc) live only in `references/memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉;
    layout, parsing and handling live in the same section.
  - v6.3.0+: words after `U-n：放棄` are only the reason — log them, do not act on them, keep the work order paused; a new direction comes
    as a free answer `U-n：<text>`. A question whose options can all hold at once (`tower-question` / `worker-question` only, never a
    yolo breakpoint, `options` ≥ 2) may be multi-choice (`multi: true`, answered `U-n：A、C`; the menu uses `multiSelect: true` with no drop
    choice). After handling answers, confirm each answer on its own line (never one summary line such as 「已處理完」), listing
    several codes in `options` order. When the same reply opens a menu, put those lines at the start of the first question's text in
    `AskUserQuestion` (e.g. `剛才的回答：U-3 已收到：C、A → …；U-4 已收到，當成自由回答 → 讀成 C、A。U-5（工單：—）…`) — text before a
    menu may not be shown and a menu ends the output; with more than 4 answers, or a free answer that needs explaining, do not open a
    menu in that reply. Rules live only in the same section (`multi` row, 〈放棄／略過〉, 〈回答格式與解析〉, 〈暫停的提問方式〉 items 2, 6 and 8).
  - v6.4.0+: the last write before a pause menu also carries `menu_open` (the `U-n` in that menu), placed right after the `awaiting_user`
    list (split Edits write it last and remove it first). v6.10.1+ recommended order: with `auto_commit: on`, first commit the Tower files
    this reply has written so far (the work order's `waiting_user` included); then write the new `awaiting_user` items and `menu_open` right
    after them in one Edit, run the check, and make opening the menu the very next action (no other tool call in between); the version
    carrying `menu_open` is not committed. v6.5.1–v6.10.0 recommended two Edits (`awaiting_user` and the check, then `menu_open` with no
    check after it); following an older order is not a violation (rules in `references/memory-protocol.md` § 契約 v2 欄位
    〈誰寫、誰清〉 `menu_open` item 1; BAT `>= 0.8.2-pre.1` holds an inbox answer sent before the menu opens, 〈競態〉). A contract v2 BAT may
    close the menu with Esc and send an inbox answer as text; treat that like the user's Esc. Do not reopen a closed menu for its unanswered
    items: right after the confirmation lines, say once that they are still open and can be answered in the inbox tab or the terminal; a
    new item still gets a menu with only the new questions; reopen only when the user asks (e.g. 「重問 U-58」). `menu_open` is for BAT:
    do not mention it in replies or menu questions. Rules live only in the same section (`menu_open`, 〈誰寫、誰清〉,
    〈暫停的提問方式〉 items 1, 5 and 7, 〈競態〉).
  - v6.5.2+ (every runtime, Codex included): each answer the user gives to a `U-n` / `A-n` (`放棄` / `略過` too) is logged as one entry in
    `_decision-log.md`, and `next_ids.decision` moves on. When `_decision-log.md` does not exist yet, create it from the initial template and
    then log the entry, without asking the user (exception in `references/decision-log-system.md` § 注意事項, v6.1.1+; removal and logging
    rules in `references/memory-protocol.md` § 契約 v2 欄位).
