# Supplementary Workflows (v7)

> Written against upstream tag `v7.3.0`. Sources: `docs/reference/skills-and-agents.md`, `docs/reference/document-templates.md`, `docs/build/review-a-change.md`, `docs/build/walk-through-a-change.md`, `docs/build/test-completed-work.md`, `docs/learn/finish-an-epic.md`, `docs/clarify/advanced-elicitation.md`, `docs/customize/run-multi-agent-discussions.md`, each skill's `SKILL.md`, `bmod.toml`, `customize.toml`, and `help/` pages, and `CHANGELOG.md` (v7.0.0–v7.3.0).

## 1. Documents: `bmad-facilitate` and Its Templates

In v7 there is **no standalone document skill**. `bmad-prd`, `bmad-product-brief`, `bmad-prfaq`, `bmad-ux`, and `bmad-architecture` were removed; every planning, UX, and architecture document is a **template** that `bmad-facilitate` coaches. Its description says "Use when invoked by skill name only" — in practice you talk to the persona (Mary, John, Sally, Winston, Nadia, Clio) and the persona runs it.

- **Modes:** `freeform` (default), `step-by-step`, `fast`; switch mid-run, wrap up anytime.
- **Runs:** create, update, validate, or headless.
- **Output:** `<id>-<slug>.md` in its own run folder, any companion files the template defines, and an optional self-contained HTML view (`view: offer` / `always`; six Method templates always build it).
- **Assumptions** are tagged inline as `[ASSUMPTION: ...]`; state is kept in the draft itself (no memlog).
- **Team changes** go through `bmad-customize` as template extensions in `_bmad/custom/facilitate-templates/`; document settings in `_bmad/custom/bmad-facilitate.toml`.

### 1.1 The 35 Method templates (`bmod-method/doc-templates/`)

| Default coach | Templates |
|---|---|
| Mary (`bmad-agent-analyst`) | `opportunity`, `prfaq`, `brief`, `business-case`, `narrative`, `brd`; shared with John: `experiment`, `charter`; shared with Sally: `trigger-map` |
| John (`bmad-agent-pm`) | `prototype-plan`, `prd-program`, `prd`, `prd-epic`, `pitch`, `srs`, `launch` |
| Sally (`bmad-agent-ux-designer`) | `trigger-map`, `brand-identity`, `design-direction`, `ux-system`, `ux-epic`, `ux-quick`, `website-design`, `ux-audit` |
| Winston (`bmad-agent-architect`) | `arch-enterprise`, `arch-spine`, `arch-epic`, `solution-design`, `api-design`, `tech-evaluation`, `migration-plan`, `agent-readiness`, `production-readiness`, `decision-record`, `postmortem`, `security-review` |

The template set is unchanged in v7.3.0. Altitude cues: `prd-program` (program), `prd` (initiative: outcomes, guardrails, epic map, `CAP-N` Capabilities Matrix since v7.2), `prd-epic` (epic: numbered requirements); `ux-system` (initiative `DESIGN.md` + `EXPERIENCE.md`) vs `ux-epic` (epic flows) vs `ux-quick` (single flow); `arch-spine` (initiative) vs `arch-epic` (epic, against live code) vs `arch-enterprise` (several initiatives).

Founder ships 17 business templates (Nadia) and Creative ships 8 (Clio); see `ecosystem-modules.md`.

### 1.2 v6 → v7 for documents

| v6 | v7 |
|---|---|
| `bmad-product-brief` | Mary + `brief` |
| `bmad-prfaq` | Mary + `prfaq` |
| `bmad-prd` | John + `prd-program` / `prd` / `prd-epic` |
| `bmad-ux` (`DESIGN.md` + `EXPERIENCE.md`) | Sally + `ux-system` / `ux-epic` / `ux-quick` (companions `DESIGN.md`, `EXPERIENCE.md`, `BRAND.md`) |
| `bmad-architecture` (spine) | Winston + `arch-spine` / `arch-epic` / `arch-enterprise` |
| `bmad-spec` (`SPEC.md` + `stories.yaml`) | Sofia writes the initiative or epic **ticket**; no separate spec file |

## 2. Clarify Tools

| Skill | Use it when | Writes |
|---|---|---|
| `bmad-forge-idea` | Pressure-test a half-formed idea with contrasting personas, one question at a time, until you can act on it or drop it | `forge-<slug>/forge-<slug>.md` (+ `forge-report.html`) |
| `bmad-brainstorming` | "Help me brainstorm / ideate": a human-led session that opens with a named creative technique and one question | `brainstorm-<topic>/ideas.md`; `brainstorm.html` only on request |
| `bmad-deep-recon` | Cited answers to specific questions from a repository and its git history, local documents and datasets, or the web | `research-<topic>/research-<topic>.md` + `claims.md` |
| `bmad-distill` | Condense a whole transcript, thread, memo, report, or a collection into cited notes, conclusions first | Notes in `{output_folder}/notes/` (or the caller's folder); external source copies in `{output_folder}/distill-sources/` |

**`bmad-brainstorming` (v7.3.0).** Give it a topic and it skips the setup menus: lead the session yourself, trade ideas with a creative partner, or ask for ideas. The finalized `ideas.md` opens with a line-numbered table of contents and a summary of the chosen direction and why it fits, so the next agent can jump to constraints, open questions, or the attributed discussion.

**`bmad-deep-recon` (v7.3.0).** Three source tracks, alone or mixed: **codebase** (a pinned git commit; citations `path:line (symbol) @ sha`, `why` questions traced through history, historical ADRs only with the user's approval), **local corpus** (books, document folders, reports, datasets with reproducible queries; `corpus-index` lists files first), and **web** (freshness windows and two-source verification). Overlays: `Draft` (a prompt for an external deep-research tool, exported in `brief.md`), `Select` (a cited comparison matrix with no winner declared), `Refresh` / `Deepen` (update an existing report). Reports state verified facts, contradictions, and open questions, never recommendations. Effort presets `quick`, `standard`, `deep` (`workflow.preset`). Every run folder has `brief.md`, `digests/`, the report, and `claims.md`. v7.2.1's type packs (`market`, `domain`, `technical` …) are gone; ask in plain words ("market research", "competitor research", "literature review").

**`bmad-distill` (new in v7.3.0, replaces `bmad-ingest`).** The lead states the conclusions; each heading gives a supporting takeaway; every numbered point links back to the original passage. Mixed sources put decisions and open actions first; you can ask for an overview, one note per source, or both. In-project sources stay in place. Settings through `bmad-customize`: `sources_folder`, `notes_folder`, `purpose`, `mode`, `size_threshold_kb`, `subagents` (`none`, `low`, `normal`, `high`). The ingest templates (`meeting`, `thread`, `voice-memo` …) are not part of it.

**Which input tool:** `bmad-shard-pro` keeps every word and makes a long document navigable; `bmad-distill` summarizes a whole source; `bmad-deep-recon` investigates specific questions and verifies them.

## 3. Advanced Elicitation and Party Mode

**`bmad-advanced-elicitation` (`AE`).** Runs only when named: "advanced elicitation", `bmad-advanced-elicitation`, or the command **`AE`** after an answer (v7.3.0). In the default **Scene** mode two familiar characters play out a consequence you may have missed, and AE proposes an improvement in the same reply. `AE direct` returns the revision without dialogue; `AE show me` (or `AE scene`) forces Scene for one turn; `AE 3` tries three approaches (`AE 3 direct` returns one combined revision); "AE, what can I try?" browses method categories. For a full review, point it at a document or section; it picks three challenges by default and uses independent readers when available. You can name a method (pre-mortem, first principles, inversion, red team, steelman, Socratic questioning …). Saved reviews land in `elicitation-<topic>/`. Team defaults through `bmad-customize` (`persistent_facts`, `default_mode`, method lists).

**`bmad-party-mode`** brings installed agents or custom personas into one discussion. Modes: `session` (default — one mind voices every persona inline), `subagent` (opt-in, for personas needing long independent research), `agent-team` (persistent team, **Claude Code only**; elsewhere falls back to `session`). The v6 `auto` mode is gone. Optional memory (`memory.md`) and HTML keepsake (`party-<slug>/`). Founder adds a five-investor Pitch Room; Creative adds three rooms. Since v7.3.0 personas show chat icons (configurable, or "no icons this session").

## 4. `bmad-review` — Lenses on Anything

Reviews a diff, branch, file, or document through one or more independent lenses and reports triaged findings; it leaves fixes to you. Runs only when the user actually says "review" (or another skill names it).

| Lens code | Applies to | Looks for |
|---|---|---|
| `adversarial` | Anything | Missing edge handling, broken assumptions, unstated failure paths |
| `edge-case-hunter` | Anything | Branches, boundaries, nulls, concurrency, error states |
| `verification-gap` | Code | Changed behavior that could regress without a test catching it |
| `structure` | Documents | Cuts, merges, reordering, tightening |
| `prose` | Documents | Copy-editing; runs `after = "structure"` |

Who calls it: `bmad-facilitate` runs `structure` and `prose` during finalize on thorough runs. v7.2.0 added ASD-STE100 calibration. Amelia's built-in review and `bmad-code-review` use their own review levels, not `bmad-review`.

## 5. `bmad-code-review` — Standalone Code Review

Rewritten in v7.3.0. Use it on a PR, a branch, a commit or range, staged or uncommitted changes, a diff file, a ticket or result file, or existing code with no diff. Pass the intent (spec, ticket, PR description) when there is one.

- **Three modes:** *Code Change* (branch, commit, range, staged, working changes, a ticket or `*-result.md` / `*-plan.md` baseline), *Pull Request* (checks out the exact PR revision in a temporary git worktree when you are on another commit or have local edits; rechecks open threads after fixes; previews comments before posting), *Existing Code Audit* (files, a directory, a service slice, or the whole repository; large audits run as a resumable campaign in `code-review-<slug>/campaign-manifest.md`).
- **Levels:** `low` (two inline passes over the target and its direct dependencies), `medium` (default: fresh reviewers, callers and dependencies traced two steps out, sibling implementations checked), `high` (parallel angles on enclosing flow, cross-file history, verification gaps, intent alignment, standards and PR threads, plus security or concurrency when relevant, then a final pass). `quick` = `medium`, `thorough` = `high`; there is no `none`. `review_model` can route delegated reviewers to another model or CLI. Teams extend `medium_lenses` / `high_lenses`.
- **Triage** verifies each finding against the code and tests, groups by root cause, and routes it to **patch**, **defer**, or **decision needed**. Findings go under a dated `### <date>` block in `## Code Review` of the result file or plan; every `defer` goes to `deferred-work.md`. **It never changes a ticket's status.**
- **Fixes:** `workflow.fixes = "apply"` (default) fixes confirmed patches and re-verifies; `handoff` (`no-code`, `read-only`, `report`) keeps code untouched and emits a handoff block. **CI / bots:** `workflow.interactive = false`; unattended runs without an explicit fix request should also use `handoff`.
- Another pass on a built story: rerun the review incrementally, or hand the result file back to Amelia.

## 6. `bmad-walkthrough` — Guided Human Review

"Guide a human review of a commit, PR, file, or directory. Use when invoked by name." A guided block review: it walks the change block by block at the user's pace, with customizable `[[workflow.moves]]`, **Demo** and **Draw** moves, and an up-front whole-change diagram for larger changes. Writes to `walkthrough-<slug>/`. Customization keys: `on_activation`, `on_block_activation`, `on_block_complete`, `on_complete`, `persistent_facts`. It replaces v6's `bmad-checkpoint-preview`. Amelia's `WALKTHROUGH` code hands off to it.

## 7. `bmad-retrospective` — Learn From Finished Work

v7.3.0 widened it: it takes the current session (the interactive default), a story, a branch or PR, a oneshot epic, a `tickets.toml` epic, or the whole project, with or without git and with or without a ticket tree. It turns recent friction into proposed improvements — automated checks, `REVIEW.md`, `CONTRIBUTING.md`, `TESTING.md`, `GLOSSARY.md`, a lean `AGENTS.md`, navigation, tooling — and applies only what the user approves.

- **For a ticket-tree epic** it reads the tree with `tickets.py status` and writes `epic-<slug>-retrospective.md` beside the epic file with frontmatter `epic`, `date`, `verdict` (`accepted` / `accepted-with-open-items` / `rejected`), `criteria` (`declared` / `profiled`), `headless`. Unfinished tickets force a machine verdict of `rejected`; a person can override interactively.
- It does not edit the epic, story, or result files, never calls `tickets.py mark`, and does not close the epic — closing is Sofia's closure check, confirmed by the user. It no longer writes ADRs (v7.2.1 did).
- `-H` / `--headless` needs an explicit scope, proposes only, and records assumptions.
- Party Mode joins only when the user asks to discuss findings as a team. Amelia's `RETRO` code hands off to it.

## 8. Testing Finished Work: Amelia's `TEST`

`bmad-qa-generate-e2e-tests` was **retired in v7.3.0**. Its job moved to Amelia's `TEST` action (`bmad-agent-dev`): black-box E2E, API, or browser regression tests for features that already work, through public UI locators or public APIs, without changing product code. Details and the TEA comparison: `tea-module.md`.

## 9. Long Documents: `bmad-shard-pro`

Makes long documents (large PRDs, manuals, specs) easy for agents to navigate: keep intact, add a line-numbered contents table, or split losslessly into a map plus shards verified by script, with the frozen original in `.source/`. Replaces v6's `bmad-shard-doc`. Since v7.3.0 it has its own `customize.toml`.

## 10. Quick Chooser

| Want | Skill |
|---|---|
| Write or update a PRD / brief / UX / architecture document | The persona (John, Mary, Sally, Winston) → `bmad-facilitate` |
| Turn a document or notes into tickets | Sofia (`SPEC`, `TICKETS`) |
| Test an idea before committing | `bmad-forge-idea` |
| Lots of ideas fast | `bmad-brainstorming` |
| Cited answers, external, on the repo, or from local files | `bmad-deep-recon` |
| A meeting, thread, or report into notes | `bmad-distill` |
| A second look at the last answer | `AE` (`bmad-advanced-elicitation`) |
| Several viewpoints | `bmad-party-mode` |
| Review a document or diff, report only | `bmad-review` |
| Review code and fix clear findings | `bmad-code-review` |
| Add E2E / API tests to finished work | Amelia `TEST` |
| Walk a human through a change | `bmad-walkthrough` |
| Judge a finished epic, or improve checks from recent work | `bmad-retrospective` |
