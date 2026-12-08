# Supplementary Workflows (v7)

> Written against upstream tag `v7.2.1`. Sources: `docs/reference/skills-and-agents.md`, `docs/reference/document-templates.md`, `docs/build/review-a-change.md`, `docs/build/walk-through-a-change.md`, `docs/learn/finish-an-epic.md`, `docs/customize/run-multi-agent-discussions.md`, each skill's `SKILL.md` and `customize.toml`, and the v7.0.0–v7.2.0 release notes.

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

Altitude cues: `prd-program` (program), `prd` (initiative: outcomes, guardrails, epic map, `CAP-N` Capabilities Matrix since v7.2), `prd-epic` (epic: numbered requirements); `ux-system` (initiative `DESIGN.md` + `EXPERIENCE.md`) vs `ux-epic` (epic flows) vs `ux-quick` (single flow); `arch-spine` (initiative) vs `arch-epic` (epic, against live code) vs `arch-enterprise` (several initiatives).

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
| `bmad-forge-idea` | Pressure-test a half-formed idea with contrasting personas, one question at a time, until you can act on it or drop it | `forge-report.html` + `forge-<slug>.md` |
| `bmad-brainstorming` | "Help me brainstorm / ideate": divergent session with structured techniques | `brainstorm.html`, optional `brainstorm-<topic>.md`, log `ideas.md` |
| `bmad-deep-recon` | Decision-grade research on a topic or on this repository | Cited `research-<topic>.md`, optional HTML briefing, `claims.md`, optional codebase decision records |
| `bmad-ingest` | Turn a transcript, thread, voice memo, or long document into a cited note | Original kept in `{output_folder}/raw/`; note in the caller's folder or `{output_folder}/notes/` |

**`bmad-deep-recon` details.** Type packs: `market`, `domain`, `technical`, `competitive`, `user-voice`, `academic-lit`. It can draft a research prompt for an external tool, process a finished report, run parallel web research, or analyze the codebase and its git history with a file line or commit cited for every claim (`claims.md`); builds can read those as evidence, and approved ADRs are written in concise STE100 prose.

**`bmad-ingest` templates.** Core Tools: `meeting`, `thread`, `voice-memo`, `document`, `one-on-one`. BMad Method adds `standup`, `retrospective`, `sprint-review`, `discovery-workshop`, `user-interview`. Teams add more under `_bmad/custom/ingest-templates/`.

## 3. Advanced Elicitation and Party Mode

**`bmad-advanced-elicitation`** starts only when named ("advanced elicitation", optionally a section or method). It names the target and its weak spots, runs three independent lenses in parallel, and returns one numbered revision list tagged by lens in the same turn — accept all, cherry-pick by number, rerun, or reject. Methods include pre-mortem, first principles, inversion, red team, steelman, Socratic questioning, assumption audit, stakeholder lens, subtraction (48 methods in 6 directions; 14 renamed in v7.0.0 with old names accepted as aliases). Team defaults through `bmad-customize` (`persistent_facts`, `default_methods`, `additional_methods`).

**`bmad-party-mode`** brings installed agents or custom personas into one discussion. Modes: `session` (default — one mind voices every persona inline), `subagent` (opt-in, for personas needing long independent research), `agent-team` (persistent team, **Claude Code only**; elsewhere falls back to `session`). The v6 `auto` mode is gone. Optional memory (`memory.md`) and HTML keepsake. Founder adds a five-investor Pitch Room; Creative adds three rooms.

## 4. `bmad-review` — Lenses on Anything

Reviews a diff, branch, file, or document through one or more independent lenses and reports triaged findings; it leaves fixes to you. Runs only when the user actually says "review" (or another skill names it).

| Lens code | Applies to | Looks for |
|---|---|---|
| `adversarial` | Anything | Missing edge handling, broken assumptions, unstated failure paths |
| `edge-case-hunter` | Anything | Branches, boundaries, nulls, concurrency, error states |
| `verification-gap` | Code | Changed behavior that could regress without a test catching it |
| `structure` | Documents | Cuts, merges, reordering, tightening |
| `prose` | Documents | Copy-editing; runs `after = "structure"` |

Who calls it: `bmad-retrospective` runs code lenses across an epic's diff; `bmad-facilitate` runs `structure` and `prose` during finalize on thorough runs. v7.2.0 added ASD-STE100 calibration. `bmad-build` and `bmad-code-review` use their own review layers, not `bmad-review`.

## 5. `bmad-code-review` — Standalone Code Review

Use it for anything outside one `bmad-build` run: a PR, another branch, a commit range, a file, or uncommitted changes. Pass the intent (spec, ticket, PR description) — without it the run is in **no-plan mode** and can only check the diff against itself.

- With no target, it scans the ticket tree for stories awaiting review. Given a ticket or plan, it diffs every commit since the build started and checks coverage against the ticket's `REQ`, `INV`, `OKR` IDs.
- All lenses review one unified diff file in parallel; triage verifies each finding at its location, assigns `low` / `medium` / `high`, and routes it to **patch** (one clear fix), **defer** (a real pre-existing bug; bugs introduced by this change are never deferred), or **decision needed**.
- Depth: `thorough` by default here (Blind Hunter, Edge Case Hunter, Verification Gap Reviewer, Intent Alignment Auditor); say `quick` to override.
- Findings are appended under a dated `## Code Review` block in the plan; every `defer` goes to `deferred-work.md`. **It never changes a ticket's status.**
- **CI / bots:** set `workflow.interactive = false` (or say "don't ask questions"); `no-code` (`workflow.fixes = "handoff"`) keeps it read-only and emits a Markdown fix handoff block.
- Another pass on a built story: hand `bmad-build` the plan (still `built`); stop when findings narrow to exotic edge cases. A third pass that still finds serious problems points upstream to weak design or requirements.

## 6. `bmad-walkthrough` — Guided Human Review

"Guide a human review of a commit, PR, file, or directory. Use when invoked by name." Rebuilt in v7.0.0 as a guided block review: it walks the change block by block at the user's pace, with customizable `[[workflow.moves]]`, **Demo** and **Draw** moves, and an up-front whole-change diagram for changes over 50 lines. Customization keys: `on_activation`, `on_block_activation`, `on_block_complete`, `on_complete`, `persistent_facts`. It replaces v6's `bmad-checkpoint-preview`.

## 7. `bmad-retrospective` — Judge a Finished Epic

Reviews a finished epic folder against the evidence it left: the epic file, each ticket's story file and plan, diffs (from `baseline_revision`), commits. It runs `tickets.py trace` and code lenses, checks shipped `REQ`, `INV`, `OKR` coverage, and writes `epic-<slug>-retrospective.md` beside the epic file with a `verdict` in frontmatter, plus action items. Outside the tree it writes only the decision records (ADRs) the user approves, in interactive runs. It does not edit the epic file and does not close the epic — closing is Sofia's closure check, confirmed by the user. Supports `-H` / `--headless`. v6's sprint mode is gone.

## 8. `bmad-qa-generate-e2e-tests`

Adds API and end-to-end tests for features that already work, following the project's existing test harness; not for unit tests on work in flight (the build writes those). Details and the TEA comparison: `tea-module.md`.

## 9. Long Documents: `bmad-shard-pro`

Makes long documents (large PRDs, manuals, specs) easy for agents to navigate: keep intact, add a line-numbered contents table, or split losslessly into a map plus shards verified by script, with the frozen original in `.source/`. Replaces v6's `bmad-shard-doc`. Keeping large planning specs sharded also speeds up reviews.

## 10. Quick Chooser

| Want | Skill |
|---|---|
| Write or update a PRD / brief / UX / architecture document | The persona (John, Mary, Sally, Winston) → `bmad-facilitate` |
| Turn a document or notes into tickets | Sofia (`SPEC`, `TICKETS`) |
| Test an idea before committing | `bmad-forge-idea` |
| Lots of ideas fast | `bmad-brainstorming` |
| Cited research, external or on the repo | `bmad-deep-recon` |
| A meeting or thread into notes | `bmad-ingest` |
| Critique a draft now | `bmad-advanced-elicitation` |
| Several viewpoints | `bmad-party-mode` |
| Review a document or diff, report only | `bmad-review` |
| Review code and fix clear findings | `bmad-code-review` |
| Walk a human through a change | `bmad-walkthrough` |
| Judge a finished epic | `bmad-retrospective` |
