---
name: control-tower-guide
description: "Learning guide for BMad Control Tower v6.16.0 stable (replaces 6.15.0), the file-driven work order orchestrator. For concepts and rationale: Orchestrator/Worker, work order lifecycle, three-layer architecture, cross-project coordination, runtime dispatch, governance guardrails, or methodology adapters. Triggers: 塔台學習, CT 入門, ct-guide, 工單流程, 蜂王模式, context 衛生, 三層架構, Layer 1 寫入規則, frontmatter, 寫入後自檢, heredoc, 證據分道, affects_files, intervention_type, BAT, YOLO, 工單前綴, 完整工單 ID, 斷點 D, auto-session, worker_auto_close, --set-role, 分頁標題, 範圍權杖, worktree, 合併工單, Codex, $ct-exec, plugin, marketplace, ct@control-tower, 落點檢查, Landing Zone, 跨專案協調, HANDOVER, ADVISORY, 除錯防線, 品質閘門, 範圍守護, BUG, PLAN, EXP, 研究型工單, Renew, 反序寫入, 歸檔, 遷移引擎, 知識管線, Playbook, 三區學習, FIELDGUIDE, *import, *onboard, 決策日誌, 機器可讀摘要, 塔台面板, 契約 v2, 待你決定, 待辦分頁, bat_contract, 結案判準, 不回歸閘, 方法論轉接, pstack, 推薦項, 放棄, inbox_features, 多選, menu_open, 選單交接, Antigravity, agy, *clear, 收工, 塔台檔, 產出文件, deliverables, 大小預算, 讀檔上限, API 額度, CT_RUN_MODE. Not ct-help or beginner mode."
---
<!-- control-tower-guide-version: 6.16.0 -->

# BMad Control Tower Interactive Learning Guide

An interactive visual guide to the Control Tower ecosystem, written against **BMad Control Tower v6.16.0（正式版 MINOR，取代 6.15.0 成為穩定版）**.
6.16.0 (the current stable release) is a stable MINOR that replaces 6.15.0, from a monthly review of usage records. The hot-file budget only looked at
what BAT can read, so once BAT reported a 4 MiB limit, `_tower-state.md` could outgrow what the Tower reads in one go (Claude Code's Read stops at 256 KB)
with no hint; the biggest part was 〈立即待辦〉 piling up every dispatch and closeout. Now `_tower-state.md` (200 KB) and `_decision-log.md` (400 KB) also have
a Tower read budget, and the smaller of it and the BAT-tier budget applies, so the startup hint appears whatever limit BAT reports (BAT's 🔴 limit is
unchanged; decision-log condensation now always aims at about 200 KB). 〈立即待辦〉 holds only this session's entries plus a one-line summary per past session
(time, CT version, runtime, the first 8 characters of the session id, the decision range; at most 30 lines); open items live in frontmatter `todo` and
§ ⏳ 待處理事項, and the startup panel's 立即待辦 now comes from `todo`. The `*clear`／收工 checklist gains S1 (never blocking): this session's entries are
copied verbatim to `_ct-workorders/_archive/tower-state/<start>_<end>-immediate-todo.md` (a new file past 200 KB) and folded into one line; 近期完成 20 rows,
進度快照 40 lines, 本 Session 決策日誌 30 lines. Workers' two most common questions are handled up front: a work order may list 〈允許的連帶修改〉 (files outside
`affects_files` that may follow this change, with a condition and a limit), and a yolo question titled `[需要使用者動手]` (log in, enter a key, switch on a
device, test on hardware; no options, always blocking) becomes a `user_actions` item `A-n`; after `A-n：完成`／`失敗`／`略過` the Tower answers the Worker
with one sentence, through the usual channels, BAT contract unchanged. Small fixes: copy-paste commands for CT scripts (Git Bash `cygpath -m`, PowerShell
`$HOME\…`, Codex and agy paths; never hand `~` or `/c/…` to Windows python), times always `%:z` (`+08:00`; the `v2-menu-open` message now names both
commands, judgement unchanged), the full commit form in `ct-exec` (options before `--`, `git add` new files first, no commit without a change, and for an
executable new file `git add --chmod=+x` then commit without paths, since `--only` drops the bit), Glob/Read instead of shell probes for `AGENTS.md`／`CLAUDE.md`,
`*insights tools` lists CT skills' synced copies (`anthropic-skills:<n>`, `<n>:<n>`) only as duplicates, prefixed work orders archive to `_archive/workorders/`,
and the never-defined `pinned_items` exemption is gone. No new key; contract v1, `bat_contract` 2 unchanged; BAT need not be upgraded. Not verified yet:
S1 in a real Tower, the `[需要使用者動手]` flow with a real Worker, 〈允許的連帶修改〉 in a real work order, the budget hint at a real startup.
Teach it from `references/preview-read-limit-budget.md` § 6.16.0 起：塔台讀取預算, `references/three-layer-arch.md` (Tower State), `references/preview-tower-wrapup-clear.md`
(S1) and `references/work-order-lifecycle.md` (提問與連帶修改); changes: CT `CHANGELOG.md` [6.16.0], install guide § 2.90.
6.15.0 (the previous stable release) is a stable MINOR that replaces 6.14.0, prompted by public issue #3: a project that mostly dispatches and closes work orders
and rarely runs `*sync` never saw the archive hint (only at the end of `*sync`, and `auto_archive_prompt` is `off` by default), so `_ct-workorders/` grew to
thousands of files and every read got slower. New key `archive_hint_threshold` (`0`–`10000`, default `300`, `0` = off; independent of `auto_archive_prompt`):
when the hot zone holds more work orders than the threshold and at least a third of that number can be archived, the startup panel prints one `📦` line
before 立即待辦 and the `*clear`／收工 checklist adds a hint-only W5 (counted again at wrap-up); it never runs `*archive`, opens no menu and writes no to-do item.
N counts `T*.md` and prefixed `<PREFIX>-T*.md`, work order bodies only (report attachments whose `schema_kind` is not `workorder`, and files without
frontmatter, do not count), and Startup step 4 and `*sync` step 1 now use the same count; M follows the archive rules (final state `DONE`/`FIXED`/`FAILED`/
`ABANDONED`, `PARTIAL` excluded because it needs a review; older than `archive_days` by `completed_at`, else `created_at`; minus work orders mentioned by open
work orders or by the Tower state's 起手式／待處理事項／進度快照／`pinned_items`; cross-project orders are not checked, so `*archive --dry-run` has the exact list),
read in one batch (bash and PowerShell given). Also fixed: `ABANDONED` was missing from the work order final states, so such orders were never archived.
`RECOVERY_PENDING`: after the user says they answered BAT's Recovery prompt the Tower redispatches once and, if still blocked, stops and points to the BAT window
(restart BAT if no prompt can be found) or to running `/ct-exec <id>` in a Claude tab. `bmad7` 0.2.2 rewords the bugfix route (ticketed bugs go to Amelia's
`BUILD`, unexplained bugs without a ticket to `DEBUG`) and the ad-hoc result-file name (`spec-<slug>-result.md` beside a spec inside the initiative folder);
`ct-adapter-pstack` 0.2.7 quotes a `ct_guard` value YAML cut at ` ###`, and `validate-adapter.py` warns (M16) about such cuts; the `*insights sessions`
template gains an 「未計價」 line. Contract v1 and `bat_contract` 2 unchanged; BAT need not be upgraded. Not verified yet: a real hot zone of thousands at
startup, and the redispatch-once stop in a real BAT. Teach it from `references/advanced-patterns.md` § 歸檔操作 and `bat-integration.md` (範圍權杖與分頁角色);
changes: CT `CHANGELOG.md` [6.15.0], install guide § 2.89.
6.14.0 is a stable MINOR that replaces 6.13.0, finalized from the 6.14.0-pre.1 preview after real Claude Code Workers ran it
in scratch BMAD-METHOD 7.3.0 and 6.12.4 projects. It follows BMAD-METHOD 7.3.0 in the `bmad7` adapter (0.2.1): the execution layer for `feature`, `bugfix`
and `refactor` is Amelia, `bmad-agent-dev` (unattended `bmad-agent-dev auto`); the deprecated `bmad-build` and `bmad-build-auto` still run when a work order
names them, and the dispatch summary flags them. The Worker passes `workflow.commit=none` so CT's commit rules still decide what is committed, and
`workflow.fixes=handoff` to an unattended `bmad-code-review` that was not asked to fix. Monitoring reads the result file `<type>-<slug>-result.md` (old `*-plan.md`
still read) and the five-key JSON summary; Amelia's free-text `blocked_reason` maps to `BLOCKED` (any reason CT cannot classify too) and checks still red after the
fix pass map to `FAILED`. `retired_names` follows the five 7.3.0 `retired.toml` files. `version_range` is `>=7.3.0 <8.0.0`: a 7.0–7.2 project upgrades to 7.3 or
stays on CT 6.13.0, and CT reads the `bmad7-guide` version, not the project's, so it will not warn; a v7 project that gets execution work orders also needs
`active_initiative` in `_bmad/custom/config.user.toml`. For v6 (`bmad` 0.2.4) one execution work order may cover several `stories.yaml` stories, one
`bmad-build <spec-folder> <story-id>` call each, ids recorded in `methodology.layers.execution.detail`; mixed results roll up (all done → `DONE`, any `FAILED` →
`FAILED`, otherwise `PARTIAL`) and the Worker commits the work order before the first call; CT adds no fields to BMAD's own files. Also: a
`methodology_adapters_path` without `<id>/adapter.yaml` silently falls back to the built-in adapter (check the dispatch summary's source column),
`control-tower/SKILL.md` writes out `--notify-id` in its `--close-worker`/`--answer` summaries, and the BAT version is read from `resources/package.json` or
`bat-terminal.mjs --version`. Contract `ct-methodology-adapter/v1` and `bat_contract` 2 unchanged; BAT need not be upgraded. Verified with real Workers: Amelia
`auto` to `built`, `commit=none` kept, review `medium`/`low`, result-file monitoring, the Tower writeback, blocked before any edit → `BLOCKED` and the redispatch,
`fixes=handoff`, the legacy `bmad-build-auto`, the v6 two-story order and goal-text. Not verified yet: the `FAILED` row, redispatch after a block that came after
edits, 7.0–7.2 projects, agy and Codex Workers, `ORCHESTRATE` and review `high`, external trackers, mixed v6 story results. Teach it from `references/preview-bmad7.md`
§ BMAD v7.3（Amelia） and § v6 spec 流程：一張工單多個 story; changes: CT `CHANGELOG.md` [6.14.0], install guide § 2.88.
6.13.0 is a stable MINOR that replaces 6.12.1. `*insights sessions` now lists the unpriced models and their tokens
(`source.unpriced_models`; `[]` when none, `null` when the price table cannot be read) and `tower_usage`/`other_usage` carry `unpriced_tokens`, so a period priced at
`0.0` because its models are missing from the price table no longer looks free; the text output adds one line when tokens are unpriced. Haiku 5.5 is priced per request
by prompt length: a request whose prompt (input + cache read + cache writes, not output) is over 100,000 tokens pays the long-prompt prices for all its tokens
(0.50/2.50 instead of 0.10/0.50 USD per million input/output tokens); the price table schema is `ct-session-stats-pricing/0.2` with an optional `long_context`,
and a `0.1` file is still read, without the split. The one rule change: the API-credit Worker model factor, applied only when the Tower names `api_model`, is
`fable` 2, `haiku` 0.025, `sonnet` 0.5, otherwise 1, with the USD 1 floor for every model (every Haiku budget lands on the floor); the budget table was recalculated
as the rule requires before a MINOR (merge 3.27, docs 3.92, bugfix 11.27, implementation 15.21). Only fields were added; contract, settings and commands are unchanged
and BAT need not be upgraded. Not verified yet: no Fable or Haiku API Worker has been dispatched for real. No new chapter: answer from CT `CHANGELOG.md` [6.13.0],
install guide § 2.87, and for the API-credit Worker `references/preview-api-credit-worker.md`.
6.12.1 is a stable PATCH that replaces 6.12.0 and only updates the price data of `*insights sessions`: Claude Opus 5.6 and Sonnet 5.6
are out and Claude Code's `opus`/`sonnet` aliases point to them, but the 6.12.0 price table (`ct-insights/scripts/pricing.json`) only had Opus 5.5, Fable 5.1 and Haiku 5.5,
so their sessions were counted as unpriced (`unpriced_tokens`) and a fully unpriced period showed an estimated cost of `0.0`. 6.12.1 adds Claude Opus 5.6 (4/20 USD per
million input/output tokens), Sonnet 5.6 (2/10), Fable 5.2 (8/40) and Sonnet 5.5 (2/10) from the official pricing page, with cache reads at 0.05× input for Opus/Sonnet
5.5–5.6 and 0.025× for Fable. Matching is still by exact model id; rules, contract, settings, commands, and the API-credit Worker budgets and model factors are unchanged
(Sonnet 5.6 costs exactly half of Opus 5.6, and Opus 5.6 costs the same as 5.5); BAT need not be upgraded. Not verified yet: the model string a 5.6 session actually
writes (inferred as the bare id). No new chapter: answer from CT `CHANGELOG.md` [6.12.1] and install guide § 2.86.
6.12.0 is a stable MINOR that replaces 6.11.0, finalized from the 6.12.0-pre.2 preview (Worker side first previewed in 6.12.0-pre.1,
Tower side in 6.12.0-pre.2): the API-credit Worker. Some plans include monthly API credit that covers non-interactive `claude -p` runs only; with BAT 0.8.4-pre.6 or later
(a pre-release; CT checks only the `apiCreditWorker` key, never the version) the Tower can hand a small work order to BAT's "API credit" tab, where BAT runs
`claude -p "/ct-exec <id>"` on the API key it stores (CT never stores or reads a key). Two switches: BAT's "auto API credit" setting (off by default) and CT's key
`api_credit_worker` (`auto` default = follow BAT, `ask` once per Tower session, `off`). No `apiCreditWorker` key = old BAT = subscription Worker, exactly as 6.11.0.
The Tower reads `bat_whoami` before each dispatch, and when the decision table holds (BAT switch on, key stored, budget set, enough estimated credit; a merge chore,
docs, or `sizing: S` implementation/bugfix, `sizing: M` near the end of the period; no research, Workflow or Renew) it dispatches with `--agent claude-cli --no-interactive`
and `--credit api --max-budget-usd <P90 cap>` before `--wait-started`, writing `credit: api`, `api_max_budget_usd` and `worker_question_timeout: 0`. Exit `14` (BAT refused)
or `Unknown option '--credit'` → redispatch once on subscription; a `需要協助` for a `credit: api` work order still `PENDING`/`IN_PROGRESS` comes from BAT's wrapper →
Renew on subscription by `apiCost.reason` (automatic in yolo with `auto`); at closeout `api_cost_usd` is written when `apiCost.final` is `true`. A Worker that sees
`CT_RUN_MODE=print` never waits and never asks a person (a question → `### 待塔台決策` → `BLOCKED` → `需要協助`), counts `CT_INTERACTIVE` as 0, starts no Workflow or
background sub-agent, and does not reopen a final work order; `ct-done` does not run under `print`. Five additions from the real-key run: `--max-budget-usd` is a soft cap
(claude checks after each turn, so one more turn can be spent; measured 0.28 against a 0.05 cap), a per-work-order override stays at USD 1 or more (the field range is still
0.01–100), BAT does not check the remaining credit at dispatch (a budget lowered after the Tower read `bat_whoami` lets that work order run to its cap), `auth-token`
only looks at the `ANTHROPIC_AUTH_TOKEN` that reaches the Worker tab (BAT's own launch environment, not BAT workspace or global env settings), and an isolated work order
whose Worker made no commit (`ahead 0`) needs no merge. Also fixed: `*insights sessions` without `--project` adds the BAT `.bat-worktrees` project directories.
`bat_contract` 2, `inbox_features` and `_tower-state.md` fields are unchanged; `check-frontmatter.py` adds the `api-credit` code. Verified on BAT 0.8.4-pre.6 with a real
API key: API dispatch and `CT_RUN_MODE=print`, the cost at closeout, exit 14 `disabled` and `enabled: false`, a `budget-reached` wrapper report renewed on subscription,
too little credit, a budget lowered after the read, an isolated work order, an old helper; `auth-token` on CT's side with a stub helper and on BAT's side by its unit
tests. Not verified yet: the delayed close while the wrapper still runs, real credit exhaustion (`credit-exhausted`), `auth-token` end to end on a real BAT, the other
wrapper reasons (`key-source-mismatch`, `max-turns`, `permission-denied`, `question-pending`, `incomplete`, `claude-error`), and `ask` and the end-of-period widening.
Teach it from `references/preview-api-credit-worker.md` (file name kept).
6.11.0 is a stable MINOR that replaces 6.10.1, finalized from the 6.11.0-pre.1 preview (rule change): the hot-file size budget is tiered
by the `ctReadLimitBytes` that BAT reports in a declared Tower tab's `bat_whoami` (read in the startup call, no extra call; `*sync` reuses it). A positive integer of at
least 524,288 → limit = that value, budget = floor(value × 0.75) (4 MiB → 3 MiB); anything else (old BAT, old bat-server, not in BAT, no BAT MCP, a bad value) →
512 KiB / 400 KB, exactly as in 6.10.1. CT checks only the key, never the BAT version; the key comes from BAT 0.8.4-pre.1 or later (a pre-release; a remote window's
bat-server too). Decision-log condensation now aims at half the effective budget; the index table still keeps every decision. BAT renders the decisions page in batches
and raises the limit for CT hot files only (file tabs stay at 512 KiB). Five clarifications from the joint run and BAT's answers: the overview row of the read table
(new BAT also shows size and limit for `_tower-state.md` and `_tower-config.yaml`), the limit shown with 「無法讀取」 follows the answering host (4096 KB, or 512 KB
from an old bat-server), the declaration survives only a reattach to the same PTY (the Tower declares at every start anyway), the 400 KB-tier condensation range may
reach the newest decision, and an archive file name keeps the whole range even when 🔴 entries stay in the hot file (`*sync` counts headings).
Also fixed: `ct-exec`'s BAT-channel summary now says the question is one JSON object written to `q-n.json` and gives the full `--ask` command.
`bat_contract` 2, `inbox_features`, settings and commands are unchanged. Verified before release: BAT 0.8.4-pre.1 reporting 4194304 in a real Tower tab; Claude Code,
Codex and Antigravity CLI Towers using the tiers (with a stub BAT MCP), `*sync` reusing the tier, the guards, both condensation cases, a Claude Code Worker's JSON
question, and BAT's decisions page with large files. Not verified yet: an old remote bat-server on a real machine; whether real BAT Codex and Antigravity CLI Tower tabs
carry the key; a Codex Worker sending the new question form; one end-to-end run with a real Tower tab and a hot file over 3 MiB.
Teach it from `references/preview-read-limit-budget.md`.
6.10.1 is a stable PATCH that replaces 6.10.0, from BAT's observations of the menu handoff. The recommended write order before a
native menu is one step again: with `auto_commit: on`, first commit the Tower files the reply has written so far (the work order's `waiting_user` included); then write
the new `awaiting_user` items and `menu_open` right after them in one Edit, run `check-frontmatter.py`, and open the menu as the very next action; the version carrying
`menu_open` is not committed. Why: BAT's inbox tab shows a question as soon as `awaiting_user` is saved, and in the gap of the 6.5.1 two-step write (a check, and since
6.9.0 a commit, before `menu_open`) an inbox answer went straight into the Tower's terminal and the menu that opened seconds later stayed stuck; written together, BAT
0.8.2-pre.1 or later holds the answer until the menu opens, and the only cost is an `opened_at` a few seconds early. The 6.5.1 exception (no check after the Edit that adds
`menu_open`) is dropped. New rule: in Claude Code's `AskUserQuestion`, each question's `header` is its number and nothing else (`U-n`, or `XX-U-n` with a project
prefix), because BAT's handoff reads it; Antigravity CLI's `ask_question` is not covered yet. Still a recommendation: the older orders are not violations.
`bat_contract`, `inbox_features`, the shape of `menu_open`, settings and commands are unchanged. Verified since 6.10.0: BAT's installed deliverables screens, and 6.9.0's
Tower-file commits before a menu, at closeout and for an addendum (Claude Code Tower). Not verified yet: the new order on a real BAT. Teach it from `bat-integration.md`
§ 選單開著時待辦分頁作答（v6.4.0+） › 為什麼 6.10.1 改回同一筆寫入、選單 `header` 寫題號（v6.10.1+）.
6.10.0 is a stable MINOR that replaces 6.9.0, finalized from the 6.10.0-pre.1 preview (new optional field): a work order's frontmatter may carry
`deliverables`, the documents it produced for people to read or hand over (reports, specs, spreadsheets). The Tower marks them 「（給人看）」 in 〈預期產出〉 (with a `series`
and categories when needed; the same path keeps the same `series`, or none, across work orders); the Worker writes the ones that exist at closeout, in the same step as
`session_ids`, copying what the line gives and adding nothing, with a one-sentence `summary` each; the Tower checks them at closeout; archiving keeps them.
A path may not sit under `_ct-workorders/` except `_ct-workorders/research/`; `..` and `~` are blocked only as path segments. `check-frontmatter.py` adds `deliverables` (error)
and `deliverables-empty-list` (hint). BAT's deliverables view (BAT 0.8.3-pre.2 or later, a pre-release) reads the field without any `inbox_features` flag and truncates
over-long fields; `bat_contract` 2, settings and commands are unchanged. Verified before release by a joint run: Claude Code and Antigravity CLI Workers writing it, `/ct-done`
filling a gap, a Claude Code Tower checking it at closeout, and BAT's reader in its source tests (old BAT ignores it). Not verified yet: a Codex Worker once added a `series`
and skipped `summary` (1 of 2; the summary in `ct-exec` now says so); BAT's installed screens; Codex and Antigravity CLI Towers checking at closeout.
Teach it from `references/preview-workorder-deliverables.md`.
6.9.0 is a stable MINOR that replaces 6.8.1, finalized from the 6.9.0-pre.1 preview (behavior change): `auto_commit` now also covers the Tower's own files (Tower-private
state, `_insights/` snapshots, and the work orders, BUG/PLAN/EXP and `_handover`/`_reply` files the Tower writes). With `on`, before each reply ends the Tower commits
the Tower files that reply wrote, listing only those paths, in a commit of its own (after the small product change's own commit, never in one commit), and before the Edit that adds `menu_open`
when the reply opens a native menu; with `ask` (still the default) or `off`, Tower files are left for wrap-up check C6. A folder that is not a git repo is skipped (a passing 「略過 commit」 in the reply is fine);
a failed commit (for example a Codex `workspace-write` sandbox blocking `.git`) is never retried or worked around, only reported in one line (product and Tower files one line each). Codex Towers commit
too. Settings, defaults, `bat_contract` 2 and file formats are unchanged. Verified before release by automated runs of Claude Code, Codex and Antigravity CLI Towers
(`on`／`ask`／`off`／non-git; Codex in its sandbox tried once and never worked around; no one else's changes were swept in); three wordings were tightened
afterwards. Not verified yet: the commit before a native menu, at work order closeout and for a mid-flight addendum; a Codex Tower once planned one commit
for a product file and Tower files. Teach it from `references/preview-auto-commit-tower-files.md`.
6.8.1 is a stable PATCH that replaces 6.8.0 with no behavior change. The three 6.8.0 Known unverified items were measured after release: an Antigravity CLI
Tower writes the long form in `ask_question` questions, confirmation lines and the decision log (two automated BAT runs, both passed; machine fields stay
short); a Claude Code Tower did not mix the short and long forms by accident, while a Codex Tower sometimes left the prefix out; no Tower wrote an empty
list as `[]` (0 of 9). So `memory-protocol.md` 〈專案前綴〉 point 9 and `SKILL.md` § Output Style add one reminder: progress text between tool calls,
closing or summary sentences, and the decision-log entry for an answer are written in the long form too (the rule itself is unchanged). Two Antigravity CLI
Tower observations are only recorded (its sandbox may block `--set-role`; it did not commit with `auto_commit: on`). Teach it from
`references/preview-pending-ids-prefix.md`.
6.8.0 is a stable MINOR that replaces 6.7.0, finalized from the 6.8.0-pre.1 preview: pending numbers carry the project prefix. With `project-prefix` set (e.g. `XX`), every text the Tower
shows the user writes `XX-U-48` / `XX-A-3` (the reply-end line and its answer hint, pause messages, menu questions, confirmation lines, the decision-log entry
for an answer, wrap-up evidence), while every machine field keeps the short form (`awaiting_user[].id`, `user_actions[].id`, `menu_open.ids`, `next_ids`,
work order `waiting_user`). `_tower-state.md` gains one top-level key `id_prefix: "XX"` (beside `inbox_features`, never under `next_ids`) and the
`inbox_features` value `prefix`, so an older BAT keeps working (short numbers) and `bat_contract` stays `2`; BAT 0.8.2-pre.9 or later shows
the long form in its inbox tab (the CT side never checks BAT's version). Answers are accepted in both forms
(`XX-U-48：A`, `XX-U48：A`, any case, or `U-48：A`); another project's prefix is not handled (one line says so). Decision ids stay `D978`; other projects
cite them as `XX-D978`. With no prefix set, every text is exactly as in 6.7.0. `check-frontmatter.py` adds `v2-id-prefix`, `v2-id-prefix-misplaced` and the
hint `v2-id-prefix-ignored`; the stable release adds the hint `v2-empty-list` (`awaiting_user`, `user_actions` or `reminders` written as `[]`; the rule is to
leave the key out, readers treat `[]` as empty, so it only warns). Teach it from `references/preview-pending-ids-prefix.md`. Verified in a joint run before
release: a Claude Code Tower (long-form text, every answer form, a project without a prefix, changing and clearing the prefix), a Codex Tower once, and
BAT 0.8.2-pre.9 and the release before it reading the files those Towers wrote. An Antigravity CLI Tower's `ask_question` text was verified after release (see 6.8.1).
6.7.0 is a stable MINOR that replaces 6.6.0, finalized from the 6.7.0-pre.1 to pre.4 previews: a second built-in BMAD adapter, `bmad7`, for BMAD-METHOD v7, beside the v6 `bmad`. v6 and v7 cannot share one
adapter (many skills keep their name but change meaning, and v7 builds stop at `built`), so the default stays v6: `methodology: auto` never resolves to
`bmad7`; a v7 project sets `methodology: bmad7` and installs the separate `bmad7-guide` skill. When `auto` gives `bmad` and the work order's repo shows
v7 markers (`bmod-method/bmod.toml` under `.claude/skills/`, `.agents/skills/` or `.agent/skills/`, or `_bmad/method/scripts/tickets.py`), the dispatch
summary warns once and that work order runs without a methodology; this also holds midway from v6 to v7 (both markers: the same-name skills are
already v7). The Worker stops at `built` and never writes `done`; after accepting the work order as `DONE` the Tower writes the ticket back
(`writeback.by: tower-closeout`); it first checks the plan is `built` (`writeback.precheck`) and afterwards commits only that plan (`commit_after`).
A failed check, writeback or commit never changes the closeout. The previews were fixed after an isolated, LLM-free acceptance run (installs, markers,
`bmad setup` scripts, the writeback command) and a run with real Workers (Claude Code Workers running `bmad-build-auto`, `bmad-build` and
`bmad-deep-recon`; an Antigravity CLI Worker running `bmad-deep-recon`; the Tower closing out and writing back): before sending a ticket whose plan is `blocked` to a
Worker again, the Tower clears the block (`handoff.redispatch`: `tickets.py mark <ref> draft`, then commits only that plan; any failure means no redispatch);
dispatch passes the ticket as `ticket <ref>`; on Antigravity CLI only the planning layer is verified, so the dispatch warning now appears only for execution or
review. 6.7.0 also names Claude Code's first-run "trust this folder" prompt as a common cause of `--wait-started` exit `8`, and says config files may use flat
top-level keys or nest them under `control-tower:` (never both in one file). The methodology contract stays `v1` (additions only); no new setting or command;
Codex Workers and the agy execution and review layers are not verified yet.
6.7.0 also adds a reading note to `auto-session.md` § Antigravity CLI Worker: whether BAT's MCP reply has the
`agentSessionId` key is read from the raw JSON (a Worker's paraphrased field list often drops keys whose value is `null`), and an agy Worker may still see
`null` there right after starting, until BAT gets the agy plugin's startup report. That is expected; a key present with `null` is not a missing key.
Two small rules came with the stable release: when the project folder is not a git repo (`git rev-parse --is-inside-work-tree` fails), wrap-up item C6 lists every Tower file
written this session (path plus size or modified time) with verification evidence instead of a commit hash; it still blocks, it is not a relaxation, and a project's own
「收工」 flow in `_local-rules.md` is the outer flow with the CT checklist as its last step. Decision ids are `D` plus three or more digits (after 999 they simply keep counting).
The 6.6.0 automatic new conversation and the context-threshold reminder have since run in a real Tower session.
Teach it from `references/preview-bmad7.md`, with a pointer in `integration.md` § 方法論轉接（v6.0.0+）.
6.6.0 is a stable MINOR that replaces 6.5.2, finalized from the 6.6.0-pre.1 and pre.2 previews with the same rules as pre.2: the Tower wrap-up checklist `*clear`
and an optional context-threshold reminder. Before a new conversation (Claude Code `/clear`) the Tower runs a fixed checklist and gives one line of evidence per
item: C0 the user's own precondition (「等 T#### 回報後再 clear」; when unmet, one line and nothing else), C1 background sub-agents and Workflows have reported,
C2 decisions and pending items are on file, C3 the handover is checked against the sources instead of copied, C4 half-finished directions and spoken preferences
are written down, C5 `_tower-state.md` is updated and checked, C6 the Tower files are committed; W1–W4 (work orders in progress, unanswered Worker questions,
commits ahead of origin, context usage) are hints only. Only when every blocking item passes may it say 「可以 clear」 (then `/clear` and `/control-tower`).
「收工」「收尾」 run the same checklist and end with 「可以收工」 (push only when the same sentence says push). A Tower that merely thinks it is time says
「適合換新對話，說 *clear 我就收尾」, never 「可以 clear」. The reminder: when the user's status line writes the `ctx-bridge/1` file (`claude-ctx-<session_id>.json`
in the temp directory, carrying Claude Code's `used_percentage`, measured against the effective auto-compact window) and usage reaches `clear_threshold_pct`
(default 25, `0` off; BAT's own threshold wins when BAT reports one), a Claude Code Tower suggests a new conversation once after a closeout or `*sync`
(again every 20 more points); it only suggests, and unreadable usage means silence. BAT's automatic new conversation is supported from BAT 0.8.2-pre.5:
when it is turned on in BAT settings, a Claude Code Tower hands the switch to BAT after the checklist passes (BAT counts down; typing in the Tower tab or the banner's
cancel button cancels it before `/clear`; BAT cancels the switch by itself if the Tower is waiting for the user, a menu is open or the input box has a draft, and holds Worker notifications until
the new Tower declares itself); with an older BAT or the setting off, the Tower prints the manual lines. The CT rules for it did not change from pre.2, only
the wording now follows the released BAT. At the 6.6.0 release it had not run in a real Tower session (rule walk-through and unit tests only; BAT tested its side with automated tests); it has since (see 6.7.0 above).
`bat_contract` stays 2, Workers are unchanged. Teach it from `references/preview-tower-wrapup-clear.md` (file name kept from the preview; why a checklist,
the two exits, why Workers in progress do not block, the reminder, the CT／BAT split), with pointers in `concepts.md` and `bat-integration.md`.
6.5.2 (the previous stable release) is a PATCH that replaces 6.5.1, from the joint acceptance of CT 6.5.1 with BAT 0.8.2-pre.2 (13 Known unverified items of 6.3.0–6.5.1 were verified
and moved out). Two fixes: `check-frontmatter.py` now fails `bad-indent` (a line indented deeper than a key that already has a value, e.g. a placeholder glued in front
of `  - id:` turned the item into a top-level key) and `plain-key-suspicious` (an unquoted key with a double space or " - "), with or without PyYAML — 6.5.1 passed such a
file without PyYAML while BAT could not read it; and every `U-n`／`A-n` answer is logged in `_decision-log.md` (created from the template if missing), now stated in
`control-tower/SKILL.md` because a Codex Tower skipped it. Rewritten from the tests: after a BAT restart (Recovery 「保留」) or upgrade that reattaches the same Tower,
BAT restores the declaration, so the Tower does not declare again (6.5.1 said the role is not persisted); on Windows PowerShell 5.1 agy exits at once with
`--settings must be a JSON object…` (dispatch exit 8), fixed in BAT 0.8.2-pre.3; a Worker started from BAT's panel 「▶ 執行」 gets the Tower's mode from BAT 0.8.2-pre.3,
and without a mode it closes as `ask` but still prefills the message in the Tower's input box; after a merge the worktree is removed by hand with `git worktree remove`
because the tab was already closed with `keep`. Teach them from `bat-integration.md` (〈BAT 重開或升級之後，宣告還在嗎〉, 〈面板派出的 Worker 帶不帶模式〉,
〈合併後清 worktree，為什麼改成直接手動〉) and `three-layer-arch.md` for the check. `bat_contract`, `inbox_features`, `menu_open` and the minimum BAT versions are unchanged.
6.5.1 is a stable PATCH that replaced 6.5.0, with one recommendation and one clarification for the contract v2 menu handoff. Recommended write order before a pause menu:
first write `awaiting_user` (and the work order's `waiting_user`) and run `check-frontmatter.py`, then add `menu_open` in a separate Edit, and make opening the menu the
very next action, with no tool call in between and no check after that Edit (the write that clears `menu_open` afterwards is checked as usual). It replaces 6.4.0's
"new items and `menu_open` in one Edit"; "right after `awaiting_user`" and "split Edits write it last and remove it first" stay. Not following it is not a violation.
The reason is a real gap: a Tower ran two checks after writing `menu_open` and opened the menu 19 s later, and an answer sent from BAT's inbox tab in that window
became a queued message. The race rule now says when BAT 0.8.2-pre.1 or later (a preview, optional) holds such an answer until the menu opens: a `U-n` listed in
`menu_open.ids`, the Tower's turn still running (60 s without output counts as ended), and `opened_at` within 5 minutes; Claude Code and Antigravity CLI Towers alike.
Otherwise, or with an older BAT, the answer arrives as a queued message and the Tower treats it as a normal answer. `bat_contract`, `inbox_features`, the shape of
`menu_open` and the minimum BAT versions are unchanged. Teach it from `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+） › 為什麼 `menu_open` 分兩步寫（v6.5.1+）.
6.5.0 is a stable MINOR that replaces 6.4.0 and adds a third runtime: Antigravity CLI (`agy`; CT runtime id `antigravity`) can be a **Worker** and a **Tower**.
As a Worker: the Tower's dispatch command is unchanged (`--agent default`; BAT builds `agy --settings {"trustedWorkspaces":[…]} … -i "/ct-exec T####"` when the workspace's
default agent is agy, trusting only this working directory on the command line). BAT supports agy when its MCP replies carry the `agentSessionId` key (BAT 0.8.1-pre.7 or later;
dispatching an agy Worker from BAT's panel "▶ 執行" button needs BAT 0.8.1-pre.8); otherwise the Tower does not dispatch to agy. The dispatch summary says that BAT trusts
only this working directory, and for a yolo agy Worker that agy's permission prompts are not auto-approved. agy's CT copy goes in `~/.gemini/config/skills/` (all 8 skills
together), never `~/.agents/skills/`, which Codex reads too; agy does not read `CLAUDE.md`, so `ct-exec` itself carries the "time values come from the system" rule.
As a Tower: open it with BAT's new-tab menu 「以塔台開啟 Antigravity」 (BAT 0.8.1-pre.7 or later; it starts `agy -i /control-tower`) or type `/control-tower` in an Antigravity CLI tab.
It declares itself with `--set-role … --agent antigravity` (BAT titles the tab `Antigravity CLI · Tower`); BAT exits `0` for any unknown `--agent` value, so the exit code
says nothing about support: CT reads `agentKind` / `agentSessionId` and the startup line `  agent-menu: ok` instead, and only in the startup turn (agy's SessionStart runs
at the first message, so earlier values are `null` / `none (agy-plugin-missing)`). Only with that line does an agy Tower open agy's own menu `ask_question`, multi-choice
questions included (no drop choice; type 放棄 in "Other"); otherwise pauses use the text template. agy's Esc does not end the turn (the model gets `A1: User Skipped`),
so CT treats it as Esc and ends the turn briefly, because BAT hands the inbox answer over only after the turn ends. agy has no cross-session messages and no session name,
so Tower-to-Tower replies go through files the user forwards (as for Codex). When BAT does not support an agy Tower, do not run it in yolo.
It also fixes a session id bug for all three runtimes: a Codex or agy session started under Claude Code inherits `CLAUDE_CODE_SESSION_ID`, so Workers and Towers now first
decide their runtime from their own tools and read only that runtime's variable (`CLAUDE_CODE_SESSION_ID`, `CODEX_THREAD_ID`, `ANTIGRAVITY_CONVERSATION_ID`); a Codex Worker
or Tower now writes its own id. Work orders with a Workflow authorization are dispatched with `--agent claude-cli`. `bat_contract` stays 2; Claude Code is unchanged.
It was verified on a real machine with BAT 0.8.1-pre.7 and agy 1.5.20 (plus an agy Tower on the older BAT 0.8.1-pre.6, and a rerun of panel dispatch on BAT 0.8.1-pre.8), BAT-driven and judged by CT; the only miss was a
missing trust line in the dispatch summary, now a required sentence. Still unverified: picking a multi-choice answer directly in agy's menu, Windows PowerShell 5.1, an agy Worker
running a BMad workflow, not dispatching to agy when pstack owns a layer, Codex as a Tower or Worker (including a Codex Worker dispatched from BAT's panel), Codex next to agy, worktree
dispatch to agy, an agy plugin build of CT, Linux or remote agy, and `*insights` for agy.
The main chapters carry it now: `bat-integration.md` § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+） in brief with links, with pointers in `runtime-dispatch.md`,
`three-layer-arch.md` and `advanced-patterns.md`; the preview chapter `references/preview-antigravity-worker.md` is kept as the preview-period reference (file name and anchors
unchanged) and holds the reasons (why that install path, why decide the runtime first, why user-level rules do not reach agy, the Tower sections).
6.4.0 is a MINOR that replaces 6.3.0, with one change to the contract v2 inbox: you can answer in BAT's 「待辦」 tab while the Tower's native menu is open.
With BAT 0.8.1-pre.4 or later, BAT closes the menu and then sends the answer as one `U-n：…` line. BAT only knows that a menu is open, not which questions it holds,
so before opening a pause menu the Tower writes `menu_open` (`ids`: the `U-n` in that menu, 1–4, in question order; `opened_at` with a `+08:00` offset) in the last write
before the menu, right after the `awaiting_user` list (6.4.0: in one edit with the new items; 6.5.1–6.10.0: recommended as a separate edit; 6.10.1+: recommended in one edit with the new items again, checked after it, see above; split edits write it last and remove it first; readers do not
depend on key order). Every later write leaves the key out, so a leftover is cleared by the next write (startup included). `inbox_features` gains `menu`; `bat_contract` stays 2.
A closed menu is not reopened, whether the user or BAT pressed Esc: its unanswered questions stay open, the next reply says once, right after the confirmation lines, that
they can be answered in the inbox tab or the terminal, a new item gets a menu with only the new questions, and the Tower reopens the closed ones only when asked (「重問 U-n」).
Requirement menus have no `U-n` and get no `menu_open`. When one reply opens a menu for some questions and asks others as text (more than 4 options, or a free answer),
the text questions go into the first menu question, since text before a menu may never be shown; with more than 2 of them, or when they do not fit, that reply opens no menu.
Replies do not mention `menu_open`. The post-write check also rejects duplicate keys (`duplicate-key`: BAT cannot read a state file with one), with or without PyYAML.
An older BAT ignores `menu_open` (answer in the terminal menu); a new BAT with a CT 6.3.x Tower may see the closed menu's unanswered questions reopened, one extra Esc each.
It was verified on a real machine against BAT 0.8.1-pre.4 (plus CT 6.4.0 with BAT 0.8.1-pre.3 and CT 6.3.0 with the new BAT) and has no rule change from the 6.4.0-pre.2 preview
(only versions, labels and docs). Still unverified (7 items): a Codex Tower, BAT's `permission`／`elicitation` pauses, some mixed menu and text branches, the split-edit order,
the reminder when no new menu opens, Worker-question menus and `A-n` while a menu is open, and a Tower actually writing a duplicate key.
The main chapters carry it now: `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+） in brief with links, the duplicate-key check in `three-layer-arch.md` § Tower State（`_tower-state.md`）;
the preview chapter `references/preview-inbox-menu-handoff.md` is kept as the preview-period reference (file name and anchors unchanged) and holds the details, what was verified and what is not.
6.3.0 is a MINOR that replaces 6.2.0, with two changes to the contract v2 inbox. Words after `U-n：放棄` are now only the reason: the Tower logs them, does not act on them
and keeps the work order paused, and a new direction comes as a free answer `U-n：<text>` (BAT's 「其他」 box, the menu's "Other", or typing) — a behaviour change from 6.2.x.
And a question the Tower or a Worker asks whose options can all hold at once may be multi-choice (`awaiting_user[].multi: true`, at least 2 options, never a yolo breakpoint),
answered `U-n：A、C`, with possibly several recommended options and a multi-select menu that has no drop choice (type 「放棄」 in "Other").
The state file's `inbox_features` gains `multi`; `bat_contract` stays 2. BAT 0.8.0-pre.8 or later draws the ticks and has the inbox 「其他」 box; an older BAT shows the
question as single-choice and still accepts a typed `U-n：A、C`.
After handling answers the Tower confirms each one on its own line in the same reply, never with one summary sentence, and lists several codes in the order of the question's
`options` (as BAT sends them and as `recommended` lists them; a decision-log quote of the user's own words stays as typed). When that reply also opens a native menu,
the first question's text starts with 「剛才的回答：」 and the confirmations (separated by 「；」, one line), then the question itself: text before a menu may not be shown,
while the question text is always written and shown, and Claude Code repeats it after Esc. With more than 4 answers, or a free answer that needs explaining,
that reply opens no menu (confirmations as text; the next reply opens menus again). BAT needs no change for this; data format and the contract are unchanged.
It was verified on a real machine against BAT 0.8.0-pre.8 (plus CT 6.3.0 with BAT 0.8.0-pre.4 and CT 6.2.0 with the new BAT) and has no rule change from the 6.3.0-pre.3 preview
(only half a sentence on decision-log quotes, and `ct-help` now names BAT 0.8.0-pre.8). Still unverified: a Codex Tower, and the no-menu fallback.
The main chapters carry it now: `bat-integration.md` § 放棄只當原因、多選與確認行（v6.3.0+） in brief with links, plus a short pointer in `runtime-dispatch.md`;
the preview chapter `references/preview-dismiss-reason-multiselect.md` is kept as the preview-period reference (file name and anchors unchanged) and holds the details, what was verified and what is not.
6.2.0 is a MINOR that replaces 6.1.1: the contract v2 inbox gets a recommended option (listed first, its text ending in 「（推薦）」, and named by the new optional
`awaiting_user[].recommended`) and a way out (`U-n：放棄` to drop a decision, `A-n：略過` to drop an action, one item or a batch such as `U-1、U-3：放棄`;
the Tower applies no option and keeps the work order paused). With `interactive-prompts: on` a pause opens Claude Code's own option menu after writing the item
(a question with 1–3 options always ends with 「放棄（停下等新方向）」, a free-answer question is asked as text, Esc keeps the item and the next reply reminds;
text instead on Codex or when the BAT contract is not v2). The state file gains a top-level capability list `inbox_features: ["recommended", "dismiss"]`; `bat_contract` stays 2.
The setting `pending_reminder` (`every`／`on-change`) sets how often the reply-end line prints (GitHub issue #1). BAT shows the marker and the drop controls from 0.8.0-pre.4
(released the same day as CT 6.2.0); an older BAT still works and accepts a typed `U-n：放棄`. It was verified on a real machine against a test build of BAT 0.8.0-pre.4
and has no rule change from the 6.2.0-pre.2 preview (only the two row names of the state-file template's 〈編號追蹤〉 table were made explicit).
The main chapters carry it now: `bat-integration.md` § 推薦項、放棄與暫停選單（v6.2.0+） in brief with links, plus short pointers in `runtime-dispatch.md` and `ecosystem.md`;
the preview chapter `references/preview-inbox-recommended-dismiss.md` is kept as the preview-period reference (file name and anchors unchanged) and holds the details, what was verified and what is not.
6.1.1 is a patch: the session-usage script `ct-session-stats.py` reads `$CLAUDE_CONFIG_DIR/projects` (and, for `*insights tools`, `$CLAUDE_CONFIG_DIR` and
`$CLAUDE_CONFIG_DIR/.claude.json`) when `CLAUDE_CONFIG_DIR` is set, so closeout snapshots work in an isolated config directory; and two contract v2 rules are written down
(the decision log is created from its template when a `U-n`／`A-n` answer must be logged and the file does not exist yet; an `A-n：失敗` report that the Tower's re-check contradicts
becomes a new `U-n` for the user, not a BUG). Contract v2 fields, the BAT minimum, settings and commands are unchanged.
6.1.0 adds the BAT ↔ CT contract v2 (decisions waiting for the user `U-n`, actions only the user can do `A-n`, reminders, written into the `_tower-state.md` frontmatter
and shown read-only in Better Agent Terminal's new 「待辦」 tab; the startup declaration `--set-role tower --bat-contract 2`; a reply-end line listing open items in any terminal; the `user_inbox` setting).
It needs BAT 0.8.0-pre.3 or later for the inbox tab, notification protection and turn cards; an older BAT degrades on its own (one resend without the parameter, one fallback line at startup,
open items still listed at the end of every reply). It was verified on a real machine against a test build of BAT 0.8.0-pre.3 and has no rule change from the 6.1.0-pre.1 preview.
The main chapters carry it now: `bat-integration.md` § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+） in brief with links, plus short pointers in `runtime-dispatch.md`, `three-layer-arch.md`,
`work-order-lifecycle.md` and `ecosystem.md`; the preview chapter `references/preview-bat-contract-v2.md` is kept as the preview-period reference (file name and anchors unchanged) and holds the details, what was verified and what is not.
6.0.0 is the first stable release of the v6 line and replaces 5.15.0 as the stable line; 6.0.1 and 6.0.2 are its patches, 6.1.0 is the first MINOR after it, 6.1.1 its patch, then 6.2.0, 6.3.0, 6.4.0, 6.5.0, 6.6.0 and 6.7.0 the next MINORs, and 6.5.1 and 6.5.2 patches of 6.5.0 (downloads in the GitHub Release `ct-v6.7.0`, Latest; 6.6.0, 6.5.2, 6.5.1, 6.5.0, 6.4.0, 6.3.0, 6.2.0, 6.1.1, 6.1.0, 6.0.2, 6.0.1, 6.0.0 and 5.15.0 stay downloadable). Everything listed below from pre.1 through rc.1 shipped first as a pre-release (packaged only, alongside the stable line of the time); since 6.0.0 it is all part of the stable line.
v6.0.0 keeps the 5.x behavior when no `methodology*` setting is used, with one deliberate exception (since beta.1): BUG／PLAN／EXP are now on by default
(a setting that explicitly says `false` stays off). The chapters carried over from the stable guide (5.15.0) still hold; the three places that state the old default are updated.
beta.2 is the "which methodologies to adopt" release: a methodology is not something CT must adopt — BMAD is adopted (built in, default), pstack is optional,
Superpowers is not recommended (coexistence safeguards only), mattpocock/skills is an optional option-③ example with unproven quality benefit.
beta.3 is the status-hygiene and BAT Tower panel read contract release (BUG closeout criteria and `closed_reason`, closing a `PARTIAL` at the Tower's ruling,
the open-BUG review prompt, the optional customer-acceptance no-regression gate, decision-log format and condensation, the 400 KB hot-file budget);
the same batch of rules is in stable 5.13.0, so it is taught in the main chapters, and the Beta chapter only points to them.
beta.4 is the full-work-order-ID and BAT panel read contract (BAT `0.7.1-pre.9`) release (Workers send the full work order ID, prefix included, in notify, `--ask` and `--source`,
and check it against the frontmatter `id` before sending; the Tower tolerates a missing prefix; the panel contract follows pre.9's "cannot read" message and `critical` handling);
the same batch of rules is in stable 5.13.1, so it is also taught in the main chapters, and the Beta chapter only points to them.
beta.5 is the plugin-install-readiness release (the plugin marketplace text, plugin install paths as Layer 1, the call string per install method, Codex + BAT staying on the zip, which beta.6 changes to "by BAT version");
the same batch of rules is in stable 5.14.0, so it is taught in the main chapters, and the Beta chapter only points to them.
Pre-releases (beta, rc) ship **no plugin**: the marketplace lists stable releases only, so a beta or RC is installed from the zip, and plugin commands run in such a setup install the stable release next to it; stable releases from 6.0.0 on (now 6.5.2; Claude Code and Codex only, agy installs the zip) are on the marketplace.
The one v6-only difference was that § 路徑解析 counted both `~/.claude/plugins/` and `${CLAUDE_CONFIG_DIR}/plugins/` as Layer 1 (unverified); since beta.8 it is one path, as in stable 5.14.4.
beta.6 ports stable 5.14.1 and 5.14.2 (Tower-side templates use `<工單 ID>`, the marketplace also offers `bmad-guide`, Codex + BAT by BAT version,
the `AGENTS.md` project-context wording, the plugin-cache note); those rules are in stable 5.14.1／5.14.2, so they are taught in the main chapters.
It also lets methodology adapters find a methodology skill installed as a plugin (a probe resolves a skill root, a plugin probe may set `skill_root`,
the built-in `bmad.yaml` adds two plugin probes after the manual one, a one-time notice when a methodology is installed but unreadable): that part is v6-only
and is in the Beta chapter's § beta.6. The plugin probes were verified on a real machine before beta.8. The Beta still ships no CT plugin, but a beta user may install
just `bmad-guide` from the stable marketplace (it does not follow the CT version), and beta.6 finds it.
beta.7 ports stable 5.14.3: one Tower for several nested independent repos (work orders in the parent repo, the Worker runs there, sub-repos commit with `git -C`, no worktree isolation).
It is documentation only and the same text is in stable 5.14.3, so it is taught in `advanced-patterns.md` § 巢狀的獨立 repo; the Beta chapter only points to it.
beta.8 ports stable 5.14.4: the Tower looks for a methodology skill in its own runtime first (manual install, then plugin) and reads the other runtime's install only as a file source,
noting it once; the Claude plugin root is one path. Those rules are taught in `integration.md` § 偵測與降級 and `three-layer-arch.md`. The optional probe field `runtime`
and the reworked `bmad.yaml` (0.2.1) and `ct-adapter-pstack` (0.2.6) probes are v6-only and are in the Beta chapter's § beta.8.
beta.9 ports stable 5.15.0: a yolo Worker that asks several questions wakes the Tower once per batch (questions 1 … N-1 with `--ask --no-pty-write`, the last with `--submit`),
the Tower answers repeated notifications with a minimal check and never reminds the user twice, each question's 120 s lease counts on its own, and breakpoint A reads a notification by its tail.
Those rules are the same as stable 5.15.0, so they are taught in `work-order-lifecycle.md` (the yolo Tower-question channel) and `runtime-dispatch.md`; the Beta chapter's § beta.9 only points to them.
beta.10 is v6-only (stable 5.15.0 does not have it): session usage statistics (`*insights sessions` in `ct-insights`, the Worker's `session_ids`, the Tower's own session id,
the closeout backfill and snapshot; Tower usage is listed apart and never allocated), session evidence entering the learning flow (`ct-evolve --facts-from`, the existing confidence table, withdrawal),
and external enhancement governance (one learning mechanism; ECC Level 1 retired; mem0 Level 3 kept but enabled only when the project's local rules record an exception under the user-level plugin rule),
plus spec fixes (the Codex skill scanner recursion is verified, removing manually installed skills, leading spaces in helper output). Those are taught in the Beta chapter's § beta.10 sections
and in the main chapters that point to them (`advanced-patterns.md`, `work-order-lifecycle.md`, `integration.md`, `three-layer-arch.md`, `bat-integration.md`).
beta.11 is v6-only too: mid-flight addenda — while a Worker is still `IN_PROGRESS` the Tower writes `## 塔台補充（執行中 #N）` (not a Renew), and the Worker (`ct-exec`, and `ct-done` before its report)
checks the section headings at three fixed points (before validation, before the product commit, before the report) and reads only new sections; an optional cross-session nudge to the Tower's own Worker;
plus small items (`ct-help` explains `*insights sessions` and `--facts-from`, a second reason not to put `--settings` in BAT launch arguments, BAT `>= 0.7.3-pre.8` holding Worker notifications).
Those are taught in the Beta chapter's § beta.11：Worker 執行中接收塔台補充 and in `work-order-lifecycle.md`, `advanced-patterns.md`, `bat-integration.md`.
beta.12 is v6-only as well: the tool-list suggestion `*insights tools` (in `ct-insights`) reads the local Claude Code session logs and lists the skills, plugins, MCP servers, agent types and built-in tools
that are always loaded but rarely or never used, grouped by work order type, each with the layer to change it at (project, user, claude.ai account) and the key or interface;
it only suggests and never edits a setting, and core built-in tools (`Skill`, `Bash`, `Read`, …) are always kept. `*insights sessions` also counts slash commands and agent types now (snapshot `0.2`),
and packaging checks that no `SKILL.md` description contains angle brackets. Those are taught in the Beta chapter's § beta.12：工具清單建議 and in `advanced-patterns.md` (ct-insights).
rc.1 is the release candidate: the beta feedback period is over, features are frozen and only fixes land (no new feature, setting or command); if nothing needs fixing it becomes 6.0.0.
It fixes the wording of the Worker's addenda check points (`ct-exec` runs node 1 as the first step of Phase 3, `ct-done` states its check first), completes the `*insights tools` JSON field list
in `analysis-rules.md`, and corrects this guide's `ct-adapter-pstack` version to 0.2.6. Taught in the Beta chapter's § rc.1：正式版候選（只修錯）.
6.0.0 is the stable release: no feature or rule change from rc.1, only the version and labels (RC → stable); the CT plugin `ct` and this guide's plugin `ct-guide` are on the marketplace at 6.0.0. Taught in § 6.0.0：納入正式版.
6.0.1 is a patch with one rule and one script: how CT quotes string values in YAML frontmatter (a value with a backslash, e.g. a Windows path, goes in single quotes or uses
forward slashes, never inside double quotes; free text is always quoted) and a check after every frontmatter write, before the commit, with the standard-library-only
script `control-tower/scripts/check-frontmatter.py` (fallbacks: an available YAML parser, then a grep). No setting, command, field or contract changes; the BAT panel
contract stays v1. Taught in `three-layer-arch.md` § Tower State（`_tower-state.md`） (the 6.0.1 paragraph) and pointed to from `work-order-lifecycle.md` § frontmatter 欄位地圖.
6.0.2 is a patch that writes the long-content rule as what to do: the report and long sections go into the work order with the Edit or Write tool (no heredoc,
no `cat >>`), scripts, JSON and stdin content go to a scratchpad file first and are then run or sent with `<`, Python runs as `python -X utf8 -I -B`, and `*sync`
runs `check-frontmatter.py` on the hot zone and only reports. No setting, command, field or contract changes. Taught in `work-order-lifecycle.md`
§ Phase 4：Report And Commit（反序收尾） (the 6.0.2 paragraph).
What v6 adds (methodology adapters, the three adoption modes and per-methodology positioning, the `_tower-state.md` summary, the fixes from isolated trials P1／P1b／P3) was taught during the pre-release in one Beta chapter,
`references/preview-methodology.md`; since 6.0.0 that chapter is kept as the pre-release history (design rationale, test evidence, what each pre-release changed; file name and section anchors unchanged), and the main chapters carry the short version with links: methodology adapters in `integration.md` § 方法論轉接（v6.0.0+）, the Worker side in `work-order-lifecycle.md` § 方法論（v6.0.0+）.
Generates clickable SVG workflow diagrams for drill-down exploration via `sendPrompt()`.

## Positioning

This skill is the **textbook**: it explains *why* Control Tower is designed the way it is. It does not run commands or create work orders.

| Resource | Form | Analogy | Purpose |
|----------|------|---------|---------|
| **control-tower-guide** (this) | Standalone skill | 教科書 | Concepts, design rationale, architecture, the v4 → v5 worldview change |
| `ct-help` | CT skill (`/ct-help`, `$ct-help`) | 操作手冊 + 概念速答 | Short, executable answers: command syntax, settings, prefixes, BAT/YOLO in brief |
| beginner-tutorial | **Tower built-in mode**, not a skill — enabled when `experience-level=beginner` | 駕訓班教練 | In-session coaching inside a live Tower: lesson gates, violation detection, graduation |

**Who to ask when**: to *do* something now (exact flag, setting value, which command) → `ct-help`;
to *understand* why it works that way, or how the pieces fit → this guide;
to be coached while actually running a Tower → set `experience-level` to `beginner` in that Tower.
For exact rules (regexes, flags, paths), this guide points to `ct-help` or the CT reference instead of restating them.

## Command prefixes

CT skills have two entry points for the same skill: `/` in Claude Code and `$` in Codex (e.g. `/ct-exec T0001` and `$ct-exec T0001`).
v5.14.0+ (v6: the same text since v6.0.0-beta.5; on the marketplace since 6.0.0, pre-releases ship no plugin — zip only): CT can also be installed as the plugin `ct` from the `control-tower` marketplace. Claude Code keeps `/ct-exec` (full form `/ct:ct-exec`);
Codex with the plugin must use `$ct:ct-exec` (`$ct-exec` does not reach a plugin skill). BAT dispatch to Codex works with both installs on
BAT `>= 0.7.2-pre.1` (BAT sends `$ct-exec` or `$ct:ct-exec` depending on how CT is installed on the Codex side; v5.14.2, v6 since v6.0.0-beta.6), and only with the
zip manual install on older BAT.
Mention this whenever the user brings up plugin, marketplace or Codex; the rule lives in CT `auto-session.md` § 依安裝方式的 skill 呼叫字串.
`*` commands (e.g. `*evolve`) are built into a running Tower session. When explaining a command, show both `/` and `$` forms.
This guide itself is packaged as a standalone skill (zip) and, from v5.14.0 (stable only, 6.0.0 included; pre-release guides ship as a zip only), also as the plugin `ct-guide`; its frontmatter `name` stays `control-tower-guide`.

## When to use

- User asks "what is Control Tower", "how does CT work", "why Orchestrator/Worker", "why is the Worker stateless"
- User asks about the work order lifecycle, status buckets, frontmatter vs body table, or evidence lanes
- User asks about the three-layer architecture, Layer 1 write rules, or the memory hierarchy isomorphism
- User asks how dispatch works: auto-session, YOLO breakpoints (incl. breakpoint D), the yolo Tower-question channel (Worker asks the Tower, Tower decides within scope), Claude Code vs Codex Workers
- User asks about BAT: what it is, how CT and BAT split the work, how the two Towers collaborate, a Worker tab's lifecycle, scoped tokens, query channels, which BAT version a feature needs
- User asks about worktree isolation (`isolation: worktree`), merge work orders, the three merge modes, breakpoint E, or the isolated-branch SHA evidence
- User asks why a guardrail exists: Landing Zone Check, summary authority rule, single authoritative definition, versioning
- User asks about cross-project coordination (five types incl. HANDOVER/ADVISORY), mono-repo, nested independent repos under one Tower (v5.14.3; v6 since v6.0.0-beta.7), or multi-tower
- User asks about CT's relationship with BMad-Method (external bmad-guide), ECC (Level 1 retired in v6.0.0-beta.10), or mem0 (Level 3; v6.0.0-beta.10 needs a local-rules exception), or about external enhancement plugin governance (one learning mechanism), or how the Tower finds bmad-guide (zip or plugin install; v5.14.1, v6 through adapter probes since v6.0.0-beta.6)
- User asks about BUG/PLAN/EXP, archive (6.15.0+: the hot-zone hint, `archive_hint_threshold`, W5; 6.16.0+: 〈立即待辦〉 archived at wrap-up, S1), migration, knowledge pipeline, Playbooks, or `*evolve`
- User asks how Claude Code Workflow fits CT (Skill / Playbook / Workflow split, `ct-evolve --workflow`, why there is no dispatch matching yet, the `workflow_integration` switch, Worker authorization, `*insights workflow`)
- User asks about Worker safety (scope guard, three-strikes, onion detector, duration alert, reverse-order closeout)
- User asks how to install CT: zip manual install vs the plugin marketplace (v5.14.0; v6 since 6.0.0; pre-releases ship no plugin), migrating between them, which copy wins when both exist, auto-update, Codex + BAT
- User is upgrading from v4 and wants to know what changed
- User asks about `*clear`, 「收工」, 「收尾」 or switching the Tower to a new conversation (6.6.0, stable; first previewed in 6.6.0-pre.1～pre.2): why a checklist, what C0–C6 and W1–W4 check,
  why 「可以 clear」 needs every blocking item, the clear exit vs the 收工 exit (and 「收工 push」), why a Worker in progress does not block, the context-threshold reminder (why the status line
  percentage is usable, why the 1M in brackets is not the effective window, why BAT's threshold wins, why it only suggests, the status line example), how BAT's automatic new conversation works (BAT 0.8.2-pre.5, turned on in BAT settings) and how to cancel it, extra checks in `_local-rules.md` → `references/preview-tower-wrapup-clear.md`
  (say that BAT tested its side with automated tests, including that typing cancels the countdown, and that since 6.6.0 the automatic new conversation and the threshold reminder have also run in a real Tower session;
  6.7.0: when the project folder is not a git repo, C6 lists the Tower files written plus verification evidence and still blocks)
- User asks about Antigravity CLI (`agy`) as a Worker or as a Tower (6.5.0 stable: which BAT version, how to open an agy Tower, `--agent antigravity`, why the exit code is no signal, `agent-menu: ok`, `ask_question`, `A1: User Skipped`, why replies between Towers go through files, why not yolo on an unsupporting BAT): how it is dispatched, how to tell whether BAT supports it (`agentSessionId`), where to install it and why not
  `~/.agents/skills/`, why the session id now depends on the runtime (and Codex writes `CODEX_THREAD_ID`), why rules in `CLAUDE.md` do not reach agy, `--agent claude-cli` for Workflow
  work orders → `references/preview-antigravity-worker.md` (say that it is a preview, not released, stable still 6.4.0, and that Worker and Tower are accepted together)
- User asks about answering in BAT's inbox tab while the Tower's menu is open (6.4.0, stable; first previewed in 6.4.0-pre.1～pre.2): `menu_open`, `inbox_features` `menu`,
  why BAT needs to know which `U-n` are in the menu, why `menu_open` is cleared on every write, why a closed menu is not reopened, 「重問 U-n」, the rewritten race rule,
  old BAT or old CT, why `menu_open` sits right after `awaiting_user`, why text questions go into the menu's question, and the duplicate-key check;
  6.5.1: why `menu_open` is written in a separate edit right before the menu, and what happens to an answer sent before the menu opens (BAT 0.8.2-pre.1);
  6.10.1: why `menu_open` goes back to the same write as the new `awaiting_user` items (commit first, check after), and why each menu question's `header` is its number;
  6.5.2: whether the Tower must declare again after a BAT restart or upgrade, why a panel Worker gets a mode only from BAT 0.8.2-pre.3, why the worktree is now removed by hand
  after a merge, and what `bad-indent`／`plain-key-suspicious` catch
  → `references/bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+） first, then `references/preview-inbox-menu-handoff.md` for the details (say that it is part of the stable line since 6.4.0; the handoff needs BAT 0.8.1-pre.4 or later, an older BAT ignores `menu_open`)
- User asks about multi-choice questions or what words after 「放棄」 mean (6.3.0, stable; first previewed in 6.3.0-pre.1～pre.3): `multi`, `U-n：A、C`, several recommended options,
  the multi-select menu and "Other", why breakpoints stay single-choice, why the drop reason is not acted on, where a new direction goes,
  why the confirmation lines go into the menu's first question (pre.3; before the menu in pre.2) and why codes follow the `options` order (pre.2), a new BAT with a 6.2.x Tower → `references/bat-integration.md` § 放棄只當原因、多選與確認行（v6.3.0+） first, then `references/preview-dismiss-reason-multiselect.md` for the details (say that it is part of the stable line since 6.3.0; ticks and the inbox 「其他」 box need BAT 0.8.0-pre.8 or later, an older BAT accepts a typed `U-n：A、C`)
- User asks about the inbox recommended option or dropping items (6.2.0, stable; first previewed in 6.2.0-pre.1／pre.2): 「（推薦）」 and `recommended`, `U-n：放棄`, `A-n：略過`, batches,
  why `inbox_features` instead of contract 3, which BAT shows what, pauses as a native menu (`interactive-prompts`), the menu's 放棄 choice, Esc on a menu, `pending_reminder` → `references/bat-integration.md` § 推薦項、放棄與暫停選單（v6.2.0+） first, then `references/preview-inbox-recommended-dismiss.md` for the details (say that it is part of the stable line since 6.2.0; the marker and drop controls need BAT 0.8.0-pre.4 or later, an older BAT accepts a typed `U-n：放棄`)
- User asks about the BAT ↔ CT contract v2 (6.1.0, stable; first previewed in 6.1.0-pre.1): why questions got lost, `U-n`／`A-n`, BAT's 「待辦」 tab, how to answer, the reply-end line, `--bat-contract 2` and `hooks:` at startup, `user_inbox`, old BAT or non-BAT terminals, what was verified on a real machine — say that it is part of the stable line since 6.1.0 and needs BAT 0.8.0-pre.3 or later (an older BAT degrades)
- User asks about v6 (6.0.0, stable; formerly the beta／RC pre-releases): methodology adapters (BMAD, pstack, …), whether a methodology must be adopted at all and each one's positioning (BMAD adopted, pstack optional, Superpowers not recommended／coexistence only, mattpocock/skills as an option-③ example), using mattpocock/skills in a CT project, swapping or layering methodologies, the three adoption modes (full install／skills only／partial reference) and which are tested (③ tested in P3, ② not), the `methodology*` settings, the `### 方法論邊界` section, SessionStart injection, Codex hook trust, dual injection, the `_tower-state.md` machine-readable summary, BUG／PLAN／EXP on by default, env detection listing names only (bash `compgen -e`, one variable per command), `CLAUDE_CONFIG_DIR`／`CODEX_HOME`, what the isolated trials (P1／P1b／P3) changed, what beta.3 changed (status hygiene and the BAT panel read contract — the same rules as stable 5.13.0, taught in the main chapters), what beta.4 changed (the full work order ID in reports and the BAT panel contract for `0.7.1-pre.9` — the same rules as stable 5.13.1, taught in the main chapters), what beta.5 changed (plugin-install readiness — the same rules as stable 5.14.0, taught in the main chapters; the Beta itself ships no plugin), or what beta.6 changed (the ported 5.14.1／5.14.2 rules, taught in the main chapters; adapter plugin probes and `skill_root`, v6-only), or what beta.7 changed (the ported 5.14.3 nested-independent-repos layout, taught in `advanced-patterns.md`), or what beta.8 changed (the ported 5.14.4 per-runtime search order and single Claude plugin root, taught in `integration.md`; the probe field `runtime`, v6-only), or what beta.9 changed (the ported 5.15.0 question batching, minimal check for repeated notifications, per-question lease and tail reading of notifications, taught in `work-order-lifecycle.md` and `runtime-dispatch.md`), or what beta.10 changed (v6-only: session usage statistics, session evidence via `ct-evolve --facts-from`, ECC Level 1 retired, mem0 Level 3 only with a local-rules exception, the Codex scanner and skill-removal fixes), or what beta.11 changed (v6-only: mid-flight addenda `## 塔台補充（執行中 #N）` and the Worker's three check points, `ct-done` checking before its report, the optional nudge to the Tower's own Worker, the BAT notes), or what beta.12 changed (v6-only: the tool-list suggestion `*insights tools` — suggest only, each item with its layer, core built-in tools kept; `skills_invoked` counting slash commands, `agents_invoked`, snapshot `0.2`; the angle-bracket packaging check), or what rc.1 is (the release candidate: features frozen, fixes only; what it fixed), or what 6.0.0 changed (the stable release; no change from rc.1 beyond version and labels, the plugin on the marketplace) — say that since 6.0.0 these are part of the stable line (which replaces 5.15.0), and that the Beta／RC labels in the Beta chapter describe the pre-release period

## How to respond

1. **Identify the topic category** and read the appropriate reference file(s) — only the ones needed
2. **Answer in Traditional Chinese (zh-TW)**
3. **Accompany with an interactive SVG diagram** using the Visualizer tool; read `references/diagrams.md` first
4. **Make nodes clickable** with `sendPrompt('介紹 [topic]')` for drill-down

## Response modes

### Learning mode (概念理解)
When user asks "what is X", "why does X work this way", "explain X":
- Lead with clear prose explanation of the concept and design rationale
- Follow with contextual diagram showing where X fits in the CT ecosystem
- Add tips, common misconceptions, and design trade-offs

### Practical mode (實戰查詢)
When user asks "how to get started", "what should I do next", "how to set up":
- Lead with concrete steps and command examples (`/` and `$` forms)
- Show quick-reference: prerequisites → actions → expected outcomes
- Follow with a focused diagram highlighting the relevant workflow
- For exact flags or setting syntax, point to `ct-help`

### Comparison mode (比較釐清)
When user asks "difference between X and Y", "when to use X vs Y":
- Lead with side-by-side comparison table
- Explain the design reasoning behind the distinction
- Show positioning diagram with clear boundaries

## Audience routing

### Beginner indicators
Keywords: 入門, 開始, 新手, 第一次, 什麼是, 怎麼用, 基礎
→ Start with `concepts.md` + `ecosystem.md`, progress to `work-order-lifecycle.md`

### Advanced indicators
Keywords: 三層, 同構, Layer 1, 跨專案, HANDOVER, mono-repo, 巢狀 repo, 多 repo 塔台, `git -C`, 除錯, 品質閘門, 中斷, 學習萃取, 三區學習, insights, FIELDGUIDE, 三振, 範圍守護, 洋蔥, 歸檔, 遷移, auto_commit, BUG/PLAN/EXP 生命週期, Playbook, 知識管線, Renew, 反序寫入, 決策日誌, Tower State, 機器可讀摘要, `summary_version`, 決策日誌收斂, 結案判準, `closed_reason`, 未結 BUG 清理, PARTIAL 當下收尾, 塔台收尾補記, 不回歸閘, `customer_acceptance_gate`
→ Route to `three-layer-arch.md`, `advanced-patterns.md`, or `work-order-lifecycle.md`

### Workflow indicators
Keywords: Workflow, 三分法, `--workflow`, `[WF-CANDIDATE]`, `_workflows/`, 知識卡, 適配度, WFC, 工具型, 派工型, `.claude/workflows/`, `workflow_integration`, token 焦慮, Workflow 授權, 子代理記錄, `*insights workflow`, 預篩, 排除守門, G2
→ Route to `concepts.md` § Workflow：單張工單內的執行方式 (v5.11.0: § v5.11.0：回測沒過之後，先做便宜的部分); rules in `advanced-patterns.md` (ct-insights / ct-evolve); script location in `three-layer-arch.md`

### Runtime & governance indicators
Keywords: YOLO, auto-session, 斷點, 斷點 D, 塔台代決, 提問通道, `T#### 提問`, 一批提問只叫醒一次, `--no-pty-write`, 重複通知, 回報 ID 缺前綴, 送出前比對, `worker_question_timeout`, CT_MODE, Codex, `$ct-exec`, `$ct:ct-exec`, 降級鏈, 成功判讀, 落點檢查, Landing Zone, repo identity, expect_missing, 摘要授權, 單一權威, 版本治理, 棄用條款, 合併護欄
→ Route to `runtime-dispatch.md` or `governance.md`

### Install indicators
Keywords: 安裝, 升級, plugin, marketplace, `ct@control-tower`, `ct-guide`, auto-update, 自動更新, `claude plugin`, `codex plugin`, zip 手動安裝, 遷移, 並存, `/ct:ct-exec`, `$ct:ct-exec`, `skill-backups`
→ Route to `governance.md` § plugin marketplace：另一種安裝方式（v5.14.0／v6.0.0-beta.5 條文；v6 自 6.0.0 起上架） and § 安裝流程（zip 手動安裝）; Layer 1 paths in `three-layer-arch.md`; the Codex + BAT rule (by BAT version, v5.14.2／v6.0.0-beta.6) in `bat-integration.md` § 誰負責 `/` 還是 `$`. For a v6 beta or RC user (pre-release), say first that pre-releases ship no CT plugin and must not be installed from the marketplace (installing only `bmad-guide` from it is fine); a 6.0.0 user may use the marketplace

### BAT indicators
Keywords: BAT, Better Agent Terminal, BAT 塔台, CT-T###, worker_auto_close, Worker 回收, `--set-role`, 分頁標題, 範圍權杖, Worker 分頁, `Forbidden`, `RECOVERY_PENDING`, `--isolation`, `CT_HOME`, `--worktree-status`, BAT MCP, `mcp__bat__*`, `blocked`, `blockedDetection`, `--wait-started`, `agentStarted`, Worker 啟動確認, exit `8`, `--ask`, `bat_wait_question`, `bat_list_questions`, `--answer`, `blockedReason: tower`, `blockedReason: input`, `blockedDetection: osc`, OSC 7501, codex 在等使用者, BAT 問答通道, BAT 版本, BAT 塔台面板, 面板讀取契約, 頁面空了, 大小預算, 400 KB, 512 KiB, `File too large`, 無法讀取, `critical`, 工單前綴, 完整工單 ID, `--source`, 標 Done, 一次關掉 Worker 分頁
→ Route to `bat-integration.md`

### Isolation & merge indicators
Keywords: worktree, `isolation`, 隔離派工, `ct/T####`, 合併工單, `merge_mode`, 機械合併, 衝突解決, 等價移植, 直接合併判準, 斷點 E, `validated_sha`, `head_sha`
→ Route to `work-order-lifecycle.md` § worktree 隔離與合併工單; BAT-side details to `bat-integration.md`; guardrail rationale to `governance.md` § 合併護欄

### v6 indicators (v6 stable line, now 6.5.2; the Beta chapter keeps the pre-release history)
Keywords: v6, 6.0.0, 6.0.1, 6.0.2, 正式版, 長內容先寫檔, heredoc, `-X utf8`, `*sync` 自檢, YAML 引號, 反斜線, 寫入後自檢, `check-frontmatter.py`, Beta, RC, rc.1, 正式版候選, 功能凍結, beta.1, beta.2, beta.3, beta.4, beta.5, beta.6, beta.7, beta.8, beta.9, beta.10, beta.11, beta.12, 工具清單建議, `*insights tools`, 載入但沒用到, `skillOverrides`, `enabledPlugins`, `TOOLS_CORE_BUILTIN`, 核心內建工具, `agents_invoked`, 執行中補充, 塔台補充（執行中, Tower Addenda Check, 節點檢查, 重讀工單, 檔案已變更, 待送通知, session 用量, token 用量, `*insights sessions`, `session_ids`, `CLAUDE_CODE_SESSION_ID`, 塔台 session id, 收單快照, `_insights/`, `ct-session-stats.py`, 塔台用量不攤分, 候選事實, session 證據, `--facts-from`, `ct-session-fact`, 撤回候選, ECC Level 1 退場, 外部增強外掛治理, `--settings`, beta 沒有 plugin, `skill_root`, plugin probe, adapter 偵測 plugin, probe `runtime`, 依 runtime, 只當讀檔來源, 預覽, 狀態衛生, 同批規則, 方法論不是一定要引入, 不必引入, 要不要引入, 各家定位, 引入, 選用, 不建議引入, 共存, 共存防護, 結論閘門, 效益未實證, mattpocock, mattpocock/skills, `mp-`, `VENDOR.md`, `policy.allow_implicit_invocation`, ③ 已實測, P3, T0327, `compgen -e`, 一個變數一個指令, 方法論轉接, methodology adapter, adapter, 主方法論, 抽換, 分層疊加, 疊加, 5 層, `methodology`, `methodology_<layer>`, `inherit`, 這張用 X 做, 工單覆寫, `resolved_from`, pstack, `ct-adapter-pstack`, `ct-adapter-<id>`, `adapter_version`, `tested_version`, `bmad.yaml`, `_adapters/`, guide skill, 引入方式, 完整安裝, 只引用 skill, skills-only, 部分參考, 本地副本, `disable-model-invocation`, 方法論邊界, 邊界段, 【只允許】, 【不使用】, `methodology_guard`, SessionStart 注入, `methodology_ambient`, 方法論執行紀錄, compact 後重讀, hook 信任, Hooks need review, 雙注入, Superpowers, HARD-GATE, `always_on_tokens`, 未量測, `subagent_writes`, 背景子代理, 子 skill, 交付層, scratchpad 退路, 暫存目錄, 塔台語言, 預設開啟, `enable_bug_tracking`, `_bug-tracker.md`, `_backlog.md`, 待辦池, 臭蟲分頁, 只列名稱, 環境偵測, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, 隔離設定目錄, 隔離試用, P1, P1b, T0314, T0315, V1, V2a, V2b, 已知未驗, 機器可讀摘要, `summary_version`, BAT 總覽, 預發行 Release
→ For what a v6 feature is and how it is used, start from the main chapter (`integration.md` § 方法論轉接（v6.0.0+）, `work-order-lifecycle.md` § 方法論（v6.0.0+）, `advanced-patterns.md`), then `preview-methodology.md` for the design rationale, test evidence and pre-release history; say that since 6.0.0 these are part of the stable line (6.0.0 replaces 5.15.0), and that the chapter's Beta／RC labels describe the pre-release period.
beta.3's status-hygiene and BAT-panel rules are the same as stable 5.13.0: teach them from the main chapters (`work-order-lifecycle.md`, `three-layer-arch.md`, `bat-integration.md` § BAT 塔台面板讀取契約, `ecosystem.md` § 設定系統); the Beta chapter's § beta.3：狀態衛生與 BAT 塔台面板讀取契約 only maps them and adds the Beta-only notes.
beta.4's full-work-order-ID and BAT-panel (pre.9) rules are the same as stable 5.13.1: teach them from the main chapters (`work-order-lifecycle.md` § 回報與通知用完整工單 ID, `runtime-dispatch.md` § 斷點, `bat-integration.md` § Worker 執行與通知 and § BAT 塔台面板讀取契約, `three-layer-arch.md` § `_bug-tracker.md` 和 `_backlog.md`); the Beta chapter's § beta.4：通知用完整工單 ID 與 BAT 塔台面板讀取契約 only maps them and adds the Beta-only notes.
beta.5's plugin-install-readiness rules are the same as stable 5.14.0: teach them from the main chapters (`governance.md` § plugin marketplace：另一種安裝方式, `three-layer-arch.md` § plugin 安裝路徑也是 Layer 1, `bat-integration.md` § 誰負責 `/` 還是 `$`, `ecosystem.md` § 三軌前綴：`*`、`/`、`$`); the Beta chapter's § beta.5：plugin 安裝就緒 only maps them and adds the Beta-only notes (no plugin for the Beta, both plugin paths count).
beta.6's ported rules are the same as stable 5.14.1／5.14.2: teach them from the main chapters (`work-order-lifecycle.md` § 回報與通知用完整工單 ID, `bat-integration.md` § 誰負責 `/` 還是 `$`, `governance.md` § plugin marketplace：另一種安裝方式, `integration.md` § 偵測與降級); the adapter plugin probes and `skill_root` are v6-only and live in the Beta chapter's § beta.6：移植 5.14.1／5.14.2、adapter 偵測 plugin, which also maps the ported rules.
beta.7's nested-independent-repos layout is the same text as stable 5.14.3: teach it from `advanced-patterns.md` § 巢狀的獨立 repo (and `work-order-lifecycle.md` for `repo`); the Beta chapter's § beta.7：移植 5.14.3（巢狀的獨立 repo） only points to it.
beta.8's ported search order and single Claude plugin root are the same rules as stable 5.14.4: teach them from `integration.md` § 偵測與降級 and `three-layer-arch.md` § plugin 安裝路徑也是 Layer 1; the probe field `runtime` and the `bmad.yaml`／`ct-adapter-pstack` probe changes are v6-only and live in the Beta chapter's § beta.8：移植 5.14.4、probe 依 runtime.
beta.9's ported question-batching rules are the same as stable 5.15.0: teach them from `work-order-lifecycle.md` (〈一批只叫醒塔台一次〉 and the BAT channel), `runtime-dispatch.md` § 斷點 and `bat-integration.md`; the Beta chapter's § beta.9：移植 5.15.0（一批提問只叫醒塔台一次） only points to them.
beta.10 is v6-only: teach session usage from § beta.10：session 用量統計（PLAN-004 ⑥）, session evidence from § beta.10：session 證據怎麼進學習流程（PLAN-004 ⑦）, and ECC Level 1 retirement plus the mem0 Level 3 condition from § beta.10：ECC Level 1 退場 and `integration.md` § Level 3 › 啟用條件; the main chapters (`advanced-patterns.md`, `work-order-lifecycle.md`, `three-layer-arch.md`, `governance.md`) carry the short versions.
beta.11 is v6-only: teach mid-flight addenda from § beta.11：Worker 執行中接收塔台補充 (what was verified with isolated `claude -p` and what waits for real dispatch); the main chapters (`work-order-lifecycle.md` § Worker Renew 機制 and the `ct-done` paragraph, `advanced-patterns.md` § 跨 session 通知對方塔台, `bat-integration.md` § Worker 執行與通知 and the `--settings` paragraph) carry the short versions.
beta.12 is v6-only: teach the tool-list suggestion from § beta.12：工具清單建議 (what it reads, suggest only, each item's layer, why core built-in tools are kept, which levers were measured and which are not); `advanced-patterns.md` (ct-insights) carries the short version.
rc.1 is the release candidate: teach what an RC means and what it fixed from § rc.1：正式版候選（只修錯）; the fixes change wording only (the three check points and their meaning are unchanged).
6.0.0 is the stable release: teach it from § 6.0.0：納入正式版 (no change from rc.1 beyond version and labels; upgrading from 5.15.0: CT `CHANGELOG.md` [6.0.0] and install guide § 2.65).
6.0.1 is a patch: teach the frontmatter quoting rule and the post-write check from `three-layer-arch.md` § Tower State（`_tower-state.md`） (authority: CT `memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢; upgrading from 6.0.0: CT `CHANGELOG.md` [6.0.1] and install guide § 2.66).
6.0.2 is a patch: teach why long content goes through a file from `work-order-lifecycle.md` § Phase 4：Report And Commit（反序收尾） (authority: CT `ct-exec/SKILL.md` § Long Content Via Files; `*sync` self-check: CT `work-order-system.md` § 主方法論 tracker 同步; upgrading from 6.0.1: CT `CHANGELOG.md` [6.0.2] and install guide § 2.67).
6.1.0 is a stable MINOR: teach the BAT ↔ CT contract v2 from `bat-integration.md` § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+） and the preview chapter (see the contract v2 indicators below; upgrading from 6.0.2 or 6.1.0-pre.1: CT `CHANGELOG.md` [6.1.0] and install guide § 2.69).
6.1.1 is a patch: teach the `CLAUDE_CONFIG_DIR` default paths from `advanced-patterns.md` (ct-insights, Session 用量統計) and `work-order-lifecycle.md` (closeout snapshot),
and the two contract v2 additions from `bat-integration.md` § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+） and `three-layer-arch.md` (decision log) (authority: CT
`ct-insights/references/analysis-rules.md`, `decision-log-system.md` § 注意事項, `memory-protocol.md` § 契約 v2 欄位; upgrading from 6.1.0: CT `CHANGELOG.md` [6.1.1] and install guide § 2.70).
6.2.0 is a stable MINOR: teach the inbox recommended option, dropping items, pauses as a menu and `pending_reminder` from `bat-integration.md` § 推薦項、放棄與暫停選單（v6.2.0+） and the preview chapter (see the inbox indicators below; upgrading from 6.1.1, 6.2.0-pre.1 or 6.2.0-pre.2: CT `CHANGELOG.md` [6.2.0] and install guide § 2.71).
6.3.0 is a stable MINOR: teach the drop reason, multi-choice and the confirmation lines from `bat-integration.md` § 放棄只當原因、多選與確認行（v6.3.0+） and the preview chapter (see the drop reason indicators below; upgrading from 6.2.0, 6.3.0-pre.1, pre.2 or pre.3: CT `CHANGELOG.md` [6.3.0] and install guide § 2.72).
6.4.0 is a stable MINOR: teach the inbox menu handoff from `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+） and the preview chapter, the duplicate-key check from `three-layer-arch.md` § Tower State（`_tower-state.md`） (see the inbox menu handoff indicators below; upgrading from 6.3.0, 6.4.0-pre.1 or pre.2: CT `CHANGELOG.md` [6.4.0] and install guide § 2.73).
6.5.0 is a stable MINOR: teach Antigravity CLI as a Worker and a Tower, and the runtime-first session id, from `bat-integration.md` § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+） and the preview chapter (see the Antigravity CLI indicators below; upgrading from 6.4.0, 6.5.0-pre.1 or pre.2: CT `CHANGELOG.md` [6.5.0] and install guide § 2.74).
6.5.1 is a stable PATCH: teach the recommended two-step `menu_open` write and answers sent before the menu opens from `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+） › 為什麼 `menu_open` 分兩步寫（v6.5.1+） (see the inbox menu handoff indicators below; upgrading from 6.5.0: CT `CHANGELOG.md` [6.5.1] and install guide § 2.75).
6.5.2 is a stable PATCH: teach the BAT reattach, the panel Worker's mode and the hand-made worktree cleanup from `bat-integration.md` (sections named in the opening
paragraph), and the new frontmatter checks from `three-layer-arch.md` § Tower State（`_tower-state.md`） (upgrading from 6.5.1: CT `CHANGELOG.md` [6.5.2] and install guide § 2.76).
6.6.0 is a stable MINOR: teach the wrap-up checklist `*clear`, the context-threshold reminder and BAT's automatic new conversation from `references/preview-tower-wrapup-clear.md`
(see the wrap-up indicators below; upgrading from 6.5.2, 6.6.0-pre.1 or pre.2: CT `CHANGELOG.md` [6.6.0] and install guide § 2.77).
6.7.0 is a stable MINOR: teach BMAD v7 `bmad7` from `references/preview-bmad7.md` and the C6 exception for a folder that is not a git repo from `references/preview-tower-wrapup-clear.md`
(see the `bmad7` indicators below; upgrading from 6.6.0 or the 6.7.0 previews: CT `CHANGELOG.md` [6.7.0] and install guide § 2.78).
6.8.0 is a stable MINOR: teach the project prefix on pending numbers from `references/preview-pending-ids-prefix.md`
(see the project prefix indicators below; upgrading from 6.7.0 or 6.8.0-pre.1: CT `CHANGELOG.md` [6.8.0] and install guide § 2.79).
6.8.1 is a stable PATCH: teach the long-form reminder and the measured Known unverified items from `references/preview-pending-ids-prefix.md`
(upgrading from 6.8.0: CT `CHANGELOG.md` [6.8.1] and install guide § 2.80).
6.9.0 is a stable MINOR: teach `auto_commit` covering Tower files from `references/preview-auto-commit-tower-files.md`
(see the Tower-file commit indicators below; upgrading from 6.8.1 or 6.9.0-pre.1: CT `CHANGELOG.md` [6.9.0] and install guide § 2.81).
6.10.0 is a stable MINOR: teach the work order deliverables (`deliverables`) from `references/preview-workorder-deliverables.md`
(see the deliverables indicators below; upgrading from 6.9.0 or 6.10.0-pre.1: CT `CHANGELOG.md` [6.10.0] and install guide § 2.82).
6.10.1 is a stable PATCH: teach the one-step `menu_open` write and the menu `header` rule from `bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+）
› 為什麼 6.10.1 改回同一筆寫入、選單 `header` 寫題號（v6.10.1+） (see the inbox menu handoff indicators below; upgrading from 6.10.0: CT `CHANGELOG.md` [6.10.1] and install guide § 2.83).
6.11.0 is a stable MINOR: teach the tiered hot-file budget (`ctReadLimitBytes`) from `references/preview-read-limit-budget.md`
(see the hot-file size budget indicators below; upgrading from 6.10.1 or 6.11.0-pre.1: CT `CHANGELOG.md` [6.11.0] and install guide § 2.84).
6.12.0 is a stable MINOR: teach the API-credit Worker (two switches, decision table, `--credit api` dispatch, exit 14, redispatch on subscription, cost, and the
Worker side `CT_RUN_MODE=print`) from `references/preview-api-credit-worker.md` (see the API-credit Worker indicators below; upgrading from 6.11.0,
6.12.0-pre.1 or 6.12.0-pre.2: CT `CHANGELOG.md` [6.12.0] and install guide § 2.85).
6.12.1 is a stable PATCH with no new chapter: the `*insights sessions` price table gains Claude Opus 5.6, Sonnet 5.6, Fable 5.2 and Sonnet 5.5; answer from CT
`CHANGELOG.md` [6.12.1] and install guide § 2.86 (see the API-credit Worker indicators below; upgrading from 6.12.0: only `ct-insights` content changes).
6.13.0 is a stable MINOR with no new chapter: unpriced-model list and `unpriced_tokens` in `tower_usage`/`other_usage`, the Haiku 5.5 long-prompt split, and the
API-credit Worker model factors (Fable 2, Haiku 0.025, Sonnet 0.5, otherwise 1; floor USD 1) with the recalculated budgets; answer from CT `CHANGELOG.md` [6.13.0],
install guide § 2.87 and `references/preview-api-credit-worker.md` (upgrading from 6.12.1: `ct-insights` and `auto-session.md` § API 額度 Worker change).
6.14.0 is a stable MINOR (finalized from the 6.14.0-pre.1 preview): teach the `bmad7` move to Amelia and the v6 multi-story work order from `references/preview-bmad7.md`
(see the `bmad7` indicators below; upgrading from 6.13.0 or 6.14.0-pre.1: CT `CHANGELOG.md` [6.14.0] and install guide § 2.88; only `control-tower` content changes).
6.15.0 is a stable MINOR with no new chapter: teach the hot-zone hint from `references/advanced-patterns.md` § 歸檔操作 (why two conditions, why a separate key),
the `RECOVERY_PENDING` stop from `bat-integration.md`, and the rest from CT `CHANGELOG.md` [6.15.0] and install guide § 2.89 (upgrading from 6.14.0:
`control-tower`, `ct-insights` and `ct-help` content changes; the new key needs no setting).
6.16.0 is a stable MINOR with no new chapter: teach the Tower read budget from `references/preview-read-limit-budget.md` § 6.16.0 起：塔台讀取預算,
the 〈立即待辦〉 rule and S1 from `references/three-layer-arch.md` and `references/preview-tower-wrapup-clear.md`, the two question kinds from
`references/work-order-lifecycle.md`, and the rest from CT `CHANGELOG.md` [6.16.0] and install guide § 2.90 (upgrading from 6.15.0: `control-tower`,
`ct-exec`, `ct-insights` and `ct-help` content changes; no new key).
Which methodologies to adopt (and why Superpowers is not recommended) → § 方法論不是一定要引入：各家定位; mattpocock/skills → § 在 CT 專案使用 mattpocock/skills; P3 findings → § 實測 P3. Never present a methodology as recommended beyond its positioning there.
For the old Level 2 (external bmad-guide) still read `integration.md` § Level 2, then the Beta chapter's § 從 Level 2 到方法論轉接.
For env detection also read `bat-integration.md` § 兩組環境變數，兩個角色 (listing names only is the same as in 5.12.7+; the bash `compgen -e` form and one-variable-per-command are v6-only, not in 5.x).

### API-credit Worker indicators (v6.12.0 stable)
Keywords: 6.12.0, 6.12.0-pre.2, 6.12.0-pre.1, 正式版, 預覽, 0.8.4-pre.6, 軟上限, 覆寫下限, 不檢查剩餘, `ahead 0`, 兩層開關, BAT 開關, 判斷表, `--credit api`, `--max-budget-usd`, exit 14, `CREDIT_UNAVAILABLE`, 改派訂閱一次, 包裝程式代送,
`apiCreditWorker`, `apiCost`, `credit: api`, `api_max_budget_usd`, `api_model`, `api_cost_usd`, `api-credit`, 為什麼沒用 API 額度, 花費從哪裡看, 專案不用 API 額度, API 額度, API key, 附送額度, `CT_RUN_MODE`, `print`, `claude -p`, print 模式, 不等待, 不問人, 沒有人在看, `需要協助`, `BLOCKED`,
`worker_question_timeout` 0, `CT_INTERACTIVE` 0, AskUserQuestion, 背景子代理, Workflow 不啟動, 終態工單, ct-done 不執行, `api_credit_worker`, 改派訂閱,
`*insights sessions` worktree, `.bat-worktrees`, 漏算, 6.12.1, 價目表, `pricing.json`, Opus 5.6, Sonnet 5.6, Fable 5.2, 未計價, `unpriced_tokens`,
6.13.0, `unpriced_models`, 未計價模型, Haiku 5.5, 長 prompt, 分段計價, `long_context`, 模型係數, Fable 係數, Haiku 係數, 預算重算
→ Teach from `references/preview-api-credit-worker.md` (why BAT uses `claude -p`, the two switches, the decision table and budgets, dispatch, what happens on failure,
where the cost shows, the Worker side `CT_RUN_MODE=print`, FAQ, misreadings, what was verified, known unverified); the rules themselves are CT `control-tower/references/auto-session.md`
§ API 額度 Worker, `work-order-system.md` § 回報處理流程 › API Worker 未收尾, `tower-config.md` § `api_credit_worker` and `ct-exec/SKILL.md` § Mode And Environment › Run mode.

### Hot-file size budget indicators (v6.11.0 stable)
Keywords: 6.11.0, 6.11.0-pre.1, 正式版, 預覽, 0.8.4-pre.1, 聯合驗收, 宣告還原, 封存檔名, 4096 KB, 大小預算, 熱檔預算, 讀檔上限, `ctReadLimitBytes`, 3 MiB, 4 MiB, 400 KB, 512 KiB, BAT 回報上限, BAT 未回報上限, 生效預算, 收斂目標,
決策日誌太大, 索引表太大, 決策頁讀不到, 無法讀取, 分批顯示, 遠端 bat-server, `bat_whoami`, 不比版號, `--ask` JSON, `ask: INVALID_INPUT`, `q-n.json`
→ Teach from `references/preview-read-limit-budget.md` (why, the two tiers and how the Tower reads the key, the warning lines, the condensation target and the
index-table boundary, BAT's side, the known limit, misreadings, the `--ask` JSON fix, known unverified); the rule itself is CT `memory-protocol.md` § BAT 塔台面板讀取契約
› 大小預算 (single authority) and `decision-log-system.md` § 收斂. For 6.10.1 and earlier read `bat-integration.md` § BAT 塔台面板讀取契約.

### Work order deliverables indicators (v6.10.0 stable)
Keywords: 6.10.0, 正式版, 6.10.0-pre.1, 預覽, `deliverables`, 產出文件, 給人看, （給人看）, 預期產出, `series`, `categories`, 分類, 系列文件, 版次, `_ct-workorders/research/`, 研究報告, 產出文件視圖, `deliverables-empty-list`, `check-frontmatter.py` deliverables, `affects_files` 差別, 產出摘要, 收單核對, 歸檔保留, 同一路徑 `series` 一致, 路徑段 `..`, 截斷, 0.8.3-pre.2, 聯合驗收
→ Teach from `references/preview-workorder-deliverables.md` (why, the shape, the `_ct-workorders/research/` exception, the difference from `affects_files`
and 〈產出摘要〉, how the Tower marks 〈預期產出〉, when the Worker writes, the Tower's closeout check, how BAT reads it, what the second phase defers,
misreadings, what the joint run verified, known unverified); the rule itself is CT `work-order-template.md` § `deliverables` (single authority).

### Tower-file commit indicators (v6.9.0 stable)
Keywords: 6.9.0, 正式版, 6.9.0-pre.1, 預覽, `auto_commit`, `auto_commit_format`, 塔台檔, 塔台檔 commit, 塔台檔未 commit, 每次回覆結束前, 收單 commit, `auto_commit` 慣例, 兩個 commit, `control-tower` scope, `git commit --only`, 不夾帶, `git add -A`, 選單前 commit, `menu_open` 之前, 非 git, commit 失敗, 不重試, 沙箱擋 `.git`, `workspace-write`, Codex 塔台 commit, 答覆行不另 commit, 執行中補充 commit, C6, 產品先, 不合併, 各寫一行, 略過 commit, 自動驗收
→ Teach from `references/preview-auto-commit-tower-files.md` (why, what counts as a Tower file, the three values, the menu order, non-git and failed commits,
Codex, Worker work orders in progress, what changes after upgrading, misreadings, what was verified, known unverified); the rule itself is CT `tower-config.md`
§ `auto_commit` 與塔台檔 (single authority). The wrap-up checklist itself stays in `references/preview-tower-wrapup-clear.md`.

### Project prefix on pending numbers indicators (v6.8.0 stable; first previewed in 6.8.0-pre.1)
Keywords: 6.8.0, 6.8.1, 正式版, 6.8.0-pre.1, 預覽, 0.8.2-pre.9, agy 塔台已實測, 進度文字, 漏寫前綴, `v2-empty-list`, 空清單, 專案前綴, 編號前綴, 待決編號前綴, 題號前綴, `project-prefix`, `id_prefix`, `inbox_features` prefix, `prefix`, 長形, 短形, `XX-U-48`, `XX-U48`, `XX-A-3`, `XX-D978`, 別的專案的題, 前綴不符, 換前綴, 多專案, 總塔台, `v2-id-prefix`, `v2-id-prefix-misplaced`, `v2-id-prefix-ignored`
→ Teach from `references/preview-pending-ids-prefix.md` (why, machine fields short and text long, why not a prefixed `id`, how to turn it on and its side effect on
work order IDs, how to answer, cross-project references, old and new BAT, misreadings, known unverified); the rules themselves are CT `memory-protocol.md`
§ 契約 v2 欄位〈專案前綴〉 and 〈回答格式與解析〉's 〈前綴〉, and `cross-project-coordination.md` § 工單前綴機制. Contract v2 itself stays in `bat-integration.md`.

### BMAD v7 `bmad7` indicators (v6.7.0 stable; first previewed in 6.7.0-pre.1～pre.4; Amelia since 6.14.0, previewed in 6.14.0-pre.1)
Keywords: 6.7.0, 正式版, 6.7.0-pre.3, 6.7.0-pre.2, 6.7.0-pre.1, 預覽, BMAD v7, BMAD-METHOD v7, v7, `bmad7`, `bmad7-guide`, v6 與 v7, 預設仍 v6, `methodology: bmad7`, v7 專案保護, 遷移中, `project_markers`, `bmod-method`, `built`, `done`, 塔台回寫, `tower-closeout`, `tickets.py mark`, `tickets.py find`, 回寫前確認, `precheck`, 回寫後提交, `commit_after`, `_bmad/method/scripts/tickets.py`, `.agents/skills`, 重派, `handoff.redispatch`, `blocked plan supplied`, `mark <ref> draft`, `ticket <ref>`, 信任此資料夾, exit 8, 設定檔扁平格式, 票證, ticket, Sofia, `bmad-agent-po`, 外部 tracker,
6.14.0, 6.14.0-pre.1, BMAD-METHOD 7.3.0, Amelia, `bmad-agent-dev`, `bmad-agent-dev auto`, 已棄用, deprecated, `bmad-build-auto` 棄用, result 檔, `*-result.md`, `commit=none`,
`workflow.fixes=handoff`, 審查深度, `review=low`, 自由文字 `blocked_reason`, `ORCHESTRATE`, 7.2 專案, `version_range`, 一張工單多個 story, `stories.yaml`, folder+ID, story 對應, 多 story 彙總, `active_initiative`, `## Code Review`, 來源欄, 專案本地
→ Teach from `references/preview-bmad7.md` (why two adapters, the default stays v6, the v7-project warning, how to switch, `built` vs `done`, the Tower writeback,
redispatching a blocked ticket, `ticket <ref>`, what real Workers verified, known limits, the 6.14.0 sections § BMAD v7.3（Amelia） and § v6 spec 流程：一張工單多個 story (with what real Workers verified), and the 6.7.0 changes outside `bmad7`: the trust prompt, flat config files, the C6 exception, decision ids and the agy `agentSessionId` note); the rules themselves are CT `methodology-adapters.md` § 抽換 › BMAD v6 與 v7 並存, `adapters/bmad7.yaml` and `work-order-system.md` § 回報處理流程.
How BMAD v7 itself works (tickets, Sofia, `tickets.py`) is the separate `bmad7-guide` skill, not this guide; v6 BMAD stays in `integration.md`.

### Tower wrap-up `*clear` indicators (v6.6.0 stable; first previewed in 6.6.0-pre.1～pre.2; C6 exception for a non-git folder in 6.7.0)
Keywords: 6.6.0, 6.7.0, 不是 git repo, 非 git, 收工流程, 正式版, 0.8.2-pre.5, 6.6.0-pre.1, 預覽, `*clear`, 收工, 收尾, 收工 push, 準備 clear, 換新對話, 可以 clear, 可以收工, 收尾清單, 清前檢查, 交接回查, 背景子代理, `/clear`, `--new-conversation`, 自動換新, 倒數橫幅, 取消鈕, context 門檻, 收尾檢查, 6.6.0-pre.2, 門檻提醒, clear_threshold_pct, ctx-bridge/1, status line, used_percentage, 生效視窗, W4
→ Since 6.6.0 this is part of the stable line: teach from `references/preview-tower-wrapup-clear.md`; the rules themselves are CT `session-wrapup.md` (checklist, exits,
reminder) and `auto-session.md` § 塔台換新對話（`--new-conversation`） (BAT side, from BAT 0.8.2-pre.5). Context hygiene in general stays in `concepts.md`.
6.9.0: how C6 relates to the everyday commit of Tower files under `auto_commit` → `references/preview-auto-commit-tower-files.md`.

### Antigravity CLI Worker and Tower indicators (v6.5.0 stable; the preview chapter keeps the 6.5.0-pre.1～pre.2 notes)
Keywords: 6.5.0, 6.5.0-pre.1, 6.5.0-pre.2, 正式版, 實機驗證, 預覽, 0.8.1-pre.7, 以塔台開啟 Antigravity, 開工回合, Antigravity, Antigravity CLI, agy, `antigravity`, 三種 runtime, `~/.gemini/config/skills`, `~/.agents/skills`, `GEMINI.md`, `agentSessionId`, `agentKind`, `claude-cli`, `CODEX_THREAD_ID`, `ANTIGRAVITY_CONVERSATION_ID`, session id 繼承, 先判定 runtime, `-i`, `--dangerously-skip-permissions`, agy 當塔台, `--agent antigravity`, `Antigravity CLI · Tower`, `agent-menu: ok`, `ask_question`, `User Skipped`, `agy-plugin-missing`, 塔台之間轉交
→ Since 6.5.0 this is part of the stable line (agy needs BAT 0.8.1-pre.7 or later; panel dispatch of an agy Worker needs BAT 0.8.1-pre.8): start from the main chapter (`bat-integration.md` § Antigravity CLI（agy）當 Worker 與塔台（v6.5.0+）), then `references/preview-antigravity-worker.md` for the reasons; its preview labels describe the pre-release period (the rules stay in CT `auto-session.md` § Antigravity CLI Worker and § Antigravity CLI 塔台, `ct-exec/SKILL.md` § Phase 4 › Session id,
`data-layer-architecture.md` § Antigravity CLI 端安裝位置 and `memory-protocol.md` § 契約 v2 欄位〈暫停的提問方式〉). General dispatch and agent neutrality stay in `runtime-dispatch.md`; BAT-side facts in `bat-integration.md`.

### Inbox menu handoff indicators (v6.4.0 stable; the preview chapter keeps the 6.4.0-pre.1～pre.2 notes)
Keywords: 6.4.0, 6.4.0-pre.1, 6.4.0-pre.2, 正式版, 實機驗證, 預覽, 選單交接, 選單開著, 待辦分頁作答, 代按 Esc, `menu_open`, `menu_open.ids`, `opened_at`, `inbox_features` menu, `menu`, 被關掉的選單, 不重開, 重問, 重問 U-n, 只放新的題, 每次寫入就清, 殘留欄位, 競態, `question` blocked, `v2-menu-open`, 緊接 awaiting_user, 最後寫最先清, 中間狀態, 文字範本寫進題目, 混用選單與文字範本, 0.8.1-pre.4, 重複的鍵, `duplicate-key`, 6.5.1, 寫入順序, 兩步寫入, Edit ①, Edit ②, 下一個動作就開選單, 選單開出來之前, 排隊訊息, 空窗, 0.8.2-pre.1, 回合進行中, 5 分鐘, stale, 6.10.1, 同一筆寫入, 改回一步, 選單卡住, `header`, 題號, header 寫題號, XX-U-n
→ Since 6.4.0 this is part of the stable line (the handoff needs BAT 0.8.1-pre.4 or later; an older BAT ignores `menu_open`): start from the main chapter (`bat-integration.md` § 選單開著時待辦分頁作答（v6.4.0+）; the duplicate-key check in `three-layer-arch.md` § Tower State（`_tower-state.md`）), then `references/preview-inbox-menu-handoff.md` for the details; its preview labels describe the pre-release period (pre.1 and the pre.2 fixes all went through the real-machine acceptance with BAT 0.8.1-pre.4).
Exact fields, timing and handling stay in CT `memory-protocol.md` § 契約 v2 欄位 (v6.4.0: 〈`menu_open` 的鍵〉, 〈誰寫、誰清〉 `menu_open` items 1–6, 〈暫停的提問方式〉 items 1, 5 and 7, 〈競態〉; v6.5.1: 〈誰寫、誰清〉 `menu_open` item 1 for the two-step order and the check exception, 〈競態〉 for answers sent before the menu opens; v6.10.1: the same item 1 for the one-step order, 〈暫停的提問方式〉 item 2 for the `header` rule).
Esc and pause menus themselves are in the inbox indicators below; confirmation lines in the drop reason indicators.

### Drop reason and multi-choice indicators (v6.3.0 stable; the preview chapter keeps the 6.3.0-pre.1～pre.3 notes)
Keywords: 6.3.0, 6.3.0-pre.1, 6.3.0-pre.2, 6.3.0-pre.3, 正式版, 實機驗證, 預覽, 0.8.0-pre.8, 確認行, 已處理完, 確認行在選單前, 剛才的回答, 確認行寫進題目, 選單題目, Declined to answer, 代號順序, 選項順序, 多選, 複選, `multi`, `multiSelect`, `U-n：A、C`, 多個推薦項, 預設勾選, 放棄的原因, 只當原因, 新方向, 自由回答, 其他, 其他（自由回答）, 斷點單選, `inbox_features` multi, `v2-multi`
→ Since 6.3.0 this is part of the stable line (ticks and the inbox 「其他」 box need BAT 0.8.0-pre.8 or later; an older BAT still accepts a typed `U-n：A、C`): start from the main chapter (`bat-integration.md` § 放棄只當原因、多選與確認行（v6.3.0+）; the pointer in `runtime-dispatch.md` § 斷點), then `references/preview-dismiss-reason-multiselect.md` for the details; its preview labels describe the pre-release period (pre.1 and the pre.2／pre.3 fixes all went through the real-machine acceptance with BAT 0.8.0-pre.8).
Exact fields, matching and handling stay in CT `memory-protocol.md` § 契約 v2 欄位 (v6.3.0); the recommended option and dropping items themselves are the next indicator block.

### Inbox recommended option and dismiss indicators (v6.2.0 stable; the preview chapter keeps the 6.2.0-pre.1／pre.2 notes)
Keywords: 6.2.0, 6.2.0-pre.1, 6.2.0-pre.2, 正式版, 實機驗證, 預覽, 推薦項, 推薦, （推薦）, `recommended`, 預設選取, 放棄, 略過, 全部放棄, 批次放棄, `U-n：放棄`, `A-n：略過`, `inbox_features`, 能力旗標, `dismiss`, 契約 3, 0.8.0-pre.4, 未驗（使用者略過）, 原生選單, `AskUserQuestion`, `interactive-prompts`, 暫停選單, 放棄（停下等新方向）, Esc, 使用者中斷, 自由回答, `pending_reminder`, `on-change`, 重列頻率, 太吵, GitHub issue #1, 連續 FAILED／BLOCKED
→ Since 6.2.0 this is part of the stable line (the marker and drop controls need BAT 0.8.0-pre.4 or later; an older BAT still accepts a typed `U-n：放棄`): start from the main chapter (`bat-integration.md` § 推薦項、放棄與暫停選單（v6.2.0+）; the pointers in `runtime-dispatch.md` § 斷點 and `ecosystem.md` § 設定系統), then `references/preview-inbox-recommended-dismiss.md` for the details; its preview labels describe the pre-release period (pre.1 and the pre.2 fixes both went through the real-machine acceptance with a BAT 0.8.0-pre.4 test build).
Exact fields, matching and handling stay in CT `memory-protocol.md` § 契約 v2 欄位 (v6.2.0); `pending_reminder` stays in CT `control-tower/SKILL.md` § Output Style; contract v2 itself is the next indicator block.

### BAT ↔ CT contract v2 indicators (v6.1.0 stable; the preview chapter keeps the 6.1.0-pre.1 notes)
Keywords: 6.1.0, 6.1.0-pre.1, 正式版, 契約 v2, BAT ↔ CT 契約, `bat_contract`, `ct_version`, 待你決定, 待你執行, 待辦分頁, 待辦, `awaiting_user`, `user_actions`, `reminders`, `U-n`, `A-n`, `waiting_user`, `--bat-contract`, `bat-contract:`, `hooks:`, `hooks: none`, `bat-hooks`, BAT 契約, 回覆結尾, 重列, `user_inbox`, 提問被淹沒, 舊 BAT 降級, 實機驗證
→ Start from the main chapter (`bat-integration.md` § BAT ↔ CT 契約 v2：待辦分頁（v6.1.0+）; the pointers in `runtime-dispatch.md` § 斷點, `three-layer-arch.md` § Tower State, `work-order-lifecycle.md`, `ecosystem.md` § 設定系統), then `references/preview-bat-contract-v2.md` for the details (why, lifecycle, answers, the startup declaration, what was verified, known unverified, misconceptions). Say that since 6.1.0 it is part of the stable line (replaces 6.0.2) and needs BAT 0.8.0-pre.3 or later (an older BAT degrades), and that the chapter's preview labels describe the 6.1.0-pre.1 period.
The chapter explains why and how to use it; exact fields, limits and messages stay in CT `memory-protocol.md` § 契約 v2 欄位 and `auto-session.md` § 塔台分頁角色宣告. For contract v1 (the panel read contract) still start from `bat-integration.md` § BAT 塔台面板讀取契約.

### Integration indicators
Keywords: BMad-Method, bmad-guide, ECC, ECC 退場, 外部增強外掛治理, mem0, Level, 整合, 增強, Playbook 引擎, *import, *onboard, 安全匯入, 研究文件, Level 2 偵測, plugin 版 bmad-guide, `bmad-guide@control-tower`, 偵測不到 bmad-guide, 讀到另一個 runtime 的 bmad-guide, `CLAUDE_CONFIG_DIR`
→ Route to `integration.md`

## Diagram conventions

- Tower/Orchestrator = `c-gold`, Worker/Execution = `c-blue`
- Work orders/Status = `c-teal`, Learning/Extract = `c-purple`
- Query/Utility = `c-gray`, BMad integration = `c-coral`
- Advanced patterns = `c-amber`, Three-layer = `c-green`
- All labels in Traditional Chinese (zh-TW); status enums, commands and file names stay verbatim
- Never draw the different "L1/L2/L3" numberings on one axis (see `diagrams.md`)
- Clickable nodes: `onclick="sendPrompt('介紹 ...')"`

## Reference file routing

| File | Read when |
|------|-----------|
| `references/concepts.md` | Core philosophy: memory hierarchy isomorphism, Orchestrator/Worker, stateless Worker, Queen Bee, Hard Boundaries, context hygiene, two-stage SoT, evidence lanes, multi-document types, hot/cold zones, knowledge pipeline, Workflow inside one work order (v5.10.0; v5.11.0 integration switch, Worker authorization, G2 status), granularity |
| `references/ecosystem.md` | 8 skills with `/` and `$` entry points (v5.14.0／v6.0.0-beta.5 text: Codex plugin install uses `$ct:`; on the marketplace since 6.0.0, pre-releases ship no plugin), `*`/`/`/`$` prefixes, Tower commands, SKILL.md-as-router, CT reference catalogue, data flow, capability levels, full settings table, v4 → v5 worldview change table |
| `references/work-order-lifecycle.md` | Work order file and frontmatter field map (incl. `isolation`, merge work order fields), core loop (manual/BAT/YOLO), status enum and buckets, ct-exec flow (Landing Zone Check, 4 phases, BAT notify, reporting with the full work order ID incl. prefix and the three-layer fix: templates, Worker pre-send check, Tower prefix tolerance; v5.13.1／v6.0.0-beta.4; v5.14.1／v6.0.0-beta.6: the Tower-side dispatch and close templates use `<工單 ID>` too), why long content is written through a file (v6.0.2), commit policy, worktree isolation and merge work orders (why isolate, Worker in a worktree, SHA evidence, three merge modes, direct-merge criteria, breakpoint E), BUG/PLAN/EXP state machines, BUG closeout criteria and `closed_reason` and the open-BUG review prompt (v5.13.0／v6.0.0-beta.3), closing a `PARTIAL` at the Tower's ruling (v5.13.0／v6.0.0-beta.3), the optional customer-acceptance no-regression gate (v5.13.0／v6.0.0-beta.3), research work orders, the yolo Tower-question channel (v5.15.0／v6.0.0-beta.9: a batch of questions wakes the Tower once; repeated notifications get a minimal check and no second reminder to the user), Renew |
| `references/three-layer-arch.md` | Core/Global/Project layers, Layer 1 write rules (v5.14.0／v6.0.0-beta.5 text: plugin install paths are Layer 1 too; v5.14.4／v6.0.0-beta.8: the Claude plugin root is one path, verified; beta.5～beta.7 counted two), merge rules, four-level config override, learning routing, two kinds of "three layers", Tower private state files, `_decision-log.md` (v5.13.0／v6.0.0-beta.3: format rules BAT relies on, condensation), `_archive/`, BUG/PLAN index format, Tower State sections and its machine-readable summary frontmatter (v5.13.0; v6 since 6.0.0-pre.1), and why string values are quoted the way they are and checked after every write (v6.0.1) |
| `references/advanced-patterns.md` | Five cross-project coordination types, ID prefixes, multi-tower and GP namespaces, `*pause`/`*resume`, mono-repo, nested independent repos (v5.14.3; v6 since v6.0.0-beta.7: why work orders end up in a sub-repo — the Worker's cwd, not C-0/C-1; one Tower vs one per repo; limits), debug tiers, quality gates, Worker's four safeguards, beginner mode, ct-insights, ct-evolve, FIELDGUIDE, archive operations, migration, Tower auto-commit |
| `references/integration.md` | Methodology adapters in brief (v6.0.0+: 5 layers, swap vs layering, adapter sources, positioning, adoption modes, injection guard; links to the Beta chapter), Level 1 ECC (v6.0.0-beta.10: retired, why, and where each feature went), Level 2 external bmad-guide (v5.14.1: where the Tower looks — manual install first, then the Claude and Codex plugin installs; read-only; a one-time notice when it is installed but unreadable; v6.0.0-beta.6: the same order as adapter probes with `skill_root`; v5.14.4／v6.0.0-beta.8: per runtime — this runtime's manual install, then its plugin, then the other runtime's installs as a read-only source; one Claude plugin root), Level 3 mem0 REST (v6.0.0-beta.10: enabled only with a local-rules exception under the user-level plugin rule), Codex integration, Playbook engine, research/spec files, `*import`, `*onboard`, environment detection |
| `references/runtime-dispatch.md` | Terminal-independent dispatch: auto-session's four levels, how `CT_MODE` reaches the Worker, YOLO breakpoints (A/B/C/D/E; v5.13.1／v6.0.0-beta.4: a report ID missing its prefix is not breakpoint A unless ambiguous), the yolo Tower-question channel in brief, agent neutrality, success signals, fallback chain, Worker-side notify fallback |
| `references/bat-integration.md` | Everything BAT: what BAT is and why CT integrates it, the BAT-defines/CT-calls split, how the BAT Tower and the CT Tower collaborate (CT-T011/T013/T014/T015/T016), a Worker tab's lifecycle, the two env-var groups, `--workspace` vs `--cwd`, who builds `/` or `$` (v5.14.0: a Codex plugin install could not take BAT dispatch; v5.14.1／v6.0.0-beta.6: dispatch templates take `<工單 ID>`; v5.14.2／v6.0.0-beta.6: on BAT `>= 0.7.2-pre.1` BAT picks `$ct-exec` or `$ct:ct-exec`, so it can, and why BAT decides rather than the Tower; pre-releases ship no plugin, 6.0.0 is on the marketplace), 塔台分頁角色宣告 (`--set-role`), worktree isolated dispatch (`--isolation worktree`, `CT_HOME`, exit `7`), `BAT_HELPER_NODE`, scoped token and tab roles (`Forbidden`／`RECOVERY_PENDING`, naming tabs by title), Worker notify (v5.13.1／v6.0.0-beta.4: why `--source` must be the full work order ID — BAT matches the Worker tab by it), closing the Worker tab (worker_auto_close, `--worktree keep`; v5.12.0: closing the old tab before a re-dispatch), query channels (`--worktree-status`, BAT MCP), breakpoint D (`blocked`), the BAT Tower panel read contract (why a page goes empty, the 400 KB budget, how to measure; v5.13.0／v6.0.0-beta.3; v5.13.1／v6.0.0-beta.4: BAT `>= 0.7.1-pre.9` shows "cannot read" and counts `critical` as High, and why the budget stays), the BAT ↔ CT contract v2 in brief (v6.1.0+: the inbox tab, what CT writes and BAT reads, answers, the startup declaration and the downgrade, what was verified; links to the preview chapter), the inbox recommended option, dropping items, pauses as a menu and `pending_reminder` in brief (v6.2.0+; links to its preview chapter), the drop reason, multi-choice and the confirmation lines in brief (v6.3.0+; links to its preview chapter), the inbox menu handoff summary (v6.4.0+; links to its preview chapter), Antigravity CLI as a Worker and a Tower in brief (v6.5.0+; links to its preview chapter), CT ↔ BAT version table |
| `references/governance.md` | Design rationale of the guardrails: Landing Zone Check (identity ≠ path; C-0 inside a worktree), summary authority rule, single authoritative definition, Layer 1 write mechanism and install flow, the plugin marketplace as a second install method (v5.14.0／v6.0.0-beta.5 text; v6 on the marketplace since 6.0.0, pre-releases ship no plugin: what it is, relation to the zip, which copy wins when both exist, auto-update, Codex + BAT (v5.14.2／v6.0.0-beta.6: by BAT version); v5.14.1: the same marketplace also offers `bmad-guide`, which a Beta user may install alone), versioning, merge guardrails, deprecation clauses |
| `references/diagrams.md` | Before generating any SVG visualization (21 diagram types, incl. the BAT ↔ CT contract v2 flow (v6.1.0+), incl. v6.0.0-beta.10 session usage data flow, incl. BAT/YOLO dispatch loop, Landing Zone Check decision tree, frontmatter SoT/drift, EXP state machine, BAT tab relationship and lifecycle, isolated work order merge, Beta: 5 layers × adapters, three adoption modes) |
| `references/preview-api-credit-worker.md` | **API-credit Worker (6.12.0, stable; Worker side first previewed in 6.12.0-pre.1, Tower side in 6.12.0-pre.2; file name kept)**: the two switches (BAT setting + `api_credit_worker`), the decision table and P90 budgets (a soft cap; overrides at USD 1 or more), `--credit api` dispatch, exit 14 and redispatch on subscription, how the Tower tells a wrapper-sent `需要協助`, cost `api_cost_usd`, FAQ (why no API credit, where the cost shows, how to keep a project off); Worker side: why BAT runs some Workers with `claude -p`, what a `print` Worker does (no waiting, no asking a person, `CT_INTERACTIVE` 0, no Workflow or background sub-agents, a final work order is not reopened, `ct-done` not run), how it splits with `CT_MODE`, the `*insights sessions` worktree fix, misreadings, what was verified on BAT 0.8.4-pre.6, known unverified |
| `references/preview-read-limit-budget.md` | **Hot-file size budget and BAT's read limit (6.11.0, stable; first previewed in 6.11.0-pre.1; file name kept)**: why the decision-log index collided with the 400 KB budget, the two tiers by `ctReadLimitBytes` (limit × 0.75, or 400 KB / 512 KiB as in 6.10.1), when the Tower reads it and the guards, the warning lines, the condensation target (half the effective budget; the index keeps every decision), BAT's batched decisions page and file tabs at 512 KiB, the known limit with an old remote bat-server, misreadings, the `ct-exec` `--ask` JSON fix, known unverified |
| `references/preview-workorder-deliverables.md` | **Work order deliverables `deliverables` (6.10.0, stable; first previewed in 6.10.0-pre.1; file name kept)**: why a list of the documents a work order produced for people (scattered in report sections; BAT's deliverables view; why in the work order and not the Tower state file), the shape and fields, the `_ct-workorders/research/` exception, the difference from `affects_files`, 〈產出摘要〉 and the methodology `delivery` layer, how the Tower marks 「（給人看）」 and picks `series` and categories, when the Worker writes (closeout, with `session_ids`; `PARTIAL` too; `/ct-done` fills a gap), the Tower's closeout check, how BAT reads it (no `inbox_features` flag; BAT 0.8.3-pre.2; truncation; old and new BAT), what the second phase defers, misreadings, what the joint run verified, known unverified; authority stays in CT `work-order-template.md` § `deliverables` |
| `references/preview-auto-commit-tower-files.md` | **Tower-file commit under `auto_commit` (6.9.0, stable; first previewed in 6.9.0-pre.1; file name kept)**: why `auto_commit` now covers the Tower's own files (6.8.1 measurements of the three Towers), which files count, `on`／`ask`／`off`, two commits apart from small product changes, committing before the `menu_open` Edit, non-git and failed commits (no retry, one line), Codex Towers, Worker work orders in progress (mid-flight addenda, answer lines), upgrade impact, misreadings, what the automated runs verified, known unverified |
| `references/preview-pending-ids-prefix.md` | **Project prefix on pending numbers (6.8.0, stable; 6.8.1 adds a reminder; first previewed in 6.8.0-pre.1; file name kept)**: why several projects' `U-48` could not be told apart, machine fields short and shown text long (`id_prefix` at the top level beside `inbox_features`, the `prefix` flag) and why the `id` itself does not carry the prefix (an older BAT would drop the item), turning it on with `project-prefix` (new work order IDs get the prefix too), what changes on screen, how answers are read (both forms, another project's prefix not handled, batches, a changed prefix), cross-project references (`XX-D978`), old and new BAT (BAT 0.8.2-pre.9 shows the long form), the empty-list hint `v2-empty-list`, what the joint run and the 6.8.1 measurements verified (an Antigravity CLI Tower included), the 6.8.1 long-form reminder, common misreadings, known unverified; authority stays in CT `memory-protocol.md` § 契約 v2 欄位〈專案前綴〉 |
| `references/preview-bmad7.md` | **BMAD v7 adapter `bmad7` (6.7.0, stable; first previewed in 6.7.0-pre.1～pre.4; file name kept)**: why v6 and v7 need separate adapters, the default stays v6 (`auto` never picks `bmad7`; the v7-project warning, also midway from v6 to v7, and what the markers are), how to switch a project or one work order to v7, what a v7 work order looks like and where CT rules win, `built` vs `done` and the Tower writeback (check `built` first, commit only that plan; failure never changes the closeout), redispatching a ticket left `blocked` (pre.3), passing `ticket <ref>` (pre.3), what the acceptance runs verified and what they did not (Codex Workers, the agy execution and review layers), missed markers with `-g`／plugin installs before `bmad setup`, common misreadings, and two pre.3 notes outside `bmad7` (Claude Code's first-run trust prompt behind `--wait-started` exit `8`; flat or nested config files); **6.14.0** (finalized from the 6.14.0-pre.1 preview): § BMAD v7.3（Amelia） (execution layer to Amelia, `commit=none`, result files, review levels, free-text `blocked`, `active_initiative`, `ORCHESTRATE`, 7.0–7.2 projects, what real Workers verified, not verified) and § v6 spec 流程：一張工單多個 story (incl. how mixed story results roll up) |
| `references/preview-tower-wrapup-clear.md` | **Tower wrap-up checklist `*clear` (6.6.0, stable; first previewed in 6.6.0-pre.1～pre.2; file name kept; 6.7.0 adds the C6 exception for a folder that is not a git repo)**: why a checklist (only what is in files survives a new conversation; a handover is derived text and goes stale), the four reported failures and the item that now stops each, the clear and 收工 exits, blocking vs hint items, why a Worker in progress does not block, the context-threshold reminder (status line `ctx-bridge/1` file, why its percentage works, BAT's threshold first, suggestion only, a minimal status line example), the CT／BAT split for the automatic new conversation (BAT 0.8.2-pre.5), `_local-rules.md` extra checks, three runtimes, common misunderstandings, known unverified |
| `references/preview-antigravity-worker.md` | **Antigravity CLI (`agy`) as a Worker and a Tower, the preview-period chapter (6.5.0-pre.1～pre.2; included in the stable 6.5.0; file name and anchors unchanged)**: the agy Tower (why the capability line and not the exit code, why agy's Esc ends the turn, why replies between Towers go through files, session id and notification protection); agy's place as a Worker, why CT goes in `~/.gemini/config/skills/` and never `~/.agents/skills/`, why the session id must be read by runtime (the Codex-under-Claude example), why user-level rules in `CLAUDE.md` do not reach agy and what CT does about it, custom-arg pitfalls, agy's built-in features, methodology support, old/new version pairs, common misreadings, known unverified. Authority stays in CT 6.5.0 |
| `references/preview-inbox-menu-handoff.md` | **Answering in the inbox tab while a menu is open, the preview-period chapter (6.4.0-pre.1～pre.2; included in the stable 6.4.0; file name and anchors unchanged; 6.5.1–6.10.0 recommended a two-step write, 6.10.1 one step again with the menu `header` rule, see `bat-integration.md`)**: the pre.2 fixes (why `menu_open` sits right after `awaiting_user` and is written last, removed first; why text questions go into the menu's first question; the new BAT × CT 6.3.x note), what went wrong (an inbox answer typed into the open menu), what BAT does on its own and what it cannot know, `menu_open` (`ids`, `opened_at`) and why it is written in the same write right before the menu, when it is not written, why it is cleared on every write (startup and `*pause` included; not kept when the summary is rebuilt), why a closed menu is not reopened (one reminder, new items get a menu with only the new questions, 「重問 U-n」), the rewritten race rule, why still contract 2 (`inbox_features` `menu`), the CT × BAT version table, common misunderstandings, known unverified; authority stays in CT `memory-protocol.md` § 契約 v2 欄位 |
| `references/preview-dismiss-reason-multiselect.md` | **Drop reason and multi-choice, the preview-period chapter (6.3.0-pre.1～pre.3; included in the stable 6.3.0; file name and anchors unchanged)**: why the drop words became only a reason and where a new direction goes, when a question may be multi-choice and why breakpoints stay single-choice, how to answer `U-n：A、C`, several recommended options, the multi-select menu without a drop choice and the three cases of "Other" plus ticks, the pre.2／pre.3 fixes (one confirmation line per answer, written into the menu's first question since pre.3 and why, the no-menu fallback; codes in `options` order), why still contract 2 (`inbox_features` `multi`), the CT × BAT version table (incl. a new BAT with a 6.2.x Tower), common misunderstandings, known unverified; authority stays in CT `memory-protocol.md` § 契約 v2 欄位 |
| `references/preview-inbox-recommended-dismiss.md` | **Inbox recommended option and dismiss, the preview-period chapter (6.2.0-pre.1／pre.2; included in the stable 6.2.0; file name and anchors unchanged)**: why a recommended option and a way out were added, the three parts of a recommendation (first, 「（推薦）」, `recommended`), `U-n：放棄` vs `A-n：略過` vs `A-n：失敗`, what the Tower does with and without words, batches and what is not accepted, why `inbox_features` and not contract 3, pauses as a native menu (why `interactive-prompts`, when text is used instead, the pre.2 fixes), `pending_reminder`, the CT × BAT version table, common misunderstandings, known unverified; authority stays in CT `memory-protocol.md` § 契約 v2 欄位 |
| `references/preview-bat-contract-v2.md` | **BAT ↔ CT contract v2, the preview-period chapter (6.1.0-pre.1; included in the stable 6.1.0; file name and anchors unchanged)**: the details of the contract v2 — why questions got lost under later turns, the fields in brief (`bat_contract`, `ct_version`, `awaiting_user` `U-n`, `user_actions` `A-n`, `reminders`, `next_ids.user`／`action`, work order `waiting_user`) and why `summary_version` does not change, when items are written and cleared (breakpoints A／B-1／B-2／C／E, escalated Worker questions, closeout; `depends_on` held back), how to answer and the reply-end line, the startup declaration (`--bat-contract 2`, the `BAT 契約` panel field, one resend on an old BAT, `hooks:` hints), `user_inbox: off`, privacy, `+08:00`, limits and the new `check-frontmatter.py` checks (WARN level), version needs (BAT 0.8.0-pre.3 or later), what was verified on a real machine and what is still unverified, misconceptions, and a clickable SVG of "CT writes, BAT reads, you answer" |
| `references/preview-methodology.md` | **v6 pre-release history (pre.1～rc.1; included in the stable 6.0.0; chapter keeps its Beta name and anchors)**: Beta status and where to download, why methodology adapters, a methodology is not something CT must adopt (principle, per-methodology positioning with evidence, living with an installed Superpowers), using mattpocock/skills in a CT project (option ③ steps, P3 results, `.gitignore`／worktree caveat), swap vs layering (5 layers, `methodology` and `methodology_<layer>`, per-work-order override, delivery stays closed), what an adapter is (built-in bmad, external optional `ct-adapter-pstack` 0.2.6, project-local; when a guide skill is needed), the three adoption modes (full install／skills only／partial reference; ③ tested, ② not) with a clickable SVG, injection guard (`### 方法論邊界`, `methodology_guard: warn`, recording methodology use, re-read after compact／resume) with the V1／V2a／V2b numbers, Codex hook trust, dual injection, what the isolated trials P1／P1b (T0314／T0315) found and how beta.1 fixed it (P-2／P-4／P-5／Q-1／Q-3／Q-4), what P3 (T0327) found and how beta.2 fixed it (P3-1～P3-6, HARD-GATE 2/2 not triggered), BUG／PLAN／EXP on by default and the upgrade impact, env detection listing names only (bash `compgen -e`, one variable per command), `CLAUDE_CONFIG_DIR`／`CODEX_HOME`, the `_tower-state.md` machine-readable summary (BAT overview), a map of beta.3's status-hygiene and BAT-panel rules to the main chapters (same rules as stable 5.13.0), a map of beta.4's full-work-order-ID and BAT-panel (pre.9) rules to the main chapters (same rules as stable 5.13.1), a map of beta.5's plugin-install-readiness rules to the main chapters (same rules as stable 5.14.0; the Beta ships no plugin, do not install it from the marketplace), beta.6: a map of the ported 5.14.1／5.14.2 rules to the main chapters and the v6-only adapter plugin probes (how a probe resolves a skill root, `skill_root`, the two `bmad.yaml` plugin probes, the one-time notice; a beta user may install only `bmad-guide` from the stable marketplace), beta.7: a pointer to the ported 5.14.3 nested-independent-repos layout, beta.8: a map of the ported 5.14.4 rules and the v6-only probe field `runtime` (how probes are tried per runtime, the split `bmad.yaml` 0.2.1 and `ct-adapter-pstack` 0.2.6 probes), beta.9: a pointer to the ported 5.15.0 question batching, the 41 known-unverified items (as of 6.0.0, same as rc.1), and a ready clickable SVG of 5 layers × adapters; beta.10 (v6 only): session usage statistics (`*insights sessions`, Worker `session_ids`, the Tower session id, closeout backup and snapshot, Tower usage never allocated, estimates) with a clickable data-flow SVG; beta.10: how session evidence enters the learning flow (`ct-evolve --facts-from`, no new threshold, withdrawal) and ECC Level 1 retired (compatibility table, one learning mechanism, mem0 Level 3 only with a local-rules exception, BAT launch arguments without `--settings`); beta.11 (v6 only): mid-flight addenda (`## 塔台補充（執行中 #N）`, the Worker's three check points, `ct-done` before its report, the optional nudge to the Tower's own Worker, what isolated `claude -p` verified and the file-change notice); beta.12 (v6 only): the tool-list suggestion `*insights tools` (what counts as loaded and used, grouped by work order type, suggest only, layers and keys, core built-in tools kept, measured vs unverified levers); rc.1: the release candidate (features frozen, fixes only, what it fixed); 6.0.0: included in the stable release |
