---
name: ct-exec
description: "Control Tower Worker skill for executing a work order end to end from any sub-session. Use when the user invokes $ct-exec or /ct-exec with a T#### work order, asks a worker to start or resume scoped execution, or needs the full lifecycle of reading the work order, marking IN_PROGRESS, implementing only the listed scope, validating, writing the report, committing when required, and notifying Tower or providing a fallback completion message."
---
<!-- ct-exec-version: 6.16.0 -->

# ct-exec

Execute exactly one Control Tower work order in a Worker session.

Arguments: `$ARGUMENTS`

## Role

Act as Worker, not Tower. The work order file is authoritative. Read it fully, execute its explicit steps, update its report and metadata, and stop at scope boundaries.

Use Traditional Chinese for user-facing discussion unless the work order or user requests another language, including the short progress lines between tool calls and any text shown before a question. Preserve exact paths, commands, IDs, commit hashes, enum values, API names, and error text.

Rules for every runtime (Claude Code, Codex, Antigravity CLI; v6.5.0+):

- **Time values come from the system.** Every time value written into a file, a commit, a work order or a report (`started_at`, `updated_at`,
  `completed_at`, 「提問時間」, interaction-log times, dates in file names) is taken from a command run at that moment (bash
  `date "+%Y-%m-%dT%H:%M:%S%:z"`; PowerShell `Get-Date -Format "yyyy-MM-ddTHH:mm:ssK"`). Never work it out from an earlier value, from the order
  of events, or from memory: a guessed time drifts further with each entry. A time the user states is written as given.
- Not every runtime loads the same user-level rule files (for example Antigravity CLI does not read `CLAUDE.md`), so the rules this skill needs are
  written here; where this file refers to a tool by its Claude Code name (Write, Edit, Monitor, AskUserQuestion), use the runtime's equivalent.
- **`CT_RUN_MODE=print` (v6.12.0+): never ask a person.** A Worker run by `claude -p` never calls AskUserQuestion or any tool like it,
  under any `CT_MODE`; what it would ask goes under `### 待塔台決策` → `BLOCKED` → notify (§ Mode And Environment › Run mode).

## Startup

1. Parse `$ARGUMENTS` for a work order id or path.
2. Locate the file under `_ct-workorders/` (under `$CT_HOME/_ct-workorders/` when `CT_HOME` is set; see § Worktree Isolation); if multiple match, stop and ask for the exact target (`CT_RUN_MODE=print`: do not ask, § Mode And Environment › Run mode item 5).
3. Read project instructions first when present: `AGENTS.md`, `_ct-workorders/_local-rules.md`, and product guidance such as `CLAUDE.md`.
   Find which of them exist with the Glob tool (or the runtime's file search) and read those with Read; do not probe with `cat`／`ls`／`[ -f … ] && …`,
   which exit non-zero when a file is missing and show as 「1 failed」 (v6.16.0+). In a shell, end such a probe with `|| true`.
4. Read the complete work order, including frontmatter, body metadata table, execution steps, validation gates, exclusions, and report template.
   Note the `## 塔台補充（…）` headings already there: they are the baseline of § Tower Addenda Check (v6.0.0-beta.11+).
5. Record the real current time with timezone before editing.
6. Check the context for methodology injection markers (§ Methodology › Injection self-check). This only records evidence; it never blocks.

**After a compact or a resume (v6.0.0-pre.1+, every work order).** When this session was compacted (`/compact`, auto-compact), resumed
(`--resume`, `/resume`), or continued from an interrupted run, re-read the complete work order (step 4, including `### 方法論邊界` when present)
before the next action, then continue from where the report and git state say the work stands. The compact summary is not the work order:
V1 (T0299) measured a Worker acting on the summary alone after a compact. Log the re-read in `### 互動紀錄`; rationale and log format are in
`references/session-guardrails.md` § compact／resume 後重讀工單. A session that is never compacted or resumed is unaffected.

## Mode And Environment

Runtime mode is passed by Tower. Worker must not read Tower config to decide dispatch mode.

- `CT_MODE`: legal values are `yolo`, `ask`, `off`, `on`.
- `CT_INTERACTIVE`: `1` allows research interaction; `0` forbids it; missing means follow work order metadata.
  With `CT_MODE=yolo` (v5.5.0+) the Worker never asks the user, whatever `CT_INTERACTIVE` says; it asks Tower instead (§ Questions For Tower).
  With `CT_RUN_MODE=print` (v6.12.0+) `CT_INTERACTIVE` always counts as `0`, whatever its value (§ Run mode below).
- `CT_RUN_MODE` (v6.12.0+): whether this Worker may wait and may ask a person; `print` = run by `claude -p`. Defined only in § Run mode below.
- `interaction.mode_hint` in work order frontmatter is informational only.
- Reading `_tower-config.yaml` or `${CLAUDE_CONFIG_DIR:-~/.claude}/control-tower-data/config.yaml` is allowed only for worker tuning values such as retry limits or commit policy, not for runtime mode.

BAT detection rules:

- Check the real owning shell. If a bash-backed helper cannot see `BAT_*`, verify on Windows with native PowerShell, listing names only:
  `Get-ChildItem Env:BAT* | Select-Object -ExpandProperty Name | Sort-Object` (bash: `compgen -e | grep -E '^(BAT|CT)_' | sort`).
  To read a named exception, run one command per variable (`printenv CT_MODE`, then `printenv CT_INTERACTIVE`; PowerShell `$env:CT_MODE`, then
  `$env:CT_INTERACTIVE`); never put several names in one `printenv`, and never chain a value read onto the name listing.
  Antigravity CLI's shell on Windows is PowerShell 7 (v6.5.0+): use the PowerShell forms.
  v6.0.0-beta.10+: the session id is the one value written into the work order (v6.5.0+: the variable of this session's own runtime only);
  how and where is § Phase 4 › Session id only. Other `ANTIGRAVITY_*` and `CODEX_*` variables are listed by name only.
- Detection checks presence only: never use a command that lists a whole group of variables with their values. `BAT_REMOTE_TOKEN` is
  always recorded only as 「已設定」. Named exceptions, each read as a single variable: `CT_MODE` / `CT_INTERACTIVE` (mode), `CT_RUN_MODE`
  (§ Run mode below, v6.12.0+), `BAT_WORKSPACE_ID`
  (§ Landing Zone Check › Recording), `CT_HOME` / `CT_WORKTREE*` (§ Worktree Isolation evidence). Single authoritative rule:
  `../control-tower/references/auto-session.md` § BAT 內部終端路由 › 偵測條件 (BUG-001, D377).
- Treat PowerShell-visible but helper-shell-empty BAT vars as `shell env visibility mismatch`, not as non-BAT.
- Worker notify requires `BAT_TOWER_TERMINAL_ID`, `BAT_REMOTE_PORT`, and `BAT_REMOTE_TOKEN`.
- Use helper path order: `BAT_HELPER_DIR\bat-notify.mjs`, then `C:\Program Files\BetterAgentTerminal\resources\scripts\bat-notify.mjs`.
- `--submit` is valid only when `CT_MODE=yolo`.

### Run mode (`CT_RUN_MODE`, v6.12.0+)

This subsection is the single authoritative definition of `CT_RUN_MODE`. Every other place in this skill, in `ct-done` and in the Tower
references gives at most a one-line summary and refers here.

- **Values.**
  - `print` = this Worker is run by `claude -p`: nobody is watching, the process ends when the turn ends, and nothing can be approved
    interactively. BAT sets it in the tab it runs `claude -p "/ct-exec <id>"` in.
  - Not set, or the empty string = current behavior: everything else in this file applies exactly as in 6.11.0.
  - Any other non-empty value is treated as `print`, and the report gets one WARN line with the raw value, for example
    `- ⚠️ CT_RUN_MODE=<raw value>：不認得的值，當成 print 執行`.
- **Reading it.** One single-variable read, like `CT_MODE` (`printenv CT_RUN_MODE`; PowerShell `$env:CT_RUN_MODE`). It is not a secret: the
  raw value may be written into the report; record it in the landing evidence when it is set.
- **Not the same thing as `CT_MODE`; neither overrides the other.** `CT_MODE` decides how a notify is sent (`--submit` or not) and who a
  question goes to (Tower under yolo). `CT_RUN_MODE` decides whether the Worker may wait and whether it may ask a person.
- **With `print`** (each item is restated in one line at the section it changes, which refers back here):
  1. **No waiting.** Use neither the BAT question channel (`--ask` and its waits) nor the work order wait: treat `worker_question_timeout`
     as `0`, whatever the work order or config says. A question for Tower goes straight to the fallback of § Questions For Tower: questions
     under `### 待塔台決策`, `tower_question: open`, report finished, `BLOCKED`, commit, notify `<工單 ID> 需要協助`.
  2. **No asking a person.** Never call AskUserQuestion or any tool like it (Antigravity CLI `ask_question` included), under any `CT_MODE`.
     Every place that would ask the user — research interaction, an out-of-scope request, the scope guard in `references/session-guardrails.md`,
     a methodology question or approval gate — instead writes the question under `### 待塔台決策` in the format of § Questions For Tower and
     takes the same fallback as item 1 (`BLOCKED` → notify `<工單 ID> 需要協助`). The notify follows § BAT Notify And Fallback as usual:
     `--submit` only when `CT_MODE=yolo`.
  3. **`CT_INTERACTIVE` counts as `0`**, whatever its value.
  4. **No Workflow, no background sub-agents.** Do not call the Workflow tool, even when the work order authorizes it, and start no sub-agent
     in the background (methodology sub-agents included): `-p` waits for background work only for a limited time. If the work cannot be done
     without one, write the question → `BLOCKED` as in item 2. Read-only sub-agents run in the foreground may still be used.
  5. **Work order already in a final status at Startup** (§ Error Handling): do not reopen it and do not edit it, report included; send one
     `<工單 ID> 需要協助`, giving the reason in the last message before the notify. The same applies when Startup cannot settle on exactly one
     work order file (none or several match): nothing is edited, the reason goes in the last message, then the notify.
  6. **Unchanged:** the closeout notify, the session id and the commit rules work under `-p` as usual.
  7. The Tower's optional cross-session reminder to re-read the work order may not reach a `-p` session; the three nodes of
     § Tower Addenda Check are what counts.
- `ct-done` (remedial closeout) is never run under `print`; see `../ct-done/SKILL.md`.

## Worktree Isolation (`CT_HOME`, v5.3.0+)

This section is the single authoritative definition of Worker behavior inside a BAT worktree.
`ct-done` applies it to its own closeout by reference and does not restate it. Dispatch-side rules
(`--isolation worktree`, exit `7`) live in `../control-tower/references/auto-session.md` § worktree 隔離派工;
merging the branch back is Tower work, defined in `../control-tower/references/merge-workorder.md`.

**Detection.** The Worker is in a worktree exactly when `CT_HOME` is set. BAT `>= 0.7.0-pre.2` injects it,
together with `CT_WORKTREE` (worktree path, contains the cwd), `CT_WORKTREE_BRANCH` (`ct/T####`) and
`CT_WORKTREE_BASE` (40-char base SHA), only into tabs dispatched with `--isolation worktree`. Apply the same
shell-visibility rule as for `BAT_*`: if a bash-backed helper sees nothing, check native PowerShell
(`Get-ChildItem Env:CT_* | Select-Object -ExpandProperty Name | Sort-Object`, names only) before concluding it is absent.

**`CT_HOME` not set → this section does not apply, and every other section of this file behaves exactly as in
v5.2.6.** All rules below are conditional on `CT_HOME`.

When `CT_HOME` is set:

1. **Work order lives in the main checkout.** Read and write the work order only at
   `$CT_HOME/_ct-workorders/<file>`. The worktree's own `_ct-workorders/` is a read-only copy taken at base —
   never edit it and never stage anything under it in the worktree.
2. **Work order commits go to the main checkout**, touching only that file:
   `git -C "$CT_HOME" commit --only _ct-workorders/<file> -m "<message with work order id>"`.
   (If the file is untracked there, `git -C "$CT_HOME" add -- _ct-workorders/<file>` first.)
3. **Product changes stay in the worktree.** Edit and commit product files only in the worktree, on its current
   branch `ct/T####`. Never edit product files under `$CT_HOME`, never switch branches, merge, rebase, or push.
4. **Landing check C-0** compares the work order `repo` with `basename "$CT_HOME"` instead of
   `basename(REPO_ROOT)`, because the worktree's toplevel directory is named `T####`
   (PowerShell: `Split-Path -Leaf $env:CT_HOME`). C-0 keeps its meaning: load-bearing, `WRONG_REPO_CONFIRMED`
   STOP on mismatch. C-1 checks that the work order sits under `$CT_HOME`. C-3 runs against the worktree
   (`REPO_ROOT`) as usual. Record `CT_HOME` and `CT_WORKTREE_BRANCH` in the landing evidence.
5. **Dependencies.** BAT does not install dependencies, so the worktree may lack `node_modules` and similar.
   Install them the way the project documents (check the project's `CLAUDE.md` / `AGENTS.md`) before running
   validation gates that need them. If the project documents nothing, record that in the report.
6. **Commit everything before closeout.** `git -C "$CT_WORKTREE" status --porcelain` must be empty when the report
   is written: commit product changes on `ct/T####`, and remove or commit anything else that shows up (report which).
   A dirty worktree is not removed by BAT's `--worktree remove` cleanup. This applies even when the commit policy
   would otherwise skip the commit, because the branch is the deliverable.
7. **SHA evidence in the report** (add these fields; the template mirror is in
   `../control-tower/references/work-order-template.md` § 回報區):
   - `branch`: `$CT_WORKTREE_BRANCH`
   - `base_sha`: `$CT_WORKTREE_BASE`
   - `validated_sha`: `git -C "$CT_WORKTREE" rev-parse HEAD` at the moment the validation gates ran
   - `head_sha`: `git -C "$CT_WORKTREE" rev-parse HEAD` after the last product commit
   If `validated_sha` differs from `head_sha`, explain why (which commits came after validation and why they do not
   need re-validation), or re-run validation. Tower's direct-merge rule requires them to be equal.
8. **Closeout order** stays reverse-order (§ Phase 4): product commit in the worktree → record the SHAs → fill the
   report in `$CT_HOME` → final metadata → work order commit in `$CT_HOME` → notify.

## Landing Zone Check

Run this before **any** write action: before editing the work order, before touching product
files, before committing. It is the last line of defense against executing a correct work order
against the wrong repository, and it does not assume the dispatcher passed correct parameters.

```
0. REPO_ROOT = git rev-parse --show-toplevel
   Not a git repo -> record WARN, skip C-0, C-1 and C-3, continue.
```

Check order and weight:

| Check | Weight | STOP on failure? |
|---|---|---|
| **C-0** repo identity | 🔴 **load-bearing** | Yes — `WRONG_REPO_CONFIRMED` |
| C-1 work order path | cheap sanity | Yes, but rarely fires (see below) |
| C-3 `affects_files` spot check | secondary / heuristic | Only when the work order has **no** `repo` field |
| C-2 branch comparison | advisory | No |

### C-0 — Repo identity (load-bearing)

```
When the work order frontmatter has a `repo` field:
    expected = repo
    actual   = basename(REPO_ROOT)
    expected != actual
        -> 🔴 STOP. Report WRONG_REPO_CONFIRMED, listing BOTH values
           (expected repo, actual basename) and the resolved REPO_ROOT.
           Do not guess. Do not continue.
           🔴 Do not edit the work order's `repo` field to make the check pass.
    expected == actual
        -> ✅ PASS. C-3 is then informational: still run it and still record the
           result, but it no longer STOPs on its own.

When the work order frontmatter has NO `repo` field:
    -> ⚠️ Record WARN "repo identity unavailable".
       Fall back to the C-3 + C-1 verdict for the landing decision.
       Missing field is NEVER by itself a STOP — old work orders and work orders
       created by other Towers legitimately lack it.
```

`repo` is the repo root's **directory name**, not a path and not a display name:

```bash
basename "$(git rev-parse --show-toplevel)"   # -> BMad-Guide
```

In a BAT worktree (`CT_HOME` set, v5.3.0+), `actual` is `basename "$CT_HOME"` instead; see
§ Worktree Isolation item 4. With `CT_HOME` unset the comparison above is unchanged.

Do not compare against `project`. That field names a mono-repo sub-project or a PLAN/BUG
record, not a repository; the two are deliberately separate fields with different meanings.
See `../control-tower/references/work-order-template.md` § `repo`.

**Why C-0 is the load-bearing check.** Landing failure is a question of *identity* — "am I in
the repo this work order was written for?" — and identity needs an external signal. Path
existence cannot supply one: "correct repo, work order creates the whole tree" and "wrong repo
entirely" are **structurally identical** under pure path tests, so no depth threshold, ratio, or
other path-only metric separates them. C-0 answers the identity question directly, at the cost
of one field the Tower fills in when it writes the work order.

### C-1 — Work order belongs to this repo

Confirm the located work order file path sits under `REPO_ROOT` (under `$CT_HOME` when `CT_HOME`
is set; see § Worktree Isolation item 4).
Mismatch -> 🔴 STOP and report. Do not guess.

C-1 is cheap but **not** the load-bearing check: a Worker looks for the work order under its own
cwd, so a wrong cwd usually means the id is simply not found. Only an id collision produces a
false hit here — and C-0 catches that case outright. Keep C-1, never lean on it.

### C-3 — `affects_files` spot check (secondary / heuristic)

Take the first 5 entries of frontmatter `affects_files`, excluding:

- entries containing a wildcard (`*`, `?`, `[`)
- entries under `_ct-workorders/` (the work order itself — no discriminating power)

For each remaining entry, resolve its **nearest existing ancestor** under `REPO_ROOT`:
test the path itself, then its parent, then that parent's parent, and so on.

- The path exists -> **testable, present**.
- The path does not exist but an ancestor above `REPO_ROOT` does -> **testable, present**.
  A work order may legitimately create new files, so the file itself is allowed to be missing;
  in the right repo some ancestor of it almost always exists already.
- Only `REPO_ROOT` itself exists on the whole chain -> **testable, absent**. Nothing of the
  expected tree is here, which is the signature of a wrong repo.

Verdict — what "all testable entries absent" costs depends on C-0 and on
`landing_check.expect_missing`:

| Result | C-0 PASSed, or `expect_missing: true` | C-0 unavailable (no `repo` field) |
|---|---|---|
| All testable entries absent | ⚠️ Record WARN, continue. C-0 already answered the identity question, or the work order declared that it builds this tree itself. | 🔴 **STOP**. Report `WRONG_REPO_SUSPECTED` with every path checked and the resolved `REPO_ROOT`. Do not guess, do not continue, do not create the missing directories to make the check pass. |
| Some present, some absent | ⚠️ Record in the report, continue. | ⚠️ Record in the report, continue. |
| No testable entries | ℹ️ Record `C-3 not applicable`, continue. | ℹ️ Record `C-3 not applicable`, continue. |

### `landing_check.expect_missing` — the escape valve

A work order may declare in its frontmatter:

```yaml
landing_check:
  expect_missing: true
```

It means: *the execution steps of this work order create the tree that `affects_files` points
at, so those paths are expected to be absent at start.* With it set, a C-3 `absent` verdict
records WARN instead of STOP. **C-0 is unaffected and still STOPs.**

This is **not** a general-purpose mute switch:

- Only the Tower sets it, and only when the work order genuinely creates its own target tree.
- 🔴 **A Worker must never add this field to make a failing check pass.** The correct response
  to a landing STOP is to report it to the Tower — not to edit the work order until it goes
  quiet. A Worker adding this field is disabling the guard.
- It does not cover "the file should exist but I cannot find it". That is exactly the signal
  C-3 exists to catch.

Absent from frontmatter, it defaults to `false`.

**Why C-3 was demoted from load-bearing to secondary (v5.0.5).** C-3 was measured, not
guessed. The Tower replayed **34 real work orders / 65 `affects_files` entries** from the
repo of another project (project A) as if a Worker had landed in `BMad-Guide` by mistake:

| C-3 rule | Wrong-repo landings stopped |
|---|---|
| immediate parent only (the rule as originally specified) | **34 / 34 — 100%** |
| nearest existing ancestor (the rule as shipped in v5.0.4) | **14 / 34 — 41%** |

The failure mechanism: `docs/api/*.md` walks up to `docs/` — a top-level directory name both
repos happen to have. And because STOP requires **every** testable entry to be absent, a single
generically-named entry disarms C-3 for the whole work order.

Reverting to the immediate parent is not the fix — see the ancestor-walk note below; it would
restore detection at the price of false STOPs on every "create a new version tree" work order.
The real conclusion is that **path existence cannot decide repo identity at all**, so C-3 is now
a heuristic that supports the identity check rather than substituting for it.

**C-3 still earns its place** in the case C-0 cannot cover: a work order with **no `repo`
field** — an old work order, or one written by another Tower. There, C-3 + C-1 remain the only
landing signal available, and C-3 keeps its original STOP power.

Work order ids collide across projects — one project's `T0047` is another project's `T0047` —
so the id alone discriminates nothing, which is why the landing check needs `affects_files` or
`repo` rather than the id.

**Why the ancestor walk, and not just the immediate parent.** A work order whose scope is
"create a new version directory and work inside it" has every `affects_files` entry missing
*and* every immediate parent missing, in the correct repo. Stopping at the immediate parent
turns that ordinary work order into a false `WRONG_REPO_SUSPECTED`, and a guard that cries wolf
gets ignored — which costs more than the check earns. Walking up to the nearest existing
ancestor keeps the false-positive rate low: the STOP condition is still "none of the expected
tree is present here", just stated precisely.

The measurement above shows what the ancestor walk costs — 100% → 41% detection — which is why
🔴 **the ancestor walk is kept and C-0 is added on top, rather than the walk being reverted.**
A guard that cries wolf gets ignored, and that cost outlives the protection it buys. With C-0
carrying the identity decision, C-3 no longer needs the detection rate the immediate-parent rule
had.

### C-2 — Branch comparison

When frontmatter or the body metadata table carries a `branch` field, compare it with
`git rev-parse --abbrev-ref HEAD`.
Mismatch -> ⚠️ warn and ask. With `CT_INTERACTIVE=0`, record WARN and continue: a deliberate
branch switch is a normal reason for the mismatch, so this is never a hard stop.

### Recording

Write the outcome (`PASS` / `WARN` / `STOP`) into the work order report section, naming the
checks that produced anything other than PASS.

Record the C-0 comparison explicitly — the `repo` value from frontmatter (or `absent`) and the
observed `basename(REPO_ROOT)` — so the landing decision is reconstructable from the report.

Also record the observed `BAT_WORKSPACE_ID` value in the report when the variable is present.
This is **evidence only** — it is never compared against anything and never blocks.

### 🔴 C-4 (workspace consistency) is deliberately not implemented

A rejected proposal, recorded so it is not raised again: checking `BAT_WORKSPACE_ID` against
"the workspace this project normally uses" was evaluated and declined.

1. No such field exists. It would require a new `_tower-config.yaml` key.
2. **Workspace IDs are not stable.** The BMad-Guide repo's own workspace id was `c70bda35` in a
   2026-06-05 snapshot and `bc439ad7` on 2026-09-01. Pinning an id in config would produce
   steady false alarms, and a guard that fires wrongly is a guard that gets ignored.

Recording the observed value (above) is the accepted substitute: it preserves the forensic
value without the false positives.

## Phase 1: Start

Update the work order before doing product work:

1. Add or update `started_at` and `updated_at` using quoted ISO 8601 with offset.
2. Change `status` from `PENDING` to `IN_PROGRESS`.
3. Keep frontmatter as metadata SoT when present; body table is the human mirror.
4. If already `IN_PROGRESS`, keep the existing start evidence and note that this is a resume.

Show a short task summary: id, title, current status, scope, key files, explicit exclusions, and validation gates.

## Phase 2: Execute

Follow the work order literally:

- Stay within `affects_files`, execution steps, and exclusions. v6.16.0+: a work order may also list 〈允許的連帶修改〉 under
  `affects_files` (files outside it that may follow this work order's change, each with its condition and limit). Change those files only
  within the listed condition, list each one under 〈產出摘要〉 as 「連帶修改」 (`檔:行` and why), and commit them with the `affects_files`
  paths; anything outside the list or its condition is still a scope question. Rules: `../control-tower/references/work-order-template.md`
  § 填寫〈允許的連帶修改〉指引.
- Load only the documents required by the work order and project guidance.
- For frontend/UI work in this repo family, read the relevant FIELDGUIDE and design standards before editing.
- Preserve unrelated dirty files; never revert user changes.
- When the work order has a `### 相關通過案例` section (v6.0.0-beta.3+, customer acceptance gate), judge each passed case before editing, stop on any case that would change, and fill `### 相關通過案例判定` in the report; the rule lives only in `../control-tower/references/work-order-template.md` § 撰寫〈相關通過案例〉.
- Use existing repo patterns before inventing new abstractions.
- Frontmatter `methodology`, a `### 方法論邊界` section, a detected methodology injection, or any call to a methodology skill → § Methodology.
- If user input redirects the work, record it in the report and obey the newest instruction unless it makes the work order impossible.
- If the request becomes out of scope, stop and ask whether to finish current scope, record for Tower, or explicitly expand scope.
  With `CT_MODE=yolo`, that question goes to Tower (§ Questions For Tower), not to the user.
  With `CT_RUN_MODE=print` (v6.12.0+), under any `CT_MODE`: do not widen scope and do not ask; write the question → `BLOCKED` (§ Mode And Environment › Run mode item 2).

For research work:

- Use `CT_INTERACTIVE` first, then work order metadata. With `CT_MODE=yolo`, research questions go to Tower (§ Questions For Tower).
  With `CT_RUN_MODE=print` (v6.12.0+), `CT_INTERACTIVE` counts as `0` and nothing is asked of the user; a question that must be settled
  is written → `BLOCKED` (§ Mode And Environment › Run mode items 2–3).
- Ask only task-relevant questions and record Q/A in the report.
- End with a decision-ready conclusion: root cause or findings, options, recommendation, residual risk, and suggested next work order if needed.
- See `../control-tower/references/research-workorder.md` when the work order is research-heavy.

For retry, scope, timeout, and escalation behavior, read `references/session-guardrails.md` only when needed.

### Questions For Tower (`CT_MODE=yolo`, v5.5.0+)

Applies only when `CT_MODE=yolo`. With any other `CT_MODE` (or none) this subsection does not apply and nothing above changes.
The single authoritative definition is `../control-tower/references/yolo-mode.md` § Worker 向塔台提問; this is the Worker summary.
With `CT_RUN_MODE=print` (v6.12.0+) the question format and the fallback below are also used under any other `CT_MODE`, and nothing
waits: no BAT channel, no work order wait, straight to the fallback (§ Mode And Environment › Run mode items 1–2).

- Never use AskUserQuestion or any other tool that asks the user (v6.5.0+: on Antigravity CLI that includes `ask_question`; v6.12.0+:
  with `CT_RUN_MODE=print` under every `CT_MODE`). Ask only about an in-scope choice you cannot settle from the
  work order, decision log or project conventions, where a wrong guess means rework.
- Write each question as `#### Q-n` under `### 待塔台決策` at the top of `## 回報區` (question, options incl. 「其他」, your
  recommendation and reason, impact, whether it blocks later steps). Do not pre-write any answer line.
- **Needs the user to act** (v6.16.0+): when the work cannot go on until the user does something only they can do (log in in a browser tab,
  enter a key in a tool, switch on a device, test on real hardware), ask a question of that type: title `#### Q-n：[需要使用者動手] <what the user
  must do>`, then the lines 「要使用者做什麼」 (the steps; never a token or key value) and 「做完怎麼判斷」 (a visible result), 影響範圍, and
  阻塞：是. No options and no recommendation; it always blocks. On the BAT channel, `question` starts with the same `Q-n：[需要使用者動手]`,
  `options` is `[]` and `blocking` is `true`; the channels, the fallback and the BAT contract are the same as for any question. The Tower
  turns it into a `user_actions` item `A-n` and answers with one sentence (done／failed／skipped); when done, check 「做完怎麼判斷」 yourself
  before going on; failed or skipped → finish what does not depend on it, otherwise stop as the work order's stop conditions say
  (`BLOCKED` or `PARTIAL`). Q-n numbering is shared with ordinary questions; 〈完成狀態〉 gets one line
  `- **提問**：一般 <N> 題、需要使用者動手 <M> 題` when any question was asked. Format and Tower handling: authority § Worker 端 第 1–2 點,
  § 塔台端 第 2 點. Do not use it for things you can do yourself, or for a choice the user must make (that is an ordinary question).
- Before sending `<工單 ID> 提問`, check (v5.6.1):
  - frontmatter has `tower_question: open` — required on both paths, waiting in place or going straight to the fallback
    (`worker_question_timeout = 0`);
  - the work order (with the questions and `tower_question: open`) is committed, and so are product changes the commit policy says
    to commit. Commit before notify, here and for every other notify; commit rules are § Phase 4 › Commit rules, and in a worktree
    § Worktree Isolation items 2, 3 and 8;
  - every `#### Q-n：` heading carries the question text and is followed by its 「提問時間」 line (v5.7.1, same as § Phase 4 self-check (a));
    take its value as `../control-tower/references/yolo-mode.md` § Worker 端 第 2 點 says (v5.8.1).
- The three steps above (write the questions, add `tower_question: open`, commit) are the same whether or not the BAT channel is used
  (v5.7.0, written to both places). Then send each question once, by exactly one of the two ways below; never both.
- BAT channel (v5.7.0+, BAT `>= 0.7.0-pre.7`; authority § Worker 端 3-A, with the commands, exit codes, result fields and the
  version/fallback table in § BAT 通道): unless `worker_question_timeout = 0` (`CT_RUN_MODE=print` counts as `0`, § Run mode item 1), send each question with `bat-notify.mjs --ask`, then keep
  calling `bat_wait_question` (fallback `--wait-answer --timeout-ms`) until it ends.
  The question goes on stdin only (never in argv), and it is **one JSON object, not plain text** (v6.11.0 clarification; the helper
  rejects anything else with `ask: INVALID_INPUT`). Write it with the Write tool to `<scratchpad>/q-n.json` (one file per question, never a
  `.txt`; § Long Content Via Files), then send it with `<`:

  ```json
  {"question":"Q-n：<one-line question>","options":["<option A>","<option B>"],"detail":"Worker 建議：…\n影響範圍：…\n阻塞：…","blocking":true}
  ```

  ```bash
  "${BAT_HELPER_NODE:-node}" "$BAT_HELPER_DIR/bat-notify.mjs" --ask --source "<工單 ID>" --target "$BAT_TOWER_TERMINAL_ID" --submit --expires-min <worker_question_timeout> "<工單 ID> 提問" < "<scratchpad>/q-n.json"
  ```

  That is the N = 1 command; with N ≥ 2 questions, questions 1 … N-1 use `--no-pty-write` in place of `--submit` (below). The positional
  `"<工單 ID> 提問"` is required (without it the helper exits `1`, `no-message`). Field rules (`question` starts with the work order's `Q-n：`,
  `options` without 「其他」, `detail`, `blocking: true`) and the PowerShell form live only in the authority, § Worker 端 3-A step 1.
  The 120 s lease counts per question (v6.0.0-beta.9): every question needs its own first wait within 120 s of its `--ask`, and no gap over
  120 s between two of its waits; waiting on one question never renews another. Each wait's timeout is `min(45, floor(90 / K))` s for
  K questions still waiting; wait on all of them each round, at the same time when the platform can (at most 8), otherwise in turn,
  doing nothing else in between. No BAT MCP in this session (for example an Antigravity CLI tab without BAT's agy plugin): wait with
  `--wait-answer --timeout-ms`, and run each wait in the foreground until it returns; never let the shell tool move it to the background,
  which breaks the 120 s lease (v6.5.0+). `answered` → log it in `### 互動紀錄` and continue. Any failure of the channel (`--ask` fails, `lost`, `cancelled`, the wait
  tools fail) drops that question to the work order wait below; `expired` goes to the fallback. `--ask` carries the notification itself:
  never send a plain one for a question whose `--ask` succeeded.
  Reading the helper's stdout (v6.0.0-beta.10, authority § Worker 端 3-A step 2): the `question:` / `expires:` / `notified:` lines, and the
  `status:` line of `--cancel-question`, start with two spaces, so allow leading whitespace when parsing (never anchor on `^question:`).
  `--ask` exit `0` but no id parsed → the question is registered: do not treat it as a failure; find its id at once with MCP
  `bat_list_questions` (`status: all`) by `workorder` and the `Q-n：` prefix, then start waiting.
- Several questions (v6.0.0-beta.9, authority § Worker 端 3-A steps 1–2): only the last notification of a batch of N wakes Tower.
  a. Send questions 1 … N-1 with `--ask --no-pty-write` (no `--submit`; the two flags are mutually exclusive: both → exit `1`,
     `ask: USAGE`, nothing registered). Each one that fails gets a line `- **通道**：工單` at the end of its `#### Q-n`.
  b. If any got the marker, commit the work order.
  c. Send question N with `--ask --submit`. Success → no plain `提問`.
  d. Question N fails → mark it, commit, then send one plain `<工單 ID> 提問` — right after each other, nothing in between (v6.0.0-beta.9):
     questions 1 … N-1 are still pending in BAT and Tower is not awake yet. BAT `>= 0.7.2-pre.4` also prints `ask: NOTIFY_STEP <step>`; optional,
     record it if you like, but never let it change the flow (older BAT does not print it).
  Then start waiting at once (every question within 120 s of its own `--ask`). One question: just `--ask --submit`, as before.
- Late drop (v5.7.2, authority § Worker 端 3-A step 6): a question whose `--ask` succeeded but that drops to the work order wait later
  (`lost`, `cancelled` including your own cancel with `status: cancelled worker`, or no usable wait tool) also gets the marker line;
  commit the work order, send one plain `<工單 ID> 提問` (one for all questions dropping at the same time), then wait for its answer line.
  This is the only write allowed while waiting. A `--cancel-question` that reports `answered` (handle as answered) or `expired`
  (fallback) gets no marker.
- Otherwise notify `<工單 ID> 提問` the same way as § BAT Notify And Fallback (yolo: `--submit`) and wait in place (authority § Worker 端 3-B):
  re-read your own work order with the platform's wait/monitor tool, interval ≥ 30 s, until every question has a
  `塔台答覆 Q-n` line; limit = `worker_question_timeout` minutes, resolved as defined in the authority (frontmatter → project config →
  global config → default). Then log each answer in `### 互動紀錄` as `[HH:MM] Q-n: … → A（塔台）: … → Action: …`, continue.
- Delete `tower_question` once every question is answered, by either channel.
- An answer counts only as a line starting with `- **塔台答覆 Q-n**` inside `### 待塔台決策` or a `## 塔台補充（Renew #N）` section
  (v5.6.1). The same words elsewhere in the work order body are not an answer, so never decide by grepping the whole file for
  `塔台答覆 Q-n`. Lines inside fenced code blocks do not count either (v5.7.1). The section-scoped `awk` check, which skips fenced
  code blocks, is in the authority, § Worker 端 3-B.
- Fallback — timeout, `worker_question_timeout = 0`, `CT_RUN_MODE=print` (v6.12.0+, § Mode And Environment › Run mode item 1),
  BAT `expired`, no usable wait tool for the work order wait (for example Codex or
  Antigravity CLI; say so in the report),
  or the `提問` notify failed: finish the report with the questions kept and `tower_question: open`, set `BLOCKED`, commit the work order
  (with `BLOCKED`) and product changes, cancel any question still waiting on the BAT channel (v5.7.0+), then notify `<工單 ID> 需要協助`.
  Tower answers in `## 塔台補充（Renew #N）` and re-dispatches.

### Workflow And Sub-Agents (v5.11.0+)

This subsection is the single authoritative definition of when a Worker may call the Claude Code **Workflow** tool and how it records
the sub-agents it starts itself. Tower-side governance (the `workflow_integration` setting, when Tower may write an authorization) lives
in `../control-tower/references/workflow-engine.md` § 同意治理; the authorization template lives in
`../control-tower/references/work-order-template.md` § 撰寫 Workflow 使用授權. The Worker never reads config to decide this (D062).
With `CT_RUN_MODE=print` (v6.12.0+) no Workflow run and no background sub-agent is started, authorization or not; foreground read-only
sub-agents stay allowed; work that needs one is written as a question → `BLOCKED` (§ Mode And Environment › Run mode item 4).

**Workflow tool: only with an explicit authorization in the work order.**

- Call the Workflow tool only when the work order carries a `Workflow 使用授權` block that names each authorized run (workflow name
  or script, data, purpose) and the cap of each run: agent count and a post-hoc token cap. No such block → never call it, under any
  `CT_MODE`, however well the work seems to fit; write the idea under follow-ups for Tower instead.
- Do only the listed runs. Anything else — a re-run, another data set, more agents than the cap, a raised cap — is out of scope:
  stop before it and ask Tower (yolo: § Questions For Tower; otherwise as for any scope question).
- Token use cannot be read while a run is going; compare it with the cap after each run. A run over its token cap: record it,
  do not re-run it, and ask Tower before starting the next authorized run, unless the block itself says to finish the remaining runs.
- Record each run in the report: authorization row, `runId`, agents, tokens (tool-reported), duration, skipped items (`dropped`).
- No Workflow tool in this session (for example a Codex or Antigravity CLI Worker): do not emulate it under the authorization's name with other tools.
  Do the work without Workflow if the work order allows that, otherwise ask Tower; record which.
- Antigravity CLI (v6.5.0+): never use agy's `run_workflow` or `/swarm` in a CT work order — they count as an unauthorized Workflow,
  and the Workflow authorization covers Claude Code only. Never use `/learn` (it rewrites `GEMINI.md`／`AGENTS.md`). Changes to `GEMINI.md`／`AGENTS.md`
  outside `affects_files` show up in the closeout `git status` and are reported as usual.
- The design rules R1–R5 in `../control-tower/references/workflow-engine.md` still apply (read-only shapes, no `isolation: 'worktree'`).

**Sub-agents the Worker starts itself (general Agent tool, not Workflow).**

- No authorization is needed for read-only sub-agents that read in parallel within the work order's scope; writes stay with the main
  Worker and within `affects_files`, as for any other work.
- Antigravity CLI's `invoke_subagent`／`define_subagent` (v6.5.0+) count as sub-agents you start yourself: read-only only, recorded in the
  table below, with how read-only was enforced. agy sub-agents can write on their own branches; if you cannot make one read-only, do not start it.
- When any were used, the report must say so under `### 子代理與 Workflow 使用`: how many, what for, whether read-only and how that was
  enforced (agent type plus an explicit no-write prompt; an Explore agent still has a shell, see R4), approximate tokens (the tool-reported
  total when shown; otherwise state how it was estimated, e.g. "~31k fixed per agent + bytes read ÷ 1.9"), and what the main Worker
  spot-checked. Neither used → leave the section out.

```markdown
### 子代理與 Workflow 使用
| 種類 | 數量 | 用途 | 唯讀（怎麼保證） | tokens | 備註 |
|---|---|---|---|---|---|
| 子代理（Agent 工具） | 3 | 平行讀 3 份來源 | 是（Explore＋prompt 禁止寫入） | ~210k（工具回報） | 主 agent 抽查 2 項 |
| Workflow | 1 | 授權表 #1 | 是 | 548k（事後上限 450k，超出） | `runId` wf_…；dropped 70 |
```

### Methodology (v6.0.0-pre.1+)

This subsection is the single authoritative definition of how a Worker carries a methodology (BMAD, pstack, …) inside one work order.
The contract it implements (adapter fields, layers, tracker, status table, conflict IDs C1–C16) and the formats of the report lines it
requires live in `../control-tower/references/methodology-adapters.md` (formats: § 工單欄位); the boundary section template lives in
`../control-tower/references/work-order-template.md` (standard template, `### 方法論邊界`). The Worker never reads config to decide a
methodology, same as runtime mode (§ Mode And Environment): Tower resolved it and wrote it into the work order.

**Scope (hard constraint).** A work order without frontmatter `methodology` is not carried: it runs as in v5.12.6. A legacy
`### BMad 工作流程` section is followed as a written instruction, as before; the Worker never rewrites old sections. Only three rules apply to
every work order, and each fires only on an event: methodology injection seen (Injection self-check), a methodology skill called (Record every
methodology skill call), and a compact or resume (§ Startup). With none of these events, behavior is exactly v5.12.6.

**Priority.** CT wins, in the order of the contract's § 分層疊加 point 2: ① CT core rules (lifecycle, landing check, `affects_files`, report
format, commit / push, yolo questions, BAT notify, strikeout) > ② this work order's `### 方法論邊界` > ③ the flow of the adapter that owns the
layer, with its `worker.ct_overrides` applied > ④ ambient injection from any other installed methodology, which is not adopted for a layer
it does not own. A methodology step that conflicts with ①–③ is skipped and written in the skill-use table with the reason; it is not a
reason to stop the work order.

**Injection self-check (Startup step 6).** Look at what the session start put into context: SessionStart hook output that names a
methodology or tells the session to call a skill before working (for example pstack's `You have pstack.`). In Codex the injection is one
developer message placed before the user prompt, opening with the same marker strings (V2a, T0307). Antigravity CLI's `SessionStart` can inject
too (v6.5.0+; its sub-event names are not verified): when the sub-event cannot be seen, write `事件不明`. Record it as the
`methodology_ambient` line of `### 方法論執行紀錄`, in the format and with the required-when rule of the contract's § 工單欄位 ›
`### 方法論執行紀錄` 的內容 (always written when the work order has frontmatter `methodology` or a `### 方法論邊界` section, `none` if nothing
is seen; otherwise written only when something is seen). Check again after a compact or resume and add the event. Never block on it.
The event is `SessionStart:` plus the sub-event, exactly; never 「SessionStart hook 注入」 or 「SessionStart startup」 (P1 and P1b got this
wrong 5 times):

```markdown
- **methodology_ambient**：pstack（SessionStart:startup；標記「You have pstack.」）
- **methodology_ambient**：pstack（SessionStart:startup、compact；標記「You have pstack.」）、unknown（事件不明；標記「<注入文字第一句>」）
- **methodology_ambient**：none
```

**Record every methodology skill call (every work order).** Every call to a methodology skill in this session, whether the work order
declared it or not and including one an injection steered you into, gets a row in the skill-use table of `### 方法論執行紀錄`: skill, at which
step, what it did, what was skipped and why, declared or not. "Methodology skill" means any skill a methodology adapter covers (for example
`bmad-*`, `pstack:*`), any skill a SessionStart injection tells the session to use, and any skill this work order names in its
`### 方法論邊界` section or execution steps, including a local copy under option ③ of the contract's § 引入方式 that has no adapter (G2,
PLAN-002). This sentence is the single definition; other files refer here. V1 (T0299) measured a Worker entering
`pstack:poteto-mode` and leaving no trace in the report. Codex has no Skill tool: reading a methodology skill's `SKILL.md` and following it
counts as a call and gets a row the same way (V2a measured a Codex Worker entering poteto-mode this way and not reporting it in 1 of 2 runs).
A local copy under option ③ carries `disable-model-invocation: true`, so in Claude Code it cannot go through the Skill tool either:
reading its `SKILL.md` by path and following it counts as a call and gets a row the same way (P3 measured 3/3 Workers recording it so).
Antigravity CLI (v6.5.0+) has three ways in, and each counts as a call with its own row: a `/x` command expanding the skill, reading its
`SKILL.md` and following it, and the model loading the skill on its own from the skill's description.
With a `### 方法論邊界` section and no call, write the one-line statement the contract gives. Skills called **inside** a sub-agent that a
methodology skill started also get a row each, with the step written as `<parent skill> 的子代理內（背景／前景）`; the sub-agents themselves
(count, background or not, read-only or not) go in `### 子代理與 Workflow 使用` (Q-1: P1b reported counts only, twice).

**Carrying the layers (frontmatter `methodology`).** In Phase 2, before the work order's own steps:

1. Read `methodology`: `request_kind`, `layers.<layer>` (`adapter`, `workflow`, `detail`), `inputs`, `writeback`, `versions`,
   `subagent_writes`, `delivery`. `resolved_from` is evidence only: accept a mapping (one source per layer) or the early single value (same
   source for every layer); never re-resolve or rewrite it. Frontmatter and `### 方法論工作流程` drift → frontmatter wins, record the drift
   (§ Frontmatter Rules).
2. Find each layer's adapter by id in the contract's search order (§ 散布與搜尋順序). Reading `methodology_adapters_path` from Tower config
   only to locate that directory is a lookup and is allowed; which adapter to use is never taken from config. Adapter not found or broken,
   the workflow skill not installed, or (v6.5.0+) this session's runtime not in the adapter's `runtimes` (for example pstack on Antigravity CLI)
   → that layer degrades to free text: do the work order's own steps without the methodology, record it
   in `### 遭遇問題` and the skill-use table, and never invent the methodology's behavior.
3. Run the layers in order `planning` → `execution` → `review` → `verification`. Call each `workflow` the way the adapter's
   `worker.invoke.<runtime>` says, inline in this session (`run_mode: inline`; never a new session), passing `detail` and `inputs[].path` as
   the adapter's `handoff.consumes[].how` describes. The work order's own steps, exclusions and validation gates still apply.
4. Questions the methodology wants to ask the user (adapter `worker.asks_user`) follow this file: with `CT_MODE=yolo` they go to Tower
   (§ Questions For Tower); otherwise as for any in-scope question. A methodology gate that waits for the user's approval before going on
   (for example a design-approval gate) is handled the same way: never stop and wait on the gate itself. With `CT_RUN_MODE=print`
   (v6.12.0+) both are written as questions → `BLOCKED` under any `CT_MODE` (§ Mode And Environment › Run mode item 2).
5. Files the methodology writes stay in `affects_files` or the Worker scratchpad (contract C7). Without a scratchpad (headless `claude -p`,
   Codex, Antigravity CLI, a plain terminal) use `ct-<work order id>/` under the system temp directory (`$TMPDIR` / `%TEMP%`) and delete it at closeout;
   nothing is left outside the repo (wording: `### 方法論邊界` template). The closeout `git status` rule is unchanged.

**Methodology sub-agents.** Sub-agents a methodology starts on its own (for example pstack's background agents) follow
`methodology.subagent_writes`. They are not the Workflow tool (contract C4); § Workflow And Sub-Agents still governs Workflow runs and the
sub-agents you start yourself.

- `deny` (default, also when the key is missing): methodology sub-agents may only read. A step that needs a writing sub-agent is done by
  the main Worker itself or skipped, and written in the skill-use table. Read-only review sub-agents that an allowed workflow starts on its
  own (adapter `session.subagents.only_in` / `background`; for example `pstack:thermos`, `pstack:interrogate`) may run, background ones
  included; report each as below, with whether it ran in the background and the skills it called. With `CT_RUN_MODE=print`
  (v6.12.0+) background ones are not started (§ Mode And Environment › Run mode item 4).
- `authorized`: only together with a 〈方法論子代理授權〉 block in the work order (`work-order-template.md` § 撰寫方法論子代理授權). Do only the
  listed rows, within each row's sub-agent cap and write scope (inside `affects_files`); a sub-agent commits only where its row says it may.
  No methodology-made worktree or branch: isolation is BAT `--isolation worktree` only. `authorized` without the block, or the block with
  `deny` → treat as `deny` and record the mismatch in `### 遭遇問題`.
- Anything beyond the block (another adapter or workflow, more sub-agents, writes outside the scope, a raised cap): stop before it and ask
  Tower (yolo: § Questions For Tower; otherwise as a scope question).
- Report: rows in `### 子代理與 Workflow 使用` with 種類 `方法論子代理（<adapter>/<workflow>）`, count, purpose, whether it wrote and which
  files, and the authorization row number.

**Delivery layer.** `methodology.delivery` is `none` by default and when missing: no PR, no release, deploy or publish, no landing, no
branch; push only under § Phase 4 › Commit rules. A methodology step that would deliver is skipped and written in the skill-use table. Only
when `layers.delivery` names an adapter does the Worker run delivery steps, and then only the actions the work order lists; push still
needs the work order to say the user authorized it.

**Status and writeback.** Phase 3 runs the work order's gates; then map the methodology's result with the adapter's `status_mapping`
inside the contract's § 狀態對應總則 (methodology "done" with a failing gate is never `DONE`) and fill the adapter's `required_report` items
in `### 方法論執行紀錄`. With `methodology.writeback`, or a main methodology tracker sync the work order's steps ask for, write back as the
adapter's `handoff.writeback` / `tracker` says (the target is in `affects_files`) and record what changed in `### 方法論狀態回寫`.
An adapter whose `handoff.writeback.by` is `tower-closeout` (v6.7.0+, for example `bmad7`) is the exception: the Worker never runs the
writeback; it writes 「由塔台收單回寫」 and the item's ref there, and Tower writes it back after accepting the work order. A BMAD v7 `built` is not
`done`: the Worker never writes `done`.

**Report sections.** Fill `### 方法論執行紀錄` and `### 方法論狀態回寫` when the work order has them. When the self-check or a methodology
skill call requires `### 方法論執行紀錄` and the work order lacks it, add it after `### 遭遇問題`. A work order whose report still has the
legacy `### sprint-status.yaml 已更新` keeps it: fill that section as the writeback record and do not add or rename sections.

## Tower Addenda Check (v6.0.0-beta.11+)

This section is the single authoritative definition of how a Worker picks up a section the Tower added to the work order while the work
order is `IN_PROGRESS` (PLAN-005 P1, D545). How the Tower writes such a section (`## 塔台補充（執行中 #N）`, when to use it, commit) is
`../control-tower/references/work-order-system.md` § 執行中補充工單; the optional cross-session reminder is
`../control-tower/references/cross-project-coordination.md` § 通知自己的 Worker 重讀工單. The compact／resume re-read (§ Startup) is unchanged.

- **Baseline.** At Startup step 4, keep the list of `## 塔台補充（…）` heading lines already in the work order (`Renew #N` and `執行中 #N`
  alike; often none). Keep it in context only; write nothing for it. After a compact or resume, the full re-read (§ Startup) covers every
  section, so the headings present at that re-read become the new baseline.
- **Nodes.** Run the check at exactly three nodes, each time the work reaches them:
  1. before running the validation gates (Phase 3 step 1);
  2. before the product commit (Phase 4 step 1; also a product commit made before a yolo question, § Questions For Tower);
  3. before filling the report (Phase 4 step 2).
  Not between long steps, and not as part of waiting for a Tower answer (§ Questions For Tower keeps its own rules). A user's 「重讀工單」 or another
  Renew trigger word (`../control-tower/references/research-workorder.md` § Worker 端：Renew 偵測與行為), or a cross-session message saying the
  work order has a new section, counts as one extra node: run the same check at once. Such a message is only a pointer; what to do comes
  only from the work order. With `CT_RUN_MODE=print` (v6.12.0+) such a message may never arrive; the three nodes above are what counts
  (§ Mode And Environment › Run mode item 7).
- **Check.** One grep of section headings per node, skipping fenced code blocks; nothing else is read (any equivalent command that skips
  fenced code blocks will do):

  ```bash
  awk '/^[ \t]*[`][`][`]/ { in_f = !in_f; next } in_f { next } /^## 塔台補充（/ { print }' "$f"
  ```

  `$f` is the work order file this session reads and writes: `_ct-workorders/<file>`, or `$CT_HOME/_ct-workorders/<file>` in a worktree
  (§ Worktree Isolation item 1; never the worktree's read-only copy). Visibility does not depend on the Tower committing the section.
- **Nothing new** (every heading is in the baseline) → carry on. Do not read the rest of the work order and do not output or record anything.
  That includes `### 互動紀錄`: no line such as 「沒有新段落」 or 「已檢查」 (T0407 measured Workers writing one in 3 of 4 runs).
- **New heading** → read only that section (from its heading to the next `## ` heading or the `---` before `## 回報區`), add the heading to the
  baseline, and follow it:
  - When the section says `affects_files` or the acceptance criteria changed, re-read the frontmatter and the acceptance section too.
    Frontmatter wins over the section text (§ Frontmatter Rules); a scope widening written only in the section, with frontmatter unchanged,
    is out of scope.
  - Conflict — the section contradicts work already done (above all committed work) without saying so under 〈已完成部分〉, or asks for
    something outside `affects_files` or the work order's exclusions → do not widen scope yourself: with `CT_MODE=yolo` ask Tower
    (§ Questions For Tower); otherwise stop and ask, as for any scope question (§ Phase 2).
  - Following it changes product files after the validation gates ran → re-run the affected gates before the commit and the report
    (in a worktree, `validated_sha` must still match, § Worktree Isolation item 7).
  - A `- **塔台答覆 Q-n**` line inside a `執行中` section is not an answer (§ Questions For Tower); answers stay in `### 待塔台決策` or a Renew section.
- **Record** one line per section read, in `### 互動紀錄`; the report gets no new section:
  `[HH:MM] 📥 塔台補充（執行中 #1）於〈驗證前〉讀到 → <what you did>`. A `Renew #N` section read this way also gets its usual
  `### Renew 歷程` line (`../control-tower/references/research-workorder.md` § 回報區 Renew 歷程格式).

## Phase 3: Verify

1. Run § Tower Addenda Check first (node 1, v6.0.0-beta.11+).
2. Run the validation gates named in the work order. If a gate cannot run, record the exact blocker and do not imply PASS.
3. With frontmatter `methodology`, map the methodology's result after the gates as § Methodology › Status and writeback says.

Separate evidence lanes:

- source or docs checks
- build and tests
- runtime smoke
- deployment
- release or installed-bundle verification
- external SIT or customer confirmation

Use `PASS`, `PARTIAL`, `BLOCKED`, or `FAILED` with concrete evidence.

## Phase 4: Report And Commit

Use reverse-order closeout to avoid watchers seeing terminal status before the report exists. Since v5.7.0 this is the same order as
§ Worktree Isolation item 8 (which still governs in a worktree):

1. Commit the product changes first, when the work order or worker policy requires a commit, so the report can record their hashes.
   Run § Tower Addenda Check first (node 2, v6.0.0-beta.11+).
2. Fill the report section: result summary, files changed, validation evidence, commit status (the product commit hashes), deviations,
   blockers, and follow-ups. Run § Tower Addenda Check first (node 3, v6.0.0-beta.11+); a section it reads may still change steps 1–2.
   Write the report with the Edit or Write tool (another runtime: its file write／exact replace tool), never by appending with a heredoc or `cat >>`
   (v6.0.2+, § Long Content Via Files).
3. Include interaction history and Renew history when present, sub-agent / Workflow use when any (v5.11.0+, § Workflow And Sub-Agents),
   and the methodology sections when § Methodology requires them (v6.0.0-pre.1+).
4. Only after the report is complete, update final metadata status and completion timestamps, and the frontmatter `session_ids`
   (v6.0.0-beta.10+, § Session id below; its mirror line goes into 〈完成狀態〉 in step 2).
   In the same step write the frontmatter `deliverables` (v6.10.0+): only the files the work order's 〈預期產出〉 marks 「（給人看）」 that exist
   at closeout, with the `series`, categories and version it gives copied as written; never add a `series`, category or version the
   〈預期產出〉 line does not give; write a one-sentence `summary` for each entry; no mark → no key. `PARTIAL`, `BLOCKED` and `FAILED`
   list what was produced too; a marked file that was not produced is left out and explained in the report. The single authority (shape,
   path rules, limits) is `../control-tower/references/work-order-template.md` § `deliverables`.
   Then self-check the work order before step 5 (v5.7.1; checks only, the formats themselves are unchanged):
   (a) every `#### Q-n：` heading under `### 待塔台決策` carries the question text and is followed by its 「提問時間」 line;
   (b) the report section has no template placeholder text left, such as 「（Worker 填寫）」;
   (c) there is exactly one `### 互動紀錄` section;
   (d) (v6.0.0-pre.1+) every methodology skill this session called has a row in `### 方法論執行紀錄`, and the `methodology_ambient` line is
   there whenever § Methodology › Injection self-check requires it.
   (e) (v6.0.1+) the frontmatter passes the post-write check of § Frontmatter Rules.
   (b), (c), (d) or (e) fails: fix it, then continue. (a) fails (v5.8.1): do not edit a question already sent, since Tower may have answered it
   as written; record under `### 遭遇問題` which question and what is missing, then continue.
5. Commit the work order file (report and final metadata), when a commit is required, before any notify.
6. Then notify Tower (§ BAT Notify And Fallback).

With no commit required, skip steps 1 and 5 and say so in the report.

### Session id (v6.0.0-beta.10+)

This subsection is the single authoritative definition of the Worker writing its own session id. Tower's closeout backup
(reading the Worker tab's `agentSessionId`, or `claudeSessionId` on an older BAT, before `--close-worker`) is `../control-tower/references/work-order-system.md`
§ 收單補記 session id; the statistics that read it are `../ct-insights/references/analysis-rules.md` § Session 用量統計 (attribution ⓪).
Tower's own session id is `../control-tower/references/memory-protocol.md` § 塔台 session id; since v6.5.0 it uses the same runtime
decision, variable table and BAT cross-check as this subsection and refers here for them.

- **First decide which runtime this session is** (v6.5.0+). Decide it from the tools this session actually has, not from the environment:
  Claude Code has tools such as Bash, Read, Edit, Write and Skill; Codex has its own shell and patch tools; Antigravity CLI has tools such as
  `run_command` and `read_file`. 🔴 Never decide it from whether another runtime's variable exists: a program started under another runtime
  inherits that runtime's variables (measured: Codex and agy started under Claude Code both see the parent's `CLAUDE_CODE_SESSION_ID`, and Codex
  also sees `CLAUDECODE` and other `CLAUDE_*` names). Environment variables tell you which programs are your ancestors, not who you are.
- **Value.** Read exactly one variable, the one of this session's runtime, with a command that prints only its value:

  | Runtime | Variable | bash | PowerShell |
  |---|---|---|---|
  | Claude Code | `CLAUDE_CODE_SESSION_ID` | `printf '%s' "$CLAUDE_CODE_SESSION_ID"` | `$env:CLAUDE_CODE_SESSION_ID` |
  | Codex | `CODEX_THREAD_ID` (UUIDv7; the same id as Codex's own session id and rollout file name) | `printf '%s' "$CODEX_THREAD_ID"` | `$env:CODEX_THREAD_ID` |
  | Antigravity CLI | `ANTIGRAVITY_CONVERSATION_ID` | `printf '%s' "$ANTIGRAVITY_CONVERSATION_ID"` | `$env:ANTIGRAVITY_CONVERSATION_ID` |

  Before writing, check it against `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` (a generic UUID shape with no version check,
  so Claude's v4 and Codex's v7 both pass). Not set or not matching (an older runtime, another runtime, a runtime that cannot be decided)
  → write `unavailable`. 🔴 When this runtime's variable cannot be read, never fall back to another runtime's variable. Never fail closeout over it.
- **BAT cross-check** (optional, v6.5.0+; only when BAT MCP is available). `bat_whoami` from a BAT that supports Antigravity CLI carries
  `agentKind` and `agentSessionId` (`../control-tower/references/auto-session.md` § BAT MCP 唯讀 tool). Use its `agentSessionId` only when `agentKind`
  equals this session's runtime (`"claude"` = Claude Code, `"codex"` = Codex, `"antigravity"` = Antigravity CLI) and the value is not `null`:
  it may stand in for a variable that could not be read; when both are there and differ, write the variable's value and note the difference in
  `### 遭遇問題`. `agentKind` different from your runtime → do not use the BAT value, note it once. `agentKind` is `null` (v6.5.2+; for example a
  tab BAT reattached after an upgrade) → there is no value to cross-check: write nothing about it. `claudeSessionId` is only ever a Claude value:
  never use it for Codex or Antigravity CLI. No key, `null`, or no MCP → nothing to cross-check; that is not an error.
- **The only value exception to "list environment variable names only".** A session id is not a secret, so this one value may be
  written, and only in the two places below. Do not list or print any other variable for it (other `ANTIGRAVITY_*` such as `ANTIGRAVITY_CSRF_TOKEN`,
  other `CODEX_*`), never in the same command as another variable, and never write any token. The names-only rule itself is
  `../control-tower/references/auto-session.md` § BAT 內部終端路由 › 偵測條件.
- **Frontmatter** (machine SoT): a YAML block list, quoted.

  ```yaml
  session_ids:
    - "<value of this runtime's session id variable>"
  ```

  Renew or resume in a new session: append, never overwrite; skip a value already in the list. Do not append `unavailable` when the
  list already has a value, and replace a lone `unavailable` once a real id is known.
- **Mirror line** in the report's 〈完成狀態〉: `- **session_id**：<value>` (the value of this session; for a Renew, the new session's value).
- In a worktree (`CT_HOME` set) the work order is the one under `$CT_HOME`, as for every other report field (§ Worktree Isolation item 1).
- Closeout via `ct-done` from another session: write that session's id the same way; do not guess the original Worker's id.

Status rules:

- `DONE`: scoped acceptance criteria passed.
- `FIXED`: bug-fix implementation completed and awaits verification.
- `PARTIAL`: some scoped gates passed but at least one remains incomplete.
- `BLOCKED`: needs external input, auth, environment, vendor state, or Tower decision.
- `FAILED`: attempted approach did not satisfy the objective.
- `ABANDONED` or superseded final-state: use only when the work order is intentionally retired by scope decision.

When the work order splits its steps between Worker and Tower (v5.6.1), judge the status on the Worker steps only. Missing evidence
for Tower steps is not a reason for `PARTIAL`; Tower fills those in. Tower marks which steps are its own when it writes the work order
(`../control-tower/references/work-order-template.md` § 撰寫 verification 工單的驗收步驟).

Commit rules:

- Commit only when the work order or policy requires or recommends it.
- Commit message must include the work order id.
- Use `git commit --only` or precise staging when unrelated dirty files exist.
- **Command form** (v6.16.0+; measured in a scratch repo, Git for Windows, `core.filemode=false`):
  - `git commit --only -m "<message>" -- <path…>`: every option (`--only`, `-m`, `-q`) goes **before** `--`; anything after `--` is a path,
    so `git commit --only -- <path> -m "…"` fails with `pathspec '-m' did not match any file(s) known to git`.
  - A **new** (untracked) file: `git add -- <new file>` first; without it the commit fails with `pathspec '<file>' did not match any file(s) known to git`.
  - **Nothing to commit**: check first with `git diff --quiet -- <path…> && git diff --cached --quiet -- <path…>` (both exit `0` = no change; a
    new file needs the `git add` above before this check). No change → do not commit; write 「無變更」 for that commit in the report. A commit
    with nothing to commit exits `1`, and that is not a failure to retry.
  - A new file that must be **executable** on Windows: `--only` and any commit that names paths rebuild the entry from the working tree and
    drop the bit (both commit `100644`). Use `git add --chmod=+x -- <file>`, check that `git diff --cached --name-only` lists only this commit's
    paths, then `git commit -m "<message>"` **without paths** (it commits the index as staged); afterwards `git ls-files -s -- <file>` and
    `git ls-tree HEAD -- <file>` must both show `100755`. If other paths are staged, stop and record it; never unstage someone else's files.
  - The Tower writes its own files the same way: `../control-tower/references/tower-config.md` § `auto_commit` 與塔台檔.
- Never push unless the work order explicitly says the user authorized push.
- If commit cannot be made, record why and continue closeout only when policy allows.
- Until a commit has actually succeeded (exit `0`, the hash shows in `git log`), never write it in the report or 〈Commit〉 as committed;
  write the commit status only after the command returned. When a write that changes the status or the report fails (the command exits
  non-zero), re-read the file to confirm what it now says before going on, so the work order and your reply say the same thing.

## BAT Notify And Fallback

After metadata/report closeout:

`<工單 ID>` below is the full work order id exactly as `/ct-exec` received it — the frontmatter `id`, prefix included, never
cut down to `T` plus digits (`LB-T0184 完成`, not `T0184 完成`; without a prefix: `T0341 完成`). The single authority is
`../control-tower/references/work-order-system.md` § 回報與通知用的工單 ID; it covers `--source`, the message, `--ask` and the
manual fallback message.

1. Map status to fixed Tower message:
   - `DONE` / `FIXED`: `<工單 ID> 完成`
   - `PARTIAL`: `<工單 ID> 部分完成`
   - `FAILED` / `BLOCKED`: `<工單 ID> 需要協助`
   - Still `IN_PROGRESS` with open questions for Tower (`CT_MODE=yolo` only, v5.5.0+): `<工單 ID> 提問` — sent mid-execution by
     § Questions For Tower, not at closeout. The Tower-side regex is `../control-tower/references/yolo-mode.md` § 斷點 A.
     On the BAT channel (v5.7.0+) the same message is sent by `bat-notify.mjs --ask` itself; do not send it again. Within a batch only the
     last `--ask` (the one with `--submit`) wakes Tower; the earlier ones use `--no-pty-write` (v6.0.0-beta.9, § Questions For Tower).
   Before every send — closeout notify, `--ask`, or the manual fallback message — compare the id you are about to use with the
   frontmatter `id` and use the frontmatter value if they differ (v6.0.0-beta.4; steps and the report line in the authority above).
2. If `CT_MODE=on`, run `bat-notify.mjs` without `--submit`.
3. If `CT_MODE=yolo`, run `bat-notify.mjs --submit`.
4. If `CT_MODE=ask` or `off` — or `CT_MODE` is missing or invalid, which the Worker treats as `ask` (`../control-tower/references/auto-session.md` § Mode 與互動旗標協定 › Worker 側讀取規則) — never add `--submit` (`--submit` is yolo-only, see § Mode And Environment).
   v6.5.2+: with `ask` (missing or invalid included) and the notify variables present (`BAT_TOWER_TERMINAL_ID`, `BAT_REMOTE_PORT`, `BAT_REMOTE_TOKEN`), still run
   `bat-notify.mjs` without `--submit`, so the message is prefilled in the Tower's input box; show the exact manual Tower message only when that fails or the
   variables are missing (a restricted Worker has no `BAT_TOWER_TERMINAL_ID`). This covers a Worker opened from BAT's panel 「▶ 執行」 without `CT_MODE`
   (older BAT, restricted Worker, a Tower that declared no mode, a rebuilt tab; `../control-tower/references/auto-session.md` § 範圍權杖與分頁角色 第 3 點).
   With `off`, show the exact manual Tower message as the clipboard/manual fallback, the same rule as `ct-done` § BAT Notify (`ct-done` keeps the manual message for `ask` too).
5. If notify fails in `on`, record failure and show clipboard/manual fallback.
6. If notify fails in `yolo`, do not claim auto-submit succeeded. Mark the closeout evidence honestly and tell the user the exact manual Tower message.

Notify command pattern:

```bash
"${BAT_HELPER_NODE:-node}" "<helper>\\bat-notify.mjs" --source "<工單 ID>" --target "$BAT_TOWER_TERMINAL_ID" [--submit] "<工單 ID> 完成"
```

PowerShell (v6.5.0+ writes it out; for example an Antigravity CLI Worker on Windows):

```powershell
$n = if ($env:BAT_HELPER_NODE) { $env:BAT_HELPER_NODE } else { 'node' }
& $n "<helper>\bat-notify.mjs" --source "<工單 ID>" --target $env:BAT_TOWER_TERMINAL_ID [--submit] "<工單 ID> 完成"
```

`"${BAT_HELPER_NODE:-node}"`: unset locally → `node`; remote PTYs (WSL / SSH / Docker) get BAT's bundled node. The authoritative rule, including the PowerShell form, is `../control-tower/references/auto-session.md` § 執行方式 › Node 解析.

If BAT notify is unavailable, show the exact manual message for Tower. Use clipboard only when the platform supports it reliably; on Windows prefer PowerShell `Set-Clipboard` for Unicode.

## Frontmatter Rules

For v1 work orders:

- Frontmatter is machine SoT.
- Body metadata table is a human mirror.
- Write list fields as YAML block lists.
- Write timestamps as quoted ISO 8601 with offset.
- Do not silently fallback unknown statuses to `PENDING`.
- v6.0.1+: quote string values as `../control-tower/references/memory-protocol.md` § YAML frontmatter 字串寫法與寫入後自檢
  says (the single authority): a value with a backslash (`\`, e.g. a Windows path) goes in single quotes (`'` written as `''`)
  or uses forward slashes, never inside double quotes; free text with `: ` or a leading special character is quoted.
  Already-parseable old values are not rewritten.
- v6.0.1+: after every frontmatter write (Phase 1 start, `tower_question`, Phase 4 closeout) check the file before committing it:
  `python -X utf8 -I -B <control-tower>/scripts/check-frontmatter.py <work order>` (`<control-tower>` = the installed `control-tower` skill,
  usually `../control-tower` next to this skill). Copy one of these as is (v6.16.0+; the Windows rows were run as written and exit `0` on a passing file):

  | Runtime and shell | Command |
  |---|---|
  | Claude Code, Git Bash (Windows) | `python -X utf8 -I -B "$(cygpath -m "$HOME/.claude/skills/control-tower/scripts/check-frontmatter.py")" <work order>` |
  | Claude Code, PowerShell | `python -X utf8 -I -B "$HOME\.claude\skills\control-tower\scripts\check-frontmatter.py" <work order>` |
  | Codex (manual install) | `python -X utf8 -I -B "$HOME\.codex\skills\control-tower\scripts\check-frontmatter.py" <work order>` (PowerShell; in Git Bash wrap the path in `$(cygpath -m "…")` as above) |
  | Antigravity CLI | `python -X utf8 -I -B "$HOME\.gemini\config\skills\control-tower\scripts\check-frontmatter.py" <work order>` (PowerShell 7) |
  | macOS／Linux shells | `python3 -X utf8 -I -B "$HOME/.claude/skills/control-tower/scripts/check-frontmatter.py" <work order>` (`.codex/skills` for Codex) |

  🔴 Never hand a path written with `~` or `/c/…` straight to python on Windows: python reads it as `<current drive>:\c\…` and fails with
  `can't open file`. A plugin install keeps the script under the plugin's `skills/control-tower/scripts/`. The work order path itself is
  repo-relative (`_ct-workorders/<file>`) and needs no conversion. Not found → an available YAML parser (PyYAML, node `yaml`/`js-yaml`), printing only
  the problem and line; none either → at least list the frontmatter lines with a backslash inside double quotes and fix them by hand.
  Commands for both fallbacks are in the authority. A failure is fixed and re-checked at once; never commit a file that fails.
  Output and report lines name only file, line and problem type, never the file text.
- v6.10.0+: `deliverables` is written only by the Worker at closeout (Phase 4 step 4), as a block list of mappings with a quoted
  repo-relative `path`; never under `_ct-workorders/` except `_ct-workorders/research/`, never code or tracking files, never `deliverables: []`.
  The check above reports `deliverables` (error) and `deliverables-empty-list` (warning). Rules: `../control-tower/references/work-order-template.md`
  § `deliverables`.
- If frontmatter/body drift exists, use frontmatter and record the drift rather than rewriting unrelated content.

## Long Content Via Files (v6.0.2+)

This section is the single authoritative definition of how a Worker gets long content, or content with backslashes, into a work order,
a script or a program's stdin. The Tower follows the same rule when it writes work orders, addenda, answers and scripts
(`../control-tower/SKILL.md` § Alignment And Work Orders refers here). Other files refer here and do not restate it.

- **Report, long paragraphs, addenda → Edit or Write.** Write the report section, long paragraphs and any section added to a work order
  with the Edit or Write tool, straight into the work order file. Do not append with a heredoc, `cat >>`, `echo >>` or `printf >>`.
  Another runtime (v6.5.0+) uses its own file write and exact-replace tools the same way. Antigravity CLI's write tools have not been
  checked for encoding: after writing a work order there, confirm it is still UTF-8 without a BOM and that its line endings did not change
  (for example compare the first 3 bytes and the count of `\r\n` before and after); if either changed, restore them before committing.
- **Scripts, JSON, stdin content → a file first.** Write the script, JSON or text with the Write tool to a file in the session scratchpad
  (no scratchpad: `ct-<work order id>/` under the system temp directory, deleted at closeout, as § Methodology item 5 says). Then run it
  with a short command (`python -X utf8 -I -B <script>`, `node <script>`) or send it on stdin: `< <file>` in bash,
  `Get-Content -Raw <file> | …` in pwsh 7. Do not use a heredoc or a PowerShell here-string for it.
- **When to switch.** Use a file when the command would be longer than one screen, contains a backslash, or has two or more levels of
  quoting (for example code inside `python -c "…"` inside a bash command). A short command with none of these stays inline.
- **Why.**
  - The Bash tool cuts off a command of about 7,500 characters or more after escaping (each `'` costs about four characters); bash then
    sees half a command and fails with `unexpected EOF`. Measured over a large set of local sessions, almost every Bash command above
    that length failed, and the whole content had to be produced again.
  - A heredoc can collapse two backslashes into one, so a regex or Windows path that is correct for Python is wrong by the time
    Python reads it.
  - The Write and Edit tools turn a `\uXXXX` escape into the real character. In a script or test file that needs a literal backslash,
    build it in code (`chr(92)`) and check the written file as bytes.
- **Python** runs as `python -X utf8 -I -B`: `-I` ignores `PYTHONIOENCODING`, and without `-X utf8` (which `-I` does not turn off) a
  console code page such as cp950 breaks non-ASCII output. A third-party module goes through the project's venv or
  `uv run --no-project --with <package> python -X utf8 -I -B …`; drop `-I` only for a module that exists only in the user site.
- **Paths for native programs** in Git Bash: pass them through `cygpath -m` (or write `<drive>:/…`). The Bash tool may set
  `MSYS_NO_PATHCONV=1`, so `/c/…` is not converted and a native Python reads it as `<current drive>:\c\…`.

## Error Handling

- Missing work order: list likely matches and stop.
- Work order already final: ask before reopening or changing. With `CT_RUN_MODE=print` (v6.12.0+): do not ask, reopen or edit it;
  send one `<工單 ID> 需要協助` with the reason in the last message (§ Mode And Environment › Run mode item 5; also for a missing or ambiguous work order).
- Work order has contradictory scope: stop and report the contradiction.
- Validation blocker: record as `PARTIAL` or `BLOCKED` with the exact gate.
- Repeated same failure: stop after the configured retry threshold and write a structured blocker report.

## Reference Routing

- `references/session-guardrails.md`: retries, scope guard, strikeout, timeout, onion-problem handling.
- `../control-tower/references/research-workorder.md`: research work order interaction and Renew rules.
- `../control-tower/references/work-order-system.md` § 執行中補充工單: only when § Tower Addenda Check finds a new section and its format matters (v6.0.0-beta.11+); the Worker rule itself is § Tower Addenda Check in this file.
- `../control-tower/references/work-order-template.md`: metadata/report shape.
- `../control-tower/references/merge-workorder.md`: only for a merge work order (frontmatter `kind: merge`, v5.3.0+) — Worker scope, guardrails, and report requirements per merge mode.
- `../control-tower/references/auto-session.md` and `../control-tower/references/yolo-mode.md`: BAT and YOLO dispatch contracts.
- `../control-tower/references/workflow-engine.md`: only when the work order authorizes the Workflow tool (v5.11.0+) — rules R1–R5 and the Tower-side governance; the Worker rule itself is § Workflow And Sub-Agents in this file.
- `../control-tower/references/methodology-adapters.md`: only when § Methodology applies (v6.0.0-pre.1+) — the adapter contract, report-line formats (§ 工單欄位), status table, search order, conflicts; the Worker rule itself is § Methodology in this file.
- `## Landing Zone Check` in this file is the single authoritative definition of the landing-zone rules; `ct-done` and `ct-status` reference it rather than restating it. Change it here only.
