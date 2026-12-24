# BMad-Method v7 Diagram Templates

> Diagram rules for BMad-Method v7.3.0. Adapted from the `bmad-guide` v6.12.4 diagram rules: the SVG setup, clickable node pattern, and layout rules are unchanged; the color scheme moves from four phases to four activities and four altitudes. This file has no upstream source of its own: names, chains, and artifacts follow `workflow-map.md`, `ticket-tree.md`, and `supplementary-workflows.md`, and must be re-checked on every update (`update-protocol.md`, Phase 3). Upstream's own diagrams (`docs/start/how-bmad-works.md` "activity map"; since v7.3.0 also `build-run`, `plan-states`, `development-paths`, `v6-to-v7` under `docs-site/src/diagrams/`) are the model for the layouts.

## Color Conventions

| Element | Class | Usage |
|---------|-------|-------|
| Clarify | `c-teal` | Mary, `bmad-forge-idea`, `bmad-brainstorming`, `bmad-deep-recon`, `bmad-distill` |
| Plan | `c-blue` | John, Sofia, Sally, Winston, `bmad-facilitate` templates |
| Build and verify | `c-coral` | Amelia (`bmad-agent-dev`) and her actions, `bmad-code-review`, `bmad-walkthrough` |
| Learn and adjust | `c-purple` | `bmad-retrospective`, Sofia replan / close |
| Altitude: program | `c-indigo` | `program-<slug>/` |
| Altitude: initiative | `c-blue` (outline only, `fill="none"`) | `initiative-<slug>/` |
| Altitude: epic | `c-teal` (outline only) | `epic-<slug>/` |
| Altitude: story / bug / spike | `c-green` | Leaf files and result files |
| Status values | `c-amber` | `ready-for-dev` … `built`, `done` |
| Anytime helpers | `c-gray` | `bmad`, `bmad-advanced-elicitation` (`AE`), `bmad-party-mode`, `bmad-customize`, `bmad-project-context` |
| Review levels and lenses | `c-slate` | `none` / `low` / `medium` / `high`, `bmad-review` lenses, code-review angles |
| External modules | `c-pink` | TEA, BMad Loop |
| Optional modules | `c-green` at opacity 0.7 | Toolsmith, Founder, Creative |
| Deprecated name | `c-coral` at opacity 0.5, solid stroke, label 「已棄用」 | `bmad-build`, `bmad-build-auto` (still run by name) |
| Retired v6 name | `c-gray` at opacity 0.5, `stroke-dasharray="4 3"` | Old IDs shown only for recognition |

Three conventions to keep apart:

- Activities color **workflow nodes**; altitudes color **containers in the ticket tree**. When one diagram shows both, draw altitudes as outlined containers and activities as filled nodes.
- Retired names never get a live color. v7 has no shims, so a retired node never has a "still runs" edge.
- Deprecated names **do** still run: draw them dimmed but solid, with an arrow 「改用」 to Amelia. Never draw them as the main path.

## SVG Setup

```svg
<svg width="100%" viewBox="0 0 680 [H]">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  </marker>
</defs>
```

## Diagram Types

### 1. Activity Map

The lifecycle overview. Four activity columns side by side (Clarify, Plan, Build and verify, Learn and adjust), all writing to one shared "project artifacts" band (ticket tree, result files, documents) that `bmad` reads to name the next step. Edges: Build loops to the next story; a blocked story or changed requirement goes to Learn and adjust; Learn and adjust returns to Plan. **Do not draw the activities as a forced left-to-right sequence** — upstream says they are not a sequence; mark the entry points (small fix → Build, rough idea → Clarify, mid-flight change → Learn and adjust).

### 2. Ticket Tree

Nested outlined containers: optional program → initiative → epic → story leaves, each container showing its `<type>-<slug>.md` and a `tickets/` folder with `tickets.toml`. Show a leaf's result file (`story-<slug>-result.md`) beside it, and an optional `epic-<slug>-result.md` beside an orchestrated epic. Mark `hitl` leaves with a person icon and draw `after` as a dashed arrow from the prerequisite. Use the room-booker example from upstream only as a pattern, with Traditional Chinese labels.

### 3. Status Lifecycle

A horizontal chain `ready-for-dev → in-progress → built` (Amelia), with `draft` and `in-review` drawn small as 「舊版 Build」, then a **visually separate** human gate `built ⇢ done` labeled `tickets.py mark`（人或編排者）. Side states: `blocked` (from Amelia, with free-text `blocked_reason`, and a return arrow labeled `tickets.py mark <resume-status>`) and `dropped` (Sofia). Annotate the board states (`backlog`, `in-progress`, `review`, `done`). The gap between `built` and `done` is the point of the diagram; never draw a build arrow reaching `done`.

### 4. Amelia's Build

`bmad-agent-dev` at the left, input chips (sentence, issue, `spec-*.md`, ticket `2.3`, result file). Main lane `BUILD`: 偵察與就緒 → (no spec → 快速 spec `spec-<slug>.md` → 繼續精修／新 session／立即建置) → 實作與測試 → 驗證與審查（`review` 等級）→ result 檔 → `built` → 本機 commit（`workflow.commit`）. A second lane `auto`: the same steps, safety halts to `blocked`, a five-key JSON chip at the end. A third lane `ORCHESTRATE`: parent → depth-1 workers in worktrees → merger → integration review → `epic-<slug>-result.md`. Side chips for `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`. Draw `bmad-build` / `bmad-build-auto` once, dimmed (「已棄用」), with an arrow to Amelia; do not draw their `oneshot` / `full` routes as current.

### 5. Agent Roster

Six Method cards: **Mary** (Analyst), **John** (PM), **Sofia** (PO), **Sally** (UX), **Winston** (Architect), **Amelia** (Dev), plus **the BMad Agent** above them as the front door. Show menu codes only where they exist (Mary, Sofia, Amelia; `workflow-map.md` § 5); Amelia's card lists `BUILD`, `ORCHESTRATE`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST` and the hand-offs `REVIEW`, `WALKTHROUGH`, `RETRO`, `CUSTOMIZE`. Optional-module cards (Smithy, Nadia, Clio) go in a dimmed row; TEA's Murat in `c-pink`.

### 6. Documents Through Facilitation

`bmad-facilitate` at the center; four coach cards around it with their template families (Mary: brief, PRFAQ, business case …; John: `prd-program` / `prd` / `prd-epic` …; Sally: `ux-system` / `ux-epic` …; Winston: `arch-spine` / `arch-epic` …). An arrow from the finished document to Sofia ("lift into the ticket"). Draw the removed v6 skills (`bmad-prd`, `bmad-ux`, `bmad-architecture`, `bmad-product-brief`, `bmad-prfaq`) as retired labels pointing at the right coach.

### 7. Review Map

Two columns. Left: Amelia's built-in review, levels `none` / `low` / `medium`（預設）/ `high`, inside the build. Right: `bmad-code-review`, levels `low` / `medium`（預設）/ `high`, with three entry modes (變更、PR、既有程式稽核) and triage into patch / defer / decision needed, writing `## Code Review` into the result file. A third, smaller box: `bmad-review` for documents or named lenses (`adversarial`, `edge-case-hunter`, `verification-gap`, `structure`, `prose`; draw `prose` after `structure`). Note `quick` → `medium`, `thorough` → `high` as an alias chip.

### 8. Deep Recon Map

`bmad-deep-recon` at the center with three source tracks (codebase at a pinned commit, local corpus, web) that can be mixed; overlays `Draft`, `Select`, `Refresh` / `Deepen`; presets `quick` / `standard` / `deep`; outputs `research-<topic>.md`, `claims.md`, `brief.md`. Place `bmad-distill` (whole-source notes) and `bmad-shard-pro` (lossless split) beside it as the other two input tools.

### 9. v6 → v7 Migration Map

Old ID (dimmed, dashed) → v7 node, with edge label **改名** (renamed: customization moves) or **移除→改用** (removed; guide's suggested replacement). No "shim" edge kind exists in v7. The two deprecated names get a third edge kind, **棄用→改用** (still runs). Add a separate artifact lane: `epics.md` + `sprint-status.yaml` → ticket tree, `stories.yaml` → `tickets.toml`, `_bmad/*/config.yaml` → `_bmad/config.toml` + `_bmad/custom/`. Full tables in `v6-to-v7-migration.md`; the diagram is an index, not a replacement.

### 10. Ecosystem Overview

Core Tools at the center (with `bmad`), Method as the main ring, Toolsmith / Founder / Creative as optional satellites, TEA and BMad Loop as external satellites in `c-pink`, GDS dimmed with the note "仍為 v6.12". Show the three install channels (installer, Skills CLI, plugins) as entry arrows.

### 11. Control Tower Layers

Four horizontal lanes (規劃、執行、審查、驗證) with the v7 skill per lane from `ct-routing.md` (執行：Amelia, with the legacy `bmad-build` / `bmad-build-auto` as a dimmed chip), and the status writeback arrow from the Tower to `tickets.py mark <ref> done` drawn outside the Worker box.

## Clickable Node Pattern

```svg
<g class="node c-[color]" onclick="sendPrompt('介紹 [workflow] 的詳細流程')">
  <rect x="X" y="Y" width="W" height="52" rx="8" stroke-width="0.5"/>
  <text class="th" x="CX" y="CY-8" text-anchor="middle" dominant-baseline="central">Title</text>
  <text class="ts" x="CX" y="CY+10" text-anchor="middle" dominant-baseline="central">-> output</text>
</g>
```

## Layout Rules

- ViewBox width is 680; height is content height plus about 40px padding.
- Activity or lane containers: 600px wide, x=40, rx=16.
- Workflow nodes: 140-200px wide, 44-56px tall, rx=8.
- Use stable dimensions so labels and hover states cannot resize the layout.
- Dashed grouping containers use `stroke-dasharray="4 3"` and opacity 0.4-0.5.
- Title text class `th`: about 14px. Subtitle text class `ts`: about 12px.
- Keep labels short, preferably five Traditional Chinese words or fewer; skill IDs, template IDs, menu codes, and status values stay in their original form.
- All `sendPrompt()` calls should be in Traditional Chinese.
- Do not use diagrams to hide uncertainty; if routing depends on project state, show the decision node (or "問 `bmad`").

## Common Node Labels

### Current skills

| Skill | Label |
|-------|-------|
| `bmad` | BMad 總管 |
| `bmad-agent-analyst` | Mary 分析 |
| `bmad-agent-pm` | John 產品 |
| `bmad-agent-po` | Sofia 票證 |
| `bmad-agent-ux-designer` | Sally 體驗 |
| `bmad-agent-architect` | Winston 架構 |
| `bmad-agent-dev` | Amelia 開發 |
| `bmad-facilitate` | 文件引導 |
| `bmad-forge-idea` | 想法鍛造 |
| `bmad-brainstorming` | 腦力激盪 |
| `bmad-deep-recon` | 深度偵查 |
| `bmad-distill` | 素材提煉 |
| `bmad-code-review` | 程式審查 |
| `bmad-walkthrough` | 變更導覽 |
| `bmad-retrospective` | 回顧改進 |
| `bmad-project-context` | 專案脈絡 |
| `bmad-review` | 多鏡審查 |
| `bmad-advanced-elicitation` | 進階追問（AE） |
| `bmad-party-mode` | 多角討論 |
| `bmad-customize` | 客製設定 |
| `bmad-shard-pro` | 長文切分 |
| `bmad-toolsmith` | Smithy 工具 |
| `bmad-eval` | Skill 評測 |

Amelia's actions as sub-labels: `BUILD` 建置、`ORCHESTRATE` 編排、`DEBUG` 除錯、`REFACTOR` 重構、`SIMPLIFY` 精簡、`TEST` 黑箱測試.

### Deprecated names (still run)

Draw these dimmed but solid, labeled 「已棄用」.

| Deprecated skill | Label |
|---|---|
| `bmad-build` | ◇棄用 → Amelia 開發 |
| `bmad-build-auto` | ◇棄用 → Amelia（auto） |

### Retired names, kept for recognition only

Draw these dimmed and dashed, with the arrow in the label.

| Retired skill | Label |
|---------------|-------|
| `bmad-help` | ◇改名 → BMad 總管 |
| `bmad-checkpoint-preview` | ◇改名 → 變更導覽 |
| `bmad-quick-dev` / `bmad-dev-auto` | ◇移除 → Amelia 開發 |
| `bmad-qa-generate-e2e-tests` | ◇移除 → Amelia（TEST） |
| `bmad-ingest` / `bmad-distillator` | ◇移除 → 素材提煉 |
| `bmad-spec` | ◇移除 → Sofia 票證 |
| `bmad-sprint-planning` / `bmad-sprint-status` / `bmad-create-epics-and-stories` / `bmad-correct-course` | ◇移除 → Sofia 票證 |
| `bmad-prd` / `bmad-product-brief` / `bmad-prfaq` | ◇移除 → 文件引導（John／Mary） |
| `bmad-ux` / `bmad-architecture` | ◇移除 → 文件引導（Sally／Winston） |
| `bmad-create-story` / `bmad-dev-story` | ◇移除 → Sofia 票證＋Amelia 開發 |
| `bmad-document-project` / `bmad-generate-project-context` | ◇移除 → 專案脈絡 |
| `bmad-shard-doc` / `bmad-index-docs` | ◇移除 → 長文切分 |
| `bmad-agent-builder` / `bmad-workflow-builder` / `bmad-module-builder` | ◇移除 → Smithy 工具 |
| `bmad-cis-*` | ◇移除 → Clio（Creative） |
