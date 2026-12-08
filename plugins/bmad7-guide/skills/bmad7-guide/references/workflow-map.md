# BMad-Method v7 Workflow Map

> Written against upstream tag `v7.2.1` (commit `5b9138e6`). Sources: `docs/start/how-bmad-works.md`, `docs/reference/skills-and-agents.md`, `docs/build/build-a-change.md`, `docs/build/review-a-change.md`, `docs/reference/autonomous-loop-contract.md`, `docs/reference/ticket-tree.md`, `tools/ticket-tree-rules.md`, `skills/method/bmod-method/bmod.toml`, `skills/core-tools/bmod-core-tools/bmod.toml`, each agent's `customize.toml`, and the v7.0.0–v7.2.1 release notes.

## 1. The Big Picture

v7 is a ground-up rebuild on the open Agent Skills format. Three ideas replace the v6 phase model:

1. **Four activities, not four phases.** Work enters wherever its inputs are and skips what does not apply. The activities are not a sequence.
2. **The ticket is the spec.** Each program, initiative, and epic file is the single source of truth at its level; every skill working on a ticket reads it first. There is no `sprint-status.yaml`, `epics.md`, or `stories.yaml`.
3. **One front door.** The BMad Agent (`bmad`) replaces `bmad-help` and also runs setup, status, updates, migrations, module add/remove, and the active initiative.

## 2. The Four Activities

| Activity | Question it answers | Ends with | Main skills and agents |
|---|---|---|---|
| **Clarify** | Why build it, and is it worth it? | A clear intent: what should be true, what must not change, what is out of scope | Mary (`bmad-agent-analyst`) for briefs, business cases, PRFAQs; `bmad-brainstorming`, `bmad-deep-recon`, `bmad-ingest`, `bmad-forge-idea` |
| **Plan** | What exactly, how, in what order? | Requirements in the ticket, shared UX or technical decisions, stories ready to build | John (`bmad-agent-pm`), Sofia (`bmad-agent-po`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`) |
| **Build and verify** | Does it work as intended? | Reviewed, tested, committed code that a person has marked done | Amelia (`bmad-agent-dev`), `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-walkthrough`, `bmad-qa-generate-e2e-tests` |
| **Learn and adjust** | What should we change? | Each finished epic reviewed with a verdict and closed; mid-flight changes routed back into the plan | `bmad-retrospective` (via Amelia), then Sofia (`bmad-agent-po`) to validate and close, or replan |

A small fix starts at Build and verify, a rough idea at Clarify, a change mid-flight at Learn and adjust. Any activity can repeat at each altitude.

**Anytime helpers** (any activity):

| Want | Use |
|---|---|
| What to run next, from the real project state | `bmad` ("What's next?") |
| A draft challenged before accepting it | `bmad-advanced-elicitation` |
| Several viewpoints on one decision | `bmad-party-mode` |
| Agents that follow the repo's conventions | `bmad-project-context` |
| A skill that behaves differently for the team | `bmad-customize` |
| A workflow BMad does not cover | Smithy (`bmad-toolsmith`, Toolsmith module) |

## 3. Altitudes in One Table

The level comes from the work itself, never from team size or time (`tools/ticket-tree-rules.md` § Which level). Work starts at the lowest level that holds it and moves up when it proves bigger.

| Altitude | Holds | When |
|---|---|---|
| **story** (also spike, bug) | Nothing; a local build plan records its progress | One complete end-to-end behavior a person can verify |
| **epic** | Its stories in build order | More than one story of one capability; can stand alone at the top level |
| **initiative** | Its epics (or stories directly) in build order | Several capabilities sharing outcomes, invariants, or nouns |
| **program** (optional) | Child initiatives in build order | Several initiatives sharing portfolio outcomes |

Sizes: a build session is one focused goal, roughly 500 changed lines (excluding tests) in a handful of files. Full folder layout, `tickets.toml`, and statuses: `ticket-tree.md`.

## 4. Pick a Route (by what you have)

From `docs/start/how-bmad-works.md` § Pick a Route. `bmad` follows the same routes and recommends the smallest that fits.

| You have | Route |
|---|---|
| An obvious, low-risk edit (typo, rename, formatting) | No BMad skill — ask the coding tool directly (`bmad-build`'s own description excludes it) |
| One clear, self-contained change or a small new app | `bmad-build` |
| A clear idea with several connected parts, no plan yet | Sofia sizes it and writes the initiative or epic |
| A decision made in a conversation, one decision-maker | Scenario "Build from a Conversation": a cited note or summary → an initiative written by Sofia → stories built one by one, no PRD |
| A quick prototype that proved an idea | Scenario "Turn a Prototype into a Product": the prototype's lessons become the spec; build properly with UX and shared architecture where needed |
| A feature several people must agree on first | Scenario "Plan a Feature as a Team": John writes the PRD, Sofia slices it into epics, Sally and Winston settle what the epics share, each epic owner plans, builds, reviews, closes |
| Several related initiatives | "Plan Inside an Organization": a program container above the initiatives |
| Code that works but has no written decisions | Scenario "Change an Existing Codebase": project context first, learn the code, one small change first, then the route the larger work needs (see `brownfield.md`) |
| Raw notes, a vague idea, doubts it is worth building | Clarify (Mary, `bmad-forge-idea`, `bmad-brainstorming`, `bmad-deep-recon`) |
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
| Amelia | `bmad-agent-dev` | Developer: builds, unattended runs, reviews, walkthroughs, tests, retros | `BUILD`, `UNATTENDED`, `REVIEW`, `WALKTHROUGH`, `TESTS`, `RETRO` |

Optional modules add Smithy (`bmad-toolsmith`), Nadia (`bmad-founder-agent-advisor`), and Clio (`bmad-creative-agent-director`); see `ecosystem-modules.md`. Mary, John, Sally, and Winston write every document through `bmad-facilitate` (`supplementary-workflows.md` § 1).

**Sofia or straight to building?** Go straight to `bmad-build` for one clear change you can verify end to end, even across several sessions. Start with Sofia when the work has interdependent parts, needs designs or technical decisions attached, or a team tracks it on a board.

## 6. Build: `bmad-build` and `bmad-build-auto`

### 6.1 What a build takes

A sentence, an issue link, a plan or intent file, or a ticket reference (`2.3` = story 3 of epic 2, a file path, or a title). A branch name containing a ticket reference (for example `story/2.3-digest-delivery`) is detected automatically. With no argument and no branch match, `bmad-build` first resumes an unfinished plan, then picks the next ready story from the active initiative, or asks.

### 6.2 Steps of `bmad-build`

1. **Clarify and route** — resolve the target; check that the Git tree is clean and the branch fits (for a ticket, judged against its epic); offer to split a request that packs several independent goals and log the extras to `deferred-work.md`.
2. **Investigate silently** — read the story file, epic, linked UX (`DESIGN.md`, `EXPERIENCE.md`) and architecture contracts, and plans of earlier stories in the same epic; score `risk` (`low` / `medium` / `high`).
3. **Route** — `workflow.route` is `auto` by default and picks after planning:

| Route | When | What happens |
|---|---|---|
| `oneshot` | About 100 lines or fewer, up to 5 simple files | Compact plan, implement in the same session, review afterwards, no separate approval gate |
| `full` | Larger, or more than 5 non-mechanical files | Full plan (code map, design notes, acceptance criteria); implementation runs in a clean **subagent** that reads only the plan and its linked contracts |

4. **Checkpoint 1 (full route)** — "Approve and continue", "Approve and stop" (plan saved at `ready-for-dev` for a fresh chat), or "Review plan".
5. **Implement, verify, self-review** — independent review subagents on the diff; findings caused by this change are fixed; real pre-existing issues go to `deferred-work.md`; a plan flaw loops back to the plan.
6. **Finish** — a clean **local commit** with a conventional message, plan status `built`. It never pushes. Push, PR, and marking done are the user's.

### 6.3 Plan file location

- Ticket from the tree: `<type>-<slug>-plan.md` beside the epic's `tickets.toml` (path returned by `tickets.py find`; `-<id>` added when the name is taken).
- Standalone work: `plan-<slug>.md` in the active initiative folder, or in `{output_folder}/` when no initiative is active.

### 6.4 `bmad-build-auto` (unattended)

One invocation = one implementation iteration: clarify and route, plan, implement, review, write a terminal status. It never picks the next ticket, loops over a backlog, or runs retrospectives — that is the orchestrator's job (a script, CI, BMad Loop, or Control Tower). Key contract points (`docs/reference/autonomous-loop-contract.md`):

- **Requires blocking subagents.** No subagents → halts `blocked` with `no subagents`. Subagents must not run in the background.
- **Clean tree required** with VCS; finishes with a local commit, never pushes; a dirty tree at the end → `blocked` (`finalization left repository dirty`). Without VCS, `baseline_revision` is `NO_VCS`.
- **Terminal statuses:** `ready-for-dev` (only when asked to `Halt after planning.`), `built`, `done` (preserved on a follow-up pass over a done plan), `blocked` (with one of the standard blocking conditions).
- Writes `## Auto Run Result` in the plan; machine-readable `deferred:` list in plan frontmatter.

## 7. Review Depth

| Depth | Runs | Default in |
|---|---|---|
| `none` | No lens, no triage | — |
| `quick` | One context-free reviewer against the plan, project rules, and diff | `bmad-build`, `bmad-build-auto` |
| `thorough` | Four lenses in parallel: Blind Hunter, Edge Case Hunter, Verification Gap Reviewer, Intent Alignment Auditor | `bmad-code-review` |
| `auto` (builds only) | Follows the route: `oneshot` → `quick`, `full` → `thorough` | — |

Say `quick` or `thorough` in the prompt for one run, or set `workflow.review` through `bmad-customize`. Lens IDs in `customize.toml`: `quick`, `blind-hunter`, `edge-case-hunter`, `verification-gap`, `intent-alignment`. Standalone review: `supplementary-workflows.md` § 5.

## 8. Status Lifecycle: `built` Is Not `done`

Plan `status` values: `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built`, `done`, `blocked`, `dropped`.

| Status | Written by |
|---|---|
| `draft`, `ready-for-dev`, `in-progress`, `in-review`, `built` | `bmad-build` / `bmad-build-auto` as they work |
| `blocked` | `bmad-build-auto` when it halts, with `blocked_reason` |
| `done` | The user, or an orchestrator, through `tickets.py mark` (Sofia runs it when the user tells her) |
| `dropped` | Sofia, when the user says so |

- **No skill moves a ticket past `built`.** `built` means "the build finished and nobody has called it done yet". `bmad-code-review` never changes status.
- A story at `built` already satisfies `after` prerequisites of later stories, so building can continue while acceptance is pending.
- Board states: none / `draft` / `ready-for-dev` → `backlog`; `in-progress` / `blocked` → `in-progress`; `in-review` / `built` → `review`; `done` and `dropped` are themselves.
- **With Control Tower:** the Worker never writes `done`. After the Tower accepts the work order (status `DONE`), the Tower writes the ticket back with `tickets.py mark <ref> done`. See `ct-routing.md` § Status Writeback.

Full status and readiness rules: `ticket-tree.md` § 5–6.

## 9. Learn and Adjust

- **End of an epic:** mark its stories done, run `bmad-retrospective` on the finished epic (it writes `epic-<slug>-retrospective.md` with a `verdict`), then ask Sofia to validate and close the epic. The retrospective never closes the epic itself.
- **A change mid-flight:** bring it to Sofia (`REPLAN`): she assesses impact, flags stale stories, re-slices or drops work.
- **A blocked unattended run:** Amelia (`UNATTENDED`) reads it; fix the cause and re-mark the ticket (`ticket-tree.md` § 7).

## 10. Artifact Map

| Artifact | Where | Written by |
|---|---|---|
| Runtime config and scripts | `_bmad/` (`config.toml`, `scripts/`, `method/scripts/tickets.py`, `custom/`) | `bmad setup` (setup owns all but `custom/`) |
| Overrides | `_bmad/custom/` (`config.toml`, `config.user.toml`, `<skill>.toml`, `rules.toml`, `facilitate-templates/` …) | `bmad-customize`, the user |
| Output root | `core.output_folder`, default `_bmad-output/` | — |
| Containers | `{output_folder}/program-* / initiative-* / epic-*`, each with `<type>-<slug>.md`, `.memlog.md`, run folders, `tickets/` | Sofia |
| Documents | `<template-id>-<slug>/` run folders beside the container file (for example `prd-<slug>/`, `ux-system-<slug>/`, `arch-spine-<slug>/`) | `bmad-facilitate` via Mary, John, Sally, Winston |
| Leaf files | `tickets/story-<slug>.md`, `bug-<slug>.md`, `spike-<slug>.md` | Sofia |
| Build plans | `tickets/<type>-<slug>-plan.md`; standalone `plan-<slug>.md` | `bmad-build`, `bmad-build-auto` |
| Deferred work | `deferred-work.md` in the active initiative or output folder | `bmad-build`, `bmad-code-review` |
| Retrospective | `epic-<slug>-retrospective.md` in the epic folder | `bmad-retrospective` |
| Loose pre-commitment runs | `brief-*`, `prfaq-*`, `research-*`, `brainstorm-*`, `forge-*` under `{output_folder}/` when no initiative is active | Mary, `bmad-deep-recon`, `bmad-brainstorming`, `bmad-forge-idea` |
| Agent instructions | `AGENTS.md` block between `<!-- bmad:context -->` markers | `bmad-project-context` |

## 11. Key Changes v7.0.0 → v7.2.1

| Version | GitHub release (UTC) | Change |
|---|---|---|
| v7.0.0 | 2026-11-29 | Ground-up rebuild: Agent Skills format; `bmad` replaces `bmad-help`; module records (`bmod.toml`) and `retired.toml`; ticket tree replaces `epics.md` / `sprint-status.yaml` / `stories.yaml`; Sofia replaces spec and sprint skills; documents through `bmad-facilitate`; layered TOML config; Toolsmith, Founder, Creative modules; no shims; English-only docs; web bundles removed |
| v7.0.1 | 2026-11-30 | Fixes and docs (install page lists plugin installs for Claude Code, Codex, Copilot CLI, Qwen Code, Cursor, Antigravity) |
| v7.1.0 | 2026-11-30 | `_bmad/` always project-local (machine-wide `~/.bmad/` removed); git worktree and polyrepo workspace support (`git config bmad.workspace`, up to 7 config layers); `rules.toml` / `rules.user.toml`; `[bmod.config_defaults]`; one-time star prompt after first setup |
| v7.2.0 | 2026-12-04 | EARS + ASD-STE100 spec model, `spec_lint.py`, `tickets.py trace`; split PO templates per altitude; loose pre-commitment runs; Windows I/O hardening |
| v7.2.1 | 2026-12-07 | Knowledge-source resolution fix; in-place `_bmad/` updates; safer v6 spec-folder folding; `tickets.py` auto-selects the sole top-level container when `active_initiative` is unset; plugin offers from the module catalog |

The cadence is fast (five releases within eight days). Re-check names on every update (`update-protocol.md`).
