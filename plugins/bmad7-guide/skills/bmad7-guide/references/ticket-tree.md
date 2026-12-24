# The v7 Ticket Tree

> Written against upstream tag `v7.3.0`. Sources: `docs/reference/ticket-tree.md`, `tools/ticket-tree-rules.md`, `docs/reference/autonomous-loop-contract.md`, `docs/reference/map-your-tracker.md`, `skills/method/bmad-agent-po/` (`config/`, `assets/`), `skills/method/bmad-agent-dev/references/` (`finalize.md`, `build-orchestrated.md`), `skills/method/bmod-method/bmod.toml` (`scripts`), `skills/method/bmod-method/scripts/tickets.py`. The ticket tree replaces v6's `epics.md`, `sprint-status.yaml`, and `stories.yaml`.

## 1. Where the Tree Lives

- The tree is `{output_folder}/{active_initiative}`. `output_folder` (default `_bmad-output`) and `active_initiative` come from `[core]` in the merged BMad config; `active_initiative` is personal and lives in `_bmad/custom/config.user.toml`.
- `active_initiative` accepts a top-level `program-*`, `initiative-*`, or `epic-*`, or a nested path such as `program-shop/tickets/initiative-checkout`.
- Since v7.2.1, when `active_initiative` is unset and `{output_folder}` holds exactly one top-level container, `tickets.py` selects it automatically and reports `"active_initiative_source": "only-container"`.
- `bmad` can show, create, switch, or clear the active initiative.
- Pre-commitment and standalone runs (`brief-*`, `prfaq-*`, `opportunity-*`, `research-*`, `brainstorm-*`, `forge-*`, Amelia's quick `spec-<slug>.md` and its `spec-<slug>-result.md`) write loose under `{output_folder}/` when no initiative is set. When a container is later created from them, Sofia and `bmad` offer to move them inside and cite them in `sources:`.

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
            epic-<slug>-result.md     # optional parent result file when Amelia orchestrates the epic
            epic-<slug>-retrospective.md
            tickets/
              tickets.toml            # [[entry]] items, in build order
              story-<slug>.md         # Refined Story (leaf file)
              story-<slug>-result.md  # result file written by bmad-agent-dev: owns status (legacy *-plan.md still read)
  backlog/                            # standalone tickets with no epic, and their result files (no tickets/ folder)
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

A **Refined Story** (`tickets/story-<slug>.md`) holds Description, flat atomic EARS Requirements, Invariants & Boundaries, a Verification I/O matrix, References, Notes, and `okrs` / `invariants` / `context` frontmatter, with `refined: true` once the user approves. Since v7.3.0 Sofia writes story descriptions that make sense on their own. Bugs add Reproduction, Cause Hypothesis, and EARS acceptance criteria (`severity` `P0`–`P3`); spikes add Approach and `Verify:` criteria and default to `hitl: true`.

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
| `plan_checkpoint` | Pause for human review **before** building. Honored by Amelia in `auto` mode (halts at `ready-for-dev` on an unrefined ticket with no `ready-for-dev` result file yet; the next run resumes) and by orchestrators; ignored by the legacy `bmad-build-auto` |
| `done_checkpoint` | Pause for human sign-off **after** the build. Honored by Amelia (stops at `built` and flags it) and by orchestrators; ignored by the legacy `bmad-build-auto` |

Optional: `okrs`, `invariants`, `context` (`{project-root}`-relative paths), `estimate`, `references`, `notes`. An initiative's `tickets.toml` holds `[[epic]]` tables (`id`, `slug`, `title`, `description`, `covers`, `after = [{ epic = 1, needs = "..." }]`); a program's holds `[[initiative]]` tables. `next_id` at the top tracks the next unused id. Once a leaf file exists it is the source of truth; `tickets.py status` flags `drift` when `after` or `hitl` diverge.

## 5. Result Files and Statuses

On the repo store a leaf's live `status` lives in its **result file**, `<type>-<slug>-result.md` beside `tickets.toml` (or `<type>-<slug>-<id>-result.md` when another ticket's file, result file, or legacy plan already holds the name). Before v7.3.0 the same role was played by a **plan**, `<type>-<slug>-plan.md`; existing plans are still read and joined seamlessly, and an Amelia run on one updates it in place. An orchestrated epic adds a parent `epic-<slug>-result.md` beside `epic-<slug>.md`, outside `tickets/`. Result files and plans always stay local; a tracker never receives them.

| Status | Written by | Board state |
|---|---|---|
| no result file or plan and no leaf file (bare entry) | nobody yet | `planned` |
| leaf file without result file; then `ready-for-dev` (`draft` is legacy) | Sofia (leaf file); then a build at a checkpoint | `backlog` |
| `in-progress` | a build (`tickets.py mark <ref> in-progress --baseline <sha>`) | `in-progress` |
| `blocked` | `bmad-agent-dev` when it halts on a blocker or a failing check, with `blocked_reason` | `in-progress` |
| `in-review`, `built` | `bmad-agent-dev` writes `built` as its final status (`in-review` only comes from the legacy `bmad-build` / `bmad-build-auto`) | `review` |
| `done` | the user through Sofia, or an orchestrator via `tickets.py mark` | `done` |
| `dropped` | Sofia on user confirmation, with a `Dropped:` note | `dropped` |

### `built` versus `done` (the rule to remember)

- **No skill moves a ticket past `built`.** `built` = the build finished and nobody has called it done.
- `done` is a human decision, written by the user (Sofia runs `mark` when told) or by an orchestrator that was explicitly directed to. Amelia's own `ORCHESTRATE` leaves each finished item at `built`.
- `bmad-code-review` appends findings but never changes `status`; `bmad-retrospective` never calls `mark` either.
- A done or dropped ticket and its result file are the record; no skill reshapes them to a newer template.
- **Control Tower:** CT is the orchestrator. The Worker stops at `built`; after the Tower accepts the work order it writes `tickets.py mark <ref> done` back. See `ct-routing.md` § Status Writeback.

**Result file frontmatter** (v7.3.0): `title`, `ticket` (the entry's exact id, or the file stem of a standalone `backlog/` ticket), `source` (input spec or intent path or URL; unticketed runs only), `status`, `interactive` (`true` / `false`), `review` (executed level: `none`, `low`, `medium`, `high`, or a custom code), `review_model` (when a reviewer target was used), `baseline_revision` (full `HEAD` before implementation, or `NO_VCS`; reviews and retrospectives diff from it), `assignee`, `blocked_at`, `blocked_reason`. The body holds `## Verification & AC Proof` (one row per requirement, invariant, OKR, and acceptance criterion; unrun rows `NOT VERIFIED`) and, unless review was `none`, `## Review`; a `ready-for-dev` checkpoint holds the spec sections instead. Standalone `bmad-code-review` appends dated blocks under `## Code Review`.

**Legacy plan keys** (written by `bmad-build` / `bmad-build-auto`, still read): `type` (`feature`, `bugfix`, `refactor`, `chore` — never a ticket type), `route` (`oneshot` / `full`), `risk`, `context`, `deferred`, `followup_review_recommended`; some carry `mode` instead of `interactive`.

## 6. What Is Ready

Ask Sofia "what's next?" or run `tickets.py next` (add `--synced` on tracker stores after mirroring):

| List | Included when |
|---|---|
| Blocked | Result file or plan is `blocked`; a prerequisite is not yet `in-review`, `built`, or `done`; a whole epic it waits on is not `done`; a prerequisite was `dropped`; or an `unknown` remains |
| In progress | Result file or plan is `in-progress`, `in-review`, or `built` |
| Ready to refine | A bug, an unattached ticket, or an entry with `refine = true` lacking an approved Refined Story |
| Ready to start | Any other open ticket whose prerequisites are `in-review`, `built`, or `done` |

## 7. `tickets.py`

Installed at `{project-root}/_bmad/method/scripts/tickets.py` by `bmad setup` (declared under `scripts` in `bmod-method/bmod.toml`, together with `frontmatter.py`; `spec_lint.py` was removed in v7.3.0). It prints one JSON object per call; Sofia and Amelia call it for you. Run it with `uv run`.

| Subcommand | Purpose |
|---|---|
| `next [dir] [--synced]` | Lists `ready_to_refine`, `ready_to_start`, `in_progress`, `blocked` (or `initiatives` on a program) |
| `status [dir]` | Resolves every ticket, container metadata, drift warnings, dependency flags (`unpinned_after`, `undeclared_after`, `order_conflict`) |
| `trace [dir]` | Coverage audit of requirements, invariants, OKRs, `context:` paths, and result-file / plan ID coverage (v7.2.0+) |
| `find [dir] <ref>` | Resolves one ticket: entry, `okrs`, `invariants`, `context`, epic file, leaf file, `refined`, prerequisites, and the result/plan path (`plan` key) |
| `body [dir] <ref>` | Title and body to publish to an external tracker |
| `pull <dir> <id>` | Writes an entry's leaf file |
| `mark [dir] <ref> <status> [--assignee <who>] [--baseline <sha>] [--blocked <reason>]` | Writes `status` to the ticket's `<stem>-result.md` (or an existing legacy `*-plan.md`), creating a frontmatter-only result file if needed; `--baseline` (v7.3.0) sets `baseline_revision` when none is recorded; **repo store only** |
| `mirror [dir]` | Writes tracker ids, links, statuses into leaf files (tracker stores only) |
| `note [dir] <ref> <text>` | One-line handoff note on an unstarted ticket (repo store only) |
| `add <dir>` / `move <from> <ref> <to>` | Append an entry / move an entry with its files and rewrite `after` |

Without a folder argument, `next`, `status`, `trace`, `find`, `body`, `mark`, `mirror`, and `note` resolve the active initiative. **Exit codes:** `0` success; `2` the store forbids the operation (for example `mark` on a tracker store); `1` any other error (malformed tree, program-level build command, missing active initiative). Files it rewrites keep their line endings and UTF-8 BOM; new files use LF.

**Locking (v7.3.0).** Commands serialize reads and writes against the resolved physical store, including linked worktrees sharing it: POSIX locks the store directory, Windows uses a named mutex; a lock waits up to 30 seconds, then fails with a retry message. Writes are atomic replacements of the file. The guarantee covers cooperating processes running the updated script **under one OS account on one machine**; direct editor writes take no lock, network filesystems and cross-machine writers are outside it, and `next` followed by `mark` is not an atomic assignment — one dispatcher must own assignment in a shared store. A multi-file `move` or `mirror` is not crash-atomic: after an interruption, stop writers and check `status`, `find`, and `trace` before resuming.

Examples:

```bash
uv run "{project-root}/_bmad/method/scripts/tickets.py" next
uv run "{project-root}/_bmad/method/scripts/tickets.py" status
uv run "{project-root}/_bmad/method/scripts/tickets.py" mark 2.3 in-progress --baseline <sha>
uv run "{project-root}/_bmad/method/scripts/tickets.py" mark 2.3 done
```

### Retrying a blocked ticket

After fixing the cause, run `tickets.py mark <ref> <resume-status>` (or delete a frontmatter-only stub to start fresh); `mark` without `--blocked` clears `blocked_at` and `blocked_reason`. Never run a bare `mark <ref> blocked`: it clears the reason (Amelia always passes `--blocked "<reason>"`). Amelia keeps the result file and the original `baseline_revision` when a run was blocked only on review, and resumes from there. For the legacy `bmad-build-auto`, an `intent gap` halt saved the attempted changes as `<plan-stem>.patch`: either fix the intent and `mark <ref> draft`, or confirm the reading, `git apply` the patch, and `mark <ref> in-review` to resume at review.

## 8. Stores: Repo or External Tracker

- **Repo store (default):** plain files under `_bmad-output/`, no setup.
- **External trackers:** Sofia ships store configs in `bmad-agent-po/config/` for **GitHub Issues, Jira, Linear, Notion, and Trello** (plus `repo-ticketing.toml`). Set up with Sofia (`STORE`) or `bmad-customize`; the settings land in `_bmad/custom/ticketing-store-config.toml`. The Jira store talks to Jira Cloud through `acli`.
- On a tracker store the leaf file is published (`tickets.py body`), `tickets.py mirror` writes `tracker_id`, `remote`, `tracker_status` back, and **`tickets.py mark` exits `2`** — status changes go through Sofia on the tracker, and Amelia updates her local result file's frontmatter directly.
- The v7.0.0 release notes also announce **Shortcut** support; the `v7.3.0` tag still ships no Shortcut store config. Treat Shortcut as **not verified**.

## 9. Spec Format (v7.2.0+)

- **Verbatim IDs** carry from PRD to retrospective: `CAP-N` capabilities, `E0X-REQ-xx` / `REQ-NN` atomic EARS requirements, `INV-N` binary invariants, `OKR-N` key results. No `R<n>` wrappers are minted; v7.0/v7.1 trees with `R<n>`, `FR`, `C<n>`, or Given/When/Then still work without migration.
- **EARS** (upstream uses only the abbreviation; the industry name is Easy Approach to Requirements Syntax) shapes each requirement as a trigger plus `shall`, for example `WHEN a visitor taps check-in, the kiosk service shall record attendance …`. Technical templates (`prd-program`, `prd`, `prd-epic`, `srs`, `ux-epic`, `arch-epic`, `decision-record`) follow EARS and pragmatic ASD-STE100 clarity; persuasive and narrative templates (`brief`, `prfaq`, `pitch`, `narrative`, `brand-identity`) keep a natural voice. Amelia's quick specs use the same shape (`INV-1..`, `REQ-01..`).
- **`spec_lint.py` is gone in v7.3.0.** The advisory EARS linter added in v7.2.0 is no longer declared by `bmod-method` or installed; the EARS rules themselves stay.
- **`tickets.py trace`** checks declared coverage, dangling `covers` / `invariants`, `covers` drift, OKR mapping, `context:` path existence, and result-file / plan coverage. Amelia runs it with `status` when she closes an orchestrated epic. (Since v7.3.0 `bmad-retrospective` reads the epic through `tickets.py status`; its 7.2 use of `trace` is gone.)
- **Brownfield single story:** one bounded change in an existing codebase can run directly in `bmad-agent-dev`, or as a standalone leaf in `backlog/story-<slug>.md` (no `parent`), without an initiative or epic.

## 10. Vocabulary Traps

| BMAD word | Means | Not to confuse with |
|---|---|---|
| ticket | A program / initiative / epic / story file in the tree | A CT work order (工單) |
| result file | `<type>-<slug>-result.md`, a build's record and status (v7.3.0+) | A CT report section (回報區) |
| plan | Legacy `<type>-<slug>-plan.md` from the deprecated Build skills, still read | A CT PLAN record or Tower plan |
| spec | Amelia's quick `spec-<slug>.md` (input), or a container ticket as "the spec" | A v6 `bmad-spec` `SPEC.md` |
| story | One verifiable capability (leaf) | A v6 story file in `implementation_artifacts` |
| `done` | Human or orchestrator acceptance | A build finishing (that is `built`) |
| epic inception | Just-in-time planning right before building an epic | v6 sprint planning |
