# Ecosystem, Installation, and Configuration (v7)

> Written against upstream tag `v7.3.0`. Sources: `docs/start/install-bmad.md`, `docs/reference/skills-and-agents.md`, `docs/reference/configuration.md`, `docs/customize/add-modules.md`, `docs/customize/adopt-bmad-across-a-team.md`, `skills/core-tools/bmad/assets/modules.toml` (official module catalog), the three `bmod-*/bmod.toml` records, `skills/core-tools/bmad/references/setup.md`, and `CHANGELOG.md` (v7.0.0–v7.3.0). External modules (TEA, BMad Loop, GDS) are **not** in this snapshot; anything about them comes only from the main repo's docs and catalog.

## 1. Modules

Every skills module requires `core-tools`; `method` is only needed for software delivery. Each module ships a record `bmod.toml` (`bmod-<code>/` or, for a single-skill module, inside that skill) with its version, skills, config questions, roster, routing, retired names, migrations, and scripts. The module catalog (`modules.toml`) is unchanged in v7.3.0.

| Module (code) | Ships | Notes |
|---|---|---|
| Core Tools (`core-tools`) | 11 skills: `bmad`, `bmad-advanced-elicitation`, `bmad-brainstorming`, `bmad-customize`, `bmad-deep-recon`, `bmad-distill`, `bmad-facilitate`, `bmad-forge-idea`, `bmad-party-mode`, `bmad-review`, `bmad-shard-pro` (+ record `bmod-core-tools`) | Always installed; `bmad` is required. v7.3.0: `bmad-distill` replaces the retired `bmad-ingest` |
| BMad Method (`method`) | 12 skills: six agents (`bmad-agent-analyst`, `bmad-agent-pm`, `bmad-agent-po`, `bmad-agent-ux-designer`, `bmad-agent-architect`, `bmad-agent-dev`) and `bmad-code-review`, `bmad-project-context`, `bmad-retrospective`, `bmad-walkthrough`, plus the deprecated `bmad-build`, `bmad-build-auto` (+ record `bmod-method`) | Declares scripts `tickets.py`, `frontmatter.py` (`spec_lint.py` removed in v7.3.0); 35 document templates. v7.3.0: `bmad-qa-generate-e2e-tests` retired (Amelia's `TEST`) |
| Toolsmith (`toolsmith`) | Smithy `bmad-toolsmith`, `bmad-eval` (+ record `bmod-toolsmith`) | Replaces BMad Builder |
| Founder (`founder`) | Nadia `bmad-founder-agent-advisor` (single-skill module) | 17 business templates, `founder_numbers.py`, Pitch Room |
| Creative (`creative`) | Clio `bmad-creative-agent-director` (single-skill module) | 8 creative templates; replaces CIS |
| Test Architect (`tea`) — external | Murat and "eight testing workflows" (catalog summary), catalog tier `partner` | Repo `bmad-code-org/bmad-method-test-architecture-enterprise`; see `tea-module.md` |
| BMAD Loop (`bmad-loop`) — external | Deterministic CLI/TUI orchestrator, catalog tier `experimental` | Picks the next ticket, launches fresh sessions in tmux/psmux, runs checks, commits; drives Claude, Codex, Gemini, Copilot, Antigravity, or OpenCode. The legacy `bmad-build-auto` contract is kept for it (`workflow-map.md` § 6.6) |
| Game Dev Studio (GDS) — external | — | **Still v6.12** ("v7 coming soon"); not in the v7 catalog |

Retired in v7: BMad Builder (now Toolsmith), CIS (`bmod-cis`, now Creative), and Web Bundles; see `v6-to-v7-migration.md` § 2.4. v6-era external modules that the v7 catalog (`modules.toml`) does not list are not covered by this guide.

### 1.1 Toolsmith — Smithy and `bmad-eval`

- **Smithy (`bmad-toolsmith`)** builds, reviews, and maintains BMad skills, agents (including memory agents), coached document templates, and modules (BMods); turns a prompt, a repeated correction, or session logs into a skill; migrates old modules. Since v7.3.0 he first checks whether an existing skill, template, or setting already does the job, agrees on one plan, and tries the draft on a real request and a boundary case. New memory agents ask before saving, load notes on demand, and let you trace, correct, or erase a saved fact.
- **`bmad-eval`** designs and runs skill evals and compares behavior: trigger accuracy and routing collisions, revisions, and (v7.3.0) customizations made with `bmad-customize` against team defaults in private copies. You approve the scenarios first, label anonymous examples and explain your choices in `judge.md`, and check grader agreement against your labels; reports keep planned, executed, graded, and verified trials apart.

### 1.2 Founder — Nadia, and Creative — Clio

- **Nadia** coaches the business side of a startup through `bmad-facilitate` (startup diagnostic, lean canvas, pricing, fundraising plan, pitch deck, investor update, board pack …), computes runway, unit economics, market sizing, and cap tables in Python, and keeps a business record in `modules.founder.record_folder` (default `company/`).
- **Clio** coaches voice-grounded talks, essays, scripts, stories, characters, worlds, decks, and non-code problem solving (`talk-script`, `presentation`, `story`, `character`, `world`, `design-thinking`, `problem-solve`, `innovation-play`), with a creative record in `modules.creative.record_folder` (default `creative/`) and an optional personal voice guide.

## 2. Three Ways to Install

Prerequisites: an AI coding tool that supports skills, `uv`, Node.js 22+, npm, Git.

### 2.1 The installer (recommended)

```bash
npx bmad-method                                              # interactive picker
npx bmad-method install -m method,creative -t claude-code,codex -y   # headless
```

A thin wrapper over the Skills CLI (published from `bmad-code-org/bmad-installer`): installs whole modules, always includes `core-tools`, resolves dependencies, and guards legacy v6 projects. Also `npx bmad-method update` and `npx bmad-method status`.

**Windows:** run `npx bmad-method` from PowerShell or cmd. From Git Bash the installer refuses with "This is Windows Node.js started from a WSL shell" (it takes a `PWD` that starts with `/` as a WSL shell). Use PowerShell / cmd, or install with the Skills CLI instead (§ 2.2). (Observed with the v7.2.1-era installer; not re-checked for v7.3.0.)

### 2.2 Skills CLI directly

```bash
npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools --skill '*'
npx skills add bmad-code-org/BMAD-METHOD/skills/method --skill '*'
npx skills add bmad-code-org/BMAD-METHOD/skills/toolsmith --skill '*'   # optional; also founder, creative
```

The CLI still asks which coding tool to install to. To pick individual skills, keep `bmad` and the record of each module you draw from (such as `bmod-core-tools` and `bmod-method`). Keep project and global scopes consistent across bundles. Pin a release with `#<tag>` (for example `npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools#<tag> --skill '*'`).

During install, the Skills CLI shows security ratings from three scanners; some BMad skills get Med or High Risk because they run Python from `_bmad/scripts/` with `uv run`, let `_bmad/custom/` add activation steps, read text others wrote (tickets, diffs), or suggest `npx skills add` for missing skills. Add only customizations you trust.

### 2.3 Native plugin marketplaces (`bmad-code-org/bmad-plugins`)

Install `bmad-core-tools` first, then any of `bmad-method`, `bmad-toolsmith`, `bmad-founder`, `bmad-creative`, `bmad-tea`, `bmad-loop` (`bmad-loop` needs both core-tools and method). No Node.js needed.

| Tool | How |
|---|---|
| Claude Code | `/plugin marketplace add bmad-code-org/bmad-plugins`, `/plugin install bmad-core-tools@bmad`, `/plugin install bmad-method@bmad`; slash commands are prefixed, for example `/bmad-core-tools:bmad setup` |
| Codex | `codex plugin marketplace add bmad-code-org/bmad-plugins`, then `/plugins` to install; start a new session |
| GitHub Copilot CLI | `copilot plugin marketplace add bmad-code-org/bmad-plugins`, `copilot plugin install bmad-core-tools@bmad` … |
| Qwen Code | `qwen extensions install bmad-code-org/bmad-plugins:bmad-core-tools` … |
| Cursor | Register `.cursor-plugin/marketplace.json` from `bmad-plugins`, or load a cloned plugin folder |
| Antigravity | `git clone --depth 1 https://github.com/bmad-code-org/bmad-plugins.git`, then `agy plugin install ./bmad-plugins/plugins/bmad` (the self-contained bundle: core-tools + method + toolsmith) |

Plugin installs update through the tool's plugin manager; then run `bmad setup` to refresh `_bmad/`. `bmad setup` never overwrites plugin-managed copies, and module removal never deletes them. The `bmad-plugins` repository is outside the snapshot; the commands above come from `docs/start/install-bmad.md`.

### 2.4 Where skills live (Skills CLI)

| Tool | Project skills folder |
|---|---|
| Claude Code | `.claude/skills/` |
| Cursor, Windsurf, Codex, Auggie, Amp, and most others | `.agents/skills/` |
| Cline | `.cline/skills/` |
| IBM Bob | `.bob/skills/` |
| Antigravity | `.agent/skills/` (singular) in the upstream docs; the Skills CLI 1.9.1 / 1.10.1 actually installs to `.agents/skills/` |
| AdaL | `.adal/skills/` |

`-g` installs to the user-level folder instead; the CLI prints the exact path. Each folder name is the skill ID. A user-global install works across scattered repos and worktrees; some harnesses (upstream names Antigravity) stop skill discovery at a repository's `.git` boundary, so skills placed only in a shared parent folder can be hidden inside a child repo. Control Tower note: CT has verified that Antigravity CLI reads `~/.gemini/config/skills/`, `~/.agents/skills/`, and a workspace `.agents/skills` — the folder the Skills CLI actually uses for Antigravity; whether Antigravity CLI runs the v7 execution skills from there is **not verified** (`ct-routing.md` § Not Verified Here).

## 3. `bmad setup`, Status, Update

- **First setup** (`/bmad setup` in the coding tool, once per project or once at a shared workspace root): writes `_bmad/` (config and helper scripts), shows one summary of each module's settings with proposed defaults, asks `monorepo` or `polyrepo` when Method is installed, then offers a short tour (and once, a star prompt with learning links, v7.1.0). Next suggested step: `bmad-project-context`; then hand a change to `bmad-agent-dev` or ask `bmad` where to start.
- **Status:** `/bmad status` — installed module versions, available updates, missing requirements, duplicate copies, retired skills, pinned installs.
- **Startup check:** `bmad` surfaces stale `_bmad/` scripts and newer module releases at startup (cached 24 hours), with per-version dismissal.
- **Update:** `/bmad setup` again (runs `npx skills update` when a newer version is available), or `npx bmad-method update`, then `/bmad setup`. Setup then asks new config questions, moves `_bmad/custom/` files of renamed skills, offers to remove retired skills, and checks whether a project migration applies. Its report lists `custom_not_renamed`, `custom_unused` (overrides of removed skills), and, new in v7.3.0, **`custom_incompatible`**: overrides with undeclared keys, invalid values, or parse errors that will halt a skill on its next run (for example a v7.2 `quick_lenses` table for `bmad-code-review`).
- **Upgrading from v7.2:** check review overrides before the first standalone code review, move settings of the deprecated `bmad-build*` to Amelia, and recreate overrides of the retired `bmad-ingest` for `bmad-distill` (`v6-to-v7-migration.md` § 5).
- **Modules:** ask `bmad` to list the catalog, add, or remove a module (dry-run preview first; `_bmad/custom/` preserved).

## 4. Configuration Layers

Central config, four layers in one repository (higher wins):

```text
1 (wins) _bmad/custom/config.user.toml          personal, gitignored
2        _bmad/custom/config.toml               team overrides, committed
3        _bmad/config.toml                      setup-owned project defaults, committed
4 (base) <module>/bmod.toml [bmod.config_defaults]
```

With an outer workspace `_bmad/` (shared parent folder, or `git config bmad.workspace <path>`), up to **seven** layers stack: repo personal > workspace personal > repo team > repo setup > workspace team > workspace setup > module defaults. `core.standalone = true` (or `--no-workspace`) isolates a repo. A linked git worktree without its own `_bmad/` uses the main checkout's, and reads the main checkout's `*.user.toml` read-only until it gets its own.

Main keys: `core.output_folder` (team; default `_bmad-output`), `core.project_name`, `core.active_initiative` (personal), `core.standalone`, `modules.method.repo_topology` (`monorepo` / `polyrepo`), `modules.core-tools.design_system`, `modules.founder.record_folder`, `modules.creative.record_folder`, `modules.creative.voice_guide`. `core.models`, `core.capabilities`, `core.tooling`, `core.knowledge_sources.<id>`, and `core.artifact_destinations.<id>` exist but are not prompted during setup while bundled skills adopt them; configure through `bmad-customize`. Artifact destinations default to `mode = "ask"`.

**Chat icons (v7.3.0).** The BMad Agent uses 👑; other speakers show a personal icon, followed by the active workflow's icon. They come from each skill's `agent.icon` or `workflow.icon`; an empty string hides one. Files, quotations, headless results, and exact outputs stay clean. Use text labels, or say "no icons this session".

## 5. Customization: Per-Skill Overrides and `rules.toml`

Every customizable skill ships a `customize.toml`. Never edit installed skill files; put sparse overrides under `_bmad/custom/`, merged in five layers:

```text
1 (wins) _bmad/custom/<skill>.user.toml   personal skill overrides, gitignored
2        _bmad/custom/rules.user.toml     personal cross-skill rules, gitignored
3        _bmad/custom/<skill>.toml        team skill overrides, committed
4        _bmad/custom/rules.toml          team cross-skill rules, committed
5 (base) <skill-dir>/customize.toml       shipped defaults
```

`rules.toml` (v7.1.0+) holds `[[rules]]` entries with a `match` glob (for example `bmad-*` or `bmad-agent-*`) and `[rules.agent]` / `[rules.workflow]` tables. Merging: scalars replace; tables merge by key; keyed arrays (by `code` or `id`) replace in place; other lists append. An override cannot delete a base list item, and an agent's name and title stay fixed. **The renderer halts on any key a skill's `customize.toml` does not declare** — keep overrides sparse. A single run can also take `--set workflow.<key>=<value>` (Amelia's `review`, `commit`, …).

**`bmad-customize`** covers four surfaces: per-skill overrides, cross-skill rules, central and module config overrides (`_bmad/custom/config*.toml`, never `_bmad/config.toml`), and facilitation templates. It shows the change before writing and validates the merged result (`resolve_config.py --check`, `resolve_customization.py --check`). Since v7.3.0 it also migrates overrides from a deprecated skill (for example `bmad-build` → `bmad-agent-dev`). To test whether an override actually helps, use `bmad-eval` (§ 1.1). Ask in plain English — directly, or through `bmad`.

## 6. Quick Answers

| Question | Answer |
|---|---|
| Do I still need Node.js? | For the installer and Skills CLI yes (22+); plugin installs do not need it. `uv` is always needed. |
| Where do outputs go? | `core.output_folder`, default `_bmad-output/`, inside the active initiative once one exists |
| Can v6 and v7 coexist in one project? | Not as a working setup: v7 reads none of the v6 config; "Clean up v6" removes the leftovers. Stay on v6 with `npx bmad-method@6 install`. |
| Which skill builds code now? | Amelia (`bmad-agent-dev`); `bmad-build` / `bmad-build-auto` are deprecated aliases |
| Where is the web-bundle (Gemini Gem / Custom GPT) version? | Removed in v7.0.0 |
| Are there Chinese docs? | No; v7 docs are English-only. This guide is the Chinese layer. |
