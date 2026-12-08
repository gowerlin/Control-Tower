# Control Tower Routing for BMad-Method v7

> For the Control Tower (CT) `bmad7` methodology adapter. Its `routing.reference` points at the section titles below; **keep these H2 titles stable** across updates (rename only together with the adapter). Upstream facts are from tag `v7.2.1`; the CT rules here follow the design research and decisions made for the `bmad7` adapter. The adapter file (`bmad7.yaml`) is authoritative for what CT actually dispatches; this file explains the routes in teaching terms.

## How CT Picks v7

- CT's default stays **v6**: `methodology: auto` resolves to the v6 `bmad` adapter (or `none`) and **never** to `bmad7`. To use v7, the project (or a single work order) sets `methodology: bmad7`.
- `bmad7` finds this guide by its skill name `bmad7-guide` and reads `current_version: v7…` from `SKILL.md`.
- v6 and v7 cannot share one adapter: many skills keep their name but change meaning (`bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-agent-dev` …), and v7 has a `built` status v6 lacks (`v6-to-v7-migration.md` § 2.5).
- When `auto` meets a repo that shows v7 markers, CT warns once and runs that work order **without a methodology**. This holds both for a pure v7 repo and for a repo midway from v6 to v7 (v6 leftovers still present): once v7 is installed on top of v6, the same-name skills in the project (`bmad-build` …) are already the v7 versions, so v6 routing would call v7 skills. Set `methodology: bmad7` to use v7.

## Planning Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `feature` | Sofia `bmad-agent-po` — turns an idea, brief, PRD, transcript, or notes into a program / initiative / epic ticket and slices it into stories | `bmad-agent-pm` (PRD), `bmad-agent-analyst` (brief, research), `bmad-agent-architect`, `bmad-agent-ux-designer`, `bmad-forge-idea`; documents run through `bmad-facilitate` |
| `research` | `bmad-deep-recon` | `bmad-project-context` (agent instructions for the repo) |

What planning produces: a ticket (`initiative-*.md` / `epic-*.md`), its `tickets/tickets.toml`, and Refined Story files; the downstream build input is a ticket reference such as `2.3`, passed as `ticket 2.3` (see Execution Layer). Planning agents are conversational and ask the user a lot; settle the questions in the Tower before dispatch, or do not run this layer unattended. Sofia can publish tickets to an external tracker — an external write that a work order must authorize explicitly.

Teaching references: `workflow-map.md` § 2, § 5; `ticket-tree.md` § 2–4; `supplementary-workflows.md` § 1–2.

## Execution Layer

| CT request type | v7 skill | Notes |
|---|---|---|
| `feature`, `bugfix`, `refactor` | `bmad-build` | Unattended: `bmad-build-auto`. Persona: Amelia `bmad-agent-dev` |
| `small-change` | none | Fallback `bmad-build`; the skill itself says obvious low-risk mechanical edits do not need it |

Execution input: a ticket reference written as a ticket (`bmad-build ticket 2.3`), a plan file, an intent file, or one sentence. Output: code, tests, a **local commit** made by the skill, and a plan `<type>-<slug>-plan.md` (standalone `plan-<slug>.md`) at status `built`.

Things a CT Worker must expect:

- **Say "ticket" in the argument:** `bmad-build-auto` treats a reference as a ticket only when the invocation calls it one (`ticket 2.3`, a ticket file name, or a title called a ticket); a bare `2.3` is read as loose intent, and its plan and status never reach the ticket tree. `bmad-build` also accepts a bare reference, so `ticket <ref>` works for both. CT dispatch examples use `ticket <ref>`.
- **Clean tree and matching branch** before code changes; otherwise `bmad-build` halts and asks, and `bmad-build-auto` ends `blocked`. Unrelated dirty files in the repo collide with this. The `blocked` halt runs `tickets.py mark <ref> blocked`, which creates or updates the plan at `status: blocked`; a later run of the same ticket stops at once with `blocked plan supplied` until the block is cleared (Status Writeback, last point).
- **The skill commits by itself** and never pushes. Record its commit range (`baseline_revision..HEAD`) in the work order report; keep commits inside the work order's `affects_files`.
- **Subagents:** the `full` route implements in a subagent; `bmad-build-auto` requires blocking (never background) subagents and ends `blocked` with `no subagents` without them.
- **Interactive gates:** `bmad-build`'s Checkpoint 1 ("Approve and continue / Approve and stop / Review plan") waits for a human; in a yolo Worker that question goes to the Tower, or `bmad-build-auto` is dispatched instead.
- **No setup inside a work order:** v7 skills need `bmad setup` done beforehand (`_bmad/scripts/render_skill.py`); a Worker does not run `bmad setup`, the first-run tour, or installs (`npx skills add`, plugins).

Teaching references: `workflow-map.md` § 6; `ticket-tree.md` § 5, § 7.

## Review Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `feature`, `bugfix`, `refactor`, `review` | `bmad-code-review` | `bmad-review` (documents, or lenses only, report without fixing) |

`bmad-code-review` defaults to `thorough` (four parallel lenses), appends a dated `## Code Review` block to the plan, sends `defer` findings to `deferred-work.md`, and **never changes ticket status**. For a read-only review, invoke it with `no-code`; for no questions, `workflow.interactive = false`.

Teaching references: `workflow-map.md` § 7; `supplementary-workflows.md` § 4–5.

## Verification Layer

| CT request type | v7 skill | Alternatives |
|---|---|---|
| `test` | TEA (`requires_module: tea`; for example `bmad-tea-automate`) | `bmad-qa-generate-e2e-tests` (Method module) |

TEA is external and its own skills are not verified by this guide (`tea-module.md` § 4). `bmad-qa-generate-e2e-tests` reports in chat only.

Teaching references: `tea-module.md`.

## Status Mapping

Plan `status` values: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`, `blocked`, `dropped`. Draft mapping from the adapter design (the adapter's `status_mapping` is authoritative):

| Upstream result | CT work order status |
|---|---|
| `built`, and the work order's validation gates pass | `DONE` (ticket `done` is written back separately, below) |
| `ready-for-dev`, and the work order asked to stop after planning (`Halt after planning.`) | `DONE`; otherwise `PARTIAL` |
| Still `draft` / `in-progress` / `in-review` at session end | `PARTIAL` |
| `blocked`: `unclear intent`, `intent gap`, `ticket not resolved`, `handoff conflicts with plan`, `matrix ambiguity`, `plan failed ready-for-development standard` | `BLOCKED` (needs a human decision) |
| `blocked`: `implementation verification failed`, `patch verification failed`, `matrix test audit failed`, `review repair loop exceeded 5 iterations (non-convergence)` | `FAILED` |
| `blocked`: `no subagents`, `version-control metadata not writable`, `finalization left repository dirty`, `missing plan_file before implementation`, `plan file disappeared before implementation`; `uv` missing; no `bmad setup` | `BLOCKED` (environment) |
| `blocked plan supplied`, `dropped plan supplied` | `BLOCKED` (wrong dispatch) |

A methodology "done" never overrides a failing work order gate.

Items to report from a v7 run: plan path, `status` and `route`, `blocked_reason`, `baseline_revision`, commit range, `deferred`, `followup_review_recommended`, `risk`, changed files and verification evidence, ticket reference.

## Status Writeback

- Upstream rule: **no skill moves a ticket past `built`**; `done` is written by the user (through Sofia) or by an orchestrator through `tickets.py mark` (`ticket-tree.md` § 5).
- CT rule: **the Worker never writes `done`.** After the Tower accepts the work order as `DONE`, the Tower writes the ticket back from the repo root, passing `--project-root` the way the upstream skills do:

```bash
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" find <ref>
uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" mark <ref> done
```

- **Check before writing back:** `mark` does not look at the previous status (an `in-progress` plan becomes `done` just the same), so the Tower first runs the read-only `find` and writes back only when its JSON says `"status": "built"`. Any other status, or a failing check, means no writeback; the work order's status is not affected.
- **Commit after writing back:** `mark` leaves the plan modified but uncommitted, and the next v7 build would stop on the dirty tree. The Tower commits **only that plan** (the `plan` path in the JSON that `mark` prints) with `git commit --only`, never pushes, and reports "written back, not committed" if the commit fails.
- On an external tracker store `tickets.py mark` exits `2` without touching any file; the status change then goes through Sofia on the tracker.
- To retry a `blocked` ticket after fixing its cause: `tickets.py mark <ref> <resume-status>` (`ticket-tree.md` § 7). `mark` without `--blocked` also clears `blocked_at` and `blocked_reason`; `draft` plans again, `ready-for-dev` or `in-progress` implements, `in-review` reviews (upstream `bmad-agent-dev` `references/unattended.md`, `docs/reference/autonomous-loop-contract.md`). CT's `bmad7` adapter declares this as the step before a redispatch: before sending the same ticket to a Worker again, the Tower runs `find`; when it says `"status": "blocked"`, the Tower runs the command below and commits **only that plan**, the same way as a writeback. If any of it fails (for example exit `2` on an external tracker), the Tower does not redispatch and tells the user. The cause itself (for example an unrelated file in the tree) is cleared first, by the user or another work order.
  ```bash
  uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" mark <ref> draft
  ```

## CT Cautions

| # | Caution |
|---|---|
| 1 | Words collide: BMAD **ticket** ≠ CT work order; BMAD **plan** ≠ CT PLAN; prefix BMAD IDs in reports (for example "BMAD story 2.3") |
| 2 | v7 has no single tracker file (no `sprint-status.yaml`); state lives in each plan, summarized by `tickets.py status` / `next` |
| 3 | `bmad` (the BMad Agent) asks to load first whenever the user addresses BMad directly, and runs network update checks at startup; a Worker should not drive it for setup or tours |
| 4 | Skills may offer `npx skills add` or plugin installs for missing skills; a Worker installs nothing and lists it as a follow-up |

## Not Verified Here

Observed in CT's isolated acceptance run at tag `v7.2.1` (scripts only, no coding tool session): `bmad setup` runs as plain scripts (`setup.py`, then `migrate_v6.py` for v6 leftovers) and writes `_bmad/`, including `_bmad/method/scripts/tickets.py`; the Skills CLI puts Codex and Antigravity skills in `.agents/skills/`; `-g` and plugin installs write nothing into the project; on an external tracker store `tickets.py mark` exits `2` and changes no file.

Observed in CT's acceptance run with real Workers at tag `v7.2.1`:

- Claude Code Workers ran `bmad-build-auto` (oneshot), `bmad-build` (oneshot and full), and `bmad-deep-recon` inside CT work orders and reached `built` (or a finished research document).
- `bmad-build`'s Checkpoint 1 in a yolo Worker went to the Tower as a question and the run went on after the answer.
- With an unrelated untracked file in the tree, `bmad-build-auto` ended `blocked` (`dirty working tree`) at step 1, before any code change, and left a `blocked` plan.
- The Tower's closeout ran the check (`find` = `built`), the writeback, and a commit of only that plan.
- Antigravity CLI loaded the skills from the workspace `.agents/skills/` on its own and ran `bmad-deep-recon` (planning) to the end by reading `SKILL.md` and following it, with no fallback.

Still not verified:

- Codex Workers running v7 skills.
- Antigravity CLI running the execution and review layers (`bmad-build`, `bmad-build-auto`, `bmad-code-review`). The upstream docs say `.agent/skills/`; the Skills CLI 1.9.1 / 1.10.1 actually installs to `.agents/skills/`, which is where the planning run loaded them from.
- Project markers: a repo where v7 was installed with `-g` or as plugins has no `bmod-*` folder in the project, so CT cannot tell it is v7 before `bmad setup`. Setup writes `_bmad/` (which v6.12 also has) and, with the Method module, `_bmad/method/scripts/tickets.py`, which CT uses as a v7 marker; the absence of that file in v6 was checked against v6.12.4 only.
