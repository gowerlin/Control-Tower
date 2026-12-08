# BMad-Method v7 Diagram Templates

> Diagram rules for BMad-Method v7.2.1. Adapted from the `bmad-guide` v6.12.4 diagram rules: the SVG setup, clickable node pattern, and layout rules are unchanged; the color scheme moves from four phases to four activities and four altitudes. This file has no upstream source of its own: names, chains, and artifacts follow `workflow-map.md`, `ticket-tree.md`, and `supplementary-workflows.md`, and must be re-checked on every update (`update-protocol.md`, Phase 3). Upstream's own diagram (`docs/start/how-bmad-works.md`, "activity map") is the model for the activities layout.

## Color Conventions

| Element | Class | Usage |
|---------|-------|-------|
| Clarify | `c-teal` | Mary, `bmad-forge-idea`, `bmad-brainstorming`, `bmad-deep-recon`, `bmad-ingest` |
| Plan | `c-blue` | John, Sofia, Sally, Winston, `bmad-facilitate` templates |
| Build and verify | `c-coral` | Amelia, `bmad-build`, `bmad-build-auto`, `bmad-code-review`, `bmad-walkthrough`, `bmad-qa-generate-e2e-tests` |
| Learn and adjust | `c-purple` | `bmad-retrospective`, Sofia replan / close |
| Altitude: program | `c-indigo` | `program-<slug>/` |
| Altitude: initiative | `c-blue` (outline only, `fill="none"`) | `initiative-<slug>/` |
| Altitude: epic | `c-teal` (outline only) | `epic-<slug>/` |
| Altitude: story / bug / spike | `c-green` | Leaf files and plans |
| Status values | `c-amber` | `draft` … `built`, `done` |
| Anytime helpers | `c-gray` | `bmad`, `bmad-advanced-elicitation`, `bmad-party-mode`, `bmad-customize`, `bmad-project-context` |
| Review lenses | `c-slate` | `bmad-review` lenses, code-review lenses |
| External modules | `c-pink` | TEA, BMad Loop |
| Optional modules | `c-green` at opacity 0.7 | Toolsmith, Founder, Creative |
| Retired v6 name | `c-gray` at opacity 0.5, `stroke-dasharray="4 3"` | Old IDs shown only for recognition |

Two conventions to keep apart:

- Activities color **workflow nodes**; altitudes color **containers in the ticket tree**. When one diagram shows both, draw altitudes as outlined containers and activities as filled nodes.
- Retired names never get a live color. v7 has no shims, so a retired node never has a "still runs" edge.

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

The lifecycle overview. Four activity columns side by side (Clarify, Plan, Build and verify, Learn and adjust), all writing to one shared "project artifacts" band (ticket tree, plans, documents) that `bmad` reads to name the next step. Edges: Build loops to the next story; a blocked story or changed requirement goes to Learn and adjust; Learn and adjust returns to Plan. **Do not draw the activities as a forced left-to-right sequence** — upstream says they are not a sequence; mark the entry points (small fix → Build, rough idea → Clarify, mid-flight change → Learn and adjust).

### 2. Ticket Tree

Nested outlined containers: optional program → initiative → epic → story leaves, each container showing its `<type>-<slug>.md` and a `tickets/` folder with `tickets.toml`. Show a leaf's plan beside it. Mark `hitl` leaves with a person icon and draw `after` as a dashed arrow from the prerequisite. Use the room-booker example from upstream only as a pattern, with Traditional Chinese labels.

### 3. Status Lifecycle

A horizontal chain `draft → ready-for-dev → in-progress → in-review → built`, then a **visually separate** human gate `built ⇢ done` labeled `tickets.py mark`（人或編排者）. Side states: `blocked` (from `bmad-build-auto`, with a return arrow labeled `tickets.py mark <resume-status>`) and `dropped` (Sofia). Annotate the board states (`backlog`, `in-progress`, `review`, `done`). The gap between `built` and `done` is the point of the diagram; never draw a build arrow reaching `done`.

### 4. Build Routes

`bmad-build` with three steps (clarify and route → investigate → route decision), then two branches: `oneshot`（≤ 約 100 行，同一 session 實作） and `full`（完整計畫 → Checkpoint 1 → 子代理實作）. Both end in review → local commit → `built`. Side node: `deferred-work.md`. A second lane shows `bmad-build-auto` with its four terminal statuses.

### 5. Agent Roster

Six Method cards: **Mary** (Analyst), **John** (PM), **Sofia** (PO), **Sally** (UX), **Winston** (Architect), **Amelia** (Dev), plus **the BMad Agent** above them as the front door. Show menu codes only where they exist (Mary, Sofia, Amelia; `workflow-map.md` § 5). Optional-module cards (Smithy, Nadia, Clio) go in a dimmed row; TEA's Murat in `c-pink`.

### 6. Documents Through Facilitation

`bmad-facilitate` at the center; four coach cards around it with their template families (Mary: brief, PRFAQ, business case …; John: `prd-program` / `prd` / `prd-epic` …; Sally: `ux-system` / `ux-epic` …; Winston: `arch-spine` / `arch-epic` …). An arrow from the finished document to Sofia ("lift into the ticket"). Draw the removed v6 skills (`bmad-prd`, `bmad-ux`, `bmad-architecture`, `bmad-product-brief`, `bmad-prfaq`) as retired labels pointing at the right coach.

### 7. Review Map

Content type → reviewer. Code in a build → `bmad-build` review depth (`quick` / `thorough`); any diff or PR → `bmad-code-review` (four lenses, triage into patch / defer / decision needed, `## Code Review` in the plan); documents or named lenses → `bmad-review` (lens codes `adversarial`, `edge-case-hunter`, `verification-gap`, `structure`, `prose`; draw `prose` after `structure`).

### 8. Deep Recon Map

`bmad-deep-recon` at the center with: six type packs (`market`, `domain`, `technical`, `competitive`, `user-voice`, `academic-lit`); modes (draft a prompt for an external tool, process a finished report, run inline web research, research this repository and its git history); outputs `research-<topic>.md`, `claims.md`, optional HTML briefing and ADRs.

### 9. v6 → v7 Migration Map

Old ID (dimmed, dashed) → v7 node, with edge label **改名** (renamed: customization moves) or **移除→改用** (removed; guide's suggested replacement). No "shim" edge kind exists in v7. Add a separate artifact lane: `epics.md` + `sprint-status.yaml` → ticket tree, `stories.yaml` → `tickets.toml`, `_bmad/*/config.yaml` → `_bmad/config.toml` + `_bmad/custom/`. Full tables in `v6-to-v7-migration.md`; the diagram is an index, not a replacement.

### 10. Ecosystem Overview

Core Tools at the center (with `bmad`), Method as the main ring, Toolsmith / Founder / Creative as optional satellites, TEA and BMad Loop as external satellites in `c-pink`, GDS dimmed with the note "仍為 v6.12". Show the three install channels (installer, Skills CLI, plugins) as entry arrows.

### 11. Control Tower Layers

Four horizontal lanes (規劃、執行、審查、驗證) with the v7 skill per lane from `ct-routing.md`, and the status writeback arrow from the Tower to `tickets.py mark <ref> done` drawn outside the Worker box.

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
- Keep labels short, preferably five Traditional Chinese words or fewer; skill IDs, template IDs, and status values stay in their original form.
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
| `bmad-ingest` | 素材轉筆記 |
| `bmad-build` | 建置實作 |
| `bmad-build-auto` | 無人建置 |
| `bmad-code-review` | 程式審查 |
| `bmad-walkthrough` | 變更導覽 |
| `bmad-qa-generate-e2e-tests` | E2E 測試生成 |
| `bmad-retrospective` | Epic 回顧 |
| `bmad-project-context` | 專案脈絡 |
| `bmad-review` | 多鏡審查 |
| `bmad-advanced-elicitation` | 進階追問 |
| `bmad-party-mode` | 多角討論 |
| `bmad-customize` | 客製設定 |
| `bmad-shard-pro` | 長文切分 |
| `bmad-toolsmith` | Smithy 工具 |
| `bmad-eval` | Skill 評測 |

### Retired names, kept for recognition only

Draw these dimmed and dashed, with the arrow in the label.

| Retired skill | Label |
|---------------|-------|
| `bmad-help` | ◇改名 → BMad 總管 |
| `bmad-quick-dev` | ◇改名 → 建置實作 |
| `bmad-dev-auto` | ◇改名 → 無人建置 |
| `bmad-checkpoint-preview` | ◇改名 → 變更導覽 |
| `bmad-spec` | ◇移除 → Sofia 票證 |
| `bmad-sprint-planning` / `bmad-sprint-status` / `bmad-create-epics-and-stories` / `bmad-correct-course` | ◇移除 → Sofia 票證 |
| `bmad-prd` / `bmad-product-brief` / `bmad-prfaq` | ◇移除 → 文件引導（John／Mary） |
| `bmad-ux` / `bmad-architecture` | ◇移除 → 文件引導（Sally／Winston） |
| `bmad-create-story` / `bmad-dev-story` | ◇移除 → Sofia 票證＋建置實作 |
| `bmad-document-project` / `bmad-generate-project-context` | ◇移除 → 專案脈絡 |
| `bmad-shard-doc` / `bmad-index-docs` | ◇移除 → 長文切分 |
| `bmad-agent-builder` / `bmad-workflow-builder` / `bmad-module-builder` | ◇移除 → Smithy 工具 |
| `bmad-cis-*` | ◇移除 → Clio（Creative） |
