# Testing in v7: Built-In QA and TEA

> Written against upstream tag `v7.2.1`. Sources: `docs/build/test-completed-work.md`, `docs/start/install-bmad.md` (module table and plugins), `skills/core-tools/bmad/assets/modules.toml` (`tea` entry), `skills/method/bmad-qa-generate-e2e-tests/SKILL.md`, `tools/ticket-tree-rules.md` (TEA restates ticket identity rules). **TEA is an external module** (`bmad-code-org/bmad-method-test-architecture-enterprise`) and is not in the main-repo snapshot: everything below about TEA comes from the main repo's own pages, and the TEA skill IDs named here are the ones those pages name. Anything else about TEA is **not verified** by this guide.

## 1. Where Testing Sits

- `bmad-build` writes **unit tests** with the feature and keeps existing tests passing; it verifies with the narrowest relevant tests.
- Test generation is the **optional next step** for API or end-to-end coverage of finished work. It does not replace code review or `bmad-walkthrough`.
- It may run after a **single story**; there is no need to wait for the whole epic. At the end of an epic, `bmad-retrospective` judges the epic as a whole — a different check.

## 2. Which Path

| | `bmad-qa-generate-e2e-tests` | `bmad-tea-automate` (TEA) |
|---|---|---|
| Best for | Straightforward coverage of implemented features | Deeper suites with reusable fixtures and extra layers |
| Setup | Included in the Method module (Amelia's `TESTS`) | Install the TEA module |
| Covers | API and end-to-end tests for main paths and user-visible errors | API, end-to-end, fixtures, extra patterns, optional component tests |

Start with the built-in skill; add TEA when the suite needs structured fixtures, deeper test planning, or release gates.

## 3. `bmad-qa-generate-e2e-tests` Run

1. Picks the target from the prompt, a ticket awaiting review, or the current branch's changes (asks only if none is clear).
2. Proposes one-sentence scenarios — tagged with verbatim `REQ`, `INV`, `OKR` IDs when derived from a ticket — and waits for confirmation.
3. Inspects how the project writes tests and runs the current suite once.
4. Writes one test per scenario, each managing its own setup data.
5. Runs the new tests twice to check they are deterministic; a test that catches a real bug is kept failing and the bug is reported (assertions are not weakened).
6. Reports coverage, skipped items, bugs found, and the exact command — **in chat**. Since v7.0.0 there is no `test-summary-<slug>` file.

If no test setup exists, it proposes one and waits for approval before installing anything.

## 4. TEA (Test Architect)

- Agent: **Murat**. Catalog summary: "Test strategy, automation, test review, traceability, and release-gate decisions through a dedicated test architect agent (Murat) and eight testing workflows." Catalog tier `partner`.
- Install: `npx skills add bmad-code-org/bmad-method-test-architecture-enterprise --skill '*'` then `bmad setup tea`; or the plugin `bmad-tea` from `bmad-code-org/bmad-plugins`.
- Skill IDs the main repo names: `bmad-tea-automate`, `bmad-tea-test-design` (optional risk-based test design first), `bmad-tea-trace` (optional requirement-to-test traceability afterwards). The other capabilities (test review, NFR assessments, release gates) are named only by description in the main repo; label them by description, not by a guessed ID.
- **ATDD:** Automate's red mode writes failing acceptance tests before implementation. To run ATDD before coding on the full build route, customize the build's implementation handoff through `bmad-customize` (`implementation_handoff`).
- TEA restates the ticket-identity rules for its own artifacts in `skills/bmod-tea/contracts/story-identity.md` in its repository (named by `tools/ticket-tree-rules.md`; not read by this guide).

## 5. v6 → v7 Names

| v6.12 (as `bmad-guide` documented) | v7.2.1 main-repo docs |
|---|---|
| `bmad-testarch-automate` | `bmad-tea-automate` |
| `bmad-testarch-test-design` | `bmad-tea-test-design` |
| `bmad-testarch-trace` | `bmad-tea-trace` |

These are names in docs, not entries in any `retired.toml` of the main repo; confirm against the installed TEA version.

## 6. Control Tower Note

The CT `bmad7` adapter's verification layer uses TEA when installed (`requires_module: tea`) and `bmad-qa-generate-e2e-tests` as the alternative. See `ct-routing.md` § Verification Layer.
