# v6 → v7 Migration Map

> Written against upstream tag `v7.3.0`. Sources: the five `retired.toml` files (`skills/core-tools/bmod-core-tools/`, `skills/method/bmod-method/`, `skills/toolsmith/bmod-toolsmith/`, `skills/creative/bmad-creative-agent-director/`, `skills/founder/bmad-founder-agent-advisor/`), `skills/method/bmod-method/migration-1.toml` and `migration-2.toml`, `skills/core-tools/bmad/scripts/migrate_v6.py`, `skills/core-tools/bmad/references/setup.md` and `migrate.md`, `docs/start/upgrade-from-v6.md`, `docs/start/install-bmad.md`, `docs/build/review-a-change.md`, and `CHANGELOG.md` (§ v7.0.0 Breaking, § v7.3.0 Breaking).

## 0. Read This First

- **v7 has no forwarding shims for retired names.** A retired name does not run. "All v6 forwarding shims and legacy `bmad-bmm-*` names" were removed in v7.0.0. A retired name is never reused.
- **Deprecated is not retired.** `bmad-build` and `bmad-build-auto` are deprecated in v7.3.0: they still run when called by name, are not in any `retired.toml`, and upstream plans to turn them into shims that forward to Amelia (`bmad-agent-dev`) before removing them (§ 2.5).
- **`bmad setup` cleans up.** It reads every module's `retired.toml`, offers to delete retired skills still installed (project or global folders), and moves `_bmad/custom/` overrides of a one-to-one **rename** when no target file exists yet. Its report also lists `custom_unused` (overrides of removed skills) and, since v7.3.0, `custom_incompatible` (overrides with undeclared keys, invalid values, or parse errors that will halt a skill).
- **v6 is still maintained** for bug fixes on the `V6.12` branch: `npx bmad-method@6 install`. For v6.12 teaching, use `bmad-guide`.
- **From v6.12.4 straight to 7.3:** upstream's "Upgrade from BMad v6" page (new in v7.3.0) covers it; you can bring forward specs and story breakdowns from `bmad-spec`, sprint history, or both.
- **Back up first.** Back up `_bmad/` and `_bmad-output/` (or commit both) **before** upgrading.

## 1. Upgrade Path in Four Steps

1. **Back up** `_bmad/` and the output folder.
2. **Install the v7 skills** (`npx bmad-method`, the Skills CLI, or plugins — `ecosystem-modules.md` § 2). The v7 installer detects a v6 project by `_bmad/_config/manifest.yaml` and warns before upgrading.
3. **Run `/bmad setup`.** Its "Clean up v6" step runs `migrate_v6.py`, which lists `legacy_leftovers`, `stale_config_keys`, and `unused_customizations`, offers once to remove them, and on yes copies `_bmad/` to `.v6-v7-migration-backup-<datetime>/` before removing. The backup folder sits in the repo root with its own `.gitignore` (`*`), so it never shows up in `git status`. Keep it until step 4 is done (the method migration reuses it) and the result is confirmed, then delete it. (`migrate_v6.py` is byte-for-byte the same in v7.2.1 and v7.3.0.)
4. **Run `bmad migrate method`** to move v6 planning and implementation artifacts into the v7 ticket tree (§ 3). It shows a plan and waits for approval before changing anything.

## 2. Retired, Renamed, and Deprecated Skills (all five `retired.toml`)

The left column of every table below is copied from `retired.toml`. In § 2.2–2.4 the "Use in v7" column is this guide's routing advice, drawn from the release notes, `docs/start/upgrade-from-v6.md`, and `docs/reference/skills-and-agents.md`; `retired.toml` itself only lists `removed` names without a destination.

### 2.1 Renamed (one-to-one; `_bmad/custom/` overrides move)

| v6 / preview name | v7 name | Module |
|---|---|---|
| `bmad-help` | `bmad` | core-tools |
| `bmad-checkpoint-preview` | `bmad-walkthrough` | method |
| `bmad-ticket` | `bmad-agent-po` | method |
| `bmad-eval-runner` | `bmad-eval` | toolsmith |

When `bmad-ticket` customization moves to `bmad-agent-po`, `persistent_facts`, `activation_steps_prepend`, and `activation_steps_append` move from `[workflow]` to `[agent]` (values kept).

**Changed in v7.3.0:** `bmad-quick-dev → bmad-build` and `bmad-dev-auto → bmad-build-auto` were renames in v7.0–v7.2. In v7.3.0 both moved to the `removed` list (§ 2.2), because their targets are now deprecated; `bmad setup` no longer moves their overrides.

### 2.2 Removed — planning and delivery (method `retired.toml`)

| Removed v6 skill | Use in v7 |
|---|---|
| `bmad-spec`, `bmad-preview-ticketing` | Sofia `bmad-agent-po` (`SPEC`, `TICKETS`) |
| `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-sprint-status`, `bmad-check-implementation-readiness` | Sofia `bmad-agent-po` (`TICKETS`, `BOARD`, `VALIDATE`); `tickets.py next` / `status` |
| `bmad-correct-course` | Sofia `bmad-agent-po` (`REPLAN`) |
| `bmad-prd`, `bmad-create-prd`, `bmad-edit-prd`, `bmad-validate-prd` | John `bmad-agent-pm` with `bmad-facilitate` templates `prd-program` / `prd` / `prd-epic` |
| `bmad-product-brief`, `bmad-create-product-brief`, `bmad-product-brief-preview`, `bmad-prfaq` | Mary `bmad-agent-analyst` (`brief`, `prfaq` templates) |
| `bmad-ux`, `bmad-create-ux-design` | Sally `bmad-agent-ux-designer` (`ux-system`, `ux-epic`, `ux-quick` …) |
| `bmad-architecture`, `bmad-create-architecture` | Winston `bmad-agent-architect` (`arch-spine`, `arch-epic`, `arch-enterprise` …) |
| `bmad-quick-dev`, `bmad-dev-auto` (removed since v7.3.0; renames before) | Amelia `bmad-agent-dev`; unattended `bmad-agent-dev auto` |
| `bmad-create-story`, `bmad-dev-story` | Sofia writes the Refined Story; Amelia `bmad-agent-dev` builds it |
| `bmad-quick-spec`, `bmad-quick-flow`, `bmad-quick-dev-new-preview` | Amelia `bmad-agent-dev` (drafts a quick `spec-<slug>.md` when none is given) |
| `bmad-qa-generate-e2e-tests` (removed in v7.3.0) | Amelia's `TEST` action (`tea-module.md`) |
| `bmad-document-project`, `bmad-generate-project-context` | `bmad-project-context` (a lean `AGENTS.md`) |
| `bmad-investigate` | `bmad-deep-recon` (repo research) |
| `bmad-agent-sm`, `bmad-agent-qa`, `bmad-agent-quick-flow-solo-dev`, `bmad-agent-tech-writer` | Sofia (SM duties), Amelia `bmad-agent-dev` (builds and `TEST`); no tech-writer agent |

The method `retired.toml` also lists every legacy **`bmad-bmm-*`** name and the old `bmad-agent-bmm-*` agents. All removed; no replacement runs under those names:
`bmad-agent-bmm-analyst`, `bmad-agent-bmm-architect`, `bmad-agent-bmm-dev`, `bmad-agent-bmm-pm`, `bmad-agent-bmm-qa`, `bmad-agent-bmm-quick-flow-solo-dev`, `bmad-agent-bmm-sm`, `bmad-agent-bmm-tech-writer`, `bmad-agent-bmm-ux-designer`, `bmad-bmm-check-implementation-readiness`, `bmad-bmm-code-review`, `bmad-bmm-correct-course`, `bmad-bmm-create-architecture`, `bmad-bmm-create-epics-and-stories`, `bmad-bmm-create-prd`, `bmad-bmm-create-product-brief`, `bmad-bmm-create-story`, `bmad-bmm-create-ux-design`, `bmad-bmm-dev-story`, `bmad-bmm-document-project`, `bmad-bmm-domain-research`, `bmad-bmm-edit-prd`, `bmad-bmm-generate-project-context`, `bmad-bmm-market-research`, `bmad-bmm-qa-generate-e2e-tests`, `bmad-bmm-quick-dev`, `bmad-bmm-quick-spec`, `bmad-bmm-retrospective`, `bmad-bmm-sprint-planning`, `bmad-bmm-sprint-status`, `bmad-bmm-technical-research`, `bmad-bmm-validate-prd`.

### 2.3 Removed — core tools (core-tools `retired.toml`)

| Removed | Use in v7 |
|---|---|
| `bmad-shard-doc`, `bmad-index-docs` | `bmad-shard-pro` |
| `bmad-distillator` | `bmad-distill` (cited notes) or `bmad-shard-pro`; no one-to-one replacement |
| `bmad-ingest` (removed in v7.3.0) | `bmad-distill`; recreate any overrides, and read external source copies from `distill-sources/` instead of `raw/` |
| `bmad-init` | `bmad setup` (in `bmad`) |
| `bmad-market-research`, `bmad-domain-research`, `bmad-technical-research` | `bmad-deep-recon` ("market research", "technical research", "competitor research" …) |
| `bmad-review-adversarial-general`, `bmad-review-edge-case-hunter`, `bmad-review-verification-gap` | `bmad-review` lenses `adversarial`, `edge-case-hunter`, `verification-gap` |
| `bmad-editorial-review`, `bmad-editorial-review-prose`, `bmad-editorial-review-structure` | `bmad-review` lenses `structure`, `prose` |

### 2.4 Removed — Builder, CIS, Founder record (toolsmith, creative, founder `retired.toml`)

These three files are unchanged in v7.3.0.

| Removed | Use in v7 |
|---|---|
| `bmad-agent-builder`, `bmad-workflow-builder`, `bmad-module-builder`, `bmad-bmb-setup` (BMad Builder) | Smithy `bmad-toolsmith` (Toolsmith module) |
| `bmod-cis` and `bmad-cis-agent-brainstorming-coach`, `bmad-cis-agent-creative-problem-solver`, `bmad-cis-agent-design-thinking-coach`, `bmad-cis-agent-innovation-strategist`, `bmad-cis-agent-presentation-master`, `bmad-cis-agent-storyteller`, `bmad-cis-design-thinking`, `bmad-cis-innovation-strategy`, `bmad-cis-problem-solving`, `bmad-cis-storytelling` (CIS) | Clio `bmad-creative-agent-director` (Creative module) |
| `bmod-founder` (old record folder) | `bmad-founder-agent-advisor` carries its own record |

### 2.5 Deprecated in v7.3.0 (still run, not in `retired.toml`)

| Skill | Status | Use instead |
|---|---|---|
| `bmad-build` | Deprecated; description says "Do not auto-select or trigger"; runs its v7.2 workflow when called by name and opens with a one-line notice | Amelia `bmad-agent-dev` |
| `bmad-build-auto` | Deprecated; kept for `bmad-loop` and custom orchestrators that rely on its output contract; adds a one-line notice to its closing summary | `bmad-agent-dev auto` |

Upstream plans to turn both into compatibility shims that forward to Amelia in a later release, then remove them. Amelia does not read their `_bmad/custom/bmad-build*.toml` overrides (§ 5).

### 2.6 Same name, different meaning (not retired, but rebuilt)

These names exist in v6 and v7 and behave differently. Never assume v6 behavior:

| Skill | What changed |
|---|---|
| `bmad-agent-dev` (Amelia) | v7.3.0: the development skill itself — `BUILD`, `ORCHESTRATE`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`, `auto` mode, review effort `none` / `low` / `medium` / `high`, result files `*-result.md` (`workflow-map.md` § 6) |
| `bmad-build` (deprecated) | Plan file `<type>-<slug>-plan.md` (not `spec-*.md`), `baseline_revision` (not `baseline_commit`), `{plan_file}` (not `{spec_file}`), routes `oneshot` / `full`, stops at `built`, commits locally |
| `bmad-build-auto` (deprecated) | Same plan file; terminal statuses `ready-for-dev` / `built` / `done` / `blocked`; requires blocking subagents |
| `bmad-code-review` | Rewritten in v7.3.0: levels `low` / `medium` (default) / `high` (`quick` = `medium`, `thorough` = `high`); appends `## Code Review` to the result file or plan; `no-code` handoff; PR review in a temporary worktree, staged changes, resumable repository audits; `review_layers` gone |
| `bmad-agent-pm`, `bmad-agent-analyst` | Coach documents through `bmad-facilitate`; two-letter menu codes gone |
| `bmad-retrospective` | Takes a session, story, branch, PR, epic, or project and proposes improvements to checks and project guides; for an epic writes `epic-<slug>-retrospective.md` with a `verdict`; sprint mode dropped; no ADRs since v7.3.0 |
| `bmad-walkthrough` | Rebuilt as a guided block review with moves (Demo, Draw) |
| `bmad-deep-recon` | Repo and git-history research, local corpora (books, document folders, datasets), web or mixed sources; `claims.md` ledger |
| `bmad-project-context` | Intents setup / adopt / refresh / record / audit; since v7.3.0 it writes a lean root `AGENTS.md` directly (no marker block) |
| `bmad-advanced-elicitation` | Runs only when named; since v7.3.0 also the `AE` command after an answer; `preferences` renamed `persistent_facts` |
| `bmad-party-mode` | `auto` mode removed; `session` mode by default |
| `bmad-brainstorming` | Starts with a creative question; durable record `ideas.md`; `brainstorm.html` only on request (v7.3.0) |

## 3. `bmad migrate method`

`bmad migrate` (in `bmad`, `references/migrate.md`) finds `migration-<n>.toml` files shipped by installed modules, checks each one's `detect` signals by reading only, lists the ones that apply, and follows the chosen file. A plan is shown and approved before anything changes; it never pushes; files outside version control are never deleted. The method module ships two:

| File | from → to | Detects | Does |
|---|---|---|---|
| `migration-1.toml` | `6` → `7` | `epics.md` under `planning_artifacts`, `sprint-status.yaml` under `implementation_artifacts`, v6 story files `<epic>-<story>-<slug>.md` / `spec-<epic>-<story>-<slug>.md`, dated v6 document folders, `specs/spec-<slug>/SPEC.md` (with or without `stories.yaml`), 6.13 pre-release `spec-<slug>/` folders | Turns the v6 planning folder into an initiative, moves documents whole, turns `epics.md` + `sprint-status.yaml` into a ticket tree with joined build records, folds pre-release spec folders, sets the active initiative, optionally moves the store to its own repo or workspace |
| `migration-2.toml` | `7 preview` → `7` | An initiative or epic folder with `tickets.toml`, child folders, leaf files, or plans directly inside it | Moves each breakdown into a `tickets/` folder and rewrites paths (unchanged in v7.3.0) |

Safety rules of `migration-1`: a full backup at `<project-root>/.v6-v7-migration-backup-<datetime>/` is made first; nothing changes before the plan is approved; every move under git is a `git mv`; it commits after each step in an existing repository and never pushes; v6 tracking sources go unchanged to `archive-v6/`, and the plan and verification record to `migration-v6-v7/migration-v6-v7.md`.

**Added in v7.3.0** (`migration-1.toml`): epic statuses are reconciled with their stories' progress; old paths are searched for in code, tests, scripts, and CI and reported; each migrated story's acceptance criteria are compared with the original; a migration whose checks fail or stay unverified keeps its plan in `draft`, names the backup to keep, and resumes at the first unfinished step.

### 3.1 Where v6 artifacts go

| v6 | v7 |
|---|---|
| Planning folder (`planning_artifacts`) | `initiative-<slug>/` with `initiative-<slug>.md` (the envelope) |
| `prds/prd-<name>-<date>/prd.md`, briefs, UX, architecture folders | Moved whole into the initiative; main file renamed to match its folder |
| `epics.md` `## Epic N:` | `[[epic]]` in the initiative's `tickets/tickets.toml` + `tickets/epic-<slug>/epic-<slug>.md` |
| `### Story N.M:` | `[[entry]]` (`id = M`, `v6_key = "N-M-<slug>"`) in the epic's `tickets/tickets.toml` |
| v6 story file with build history | `story-<slug>-plan.md` (the build record; owns status). The migration still writes this legacy name; Amelia reads and updates it in place |
| Unstarted v6 story file | Folded into its entry (default yes); file moves to `archive-v6/` |
| `sprint-status.yaml`, `epics.md`, `epic-<N>-context.md` | `archive-v6/` unchanged; open `action_items` become `Action item:` lines |
| `spec-<slug>/` with `SPEC.md` + `stories.yaml` | An epic: `CAP-N` → `R<n> (CAP-N)` Requirements lines, entries from `stories.yaml` |
| v6 retrospectives | `epic-<slug>-retrospective.md` |

### 3.2 Status mapping (`sprint-status.yaml` / story file → plan)

| v6 | v7 |
|---|---|
| `backlog` | Entry only (no plan) without a build record; an unfolded build record becomes a `draft` plan |
| `ready-for-dev` | `ready-for-dev` |
| `in-progress` | `in-progress` |
| `review`, `in-review` | `in-review` |
| `done` | `done` |
| `drafted`, `contexted` (older v6) | `ready-for-dev` |
| `blocked` | `blocked` |

A migrated `done` stays `done`: the migration carries existing acceptance over; only **new** builds stop at `built`. When stories are still in progress or in review, the migration first asks whether to finish them in v6 (the default).

## 4. Configuration: YAML → Layered TOML

| v6 | v7 |
|---|---|
| `_bmad/core/config.yaml`, `_bmad/bmm/config.yaml` | Not read. `_bmad/config.toml` (setup-owned) + `_bmad/custom/config.toml` (team) + `_bmad/custom/config.user.toml` (personal, gitignored) |
| Hand-written `_bmad/config.user.toml` | Not read; personal answers live in `_bmad/custom/config.user.toml` |
| `planning_artifacts`, `implementation_artifacts` | Not read; one root `core.output_folder` (default `_bmad-output`) |
| `user_name`, `communication_language`, `document_output_language`, `user_skill_level`, `project_knowledge` | Not asked or read; removed by "Clean up v6" |
| — | `core.active_initiative` under `[core]` in `_bmad/custom/config.user.toml` |
| `~/.bmad/` (v7.0.0 only) | Removed in v7.1.0; everything is project-local `_bmad/` |

Legacy leftovers "Clean up v6" lists under `_bmad/`: `_config/manifest.yaml`, `_config/files-manifest.csv`, `_config/skill-manifest.csv`, `_config/bmad-help.csv`, `config.user.toml`, `core/config.yaml`, `core/module-help.csv`, `core/v6-shims`, `bmm/config.yaml`, `bmm/module-help.csv`, `bmm/v6-shims`.

Note: `_bmad/config.toml` exists in **both** v6.12 and v7, so it cannot tell the versions apart. `_bmad/_config/manifest.yaml` is the v6 signal.

## 5. Customization Keys That Moved or Died

| v6 / earlier v7 | v7.3.0 |
|---|---|
| `_bmad/custom/bmad-ticket*.toml` | Renamed to `bmad-agent-po*.toml` by setup |
| `[workflow] persistent_facts`, `activation_steps_prepend`, `activation_steps_append` of `bmad-agent-po` | Move to `[agent]` |
| `initiative_template`, `epic_template`, `story_template`, `spec_template`, `spec_output_path`, `run_folder_pattern`, `on_complete` (`bmad-agent-po`) | Dropped; use `initiative_ticket_template`, `epic_ticket_template`, `story_ticket_template` (or legacy `ticket_template`) and `<capability>_after` (`spec_after`, `tickets_after` …) |
| `publication.on_pull`, `spec_checkpoint` (ticketing) | `on_start`, `plan_checkpoint` |
| `_bmad/custom/bmad-build*.toml` (v7.0–v7.2) | Not read by Amelia. Ask `bmad-customize` to move compatible settings into `_bmad/custom/bmad-agent-dev.toml`: `workflow.review` (map `quick` / `thorough` to `low` / `medium` / `high`), `workflow.on_complete`; legacy `workflow.persistent_facts` and `workflow.activation_steps_*` go to `agent.persistent_facts` and `agent.activation_steps_*` |
| Amelia's old before/after hooks, `unattended_worker` (v7.2) | Remove; Amelia's keys are `workflow.interactive`, `orchestrator`, `review`, `review_model`, `commit`, `verify_commands`, `extra_review_lenses`, `on_complete`, `[[workflow.review_levels]]` |
| `review_layers`, `oneshot_review_layers` (v6) | Gone; an override still setting `review_layers` halts rendering |
| `bmad-code-review` `quick_lenses` / `thorough_lenses` (v7.2) | `medium_lenses` / `high_lenses`; check reviewer IDs and instructions too. The old tables **block startup** in `_bmad/custom/bmad-code-review.toml` or `.user.toml` |
| `bmad-deep-recon` `research_template`, `codebase_file_budget`, `codebase_history_budget` (v7.2) | `report_template`, `file_budget`, `history_budget`; check custom research types, output settings, and budgets with `/bmad setup` |
| `bmad-ingest` overrides (v7.2) | Recreate for `bmad-distill` if needed (`sources_folder`, `notes_folder`, …) |
| `bmad-advanced-elicitation` `preferences` | `persistent_facts` (old key no longer read) |
| Two-letter agent menu codes | Gone; overrides replacing items by two-letter code no longer match. Amelia's v7.2 codes `UNATTENDED` and `TESTS` are gone too (`auto` mode, `TEST`) |
| Undeclared keys in `_bmad/custom/<skill>.toml` | The renderer halts on any key not declared in the skill's `customize.toml`; `bmad setup` reports them as `custom_incompatible` |
| `{{.key}}` template syntax | Jinja2 `{{ config.key }}`, `{% if %}` |

## 6. `.memlog.md` and Other Files

- The shared `_bmad/scripts/memlog.py` was removed in v7.0.0. Most skills keep no hidden `.memlog.md`.
- Content-log skills write their own logs: `ideas.md` (`bmad-brainstorming`), `claims.md` (`bmad-deep-recon`), `memory.md` (`bmad-party-mode`), and Sofia's per-ticket `.memlog.md`. Older `.memlog.md` files in brainstorm, research, or party folders are renamed automatically on next touch.
- File readers written against v7.2 must update in v7.3.0: external source copies now land in `{output_folder}/distill-sources/` (was `bmad-ingest`'s `raw/`), the brainstorming record is `ideas.md` (`brainstorm.html` only on request), and new builds write `*-result.md` (old `*-plan.md` still read).
- `project-context.md` from the removed `bmad-generate-project-context`: `bmad-project-context` reads it during setup and offers to absorb its useful rules into `AGENTS.md`.
- Web Bundles (Gemini Gems, ChatGPT Custom GPT) and translated docs (`/zh-cn/` …) are removed.

## 7. What Is Not Verified Here

- This guide did not run `bmad setup` or `bmad migrate method` on a real v6 project; the steps above come from the shipped migration files and scripts at tag `v7.3.0`, not from observation.
- What the installer and the Skills CLI write outside the project (lock files, telemetry) was not observed.
