# Existing Codebases (Brownfield) in v7

> Written against upstream tag `v7.2.1`. Sources: `docs/existing-codebases/start-in-an-existing-codebase.md`, `set-and-maintain-project-context.md`, `theory-of-project-context.md`, `docs/scenarios/change-an-existing-codebase.md`, `docs/reference/configuration.md` (worktrees, workspaces), `docs/customize/adopt-bmad-across-a-team.md`, `tools/ticket-tree-rules.md` (brownfield single-story flow), and the v7.0.0 / v7.1.0 release notes.

## 1. The Stance

Most knowledge about an existing application already lives in its source code, and modern coding agents read code accurately. Prose descriptions of code the agent can inspect create contradictions, stale copies, and wasted context — including the app's original planning documents: archive them for the sessions that need them, and keep them out of the default path.

Therefore v7 has **no "document the whole project" step**. v6's `bmad-document-project` and `bmad-generate-project-context` (and its `project-context.md`) are removed.

## 2. Which Route

| Change | Route |
|---|---|
| Small, one goal | Straight to `bmad-build` (it reads the code first and stops to ask when intent is unclear) |
| Single bounded change you want tracked | A standalone leaf `backlog/story-<slug>.md` (no `parent`, EARS requirements, binding invariants, `{project-root}`-relative `context:` paths), then `bmad-build` — no initiative or epic needed |
| One capability needing several stories | An epic: John (`bmad-agent-pm`) writes an epic PRD first if product questions are open; otherwise straight to Sofia (`bmad-agent-po`) for requirements and ordered stories; `bmad-build` per story; `bmad-retrospective` at the end |
| Multi-feature work | See "Size and Stakes" in `workflow-map.md` § 3–4 |
| Unsure | Ask `bmad` in the project; it inspects the project before answering |

Too little planning costs one build run; too much planning produces documents nobody reads.

**Rolling BMad out to an existing team** (upstream advice): no upfront documentation pass. Start with a small verified `AGENTS.md` block, run a few bounded changes through `bmad-build`, add specs or architecture only when multi-story work calls for them. For a structured view of how well the repo supports AI-assisted delivery, ask Winston for an `agent-readiness` assessment.

## 3. `bmad-project-context` and the `AGENTS.md` Block

Sets up a repository so agents work reliably in it — new project or existing code, with or without a full BMad install. It writes a small, verified block in `AGENTS.md`, and every change is approved before saving.

| Intent | Use it when |
|---|---|
| **Setup** | The repo has no meaningful instructions yet |
| **Adopt** | Instructions already exist and should be preserved and improved |
| **Refresh** | The code changed since the block was last verified |
| **Record** | An agent just made a mistake worth writing down (a pitfall) |
| **Audit** | The block feels stale or bloated |

How a run goes:

1. Type `bmad-project-context` in the coding tool chat (not the terminal) and describe the goal ("set up AGENTS.md", "audit our context", "the agent keeps using the wrong test runner").
2. It reads `AGENTS.md`, `CLAUDE.md`, editor rule files, and docs; reports what is solid, stale, and proposed. Hand-written rules are a baseline to improve, never silently replaced.
3. It asks for rules no code scan can detect: governance, security, compliance, standards, frozen paths; it can read outside sources (handbooks, wiki exports, an MCP knowledge base).
4. It verifies every path a rule mentions and reads `package.json`, `Makefile`, `pyproject.toml`, CI config — recording only the right command when several look plausible, plus caveats.
5. After approval it splices the block between `<!-- bmad:context -->` and `<!-- /bmad:context -->` in the root `AGENTS.md`. For tools that read another file (such as `CLAUDE.md`), it proposes a one-line `@AGENTS.md` import. **It never commits.**

**What earns a line** — only facts that are expensive to rediscover or learned only after a mistake: organization policy (frozen paths, generated files, branch rules, security); command caveats; conventions that differ from framework defaults; observed pitfalls backed by evidence; cross-component rules and required tool versions; pointers to where work belongs. Repo overviews, directory trees, and tech-stack summaries stay out.

A rule stays until what it guards is gone, a linter or CI enforces it, or the user retires it. "No recent failures" is not a reason to delete a rule.

Since v7.0.0 it also reads `modules.method.repo_topology` (`monorepo` / `polyrepo`) and offers sibling repositories in turn for a polyrepo. A leftover `project-context.md` is read during setup and its useful rules are offered for the block.

Mary's `CONTEXT` menu code routes to the same work.

## 4. Learning the Code: `bmad-deep-recon` and `bmad-walkthrough`

- **`bmad-deep-recon` on the repository** ("research the codebase", "research how X works here", "why is …"): line- and commit-cited analysis, every claim in `claims.md`; `bmad-build` can read those as evidence and re-check cited claims against live code; approved ADRs land in concise STE100 prose. This replaces v6's `bmad-investigate`.
- **`bmad-walkthrough`**: a guided, block-by-block human review of a commit, PR, file, or directory — useful for unfamiliar code before changing it.

## 5. Plan Around What Exists

- A PRD from John should be written after reading the existing docs and code; a PRD that ignores the repo causes rework when the build meets the real code.
- UX with Sally is optional: run it when screens, flows, or interaction patterns change.
- Architecture with Winston should build on existing architecture files and a scan of live code (`arch-epic` designs "against live code").

## 6. Build Follows What It Finds

`bmad-build` inspects the repository on every run, notes patterns to reuse and areas not to touch, and follows them without asking. To break an existing pattern on purpose, say so in the request and record why in the spec so later sessions follow the new rule. Changing one file while leaving the rest creates two competing patterns.

## 7. Worktrees and Several Repositories (v7.1.0+)

- `_bmad/` is always project-local (the machine-wide `~/.bmad/` was removed in v7.1.0).
- **Git worktrees:** read-only config, customization, rendering, and ticket scripts follow `.git` → `gitdir` → `commondir` back to the main checkout when `_bmad/` is absent locally; personal `*.user.toml` files are inherited read-only. Mutating setup commands refuse cross-worktree writes unless `--project-root` is passed. A worktree nested inside its own checkout (for example `.claude/worktrees/` or `.worktrees/`) does not stack the main checkout as an outer workspace (v7.2.0).
- **Polyrepo workspaces:** sibling repos share one workspace `_bmad/` through a common parent folder or `git config bmad.workspace <path>`; up to seven config layers stack (`ecosystem-modules.md` § 4). Run setup at the shared root so skills reach both the output folder and the code repositories. `core.standalone = true` isolates a repo.
- **Parallel epics:** builds expect a clean tree on a branch that matches the epic, so teams running parallel epics use separate branches or worktrees.

## 8. Pitfalls

| Pitfall | Why it hurts |
|---|---|
| Running a big "document everything" pass first | Prose duplicates code, goes stale, wastes context |
| Pasting a directory tree or stack summary into `AGENTS.md` | Agents read code better; the block bloats and slows reviews |
| Starting `bmad-build` on a dirty tree or unrelated branch | It halts and asks (Build Auto: `blocked`) |
| Mixing two goals in one build request | It offers to split and logs the extra to `deferred-work.md` |
| Expecting the build to mark the story done | Builds stop at `built`; done is a human or orchestrator decision |
