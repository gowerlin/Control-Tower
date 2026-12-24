---
name: bmad7-guide
description: "Traditional Chinese learning guide for the BMad-Method v7 line (v7.3.0). Explains the four activities, the four altitudes and the ticket tree, Amelia's build and test actions, review effort, result files, the built-versus-done status rule, the v6-to-v7 migration map, and the stable sections Control Tower routes v7 work orders by. Use when the user wants to learn, compare, or look up BMad-Method v7 concepts, agents, artifacts, statuses, or retired and deprecated names. Covers bmad, bmad-agent-po (Sofia), bmad-agent-pm, bmad-agent-analyst, bmad-agent-architect, bmad-agent-ux-designer, bmad-agent-dev (Amelia), bmad-code-review, bmad-walkthrough, bmad-retrospective, bmad-project-context, bmad-facilitate, bmad-forge-idea, bmad-brainstorming, bmad-deep-recon, bmad-distill, bmad-review, bmad-advanced-elicitation, bmad-party-mode, bmad-customize, bmad-shard-pro, bmad-toolsmith, bmad-eval, the deprecated bmad-build and bmad-build-auto, tickets.py, TEA and BMad Loop. For a v6.12 project, use bmad-guide instead."
---

# BMad-Method v7 Learning Guide

> **current_version: v7.3.0**

A Traditional Chinese guide to the BMad-Method **v7 line** (upstream tag `v7.3.0`, commit `8ab4695d53138a554fb473030fd11cfb47c6dafc`). It teaches concepts, compares v7 with v6, and gives Control Tower (CT) stable section titles to route v7 work orders by. It can draw clickable SVG maps with `sendPrompt()`.

**It is not a second router.** In a project where v7 is installed, the upstream `bmad` skill (the BMad Agent) reads the real project state — installed modules, `_bmad/`, the ticket tree through `tickets.py` — and answers setup, status, update, migrate, and next-step questions more accurately than any static guide. This guide explains; `bmad` decides.

## When To Use

- User wants to learn how BMad-Method v7 works: the four activities (Clarify, Plan, Build and verify, Learn and adjust), the altitudes (story, epic, initiative, program), the ticket tree, result files, statuses.
- User names a v7 persona or skill: the BMad Agent (`bmad`), Mary (`bmad-agent-analyst`), John (`bmad-agent-pm`), Sofia (`bmad-agent-po`), Sally (`bmad-agent-ux-designer`), Winston (`bmad-agent-architect`), Amelia (`bmad-agent-dev`); optional modules Smithy (`bmad-toolsmith`), Nadia (`bmad-founder-agent-advisor`), Clio (`bmad-creative-agent-director`); TEA's Murat (external module).
- User asks how Amelia builds (`BUILD`, `ORCHESTRATE`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`), what `auto` mode does, what `review=none|low|medium|high` runs, what a `*-result.md` file holds, what `built` means, why a build never writes `done`, what `tickets.py next` / `status` / `trace` / `mark` do, or what EARS IDs (`E0X-REQ-xx`, `REQ-NN`, `CAP-N`, `INV-N`, `OKR-N`) are.
- User names `bmad-build` or `bmad-build-auto`: they are **deprecated** in v7.3.0 but still run when called by name; explain and point to Amelia (`workflow-map.md` § 6.6).
- User names a v6 skill or file (`bmad-help`, `bmad-spec`, `bmad-prd`, `bmad-ux`, `bmad-architecture`, `bmad-sprint-planning`, `bmad-create-story`, `sprint-status.yaml`, `stories.yaml`, `_bmad/bmm/config.yaml` …) or a name retired in v7.3.0 (`bmad-qa-generate-e2e-tests`, `bmad-ingest`) and wants the v7 equivalent. Read `references/v6-to-v7-migration.md`.
- User or Tower asks how CT maps v7 work to planning, execution, review, and verification layers. Read `references/ct-routing.md`.

Hand off instead of answering from this guide:

- **setup, status, update, repair, migrate, module add/remove, active initiative, "what should I run now" in a v7 project** → tell the user to ask the installed `bmad` skill (for example `/bmad setup`, `/bmad status`, `bmad migrate method`). Explain the concept if asked, but do not simulate its result.
- **The user is on v6.12** → see Startup Version Check, step 0.

## Startup Version Check

0. **Check which line the project is on — by looking, never by writing.** Signals:
   - v6: `_bmad/_config/manifest.yaml` exists in the project (the v6 installer writes it; the v7 installer uses it to detect v6 projects), and no `bmod-*` skill (`bmod-core-tools`, `bmod-method`) is in the agent's skill list or in the skills folders it loads.
   - v7: `bmod-core-tools` or `bmod-method` is installed (in the skill list, or a `bmod-*/bmod.toml` in a loaded skills folder such as `.claude/skills/`, `.agents/skills/`, `.agent/skills/`), or the plugin `bmad-core-tools` is installed.

   Results:
   - **v6 only** → say once: this guide covers the v7 line; for v6.12 use `bmad-guide` (if it is installed). Answer v6 questions only to contrast them with v7, and never present a v7 skill as available in that project. If the user wants to upgrade, point to `references/v6-to-v7-migration.md` and the installed `bmad` skill after v7 is installed; recommend backing up `_bmad/` and `_bmad-output/` first. Upstream says a v6.12.4 project can move straight to 7.3.
   - **Both** (v7 installed, v6 leftovers still present) → say the project looks half-migrated; `bmad setup` offers "Clean up v6" and `bmad migrate method` moves the artifacts.
   - **Neither can be checked** → skip silently.
1. Read the local `current_version` marker in this file.
2. Try to find the newest upstream **7.x** release (same major only):
   - Preferred: GitHub releases of `bmad-code-org/BMAD-METHOD`, highest tag matching `v7.*` that is not a draft or prerelease.
   - Fallback: npm `https://registry.npmjs.org/bmad-method`, highest `7.x` key under `versions`. This package is the installer (`bmad-code-org/bmad-installer`); its version usually, but not always, matches a method tag (there is no npm `7.0.1`). Treat it as a hint.
3. Compare:
   - Same version: continue silently.
   - Newer 7.x: show once: `bmad7-guide 知識庫版本 v{local}，上游 7.x 最新 v{remote}。輸入 *update 可更新知識庫。`
   - The newest release is 8.x or later, or only 6.x is found: say nothing about it here. Never suggest moving to another major line through `*update` (the protocol refuses it both ways).
   - Detection failure: degrade silently and continue.

The version check must never block the answer.

## Response Flow

1. Identify the topic and read the matching reference file(s).
2. Answer in Traditional Chinese, keeping skill IDs, file paths, statuses, commands, menu codes, and template IDs exactly as upstream writes them. Upstream v7 docs are English-only; do not invent Chinese names for skills or templates.
3. When a visual map helps, read `references/diagrams.md` and draw an SVG.
4. Make diagram nodes clickable with `sendPrompt('介紹 ...')`.
5. For practical questions, lead with the skill or persona, what it needs as input, what it writes, and where the result lands.
6. When the user names a retired or renamed skill, say so plainly, give the v7 replacement from `references/v6-to-v7-migration.md`, and say that v7 has **no forwarding shims**: the old name does not run. The two **deprecated** names are different: `bmad-build` and `bmad-build-auto` still run in v7.3.0 when called by name (upstream plans to turn them into shims that forward to Amelia, then remove them); recommend `bmad-agent-dev` for new work.

## Response Modes

### Learning Mode

For "what is X", "how does this work", "explain X":
- Start with a short concept explanation.
- Show where it sits among the four activities and which altitude it works at.
- Include common pitfalls and when not to use it.

### Practical Mode

For "how do I run X", "which skill writes Y":
- Lead with the exact skill ID or persona, and the menu code when one exists.
- Show input -> output -> status change.
- Say whether the step needs `bmad setup` first (almost every v7 skill renders through `_bmad/scripts/render_skill.py`).
- If the question is really "what should I do next in this project", hand off to `bmad` (see When To Use).

## Prerequisites Pointer

v7 needs an AI coding tool that supports skills, **`uv`** (it runs every bundled Python script and provisions Python itself), and **Node.js 22+, npm, and Git** for the installer, the Skills CLI, and builds. After installing the skills, **`bmad setup` must run once per project** (or once at a shared workspace root): it writes `_bmad/` with the config and helper scripts, and without it most skills halt. Install channels, plugins, and config layers are in `references/ecosystem-modules.md`.

## Diagram Conventions

- Activities: Clarify = `c-teal`, Plan = `c-blue`, Build and verify = `c-coral`, Learn and adjust = `c-purple`.
- Altitudes (ticket tree): program = `c-indigo`, initiative = `c-blue`, epic = `c-teal`, story = `c-green`.
- Anytime helpers (`bmad`, `bmad-advanced-elicitation`, `bmad-party-mode`, `bmad-customize`, `bmad-project-context`) = `c-gray`; review levels and lenses = `c-slate`; external modules (TEA, BMad Loop) = `c-pink`; status values = `c-amber`.
- Retired v6 names: dimmed, dashed, labeled with an arrow to the v7 node. Deprecated names (`bmad-build`, `bmad-build-auto`): dimmed but solid, labeled 「已棄用」.
- All visible labels in Traditional Chinese; clickable nodes use `onclick="sendPrompt('介紹 ...')"`.

## Reference File Routing

| File | Read when |
|------|-----------|
| `references/workflow-map.md` | Four activities, routes by situation, persona roster and menu codes, Amelia's actions (`BUILD`, `ORCHESTRATE`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`), `auto` mode, review effort, result files, status lifecycle (`built` vs `done`), artifact map, v7.0–v7.3.0 key changes |
| `references/ticket-tree.md` | Altitudes, folder layout, `tickets.toml` keys, result files and statuses, what is ready, `tickets.py` subcommands, locking and exit codes, repo store vs external tracker, EARS IDs, `tickets.py trace` |
| `references/v6-to-v7-migration.md` | User names a v6 skill, file, key, or menu code, or a name retired in v7.3.0; the five `retired.toml` lists; deprecated Build skills; `bmad migrate method`; YAML→TOML config; `sprint-status.yaml` / `stories.yaml` → ticket tree; customization keys that moved (including 7.2 → 7.3 review settings) |
| `references/supplementary-workflows.md` | `bmad-facilitate` templates (PRD, brief, PRFAQ, UX, architecture …), `bmad-forge-idea`, `bmad-brainstorming`, `bmad-deep-recon`, `bmad-distill`, `bmad-review`, `bmad-code-review`, `bmad-walkthrough`, `bmad-retrospective`, Amelia's `TEST`, Party Mode, Advanced Elicitation (`AE`), `bmad-shard-pro` |
| `references/ecosystem-modules.md` | Modules (core-tools, method, toolsmith, founder, creative, TEA, BMad Loop, GDS), install channels (installer, Skills CLI, plugins), where skills live, config layers, `rules.toml`, `bmad-customize`, chat icons |
| `references/brownfield.md` | Existing codebases, `bmad-project-context` and the lean `AGENTS.md`, `bmad-deep-recon` on a repo, Amelia's `DEBUG` / `REFACTOR`, worktrees and polyrepo workspaces |
| `references/tea-module.md` | Testing: Amelia's `TEST` vs TEA, ATDD, traceability |
| `references/ct-routing.md` | Control Tower `bmad7` adapter routing: layer → skill → section anchors, status mapping notes, CT-specific cautions |
| `references/diagrams.md` | Before drawing any SVG |
| `references/update-protocol.md` | `*update`, refreshing the knowledge base, or a version mismatch |

## Built-In Commands

| Command | Description |
|---------|-------------|
| `*update` | Refresh this guide to the newest upstream **7.x** release using `references/update-protocol.md`. In a plugin install it writes nothing and reports the differences instead. |
| `*update --force` | Re-read the upstream tag and regenerate references even when the version already matches (same write rules). |
