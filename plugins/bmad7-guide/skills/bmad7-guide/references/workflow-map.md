# BMad-Method v7 Workflow Map

> Written against upstream tag `v7.3.0` (commit `8ab4695d`). Sources: `docs/start/how-bmad-works.md`, `docs/reference/skills-and-agents.md`, `docs/build/build-a-change.md`, `docs/build/review-a-change.md`, `docs/reference/autonomous-loop-contract.md`, `docs/reference/ticket-tree.md`, `tools/ticket-tree-rules.md`, `skills/method/bmad-agent-dev/` (`SKILL.md`, `workflow.md`, `customize.toml`, `references/`), `skills/method/bmad-code-review/customize.toml`, `skills/method/bmod-method/bmod.toml`, `skills/core-tools/bmod-core-tools/bmod.toml`, each agent's `customize.toml`, and `CHANGELOG.md` (v7.0.0–v7.3.0).

## 1. The Big Picture

v7 is a ground-up rebuild on the open Agent Skills format. Three ideas replace the v6 phase model:

1. **Four activities, not four phases.** Work enters wherever its inputs are and skips what does not apply. The activities are not a sequence.
2. **The ticket is the spec.** Each program, initiative, and epic file is the single source of truth at its level; every skill working on a ticket reads it first. There is no `sprint-status.yaml`, `epics.md`, or `stories.yaml`.
3. **One front door.** The BMad Agent (`bmad`) replaces `bmad-help` and also runs setup, status, updates, migrations, module add/remove, and the active initiative.

Since v7.3.0, **development has one owner**: Amelia (`bmad-agent-dev`) builds, orchestrates, debugs, refactors, simplifies, and tests, interactively or unattended. Mary analyzes, John writes PRDs, Sally designs UX and UI, Winston works out architecture, Sofia organizes epics and stories; any agent can be called directly (`CHANGELOG.md` § v7.3.0).

## 2. The Four Activities

| Activity | Question it answers | Ends with | Main skills and agents |
|---|---|---|---|
| **Clarify** | Why build it, and is it worth it? | A clear intent: what should be true, what must not change, what is out of scope | Mary (`bmad-agent-analyst`) for briefs, business cases, PRFAQs; `bmad-brainstorming`, `bmad-deep-recon`, `bmad-distill`, `bmad-forge-idea` |
| **Plan** | What exactly, how, in what order? | Requirements in the ticket, shared UX or technical decisions, stories ready to build | John (`bmad-agent-pm`), Sofia (`bmad-agent-po`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`) |
| **Build and verify** | Does it work as intended? | Reviewed, tested, committed code that a person has marked done | Amelia (`bmad-agent-dev`), `bmad-code-review`, `bmad-walkthrough` |
| **Learn and adjust** | What should we change? | Each finished epic reviewed with a verdict and closed; mid-flight changes routed back into the plan | `bmad-retrospective` (Amelia's `RETRO`), then Sofia (`bmad-agent-po`) to validate and close, or replan |

A small fix starts at Build and verify, a rough idea at Clarify, a change mid-flight at Learn and adjust. Any activity can repeat at each altitude. `bmad-build` and `bmad-build-auto` no longer appear in the activity map: they are deprecated (§ 6.6).

**Anytime helpers** (any activity; `AE` and Party Mode also work in the middle of another skill):

| Want | Use |
|---|---|
| What to run next, from the real project state | `bmad` ("bmad, what's next?") |
| A second look at the last answer | Say `AE` (Advanced Elicitation); `AE direct` for the revision only, `AE 3` for three approaches |
| Several viewpoints on one decision | `bmad-party-mode` ("Party Mode, …") |
| Agents that follow the repo's conventions | `bmad-project-context` |
| A skill that behaves differently for the team | `bmad-customize` |
| A workflow BMad does not cover | Smithy (`bmad-toolsmith`, Toolsmith module) |

## 3. Altitudes in One Table

The level comes from the work itself, never from team size or time (`tools/ticket-tree-rules.md` § Which level). Work starts at the lowest level that holds it and moves up when it proves bigger.

| Altitude | Holds | When |
|---|---|---|
| **story** (also spike, bug) | Nothing; a local **result file** records its status and verification proof | One complete end-to-end behavior a person can verify |
| **epic** | Its stories in build order | More than one story of one capability; can stand alone at the top level |
| **initiative** | Its epics (or stories directly) in build order | Several capabilities sharing outcomes, invariants, or nouns |
| **program** (optional) | Child initiatives in build order | Several initiatives sharing portfolio outcomes |

Sizes: a build session is one focused goal, roughly 500 changed lines (excluding tests) in a handful of files; split independent goals into separate tickets or sessions. Every size builds the same way: one build per story, or Amelia's `ORCHESTRATE` coordinating workers across an epic's stories. Full folder layout, `tickets.toml`, and statuses: `ticket-tree.md`.

## 4. Pick a Route (by what you have)

From `docs/start/how-bmad-works.md` § Pick a Route. `bmad` follows the same routes and recommends the smallest that fits.

| You have | Route |
|---|---|
| An obvious, low-risk edit (typo, label rename, formatting) | No BMad skill — ask the coding tool directly |
| One clear, self-contained change or a small new app | Amelia (`bmad-agent-dev`); scenario "Make a Small Change" |
| A clear idea with several connected parts, no plan yet | Sofia sizes it and writes the initiative or epic |
| A decision made in a conversation, one decision-maker | Scenario "Build from a Conversation": a cited note or summary → an initiative written by Sofia → stories built one by one, no PRD |
| A quick prototype that proved an idea | Scenario "Turn a Prototype into a Product": the prototype's lessons become the spec; build properly with UX and shared architecture where needed |
| A feature several people must agree on first | Scenario "Plan a Feature as a Team": John writes the PRD, Sofia slices it into epics, Sally and Winston settle what the epics share, each epic owner plans, builds, reviews, closes |
| Several related initiatives | "Plan Inside an Organization": a program container above the initiatives |
| Code that works but has no written decisions | Scenario "Change an Existing Codebase": project context first, learn the code, one small change first, then the route the larger work needs (see `brownfield.md`) |
| Raw notes, a vague idea, doubts it is worth building | Clarify (Mary, `bmad-forge-idea`, `bmad-brainstorming`, `bmad-deep-recon`, `bmad-distill`) |
| An initiative already written | Ask Sofia "what's next?" |
| An epic whose stories are all built, or a mid-flight change | Learn and adjust (`bmad-retrospective`, Sofia `REPLAN`) |

## 5. Persona Roster and Menu Codes

Agents open into conversation and show their capability list only when asked; old v6 two-letter menu codes are gone. Optional menu codes (from each agent's `customize.toml`):

| Agent | Skill ID | Role | Menu codes (optional) |
|---|---|---|---|
| The BMad Agent | `bmad` | Chief of Staff: help, setup, status, update, migrate, modules, active initiative | — |
| Mary | `bmad-agent-analyst` | Business Analyst: briefs, PRFAQs, business cases, research | `BRAINSTORM`, `RESEARCH`, `CONTEXT` |
| John | `bmad-agent-pm` | Product Manager: PRDs at any altitude, pitches, SRS, launch | — (coaches `bmad-facilitate` templates) |
| Sofia | `bmad-agent-po` | Product Owner: ticket tree, slicing, board, replan, tracker sync | `SPEC`, `TICKETS`, `REFINE`, `BOARD`, `VALIDATE`, `REPLAN`, `STORE` |
| Sally | `bmad-agent-ux-designer` | UX Designer: UX systems, brand kits, design direction, audits | — (coaches templates) |
| Winston | `bmad-agent-architect` | System Architect: architecture at every altitude, ADRs, security reviews | — (coaches templates) |
| Amelia | `bmad-agent-dev` | Developer: builds, orchestrates, refactors, simplifies, debugs, tests; reviews, walkthroughs, retros through the matching skills | `BUILD`, `ORCHESTRATE`, `REFACTOR`, `SIMPLIFY`, `DEBUG`, `TEST`, `REVIEW`, `WALKTHROUGH`, `RETRO`, `CUSTOMIZE` |

Amelia's codes changed in v7.3.0: v7.2.1 had `BUILD`, `UNATTENDED`, `REVIEW`, `WALKTHROUGH`, `TESTS`, `RETRO`. `UNATTENDED` became the `auto` mode (§ 6.3) and `TESTS` became `TEST`.

Optional modules add Smithy (`bmad-toolsmith`), Nadia (`bmad-founder-agent-advisor`), and Clio (`bmad-creative-agent-director`); see `ecosystem-modules.md`. Mary, John, Sally, and Winston write every document through `bmad-facilitate` (`supplementary-workflows.md` § 1).

**Sofia or straight to Amelia?** Go straight to Amelia for one clear fix, a refined story, or a single bounded feature. Start with Sofia when the work has interdependent parts, needs designs or technical decisions attached, or a team tracks it on a board. If Amelia's recon finds the work needs slicing, UX, or architecture first, she says so and offers the specialist in a fresh chat, or one bounded slice with her (`docs/build/build-a-change.md` § Size the Work).

## 6. Build: Amelia (`bmad-agent-dev`)

### 6.1 What Amelia takes

A sentence, an issue or PR link, a `spec-*.md` or intent file, a ticket reference (`2.3` = story 3 of epic 2, or a file under `tickets/` or `backlog/`), or an existing `*-result.md` / legacy `*-plan.md` to resume. She treats input as a BMad ticket only when a ticket ref or a file under `tickets/` / `backlog/` is named (`references/build.md` § Ticket CLI). Examples from upstream:

```text
/bmad-agent-dev Fix the login validation bug that allows empty passwords.
/bmad-agent-dev build 2.3
/bmad-agent-dev auto ticket 2.3 review=high
```

One run can be steered in plain words or options: `auto` / `unattended`, `orchestrate` (or `orchestrator=true|false`), `review=none|low|medium|high`, `review_model=<target>`, `commit=local|none`. These map to `--set workflow.interactive`, `workflow.orchestrator`, `workflow.review`, `workflow.review_model`, `workflow.commit` on `render_skill.py` (`SKILL.md:14`). Invoked with no request, Amelia states in two sentences what she can do and asks.

### 6.2 `BUILD` (interactive, the default)

There is **no upfront code plan and no route choice** (v7.2.1's `oneshot` / `full` and Checkpoint 1 belong to the deprecated `bmad-build`).

1. **Recon and readiness** — reads the input and its linked `context:`, `references:`, `companions:`, `sources:` docs, plus `TESTING.md`, `ARCHITECTURE.md`, `DESIGN.md`, `GLOSSARY.md`, `docs/adr/` when present; with no links, checks the initiative folder for matching research docs. Traces callers and sibling implementations. A ticket or result already `done` → asks before reopening.
2. **Spec readiness** — a ticket, story, `spec-*.md`, intent file, or approved review patch → builds directly (pauses only when the code contradicts it). **New work with none of these** → drafts a concise `spec-<slug>.md` in the initiative folder first (`## Intent & Invariants`, `## Requirements` as EARS `REQ-NN`, `## Verification`), never touching code, then offers **Keep refining**, **Fresh-session handoff** (prints `/bmad-agent-dev <spec-path>`), or **Build now** (`references/spec.md`).
3. **Implement and test** — records full `HEAD` as `baseline_revision` (`NO_VCS` without git) and runs `tickets.py mark <ref> in-progress --baseline <sha>` for a ticket; on `main` / `master` or unexpected changes in target files, asks first. A bug is reproduced at the real symptom seam before production code changes. Ticket files, specs, and intent files stay immutable; small judgment calls are recorded as `Ruling: <decision> - <why> - <cost if wrong>`. Vertical slices, behavior tests with independent expected values.
4. **Verify and review** — runs `verify_commands` or the relevant repository suite fresh, plus a live app / API / CLI check when user-visible behavior changed (unrun checks are written `NOT VERIFIED`); then the review level (§ 7) and one verified fix pass.
5. **Finalize** — writes the **result file** (§ 6.7), runs `tickets.py mark <ref> built`, commits task files locally when `workflow.commit = "local"` (the default; never pushes), and reports. Separate problems found on the way are reported and offered (include / defer / leave); `deferred-work.md` is written only when the user asks to defer (`references/follow-ups.md`).

### 6.3 `auto` mode (unattended)

`bmad-agent-dev auto`, or `workflow.interactive=false`, replaces the deprecated `bmad-build-auto` and v7.2.1's `UNATTENDED`. Contract: `docs/reference/autonomous-loop-contract.md` § `bmad-agent-dev` (`auto` Mode) Factory Contract.

- **One bounded story or request per direct `BUILD` invocation**; it never picks the next ticket. Looping over a backlog is the orchestrator's job (a script, CI, BMad Loop, Control Tower) or Amelia's own `ORCHESTRATE` (§ 6.4).
- **Safety halts** (`status: blocked`, before touching code): the branch is `main` / `master` without the caller's consent, or unexpected changes touch target files; a bug report lacks repro details or does not reproduce on `HEAD`; the spec or ticket contradicts the code; an unticketed prompt is ambiguous; no target is named; the ticket is already `done`. After edits started, a spec contradiction or a check that stays red also ends `blocked`, leaving the edits on disk. Minor reversible ambiguities become `Ruling:` lines instead.
- **Terminal statuses:** `ready-for-dev` (a spec checkpoint: `'Halt after planning.'`, or `plan_checkpoint = true` on an unrefined ticket), `built`, `blocked` with a **free-text** `blocked_reason`. `done_checkpoint = true` stops at `built` and flags human sign-off.
- **Machine summary:** every halt, checkpoint, and completion ends with one fenced `json` block of five keys: `result`, `status`, `changed_files`, `blocked_reason`, `unverified_risks` (`references/machine-summary.md`).
- **Subagents are optional.** Without nested subagents Amelia still builds; such hosts should pass `review=low` (inline) or `review=none`. Required review that cannot finish blocks completion without losing edits.
- **Commit:** `workflow.commit` is strict in `auto`: `local` commits task files, `none` leaves them uncommitted.

### 6.4 `ORCHESTRATE`

For a large story, a multi-story sequence, or an epic (`orchestrate`, or `workflow.orchestrator=true`; interactive or `auto`). The parent never edits product files itself (`references/build-orchestrated.md`):

- **Depth 1:** each item goes to a fresh `bmad-agent-dev` worker with `workflow.interactive=false`, `workflow.orchestrator=false`, `workflow.on_complete=""`, and `workflow.review=none`; workers never start nested orchestrators or reviewers. Without write-capable subagents the parent says so and falls back to `BUILD`.
- **Order:** items form a dependency graph; on a ticket tree it reads `tickets.py status` and `next`. Overlapping items run in sequence; independent ones run in parallel in isolated git worktrees merged by a merger subagent (with `commit=local`), on one integration branch, never straight on `main` / `master` without consent.
- **Live result file:** `epic-<slug>-result.md` beside `epic-<slug>.md` (outside `tickets/`), or `<stem>-result.md` beside the input, kept at `status: in-progress` with item status and commit SHAs so the run survives compaction and resumes at the first unfinished item.
- `hitl` tickets are never given to a worker (`auto` marks them `blocked`). Fix retries are capped at 2 per root cause. Review runs once on the integration branch (`low`, `medium`) or per item plus integration (`high`).

### 6.5 Amelia's other actions

| Code | Does | Writes |
|---|---|---|
| `DEBUG` | Reproduce an unexplained bug, isolate the root cause, ship the smallest verified fix | Fix and a failing-first regression test; then the same verify, review, and finalize as `BUILD` |
| `REFACTOR` | Restructure against a green test baseline without changing external behavior | Code; then the same verify, review, and finalize as `BUILD` |
| `SIMPLIFY` | Clean dead code, leftovers, needless guards in a recent diff; no clean tree or ticket needed | Code, left uncommitted for review unless the user asks |
| `TEST` | Black-box E2E, API, or browser regression tests; product code untouched except minimal hooks such as `data-testid`; ticket status read-only (never `pull` or `mark`) | Tests; `auto` JSON always has `"result": null` (`tea-module.md` § 3) |
| `REVIEW` | Hands off to `bmad-code-review` | See `supplementary-workflows.md` § 5 |
| `WALKTHROUGH` | Hands off to `bmad-walkthrough` | — |
| `RETRO` | Hands off to `bmad-retrospective` | — |
| `CUSTOMIZE` | Hands off to `bmad-customize` | `_bmad/custom/` |

### 6.6 Deprecated: `bmad-build` and `bmad-build-auto`

- **Deprecated in v7.3.0, not retired.** Both still run their v7.2 workflows when called **by name**; their descriptions say "Do not auto-select or trigger". `bmad-build` opens with a one-line deprecation notice; `bmad-build-auto` adds one to its closing summary. Upstream plans to turn them into compatibility shims that forward to Amelia, then remove them. They are not in any `retired.toml`.
- Their behavior is unchanged from v7.2.1: `bmad-build` routes `oneshot` / `full` with Checkpoint 1; `bmad-build-auto` requires blocking subagents (`no subagents` → `blocked`), needs the invocation to say `ticket <ref>`, uses its fixed list of blocking conditions, and writes `*-plan.md` files (both may also update a `<leaf>-result.md`). The legacy contract is kept in `docs/reference/autonomous-loop-contract.md` § Legacy `bmad-build-auto` Contract, for existing `bmad-loop` and custom orchestrators.
- **Settings do not carry over:** Amelia does not read `_bmad/custom/bmad-build*.toml`. Ask `bmad-customize` to move compatible settings into `_bmad/custom/bmad-agent-dev.toml`. Remove the old before/after hooks and `unattended_worker`.

### 6.7 Result files

Every build against a ticket, `spec-*.md`, or intent file (or an update of a live result file) writes a compact `<slug>-result.md` (`references/finalize.md`):

- **Where:** beside the ticket or spec when it sits in the initiative folder or ticket tree (`tickets/<type>-<slug>-result.md`; standalone `backlog/<stem>-result.md`); for a repo file outside it or a remote issue, `{initiative_folder}/<slug>-result.md`. A quick spec built in place gives `spec-<slug>.md` + `spec-<slug>-result.md`. An existing legacy `*-plan.md` is updated in place, not replaced.
- **Frontmatter:** `title`, `ticket`, `source` (unticketed only), `status` (`built`, or `blocked` with `blocked_reason`), `interactive`, `review`, `review_model` (when a reviewer target was used), `baseline_revision`.
- **Body:** `## Verification & AC Proof` (`| ID | Implementation (file:line) | Executed Test / Command | Observed Result |`, one row per requirement, invariant, OKR, and acceptance criterion; unrun rows `NOT VERIFIED`), and `## Review` unless review was `none`.
- Ad-hoc unticketed changes without a spec or intent file write no result file (`"result": null`).

## 7. Review Effort

Amelia (built-in review of her own build) and `bmad-code-review` (standalone) choose their levels separately; both default to `medium`.

| Level | Amelia (`workflow.review_levels`) | `bmad-code-review` |
|---|---|---|
| `none` | Skips built-in review; repository checks still run | Not offered |
| `low` | Two inline passes over the change and its direct dependencies (one delegated reviewer under `ORCHESTRATE`) | Two inline passes over the target and direct dependencies |
| `medium` (default) | One fresh reviewer reads code before intent; larger changes split by area with a boundary check | Fresh-context two-pass review scaled across clusters, tracing callers and dependencies two steps out |
| `high` | Four independent reviewers, specialists for uncovered risks, verified fixes, one fresh gap sweep | Parallel angles (enclosing flow, cross-file history, verification gap, intent alignment, standards, adaptive security / concurrency), verification, one gap sweep |

- `bmad-code-review` still accepts `quick` (= `medium`) and `thorough` (= `high`). v7.2.1's standalone default was `thorough`.
- `review_model` sends delegated reviews to another model, alias, runtime, or CLI; a level's own `model` wins. When the host cannot use the target, the skill notes the fallback to the session model.
- Customize through `bmad-customize`: Amelia's `[[workflow.review_levels]]` (restate, disable with `prompt = ""`, or add levels such as `xhigh`) and `extra_review_lenses`; `bmad-code-review`'s `medium_lenses` / `high_lenses`. Old `quick_lenses` / `thorough_lenses` tables now **block startup** (`v6-to-v7-migration.md` § 5).
- Standalone review details: `supplementary-workflows.md` § 5.

## 8. Status Lifecycle: `built` Is Not `done`

Ticket `status` values (unchanged in v7.3.0): `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`, `blocked`, `dropped`.

| Status | Written by |
|---|---|
| `ready-for-dev` | Amelia at a spec checkpoint (`auto`) |
| `in-progress` | Amelia (`tickets.py mark <ref> in-progress --baseline <sha>`); an orchestrated parent result file while running |
| `built` | Amelia at the end of a verified build (the last status any build writes) |
| `blocked` | Amelia when she halts, with `blocked_reason` (`tickets.py mark <ref> blocked --blocked "<reason>"`) |
| `draft`, `in-review` | Only the deprecated `bmad-build` / `bmad-build-auto` |
| `done` | The user, or an orchestrator, through `tickets.py mark` (Sofia runs it when the user tells her) |
| `dropped` | Sofia, when the user says so |

- **No skill moves a ticket past `built`.** `built` means "the build finished and nobody has called it done yet". `bmad-code-review` and `bmad-retrospective` never change status.
- A story at `built` already satisfies `after` prerequisites of later stories, so building can continue while acceptance is pending.
- Board states: none / `draft` / `ready-for-dev` → `backlog`; `in-progress` / `blocked` → `in-progress`; `in-review` / `built` → `review`; `done` and `dropped` are themselves.
- **With Control Tower:** the Worker never writes `done`. After the Tower accepts the work order (status `DONE`), the Tower writes the ticket back with `tickets.py mark <ref> done`. See `ct-routing.md` § Status Writeback.

Full status and readiness rules: `ticket-tree.md` § 5–6.

## 9. Learn and Adjust

- **End of an epic:** mark its stories done, run `bmad-retrospective` on the finished epic (it writes `epic-<slug>-retrospective.md` with a `verdict`), then ask Sofia to validate and close the epic. The retrospective never closes the epic itself.
- **Smaller retrospectives (v7.3.0):** `bmad-retrospective` also takes a session, story, branch, PR, or whole project, and proposes changes to checks and project guides (`REVIEW.md`, `CONTRIBUTING.md`, `TESTING.md`, `GLOSSARY.md`, `AGENTS.md`); only epics get a verdict file (`supplementary-workflows.md` § 7).
- **A change mid-flight:** bring it to Sofia (`REPLAN`): she assesses impact, flags stale stories, re-slices or drops work.
- **A blocked unattended run:** read `blocked_reason` in the result file and the JSON summary, fix the cause, and re-mark the ticket (`ticket-tree.md` § 7).

## 10. Artifact Map

| Artifact | Where | Written by |
|---|---|---|
| Runtime config and scripts | `_bmad/` (`config.toml`, `scripts/`, `method/scripts/tickets.py`, `custom/`) | `bmad setup` (setup owns all but `custom/`) |
| Overrides | `_bmad/custom/` (`config.toml`, `config.user.toml`, `<skill>.toml`, `rules.toml`, `facilitate-templates/` …) | `bmad-customize`, the user |
| Output root | `core.output_folder`, default `_bmad-output/` | — |
| Containers | `{output_folder}/program-* / initiative-* / epic-*`, each with `<type>-<slug>.md`, `.memlog.md`, run folders, `tickets/` | Sofia |
| Documents | `<template-id>-<slug>/` run folders beside the container file (for example `prd-<slug>/`, `ux-system-<slug>/`, `arch-spine-<slug>/`) | `bmad-facilitate` via Mary, John, Sally, Winston |
| Leaf files | `tickets/story-<slug>.md`, `bug-<slug>.md`, `spike-<slug>.md` | Sofia |
| Quick specs | `{initiative_folder}/spec-<slug>.md` | Amelia (interactive, no ticket or spec given) |
| Result files | `tickets/<type>-<slug>-result.md`; `epic-<slug>-result.md` (orchestrated); `{initiative_folder}/<slug>-result.md`; legacy `*-plan.md` still read | Amelia (deprecated Build skills: `*-plan.md`) |
| Deferred work | `deferred-work.md` in the initiative or output folder | `bmad-code-review` (`defer` findings); Amelia only when asked to defer |
| Retrospective | `epic-<slug>-retrospective.md` in the epic folder | `bmad-retrospective` |
| Research, ideas, notes | `research-<topic>/` (`research-<topic>.md`, `claims.md`), `brainstorm-<topic>/ideas.md`, `forge-<slug>/`, `elicitation-<topic>/`, `walkthrough-<slug>/`, `party-<slug>/`; `{output_folder}/distill-sources/` and `notes/` | `bmad-deep-recon`, `bmad-brainstorming`, `bmad-forge-idea`, `bmad-advanced-elicitation`, `bmad-walkthrough`, `bmad-party-mode`, `bmad-distill` |
| Code-review campaign | `code-review-<slug>/campaign-manifest.md` (resumable repository audit) | `bmad-code-review` |
| Agent instructions | A lean root `AGENTS.md` (about 60–120 lines, no marker block since v7.3.0) | `bmad-project-context` |

Run folders land in `{output_folder}/{active_initiative}`, or loose in `{output_folder}/` when no initiative is active.

## 11. Key Changes v7.0.0 → v7.3.0

| Version | GitHub release (UTC) | Change |
|---|---|---|
| v7.0.0 | 2026-11-29 | Ground-up rebuild: Agent Skills format; `bmad` replaces `bmad-help`; module records (`bmod.toml`) and `retired.toml`; ticket tree replaces `epics.md` / `sprint-status.yaml` / `stories.yaml`; Sofia replaces spec and sprint skills; documents through `bmad-facilitate`; layered TOML config; Toolsmith, Founder, Creative modules; no shims; English-only docs; web bundles removed |
| v7.0.1 | 2026-11-30 | Fixes and docs (install page lists plugin installs for Claude Code, Codex, Copilot CLI, Qwen Code, Cursor, Antigravity) |
| v7.1.0 | 2026-11-30 | `_bmad/` always project-local (machine-wide `~/.bmad/` removed); git worktree and polyrepo workspace support (`git config bmad.workspace`, up to 7 config layers); `rules.toml` / `rules.user.toml`; `[bmod.config_defaults]`; one-time star prompt after first setup |
| v7.2.0 | 2026-12-04 | EARS + ASD-STE100 spec model, `spec_lint.py`, `tickets.py trace`; split PO templates per altitude; loose pre-commitment runs; Windows I/O hardening |
| v7.2.1 | 2026-12-07 | Knowledge-source resolution fix; in-place `_bmad/` updates; safer v6 spec-folder folding; `tickets.py` auto-selects the sole top-level container when `active_initiative` is unset; plugin offers from the module catalog |
| v7.3.0 | 2026-12-23 | Amelia (`bmad-agent-dev`) owns development: `BUILD`, `ORCHESTRATE`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`, `auto` mode; `bmad-build` / `bmad-build-auto` **deprecated** (still run by name); `bmad-qa-generate-e2e-tests` and `bmad-ingest` **retired** (→ Amelia `TEST`, `bmad-distill`); review effort `none` / `low` / `medium` / `high` (default `medium`) in Amelia and a rewritten `bmad-code-review` (PRs in a temporary worktree, staged changes, resumable repository audits); `*-result.md` result files with AC proof; `tickets.py` same-machine locking and `mark --baseline`; `spec_lint.py` removed; Advanced Elicitation `AE`; brainstorming record `ideas.md`; Deep Recon local corpus and mixed sources; lean `AGENTS.md`; broader retrospectives; v6 migration checks and resume |

`CHANGELOG.md` dates v7.3.0 2026-12-22; the GitHub release was published 2026-12-23 UTC. The cadence is fast (six releases in under four weeks). Re-check names on every update (`update-protocol.md`).
