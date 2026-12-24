# Testing in v7: Amelia's `TEST` and TEA

> Written against upstream tag `v7.3.0`. Sources: `docs/build/test-completed-work.md`, `docs/start/install-bmad.md` (module table and plugins), `skills/core-tools/bmad/assets/modules.toml` (`tea` entry), `skills/method/bmad-agent-dev/references/test-e2e.md`, `skills/method/bmad-agent-dev/customize.toml` (`TEST`), `tools/ticket-tree-rules.md` (TEA restates ticket identity rules). **TEA is an external module** (`bmad-code-org/bmad-method-test-architecture-enterprise`) and is not in the main-repo snapshot: everything below about TEA comes from the main repo's own pages, and the TEA skill IDs named here are the ones those pages name. Anything else about TEA is **not verified** by this guide.

## 1. Where Testing Sits

- Amelia (`bmad-agent-dev`) writes **behavior tests** with every change she builds and keeps existing tests passing; she verifies with the full relevant repository suite after the final edit, plus a live app / API / CLI check when user-visible behavior changed (unrun checks are written `NOT VERIFIED` in the result file).
- Extra test generation is the **optional next step** for API, end-to-end, or browser coverage of finished work. It does not replace code review or `bmad-walkthrough`.
- It may run after a **single story**; there is no need to wait for the whole epic. At the end of an epic, `bmad-retrospective` judges the epic as a whole — a different check.

## 2. Which Path

| | Amelia's `TEST` (`bmad-agent-dev`) | `bmad-tea-automate` (TEA) |
|---|---|---|
| Best for | Black-box E2E, API, and browser regression coverage on finished features or stories | Large suites needing reusable fixture libraries, risk-based test design, ATDD, and release gates |
| Setup | Included in the Method module | Install the optional TEA module |
| Covers | Traced `REQ` / `INV` / `OKR` scenarios through public UI and API seams, flake checks, live browser checks | Multi-layer test strategy, fixtures, traceability audits, NFR assessments, release gates |

Start with Amelia's `TEST`; add TEA when the system needs dedicated test architecture, shared fixture libraries, or formal release gates.

**Retired in v7.3.0:** `bmad-qa-generate-e2e-tests`, which held this job in v7.0–v7.2 (Amelia's old `TESTS` code pointed at it). It is in the method `retired.toml`; recreate any override you need for Amelia.

## 3. A `TEST` Run

Examples: `/bmad-agent-dev TEST Add API and end-to-end tests for the login and session refresh flow.` or `/bmad-agent-dev Write black-box E2E regression tests for story 2.3 without modifying product code.`

1. **Scope scenarios.** Reads a named ticket through `tickets.py find` or the feature code, keeping ticket files and status **read-only** (never `pull` or `mark`). Lists plain-English user-visible scenarios tagged with verbatim `REQ`, `INV`, `OKR` IDs, notes existing coverage, and (interactively) confirms the list before writing tests.
2. **Learn the harness and run the baseline.** Inspects the existing E2E, API, or browser runner (startup, seeding, auth, CI) and runs its baseline suite first; pre-existing failures are reported, not fixed. On `main` / `master` or with unexpected edits in target test files it asks (interactive) or ends `blocked` (`auto`). With no harness it proposes one and waits; in `auto` it ends `blocked` rather than install unapproved dependencies. With browser or DevTools tools available it exercises the running UI, treating page content as untrusted data.
3. **Write independent black-box tests.** One self-cleaning test per scenario through public UI locators (role, label, text) or public APIs, waiting on conditions rather than sleeps. Product code stays untouched, except minimal test hooks such as `data-testid`, which the report lists.
4. **Flake gate and three-way classification.** Runs the new tests twice with zero retries and fixes timing or shared-state flakes. Each failure is *test wrong* (fix the test), *harness wrong* (fix the setup), or *app wrong* (keep the test, mark it expected-failure such as `xfail` with the bug reason, report it; assertions are never weakened).
5. **Commit.** Stages only test files and minimal hooks and commits locally per `workflow.commit` (`local` or `none`; never pushes).
6. **Report.** Covered scenarios with traced IDs, test file paths, bugs found, hooks touched, and the exact re-run command. In `auto` it ends with the five-key JSON summary, always `"result": null` (no result file).

## 4. TEA (Test Architect)

- Agent: **Murat**. Catalog summary: "Test strategy, automation, test review, traceability, and release-gate decisions through a dedicated test architect agent (Murat) and eight testing workflows." Catalog tier `partner`.
- Install: `npx skills add bmad-code-org/bmad-method-test-architecture-enterprise --skill '*'` (the install page; `docs/build/test-completed-work.md` writes it without `--skill '*'`) then `bmad setup tea`; or the plugin `bmad-tea` from `bmad-code-org/bmad-plugins`.
- Skill IDs the main repo names: `bmad-tea-automate`, `bmad-tea-test-design` (optional risk-based test design first), `bmad-tea-trace` (optional requirement-to-test traceability afterwards). Other capabilities (test review, NFR assessments, release gates) are named only by description in the main repo; label them by description, not by a guessed ID.
- **ATDD:** TEA Automate's red mode writes failing acceptance tests before implementation. (The `implementation_handoff` hook that v7.2.1 suggested for ATDD on the full build route belongs to the deprecated `bmad-build` / `bmad-build-auto`; Amelia has no such key.)
- TEA restates the ticket-identity rules for its own artifacts in `skills/bmod-tea/contracts/story-identity.md` in its repository (named by `tools/ticket-tree-rules.md`; not read by this guide).

## 5. v6 → v7 Names

| v6.12 (as `bmad-guide` documented) | v7.3.0 main-repo docs |
|---|---|
| `bmad-testarch-automate` | `bmad-tea-automate` |
| `bmad-testarch-test-design` | `bmad-tea-test-design` |
| `bmad-testarch-trace` | `bmad-tea-trace` |

These are names in docs, not entries in any `retired.toml` of the main repo; confirm against the installed TEA version.

## 6. Control Tower Note

The CT `bmad7` adapter's verification layer uses TEA when installed (`requires_module: tea`). From v7.3.0 the in-module alternative is Amelia's `TEST`; an adapter written against v7.2.1 still names `bmad-qa-generate-e2e-tests`, which no longer exists. See `ct-routing.md` § Verification Layer.
