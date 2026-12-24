# Control Tower Routing for BMad-Method v7

> For the Control Tower (CT) `bmad7` methodology adapter. Its `routing.reference` points at the section titles below; **keep these H2 titles stable** across updates (rename only together with the adapter). Upstream facts are from tag `v7.3.0`; the CT rules here follow the design research and decisions made for the `bmad7` adapter. The adapter file (`bmad7.yaml`) is authoritative for what CT actually dispatches; this file explains the routes in teaching terms.
>
> **v7.3.0 and the adapter.** The `bmad7` adapter written before v7.3.0 was tested against `v7.2.1` and routes execution to `bmad-build` / `bmad-build-auto`. In v7.3.0 those two are **deprecated but still run** when called by name, so that routing keeps working; the upstream development skill is now Amelia (`bmad-agent-dev`). Below, each layer gives the v7.3.0 skill first and marks the older routing as legacy. Amelia inside CT work orders is **not verified** yet (§ Not Verified Here).

## How CT Picks v7

- CT's default stays **v6**: `methodology: auto` resolves to the v6 `bmad` adapter (or `none`) and **never** to `bmad7`. To use v7, the project (or a single work order) sets `methodology: bmad7`.
- `bmad7` finds this guide by its skill name `bmad7-guide` and reads `current_version: v7…` from `SKILL.md`.
- v6 and v7 cannot share one adapter: many skills keep their name but change meaning (`bmad-agent-dev`, `bmad-code-review`, the deprecated `bmad-build` / `bmad-build-auto` …), and v7 has a `built` status v6 lacks (`v6-to-v7-migration.md` § 2.5).
- When `auto` meets a repo that shows v7 markers, CT warns once and runs that work order **without a methodology**. This holds both for a pure v7 repo and for a repo midway from v6 to v7 (v6 leftovers still present): once v7 is installed on top of v6, the same-name skills in the project (`bmad-agent-dev`, the deprecated `bmad-build` …) are already the v7 versions, so v6 routing would call v7 skills. Set `methodology: bmad7` to use v7.
- The v7 markers still hold in v7.3.0: `skills/method/bmod-method/bmod.toml` ships `[bmod] version = "7.3.0"`, and `bmad setup` still installs `_bmad/method/scripts/tickets.py`.

## Planning Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `feature` | Sofia `bmad-agent-po` — turns an idea, brief, PRD, transcript, or notes into a program / initiative / epic ticket and slices it into stories | `bmad-agent-pm` (PRD), `bmad-agent-analyst` (brief, research), `bmad-agent-architect`, `bmad-agent-ux-designer`, `bmad-forge-idea`, `bmad-distill` (notes from a transcript); documents run through `bmad-facilitate` |
| `research` | `bmad-deep-recon` | `bmad-project-context` (agent instructions for the repo) |

What planning produces: a ticket (`initiative-*.md` / `epic-*.md`), its `tickets/tickets.toml`, and Refined Story files; the downstream build input is a ticket reference such as `2.3`, passed as `ticket 2.3` (see Execution Layer). Planning agents are conversational and ask the user a lot; settle the questions in the Tower before dispatch, or do not run this layer unattended. Sofia can publish tickets to an external tracker — an external write that a work order must authorize explicitly.

Teaching references: `workflow-map.md` § 2, § 5; `ticket-tree.md` § 2–4; `supplementary-workflows.md` § 1–2.

## Execution Layer

| CT request type | v7 skill | Notes |
|---|---|---|
| `feature`, `bugfix`, `refactor` | Amelia `bmad-agent-dev` | Unattended: `bmad-agent-dev auto` (`workflow.interactive=false`). Legacy: `bmad-build` / `bmad-build-auto`, deprecated in v7.3.0 but still run by name; this is what the adapter tested against v7.2.1 dispatches |
| `small-change` | none | Fallback Amelia (legacy adapter: `bmad-build`); upstream says obvious low-risk edits need no BMad skill |

Execution input: a ticket reference (`2.3`, or a file under `tickets/` or `backlog/`), a `spec-*.md` or intent file, an existing result file, or one sentence. Output: code, tests, a **local commit** when `workflow.commit = "local"` (the default), and a **result file** `<type>-<slug>-result.md` (standalone `{initiative_folder}/<slug>-result.md`) at status `built`, plus in `auto` a five-key JSON summary. The legacy skills write `<type>-<slug>-plan.md` / `plan-<slug>.md` instead.

Things a CT Worker must expect:

- **Ticket reference:** Amelia recognizes a bare ref such as `2.3`; upstream's own `auto` example still writes `auto ticket 2.3`. The legacy `bmad-build-auto` treats a reference as a ticket **only** when the invocation calls it one (`ticket 2.3`); a bare `2.3` is loose intent there. `ticket <ref>` works for all three, so CT dispatch examples keep it.
- **Branch and tree:** Amelia checks the branch and the files she will touch. In `auto` she ends `blocked` before editing when the branch is `main` / `master` without the caller's explicit consent, or when unexpected uncommitted changes touch her target files; interactively she asks. Unrelated dirty files elsewhere do not stop her. The legacy `bmad-build-auto` needs a fully clean tree and a matching branch, and its `blocked` halt leaves a `blocked` plan; a later run of the same ticket stops at once with `blocked plan supplied` until the block is cleared (Status Writeback, last point).
- **Commit:** Amelia stages only task files and commits locally without pushing; `workflow.commit=none` leaves the changes uncommitted and is strict in `auto`. Either way, record the commit range (`baseline_revision..HEAD`) or the uncommitted files in the work order report, and keep changes inside the work order's `affects_files`. Whether a CT work order should pass `commit=none` and let CT commit is an adapter decision, not verified here.
- **Subagents:** a direct `BUILD` needs none. `review=medium` / `high` use fresh reviewer subagents; on a host without nested subagents pass `review=low` or `review=none`. Required review that cannot finish ends `blocked` without losing edits. The legacy `bmad-build-auto` still requires blocking (never background) subagents and ends `blocked` with `no subagents` without them.
- **Interactive gates:** interactive Amelia asks before building on `main` / `master`, before reopening a `done` ticket, when a bug does not reproduce, and when she drafts a quick spec (Keep refining / Fresh-session handoff / Build now). In a yolo Worker those questions go to the Tower, or `bmad-agent-dev auto` is dispatched instead. The legacy `bmad-build` has its own Checkpoint 1.
- **`ORCHESTRATE`** creates an integration branch and parallel worktrees with a merger subagent. That overlaps CT's own branch and isolation rules; do not use it inside a CT work order unless the work order says so.
- **No setup inside a work order:** v7 skills need `bmad setup` done beforehand (`_bmad/scripts/render_skill.py`); a Worker does not run `bmad setup`, the first-run tour, or installs (`npx skills add`, plugins).

Teaching references: `workflow-map.md` § 6; `ticket-tree.md` § 5, § 7.

## Review Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `feature`, `bugfix`, `refactor`, `review` | `bmad-code-review` | `bmad-review` (documents, or lenses only, report without fixing) |

`bmad-code-review` was rewritten in v7.3.0 and now defaults to **`medium`** (v7.2.1: `thorough`); `low` and `high` are the other levels, and `quick` / `thorough` still select `medium` / `high`. Given a ticket, result file, or plan, it appends a dated `### <date>` block under `## Code Review` in that file, sends `defer` findings to `deferred-work.md`, and **never changes ticket status**. For a read-only review, invoke it with `no-code` (`workflow.fixes=handoff`); for no questions, `workflow.interactive=false` — and when running unattended without an explicit fix request, also pass `workflow.fixes=handoff` so it does not edit code. It can review a PR in a temporary worktree, staged changes alone, or a whole repository in resumable batches. Amelia's built-in review belongs to the Execution Layer and is chosen separately (`workflow-map.md` § 7).

Teaching references: `workflow-map.md` § 7; `supplementary-workflows.md` § 4–5.

## Verification Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `test` | TEA (`requires_module: tea`; for example `bmad-tea-automate`) | Amelia's `TEST` (`bmad-agent-dev`, Method module) |

TEA is external and its own skills are not verified by this guide (`tea-module.md` § 4). `bmad-qa-generate-e2e-tests` was **retired in v7.3.0** (replacement: Amelia's `TEST`); an adapter that still names it as the alternative no longer finds that skill. Amelia's `TEST` writes and commits test files per `workflow.commit`, keeps ticket status read-only (never `pull` or `mark`), and in `auto` reports `"result": null`.

Teaching references: `tea-module.md`.

## Status Mapping

Ticket `status` values (unchanged in v7.3.0): `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`, `blocked`, `dropped`. Draft mapping from the adapter design (the adapter's `status_mapping` is authoritative):

| Upstream result | CT work order status |
|---|---|
| `built`, and the work order's validation gates pass | `DONE` (ticket `done` is written back separately, below) |
| `ready-for-dev`, and the work order asked to stop after planning (`Halt after planning.`) | `DONE`; otherwise `PARTIAL` |
| Still `in-progress` at session end (legacy: also `draft` / `in-review`) | `PARTIAL` |
| Amelia `blocked`: `blocked_reason` is **free text** in v7.3.0. Her halts include `main` / `master` without consent, dirty target files, a missing or unreproduced bug repro, a spec contradiction, an ambiguous unticketed prompt, a ticket already `done`, required review left incomplete | `BLOCKED`; a reason CT cannot classify also maps to `BLOCKED` |
| Amelia `blocked` because checks stay red after the fix pass (unresolved root cause) | `FAILED` |
| Legacy `bmad-build-auto` `blocked`: `unclear intent`, `intent gap`, `ticket not resolved`, `handoff conflicts with plan`, `matrix ambiguity`, `plan failed ready-for-development standard` | `BLOCKED` (needs a human decision) |
| Legacy `blocked`: `implementation verification failed`, `patch verification failed`, `matrix test audit failed`, `review repair loop exceeded 5 iterations (non-convergence)` | `FAILED` |
| Legacy `blocked`: `no subagents`, `version-control metadata not writable`, `finalization left repository dirty`, `missing plan_file before implementation`, `plan file disappeared before implementation`; any run: `uv` missing, no `bmad setup` | `BLOCKED` (environment) |
| Legacy `blocked plan supplied`, `dropped plan supplied` | `BLOCKED` (wrong dispatch) |

A methodology "done" never overrides a failing work order gate. A result file whose `## Verification & AC Proof` marks a required check `NOT VERIFIED` is not evidence that the gate passed.

Items to report from a v7 run: result file path, `status`, `review` (executed level) and `review_model`, `blocked_reason`, `baseline_revision`, commit range (or uncommitted files under `commit=none`), the JSON summary's `unverified_risks`, `NOT VERIFIED` rows, changed files and verification evidence, ticket reference. Legacy plans also carry `route`, `risk`, `deferred`, `followup_review_recommended`.

## Status Writeback

- Upstream rule: **no skill moves a ticket past `built`**; `done` is written by the user (through Sofia) or by an orchestrator through `tickets.py mark` (`ticket-tree.md` § 5).
- CT rule: **the Worker never writes `done`.** After the Tower accepts the work order as `DONE`, the Tower writes the ticket back from the repo root, passing `--project-root` the way the upstream skills do:

```bash
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" find <ref>
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" mark <ref> done
```

- **Check before writing back:** `mark` does not look at the previous status (an `in-progress` ticket becomes `done` just the same), so the Tower first runs the read-only `find` and writes back only when its JSON says `"status": "built"`. Any other status, or a failing check, means no writeback; the work order's status is not affected.
- **Commit after writing back:** `mark` leaves the result file (or legacy plan) modified but uncommitted. The Tower commits **only that file** (the `plan` path in the JSON that `mark` prints; in v7.3.0 it is the `*-result.md`, or a legacy `*-plan.md` when one already exists) with `git commit --only`, never pushes, and reports "written back, not committed" if the commit fails. An uncommitted result file would stop a later legacy build on the dirty tree, and Amelia stops when such changes touch her target files.
- **Locking (v7.3.0):** `tickets.py` commands now run in turn against one store on one machine under one OS account (POSIX `flock`, Windows named mutex, 30 s wait). Direct editor writes do not take the lock, and `next` followed by `mark` is not an atomic assignment: one dispatcher (the Tower) must own ticket assignment within a shared store.
- On an external tracker store `tickets.py mark` exits `2` without touching any file; the status change then goes through Sofia on the tracker.
- To retry a `blocked` ticket after fixing its cause: `tickets.py mark <ref> <resume-status>` (`ticket-tree.md` § 7). `mark` without `--blocked` also clears `blocked_at` and `blocked_reason`. For the legacy Build skills `draft` plans again, `ready-for-dev` or `in-progress` implements, `in-review` reviews (`docs/reference/autonomous-loop-contract.md` § Legacy `bmad-build-auto` Contract). Amelia resumes a run that was blocked only on review from its result file and `baseline_revision`. CT's `bmad7` adapter declares this as the step before a redispatch: before sending the same ticket to a Worker again, the Tower runs `find`; when it says `"status": "blocked"`, the Tower runs the command below and commits **only that file**, the same way as a writeback. If any of it fails (for example exit `2` on an external tracker), the Tower does not redispatch and tells the user. The cause itself (for example an unrelated file in the tree) is cleared first, by the user or another work order. Whether Amelia needs this step is not verified.
  ```bash
  uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" mark <ref> draft
  ```

## CT Cautions

| # | Caution |
|---|---|
| 1 | Words collide: BMAD **ticket** ≠ CT work order; BMAD **plan** / **result file** ≠ CT PLAN; prefix BMAD IDs in reports (for example "BMAD story 2.3") |
| 2 | v7 has no single tracker file (no `sprint-status.yaml`); state lives in each result file (or legacy plan), summarized by `tickets.py status` / `next` |
| 3 | `bmad` (the BMad Agent) asks to load first whenever the user addresses BMad directly, and runs network update checks at startup; a Worker should not drive it for setup or tours |
| 4 | Skills may offer `npx skills add` or plugin installs for missing skills; a Worker installs nothing and lists it as a follow-up |
| 5 | Amelia's `ORCHESTRATE` makes its own integration branch and worktrees; keep it out of CT work orders unless the work order asks for it |
| 6 | Amelia writes `deferred-work.md` only when asked to defer; separate problems she finds appear in her reply and result file instead. `bmad-code-review` still writes every `defer` finding there |

## Not Verified Here

Recorded against tag `v7.2.1`, before v7.3.0; not re-run against v7.3.0.

Observed in CT's isolated acceptance run at tag `v7.2.1` (scripts only, no coding tool session): `bmad setup` runs as plain scripts (`setup.py`, then `migrate_v6.py` for v6 leftovers) and writes `_bmad/`, including `_bmad/method/scripts/tickets.py`; the Skills CLI puts Codex and Antigravity skills in `.agents/skills/`; `-g` and plugin installs write nothing into the project; on an external tracker store `tickets.py mark` exits `2` and changes no file.

Observed in CT's acceptance run with real Workers at tag `v7.2.1`:

- Claude Code Workers ran `bmad-build-auto` (oneshot), `bmad-build` (oneshot and full), and `bmad-deep-recon` inside CT work orders and reached `built` (or a finished research document).
- `bmad-build`'s Checkpoint 1 in a yolo Worker went to the Tower as a question and the run went on after the answer.
- With an unrelated untracked file in the tree, `bmad-build-auto` ended `blocked` (`dirty working tree`) at step 1, before any code change, and left a `blocked` plan.
- The Tower's closeout ran the check (`find` = `built`), the writeback, and a commit of only that plan.
- Antigravity CLI loaded the skills from the workspace `.agents/skills/` on its own and ran `bmad-deep-recon` (planning) to the end by reading `SKILL.md` and following it, with no fallback.

Still not verified:

- **Amelia (`bmad-agent-dev`) inside CT work orders:** interactive and `auto` runs, `workflow.commit=none`, review levels `low` (no nested subagents) and `medium`, the five-key JSON summary, monitoring `*-result.md`, the writeback on a result file, and whether a blocked Amelia ticket needs the `mark <ref> draft` step.
- The legacy `bmad-build` / `bmad-build-auto` at tag `v7.3.0` (upstream says their behavior is unchanged).
- Codex Workers running v7 skills.
- Antigravity CLI running the execution and review layers (`bmad-agent-dev`, the deprecated `bmad-build` / `bmad-build-auto`, `bmad-code-review`). The upstream docs say `.agent/skills/`; the Skills CLI 1.9.1 / 1.10.1 actually installs to `.agents/skills/`, which is where the planning run loaded them from.
- Project markers: a repo where v7 was installed with `-g` or as plugins has no `bmod-*` folder in the project, so CT cannot tell it is v7 before `bmad setup`. Setup writes `_bmad/` (which v6.12 also has) and, with the Method module, `_bmad/method/scripts/tickets.py`, which CT uses as a v7 marker; the absence of that file in v6 was checked against v6.12.4 only.
