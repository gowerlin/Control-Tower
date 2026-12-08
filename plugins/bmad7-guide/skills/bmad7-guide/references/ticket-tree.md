# The v7 Ticket Tree

> Written against upstream tag `v7.2.1`. Sources: `docs/reference/ticket-tree.md`, `tools/ticket-tree-rules.md`, `docs/reference/autonomous-loop-contract.md`, `docs/reference/map-your-tracker.md`, `skills/method/bmad-agent-po/` (`config/`, `assets/`), `skills/method/bmod-method/bmod.toml` (`scripts`). The ticket tree replaces v6's `epics.md`, `sprint-status.yaml`, and `stories.yaml`.

## 1. Where the Tree Lives

- The tree is `{output_folder}/{active_initiative}`. `output_folder` (default `_bmad-output`) and `active_initiative` come from `[core]` in the merged BMad config; `active_initiative` is personal and lives in `_bmad/custom/config.user.toml`.
- `active_initiative` accepts a top-level `program-*`, `initiative-*`, or `epic-*`, or a nested path such as `program-shop/tickets/initiative-checkout`.
- Since v7.2.1, when `active_initiative` is unset and `{output_folder}` holds exactly one top-level container, `tickets.py` selects it automatically and reports `"active_initiative_source": "only-container"`.
- `bmad` can show, create, switch, or clear the active initiative.
- Pre-commitment and standalone runs (`brief-*`, `prfaq-*`, `opportunity-*`, `research-*`, `brainstorm-*`, `forge-*`, non-ticket `bmad-build` work) write loose under `{output_folder}/` when no initiative is set. When a container is later created from them, Sofia and `bmad` offer to move them inside and cite them in `sources:`.

## 2. Altitudes and Layout

| Altitude | Folder | Scope |
|---|---|---|
| Altitude 0 | `program-<slug>/` | Optional portfolio container grouping several bounded initiatives |
| Altitude 1 | `initiative-<slug>/` | A product effort grouping related capabilities (epics) |
| Altitude 2 | `epic-<slug>/` | One cohesive capability holding stories, spikes, or bugs; may stand alone at the top level |
| Leaf | `story-<slug>.md`, `bug-<slug>.md`, `spike-<slug>.md` | One bounded, verifiable piece of work |

Each container keeps its own spec file (`<type>-<slug>.md`), `.memlog.md`, companion run folders (`prd-*`, `ux-*`, `arch-*` …), and its retrospective at its top; its breakdown lives in a `tickets/` subfolder:

```text
_bmad-output/
  program-<slug>/                     # optional Altitude 0
    program-<slug>.md
    tickets/
      tickets.toml                    # [[initiative]] entries, in build order
      initiative-<slug>/              # Altitude 1
        initiative-<slug>.md
        prd-<slug>/  ux-system-<slug>/  arch-spine-<slug>/
        tickets/
          tickets.toml                # [[epic]] entries, in build order
          epic-<slug>/                # Altitude 2
            epic-<slug>.md
            epic-<slug>-retrospective.md
            tickets/
              tickets.toml            # [[entry]] items, in build order
              story-<slug>.md         # Refined Story (leaf file)
              story-<slug>-plan.md    # build plan: owns status
  backlog/                            # standalone tickets with no epic, and their plans (no tickets/ folder)
```

Rules worth remembering:

- A program nests child initiatives under `tickets/` and rejects `[[epic]]` or `[[entry]]` in its `tickets.toml`. A single `tickets.toml` never mixes table kinds.
- On a program or parent initiative, `find`, `pull`, `mark`, `mirror`, `note`, `add`, and `move` refuse to run. **A build needs a child as the active initiative.**
- `tickets.py` refuses the earlier v7 preview layout (breakdown beside `<folder>.md` instead of inside `tickets/`) and names `bmad migrate` — that is `migration-2` of the method module (`v6-to-v7-migration.md` § 3).

## 3. Ticket Files

Each container file is the specification at its altitude:

| Section | Holds | Written by |
|---|---|---|
| Description, Outcome, OKRs | What the work is, what changes, measurable key results (`OKR-N`) | Sofia |
| Capabilities / Requirements | `CAP-N` capabilities, or atomic EARS requirements (`E0X-REQ-xx`, `REQ-NN`, legacy `R<n>`) | Sofia only |
| Invariants / Constraints | Non-negotiable pass/fail rules (`INV-N`, `RULE-N`, legacy `C<n>`) | Sofia only |
| Done when | Three to six observable completion checks | Sofia |
| Boundaries | Non-goals and adjacent units only touched | Sofia |
| References | Companion documents (UX docs, `arch-spine`, `arch-epic` …) | Sofia |
| Notes | `Assumption:`, `Open question:`, dated `Decision:`, `Dropped:` lines | Sofia |

Frontmatter lists `sources:` (upstream documents Sofia distilled) and `companions:` (specs read beside the ticket). An epic with `refined: false` still needs refinement.

A **Refined Story** (`tickets/story-<slug>.md`) holds Description, flat atomic EARS Requirements, Invariants & Boundaries, a Verification I/O matrix, References, Notes, and `okrs` / `invariants` / `context` frontmatter, with `refined: true` once the user approves. Bugs add Reproduction, Cause Hypothesis, and EARS acceptance criteria (`severity` `P0`–`P3`); spikes add Approach and `Verify:` criteria and default to `hitl: true`.

Sofia's templates ship per altitude in `bmad-agent-po/assets/` (`initiative-template.md`, `epic-template.md`, `story-template.md`, `bug-template.md`, `spike-template.md`); a non-empty `ticket_template` in `_bmad/custom/bmad-agent-po.toml` forces one legacy Given/When/Then template on every altitude.

## 4. `tickets.toml` Entries

`[[entry]]` keys in an epic's `tickets/tickets.toml`:

| Key | Meaning |
|---|---|
| `id` | Permanent id in that folder; referenced externally as `<epic id>.<entry id>`, for example `2.1` |
| `type` | `story`, `spike`, or `bug` |
| `title`, `description` | Short title and 1–2 outcome sentences |
| `verify` | How completion is verified |
| `covers` | Verbatim parent requirement/capability IDs delivered |
| `after` | Real prerequisites: a sibling id, `"<epic id>.<entry id>"`, or `"epic-<slug>"` |
| `hitl` | `true` when a human performs part of the work |
| `risk` | `low`, `medium`, `high` |
| `unknown` | An unresolved question blocking the entry |
| `refine` | `true` by default at epic inception: Sofia writes a Refined Story before build pickup |
| `plan_checkpoint` | Orchestrator pauses for human review **before** building (build skills ignore it) |
| `done_checkpoint` | Orchestrator pauses for human sign-off **after** the build (build skills ignore it) |

Optional: `okrs`, `invariants`, `context` (`{project-root}`-relative paths), `estimate`, `references`, `notes`. An initiative's `tickets.toml` holds `[[epic]]` tables (`id`, `slug`, `title`, `description`, `covers`, `after = [{ epic = 1, needs = "..." }]`); a program's holds `[[initiative]]` tables. `next_id` at the top tracks the next unused id. Once a leaf file exists it is the source of truth; `tickets.py status` flags `drift` when `after` or `hitl` diverge.

## 5. Plans and Statuses

On the repo store a leaf's live `status` lives in its **plan**, `<type>-<slug>-plan.md` beside `tickets.toml` (or `<type>-<slug>-<id>-plan.md` when the name is taken). Plans always stay local; a tracker never receives them.

| Status | Written by | Board state |
|---|---|---|
| no plan and no leaf file (bare entry) | nobody yet | `planned` |
| leaf file without plan; `draft`, `ready-for-dev` | Sofia (leaf file); then the build as it plans | `backlog` |
| `in-progress` | build | `in-progress` |
| `blocked` | `bmad-build-auto` when it halts, with `blocked_reason` | `in-progress` |
| `in-review`, `built` | build (`built` is the last status any build writes) | `review` |
| `done` | the user through Sofia, or an orchestrator via `tickets.py mark` | `done` |
| `dropped` | Sofia on user confirmation, with a `Dropped:` note | `dropped` |

### `built` versus `done` (the rule to remember)

- **No skill moves a ticket past `built`.** `built` = the build finished and nobody has called it done.
- `done` is a human decision, written by the user (Sofia runs `mark` when told) or by an orchestrator that was explicitly directed to.
- `bmad-code-review` appends findings but never changes `status`.
- A done or dropped ticket and its plan are the record; no skill reshapes them to a newer template.
- **Control Tower:** CT is the orchestrator. The Worker stops at `built`; after the Tower accepts the work order it writes `tickets.py mark <ref> done` back. See `ct-routing.md` § Status Writeback.

Plan frontmatter keys: `ticket`, `status`, `baseline_revision` (commit before implementation; reviews and retrospectives diff from it), `type` (`feature`, `bugfix`, `refactor`, `chore` — never a ticket type), `route` (`oneshot` / `full`), `risk`, `context`, `assignee`, `blocked_at`, `blocked_reason`, and from `bmad-build-auto` also `deferred` and `followup_review_recommended`. `bmad-code-review` appends dated blocks under `## Code Review`.

## 6. What Is Ready

Ask Sofia "what's next?" or run `tickets.py next` (add `--synced` on tracker stores after mirroring):

| List | Included when |
|---|---|
| Blocked | Plan is `blocked`; a prerequisite is not yet `in-review`, `built`, or `done`; a whole epic it waits on is not `done`; a prerequisite was `dropped`; or an `unknown` remains |
| In progress | Plan is `in-progress`, `in-review`, or `built` |
| Ready to refine | A bug, an unattached ticket, or an entry with `refine = true` lacking an approved Refined Story |
| Ready to start | Any other open ticket whose prerequisites are `in-review`, `built`, or `done` |

## 7. `tickets.py`

Installed at `{project-root}/_bmad/method/scripts/tickets.py` by `bmad setup` (declared under `scripts` in `bmod-method/bmod.toml`, together with `spec_lint.py` and `frontmatter.py`). It prints one JSON object per call; Sofia and the build skills call it for you. Run it with `uv run`.

| Subcommand | Purpose |
|---|---|
| `next [dir] [--synced]` | Lists `ready_to_refine`, `ready_to_start`, `in_progress`, `blocked` (or `initiatives` on a program) |
| `status [dir]` | Resolves every ticket, container metadata, drift warnings, dependency flags (`unpinned_after`, `undeclared_after`, `order_conflict`) |
| `trace [dir]` | Coverage audit of requirements, invariants, OKRs, `context:` paths, and plan alignment (v7.2.0+) |
| `find [dir] <ref>` | Resolves one ticket: entry, `okrs`, `invariants`, `context`, epic file, leaf file, `refined`, prerequisites, plan path |
| `body [dir] <ref>` | Title and body to publish to an external tracker |
| `pull <dir> <id>` | Writes an entry's leaf file |
| `mark [dir] <ref> <status> [--assignee <who>] [--blocked <reason>]` | Writes `status` to the plan (creating a frontmatter-only plan if needed); **repo store only** |
| `mirror [dir]` | Writes tracker ids, links, statuses into leaf files (tracker stores only) |
| `note [dir] <ref> <text>` | One-line handoff note on an unstarted ticket (repo store only) |
| `add <dir>` / `move <from> <ref> <to>` | Append an entry / move an entry with its files and rewrite `after` |

Without a folder argument, `next`, `status`, `trace`, `find`, `body`, `mark`, `mirror`, and `note` resolve the active initiative. **Exit codes:** `0` success; `2` the store forbids the operation (for example `mark` on a tracker store); `1` any other error (malformed tree, program-level build command, missing active initiative). Files it rewrites keep their line endings and UTF-8 BOM; new files use LF.

Examples:

```bash
uv run "{project-root}/_bmad/method/scripts/tickets.py" next
uv run "{project-root}/_bmad/method/scripts/tickets.py" status
uv run "{project-root}/_bmad/method/scripts/tickets.py" mark 2.3 done
```

### Retrying a blocked ticket

After fixing the cause, run `tickets.py mark <ref> <resume-status>` (or delete a frontmatter-only stub plan to start fresh). For an `intent gap` halt, `bmad-build-auto` saved the attempted changes as `<plan-stem>.patch`: either fix the intent and `mark <ref> draft`, or confirm the reading, `git apply` the patch, and `mark <ref> in-review` to resume at review.

## 8. Stores: Repo or External Tracker

- **Repo store (default):** plain files under `_bmad-output/`, no setup.
- **External trackers:** Sofia ships store configs in `bmad-agent-po/config/` for **GitHub Issues, Jira, Linear, Notion, and Trello** (plus `repo-ticketing.toml`). Set up with Sofia (`STORE`) or `bmad-customize`; the settings land in `_bmad/custom/ticketing-store-config.toml`. The Jira store talks to Jira Cloud through `acli`.
- On a tracker store the leaf file is published (`tickets.py body`), `tickets.py mirror` writes `tracker_id`, `remote`, `tracker_status` back, and **`tickets.py mark` exits `2`** — status changes go through Sofia on the tracker.
- The v7.0.0 release notes also announce **Shortcut** support; the `v7.2.1` tag ships no Shortcut store config, and `docs/reference/map-your-tracker.md` lists only the five above. Treat Shortcut as **not verified** in v7.2.1.

## 9. Spec Format (v7.2.0+)

- **Verbatim IDs** carry from PRD to retrospective: `CAP-N` capabilities, `E0X-REQ-xx` / `REQ-NN` atomic EARS requirements, `INV-N` binary invariants, `OKR-N` key results. No `R<n>` wrappers are minted; v7.0/v7.1 trees with `R<n>`, `FR`, `C<n>`, or Given/When/Then still work without migration.
- **EARS** (upstream uses only the abbreviation; the industry name is Easy Approach to Requirements Syntax) shapes each requirement as a trigger plus `shall`, for example `WHEN a visitor taps check-in, the kiosk service shall record attendance …`. Technical templates (`prd-program`, `prd`, `prd-epic`, `srs`, `ux-epic`, `arch-epic`, `decision-record`) follow EARS and pragmatic ASD-STE100 clarity; persuasive and narrative templates (`brief`, `prfaq`, `pitch`, `narrative`, `brand-identity`) keep a natural voice.
- **`spec_lint.py`** (`{project-root}/_bmad/method/scripts/spec_lint.py`) is advisory: EARS clause shape, banned vague words, actorless passives, multi-`shall` clauses, sentences over 25 words. Exit `0` with JSON warnings by default; `--fail-on-findings` makes it gate CI. Skips `done` / `dropped` tickets.
- **`tickets.py trace`** checks declared coverage, dangling `covers` / `invariants`, `covers` drift, OKR mapping, `context:` path existence, and plan coverage. `bmad-retrospective` runs it on the epic.
- **Brownfield single story:** one bounded change in an existing codebase can run directly in `bmad-build`, or as a standalone leaf in `backlog/story-<slug>.md` (no `parent`), without an initiative or epic.

## 10. Vocabulary Traps

| BMAD word | Means | Not to confuse with |
|---|---|---|
| ticket | A program / initiative / epic / story file in the tree | A CT work order (工單) |
| plan | `<type>-<slug>-plan.md`, a build's record and status | A CT PLAN record or Tower plan |
| story | One verifiable capability (leaf) | A v6 story file in `implementation_artifacts` |
| `done` | Human or orchestrator acceptance | A build finishing (that is `built`) |
| epic inception | Just-in-time planning right before building an epic | v6 sprint planning |
