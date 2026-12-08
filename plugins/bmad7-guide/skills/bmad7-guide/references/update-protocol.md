# bmad7-guide Update Protocol

This file defines how `bmad7-guide` checks the upstream BMad-Method version and refreshes its reference files. It covers the **v7 line only**; `bmad-guide` covers v6.12.

## Passive Version Detection

1. Read `current_version` in `SKILL.md`.
2. Resolve the newest upstream **7.x** release:

| Priority | Method | Query |
|----------|--------|-------|
| 1 | GitHub releases | `gh release list -R bmad-code-org/BMAD-METHOD` (or the releases page): highest non-draft, non-prerelease tag matching `v7.*` |
| 2 | npm registry | `https://registry.npmjs.org/bmad-method`: highest key under `versions` that starts with `7.` |
| 3 | Web search | `BMAD-METHOD v7 release bmad-code-org` |

   The npm package `bmad-method` is the **installer** (`repository`: `bmad-code-org/bmad-installer`), not the skills repository. Its versions usually match method tags but not always: npm has `7.0.0`, `7.1.0`, `7.2.0`, `7.2.1` and no `7.0.1`, while GitHub has a `v7.0.1` tag. Use npm only as a fallback hint; never as the source of a snapshot.

3. Compare:
   - Same version: continue silently.
   - Newer 7.x: show a one-time update hint.
   - Only a newer major (8.x or later) or only 6.x found: no hint. A new major line is a new guide, not an update.
   - Detection failure: continue silently.

The guide must never block normal help because version detection failed.

## Manual Update Command

Triggered by `*update` or `*update --force`.

### Phase 0: Install Type (write gate)

Decide **before anything else** whether this copy of the guide may be written.

This guide is a **plugin install** when its own skill folder (the folder holding this `SKILL.md`) sits inside a plugin cache. Signals, any one is enough:

| Runtime | Signal |
|---|---|
| Claude Code | The skill folder path contains `/plugins/cache/` under `${CLAUDE_CODE_PLUGIN_CACHE_DIR:-${CLAUDE_CONFIG_DIR:-~/.claude}/plugins}` (layout `cache/<marketplace>/<plugin>/<version>/skills/bmad7-guide/`), or `installed_plugins.json` there lists an `installPath` that contains the skill folder |
| Codex | The skill folder path is under `${CODEX_HOME:-~/.codex}/plugins/cache/<marketplace>/<plugin>/<version>/` |
| Any | Two levels above the skill folder (the plugin root) there is `.claude-plugin/plugin.json` or `.codex-plugin/plugin.json` |

Compare paths after normalizing separators (`\` → `/`) and case on Windows. If the install type cannot be decided, treat it as a plugin install.

**Plugin install → read-only `*update`.** Run Phases 1–2 and the diff part of Phase 3, then stop and report:

- the resolved upstream tag and commit, and the guide version in this plugin;
- which reference files would change and why (a short diff summary per file: new or renamed skills, changed statuses, changed paths);
- how to update instead: the plugin cache is owned by the plugin manager and is overwritten on the next plugin update, so editing it in place is lost and can be refused. Update the plugin through the tool's plugin manager (Claude Code: `/plugin`, the marketplace that provides `bmad7-guide`; Codex: `/plugins`), or install the guide from its zip to a user skills folder and run `*update` there.

**Write nothing** in a plugin install: no reference file, no `SKILL.md`, no backup copy inside the cache.

**Manual install** (a skills folder such as `~/.claude/skills/bmad7-guide/`, `~/.agents/skills/bmad7-guide/`, `~/.gemini/config/skills/bmad7-guide/`) or **versioned repo package** (`BMad-Guide-Skill/bmad7-guide-v{version}/`) → continue with full writes, under Safety Rules.

### Phase 1: Version Resolution

1. Detect `--force`.
2. Resolve the newest 7.x release through the fallback chain.
3. If detection fails and not force mode, stop with a clear network / version-resolution error.
4. If the version matches and not force mode, say the guide is current.
5. **Major gate, both directions.** Stop and report instead of regenerating when the resolved target is not a 7.x release:
   - **8.x or later** → the target is a new major line; this guide's layout and claims assume v7. Report it; a new guide (for example `bmad8-guide`) is a separate decision.
   - **6.x or lower** → wrong line; v6.12 is `bmad-guide`'s job. Never downgrade this guide.
   - A tag clone whose `skills/*/bmod-*/bmod.toml` `[bmod] version` does not start with `7.` → same stop, whatever the tag name says.
6. Otherwise continue.

### Phase 2: Source Snapshot

**Read the release tag, never `main`.** `main` carries unreleased work. Clone to a temporary directory **outside** this repository and outside any skills folder:

```bash
git clone --depth 1 --branch v{version} https://github.com/bmad-code-org/BMAD-METHOD.git <temp-dir>
git -C <temp-dir> rev-parse "v{version}^{commit}"   # dereferenced commit SHA — record this one
git -C <temp-dir> rev-parse HEAD                    # equals the commit SHA in a tag clone
git -C <temp-dir> rev-parse "v{version}"            # annotated tag object SHA (not the commit)
```

For v7.2.1: commit `5b9138e610fb5f9d16e302b4be3f5f031f440864`, tag object `1ef2d16b11a1e67d5f525fc48ad4fb82debf9cfb`.

Record: resolved tag, commit SHA, the `[bmod] version` of `skills/core-tools/bmod-core-tools/bmod.toml`, `skills/method/bmod-method/bmod.toml`, `skills/toolsmith/bmod-toolsmith/bmod.toml`, and the `CHANGELOG.md` sections of every 7.x release since `current_version`. Prefer `CHANGELOG.md` to GitHub release notes: it is in the tag and carries the same text (checked for v7.2.1). Both are **claims**: confirm them against shipped files (for example the v7.0.0 notes announce Shortcut tracker support that the v7.2.1 tag does not ship).

There is no `package.json` in the v7 repository; the version marker is `[bmod] version` in each module record.

> Environment note: on Windows, sandboxed shells have been observed to report `exit 0` on a clone while writing nothing. Check the snapshot is non-empty before trusting it.

### Phase 3: Reference Regeneration

All paths are relative to the snapshot root and were checked against tag `v7.2.1`. `_bmad/…` paths are runtime paths inside an installed project, never snapshot paths — do not report them missing.

| Guide File | Upstream Sources |
|------------|------------------|
| `SKILL.md` | `skills/*/bmod-*/bmod.toml` (`version`, `skills`), single-skill module `bmod.toml` (`skills/founder/…`, `skills/creative/…`), every `skills/**/SKILL.md` frontmatter (names in `description`), `docs/reference/skills-and-agents.md` (persona roster), `docs/start/install-bmad.md` (prerequisites) |
| `workflow-map.md` | `docs/start/how-bmad-works.md`, `docs/reference/skills-and-agents.md`, `skills/method/bmad-agent-*/customize.toml` (menu codes), `docs/build/build-a-change.md`, `docs/build/review-a-change.md`, `skills/method/bmad-build*/customize.toml` (`route`, `review`, lens ids), `skills/method/bmad-build/step-01-clarify-and-route.md` (plan path), `docs/reference/autonomous-loop-contract.md`, release notes |
| `ticket-tree.md` | `docs/reference/ticket-tree.md`, `tools/ticket-tree-rules.md`, `docs/reference/map-your-tracker.md`, `skills/method/bmad-agent-po/config/*.toml`, `skills/method/bmad-agent-po/assets/`, `skills/method/bmod-method/bmod.toml` (`scripts`), `skills/method/bmod-method/doc-templates/guidance-method.md` (EARS) |
| `v6-to-v7-migration.md` | All `retired.toml` files (`find skills -name retired.toml`; five in v7.2.1), `skills/method/bmod-method/migration-*.toml`, `skills/core-tools/bmad/scripts/migrate_v6.py` (`LEGACY_LEFTOVERS`, `V6_KEYS`, `RETIRED_CUSTOM_KEYS`, `MOVED_CUSTOM_KEYS`), `skills/core-tools/bmad/references/setup.md`, `skills/core-tools/bmad/references/migrate.md`, release notes § Breaking |
| `supplementary-workflows.md` | `docs/reference/document-templates.md`, `skills/method/bmod-method/doc-templates/`, `skills/core-tools/*/SKILL.md`, `skills/core-tools/bmad-review/customize.toml` (lens codes), `skills/method/bmad-code-review/customize.toml`, `skills/core-tools/bmad-deep-recon/types/`, `skills/core-tools/bmad-party-mode/customize.toml` (modes), `docs/build/*.md`, `docs/learn/*.md`, `docs/reference/ingest-templates.md` |
| `ecosystem-modules.md` | `skills/core-tools/bmad/assets/modules.toml` (**module catalog: single source of truth**), `bmod.toml` records, `docs/start/install-bmad.md`, `docs/reference/skills-and-agents.md` § Where Skills Live, `docs/reference/configuration.md`, `docs/customize/add-modules.md` |
| `brownfield.md` | `docs/existing-codebases/*.md`, `docs/scenarios/change-an-existing-codebase.md`, `skills/method/bmad-project-context/SKILL.md`, `docs/reference/configuration.md` (worktrees, workspaces) |
| `tea-module.md` | `docs/build/test-completed-work.md` (the only main-repo page naming TEA skill IDs), `modules.toml` (`tea`), `docs/start/install-bmad.md`. TEA's own repo is outside the snapshot: mark anything sourced only from it as unverified |
| `ct-routing.md` | The same sources as `workflow-map.md` and `ticket-tree.md`, plus the CT `bmad7` adapter. **Keep its H2 titles unchanged**; CT's `routing.reference` points at them |
| `diagrams.md` | Internal rules; follows the names settled above and must be re-checked every update |
| `update-protocol.md` | This protocol; update it when upstream layout or release practice changes |

#### Source-selection rules

1. **Skill existence comes from the module records and `SKILL.md` files, not the docs.** A docs page can lag a rename. A name counts as live only if a `skills/**/SKILL.md` has it as `name:` (excluding `bmod-*` metadata skills, which say "Never invoke this skill", and sample skills under `shapes/…/assets/`).
2. **Retirement comes from `retired.toml`.** Find them all with `find skills -name retired.toml`; single-skill modules keep theirs beside the skill, not in a `bmod-*` folder.
3. **Release notes are claims; shipped files are evidence.** When they disagree, follow the shipped file and say so.
4. **Menu codes come from each agent's `customize.toml`.** John, Sally, and Winston have none in v7.2.1.
5. **The module list comes from `modules.toml`**, which also gives external modules' tier and repository.
6. **Prefer `CHANGELOG.md` to GitHub release notes**: in-repo, tag-pinned, same text.

### Phase 4: Merge Policy

- Keep the guide concise and navigational; do not paste whole upstream skills.
- Use upstream names exactly for skill IDs, template IDs, statuses, paths, keys, and commands. Upstream is English-only; do not translate names.
- Preserve the Traditional Chinese answering style.
- Mark retired names as retired with their replacement; v7 has no shims.
- Keep `ct-routing.md` H2 titles stable.
- Update `current_version`, title, description, and the key-changes table in `workflow-map.md` § 11.
- Never upgrade an unverified claim into a fact. External modules (TEA, BMad Loop, GDS) and anything from `main` carry an explicit "not verified against the tag" note.

### Phase 5: Verification

Run at minimum:

```bash
git diff --check -- BMad-Guide-Skill
```

**Name check** (script, not eyeballing): extract every live skill name (rule 1) and every `retired.toml` entry from the snapshot, then every `bmad-*` / `bmod-*` token in the guide. Every guide token must be live, or retired **and** described as retired/removed/renamed in its sentence, or an external-module name explicitly marked as such. Every live, user-visible skill must appear in the guide at least once; list any omission with a reason.

**Retired-name sweep** — over the whole guide tree:

```powershell
Select-String -Path BMad-Guide-Skill/bmad7-guide-v{version}/**/*.md -Pattern 'bmad-help|bmad-spec|bmad-prd|bmad-ux|bmad-architecture|bmad-product-brief|bmad-prfaq|bmad-sprint-planning|bmad-sprint-status|bmad-create-epics-and-stories|bmad-correct-course|bmad-create-story|bmad-dev-story|bmad-quick-dev|bmad-dev-auto|bmad-checkpoint-preview|bmad-document-project|bmad-generate-project-context|bmad-shard-doc|bmad-distillator|bmad-investigate|sprint-status\.yaml|stories\.yaml|baseline_commit|review_layers'
```

Each hit must sit in a sentence or table row that says the name is retired, removed, renamed, or a v6 artifact. A hit in a live routing sentence is a defect.

**Positive sweep:** confirm `built`, `tickets.py`, `bmad-agent-po`, `bmad-facilitate`, `bmad setup`, `retired.toml`, and `current_version: v{version}` appear where expected.

**File inventory and dot-paths:**

```powershell
Get-ChildItem BMad-Guide-Skill/bmad7-guide-v{version} -Recurse -File
Get-ChildItem BMad-Guide-Skill/bmad7-guide-v{version} -Recurse -Force | Where-Object { $_.Name -like '.*' }
```

### Phase 6: Output Summary

Report: version and commit used; install type (plugin → read-only); files created or updated (or, for a plugin install, the diff report); verification commands and results with per-hit verdicts; upstream contradictions and which source was followed; claims left unverified; any intentionally preserved dirty worktree state.

## Safety Rules

- Plugin install: write nothing (Phase 0).
- In a versioned repo package, write only under `BMad-Guide-Skill/bmad7-guide-v{version}/` unless the user explicitly asks to update an installed skill path.
- In a manual install, write only under the installed `bmad7-guide` folder.
- Never modify `bmad-guide` (v6), other skills, or global skill definitions without explicit authorization.
- Do not delete older versioned guide directories.
- Keep the upstream clone outside this repository and outside every skills folder.
- Back up an installed skill folder before overwriting it, **outside** the skills folders (for example `~/.claude/skill-backups/`): a backup with a `SKILL.md` inside a skills folder registers as a live skill.
- Exclude dot-paths (`.sonar/` and similar) from packaging and installation.
- If upstream lookup fails, stop or keep files unchanged rather than inventing a version.
