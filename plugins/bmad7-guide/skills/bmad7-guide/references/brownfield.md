# Existing Codebases (Brownfield) in v7

> Written against upstream tag `v7.3.0`. Sources: `docs/existing-codebases/start-in-an-existing-codebase.md`, `set-and-maintain-project-context.md`, `theory-of-project-context.md`, `getting-deeper.md`, `docs/scenarios/change-an-existing-codebase.md`, `docs/reference/configuration.md` (worktrees, workspaces), `docs/customize/adopt-bmad-across-a-team.md`, `tools/ticket-tree-rules.md` (brownfield single-story flow), `skills/method/bmad-project-context/` (`SKILL.md`, `help/`, `references/`), `skills/method/bmad-agent-dev/references/`, and `CHANGELOG.md` (v7.0.0–v7.3.0).

## 1. The Stance

Most knowledge about an existing application already lives in its source code, and modern coding agents read code accurately. Prose descriptions of code the agent can inspect create contradictions, stale copies, and wasted context — including the app's original planning documents: archive them for the sessions that need them, and keep them out of the default path.

Therefore v7 has **no "document the whole project" step**. v6's `bmad-document-project` and `bmad-generate-project-context` (and its `project-context.md`) are removed.

## 2. Which Route

Start with the change you need to make. If you know the behavior and how to check it, give the task to Amelia; if you are unsure which parts of the system depend on it, ask Deep Recon to trace it first (§ 4).

| Change | Route |
|---|---|
| Small change, bug fix, refactor, diff cleanup, or an E2E suite | Straight to Amelia `bmad-agent-dev` (`BUILD`, `DEBUG`, `REFACTOR`, `SIMPLIFY`, `TEST`); she reads the code first and stops to ask when intent is unclear |
| Single bounded change you want tracked | A standalone leaf `backlog/story-<slug>.md` (no `parent`, EARS requirements, binding invariants, `{project-root}`-relative `context:` paths), then Amelia — no initiative or epic needed |
| One capability needing several stories | An epic: John (`bmad-agent-pm`) writes an epic PRD first if product questions are open; otherwise straight to Sofia (`bmad-agent-po`) for requirements and ordered stories; Amelia per story (or `ORCHESTRATE` across them); `bmad-retrospective` at the end |
| Multi-feature work | See `workflow-map.md` § 3–4 |
| Unsure | Ask `bmad` in the project; it inspects the project before answering |

Too little planning costs one build run; too much planning produces documents nobody reads.

**Rolling BMad out to an existing team** (upstream advice): no upfront documentation pass. Start with a small verified `AGENTS.md`, run a few bounded changes through Amelia, add specs or architecture only when multi-story work calls for them. For a structured view of how well the repo supports AI-assisted delivery, ask Winston for an `agent-readiness` assessment.

## 3. `bmad-project-context` and a Lean `AGENTS.md`

Sets up a repository so agents work reliably in it — new project or existing code, with or without a full BMad install. **Since v7.3.0 it writes the root `AGENTS.md` directly**: a lean, verified file of about 60–120 lines, **with no `<!-- bmad:context -->` marker block** (v7.2.1 spliced a block between markers). It always shows the exact proposed diff, needs explicit approval before changing any file, and **never commits**.

| Intent | Use it when |
|---|---|
| **Setup** | The repo has no meaningful instructions yet |
| **Adopt** | `AGENTS.md` or a vendor rule file (`CLAUDE.md`, `.cursorrules`) exists and should be folded in cleanly |
| **Refresh** | The code or repo-native standards changed since the last verified commit |
| **Record** | An agent just made a mistake worth writing down (a pitfall) |
| **Audit** | `AGENTS.md` feels stale or bloated (an audit always ends equal or smaller) |

How a run goes:

1. Type `bmad-project-context` in the coding tool chat (not the terminal) and describe the goal ("set up AGENTS.md", "audit AGENTS.md", "the agent keeps using the wrong test runner").
2. It reads `AGENTS.md`, `CLAUDE.md`, editor rule files, and docs; reports what is solid, stale, and proposed. Hand-written rules are a baseline to improve, never silently replaced. It also checks related repository guides.
3. It asks for rules no code scan can detect: governance, security, compliance, standards, frozen paths; it can read outside sources (handbooks, wiki exports, an MCP knowledge base).
4. It verifies every path a rule mentions and reads `package.json`, `Makefile`, `pyproject.toml`, `.pre-commit-config.yaml`, CI config — recording only the right command when several look plausible, plus caveats.
5. After approval it edits `AGENTS.md` and records the date and commit it verified against, so later refreshes can diff from there. For tools that read another file (such as `CLAUDE.md`), it proposes a one-line `@AGENTS.md` import.

**What earns a line** — policies code cannot show (branch, release, security rules), always-on build rules, command caveats the manifests do not state, conventions that differ from framework defaults, observed pitfalls backed by evidence, required tool versions, and **one-line trigger-gated pointers** under `## Where things are` to the repo's own standards (`CONTRIBUTING.md`, `CODING_STANDARDS.md`, `TESTING.md`, …). Repo overviews, directory trees, stack lists, obvious commands, and pasted code stay out. A style rule an agent would have to self-enforce belongs in a formatter, linter, hook, or CI check instead.

A rule stays until what it guards is gone, a check enforces it mechanically, it contradicts another rule, or the user retires it. "No recent failures" is not a reason to delete a rule.

It also reads `modules.method.repo_topology` (`monorepo` / `polyrepo`) and offers sibling repositories in turn for a polyrepo. A leftover `project-context.md` is read during setup and its useful rules are offered for `AGENTS.md`. Mary's `CONTEXT` menu code routes to the same work.

## 4. Learning the Code: `bmad-deep-recon` and `bmad-walkthrough`

- **Trace a behavior with `bmad-deep-recon`** ("research the codebase", "what touches this code", "trace the Git history"): name the behavior, the sources it may inspect, and the question. It reads one committed revision, follows callers, checks the relevant history, and since v7.3.0 can combine that with documents, datasets, or web sources you provide in one cited report (`path:line (symbol) @ sha`, every claim in `claims.md`). It does not run the app or include uncommitted edits; for local edits use code review. Give Amelia the report and the change, and ask her to reproduce the problem through the affected interface. After a change, ask it to refresh the report; to investigate another caller, ask it to deepen that part. It replaces v6's `bmad-investigate`.
- **`bmad-walkthrough`**: a guided, block-by-block human review of a commit, PR, file, or directory — useful for unfamiliar code before changing it (Amelia's `WALKTHROUGH`).

## 5. Plan Around What Exists

- A PRD from John should be written after reading the existing docs and code; a PRD that ignores the repo causes rework when the build meets the real code.
- UX with Sally is optional: run it when screens, flows, or interaction patterns change.
- Architecture with Winston should build on existing architecture files and a scan of live code (`arch-epic` designs "against live code").

## 6. Build Follows What It Finds

On every run Amelia inspects the repository and any repo guides present (`TESTING.md`, `ARCHITECTURE.md`, `DESIGN.md`, `GLOSSARY.md`, `docs/adr/`), traces callers and sibling implementations, reuses helpers only where they keep the contract, and leaves unrelated code and legacy debt alone. To break an existing pattern on purpose, say so in the request and record why in the spec so later sessions follow the new rule. Changing one file while leaving the rest creates two competing patterns.

For brownfield bugs, `DEBUG` reproduces the failure at the real symptom seam before touching production code and ships the smallest verified fix; `REFACTOR` works only against a green test baseline and keeps external behavior unchanged.

## 7. Worktrees and Several Repositories (v7.1.0+)

- `_bmad/` is always project-local (the machine-wide `~/.bmad/` was removed in v7.1.0).
- **Git worktrees:** read-only config, customization, rendering, and ticket scripts follow `.git` → `gitdir` → `commondir` back to the main checkout when `_bmad/` is absent locally; personal `*.user.toml` files are inherited read-only. Mutating setup commands refuse cross-worktree writes unless `--project-root` is passed. A worktree nested inside its own checkout (for example `.claude/worktrees/` or `.worktrees/`) does not stack the main checkout as an outer workspace (v7.2.0). Since v7.3.0, `tickets.py` serializes writes across linked worktrees that share one store (`ticket-tree.md` § 7).
- **Polyrepo workspaces:** sibling repos share one workspace `_bmad/` through a common parent folder or `git config bmad.workspace <path>`; up to seven config layers stack (`ecosystem-modules.md` § 4). Run setup at the shared root so skills reach both the output folder and the code repositories. `core.standalone = true` isolates a repo. Some skills, Amelia included, look for `_bmad/` in the current directory and its parents; v7.3.0 documents a workaround for a scattered repository with a single checkout: link the shared `_bmad/` into the repository (symbolic link, or a directory junction on Windows) and unset `bmad.workspace` — not when the repository has several worktrees.
- **Where skills live:** a user-global skills install works across scattered repos and worktrees; some harnesses stop skill discovery at a repository's `.git` boundary, so skills placed only in a shared parent folder can be hidden from a session opened inside a child repo.
- **Parallel epics:** builds expect a clean tree on a branch that matches the epic, so teams running parallel epics use separate branches or worktrees. Amelia's `ORCHESTRATE` makes its own integration branch and worktrees for one epic.

## 8. Pitfalls

| Pitfall | Why it hurts |
|---|---|
| Running a big "document everything" pass first | Prose duplicates code, goes stale, wastes context |
| Pasting a directory tree or stack summary into `AGENTS.md` | Agents read code better; the file bloats and every session pays for it |
| Starting Amelia on `main` / `master`, or with unrelated edits in the files she will touch | She asks first; in `auto` she ends `blocked` |
| Mixing two goals in one build request | Keep one goal per session; split the rest into separate tickets |
| Expecting the build to mark the story done | Builds stop at `built`; done is a human or orchestrator decision |
| Still calling `bmad-build` out of habit | It is deprecated; it runs, but new features land in Amelia (`workflow-map.md` § 6.6) |
