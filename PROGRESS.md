# PROGRESS.md — PR #1412 CI Unblock

## PR #1284 Review Re-fire NO-OP — 2026-11-28

Finding: re-fired card t_0994ac50 (already done since 2026-10-01, pin 5963fc77) → Status: NO-OP dedup close, fourth cycle; PR #1284 MERGED 2026-09-25 at head 22a1cebd, our review 5317551633 already stands at that exact head; nothing published → Files touched: `artifacts/pr1284_refire_20261128/REPORT.md`, `artifacts/pr1284_refire_20261128/PROGRESS.md`, `artifacts/pr1284_refire_20261128/raw/*.json`, `PROGRESS.md`, `REPORT.md`, gate state `prs.1284`, `~/reports/reviews/plebeian-pr-reviews-t_0994ac50-kimi.md`, kanban comment on t_0994ac50.

No GitHub or board mutations beyond the card comment. Full report: `artifacts/pr1284_refire_20261128/REPORT.md`.

## PR #1226 Review Tree Retirement — 2026-11-28

Finding: requested retirement was already executed on 2026-10-29 → Status: verified no-op; all 16 targeted review cards remain archived, operator card `t_68bf065d` is done, PR #1226 remains closed and unmerged → Files touched: `artifacts/pr1226_retire/REVERIFICATION_20261128.md`, `artifacts/pr1226_retire/reverification_20261128_cards.json`, `artifacts/pr1226_retire/PROGRESS_20261128.md`, `PROGRESS.md`, `REPORT.md`.

No GitHub or board mutations were made in this run. Full report: `artifacts/pr1226_retire/REVERIFICATION_20261128.md`.

## Earlier Task — PR #1412 CI Unblock

## Finding

PR #1412 (`feat: sdk port`, author hkarani) has failing `unit-integration`, `e2e-grep`, `footprint`, and `prettier` checks at unchanged head `9172219ef2c59e21a79fb5fc9a81706ef36b3f52` on `PlebeianApp:feat/architecutre`.

## Status

Complete: a prior session already delivered the requested diagnostic comment and fork patch PR. This session re-read the live PR head, failing job logs, comments, patch branch, and committed verification artifacts. It created no duplicate comment or PR and did not push to the author's branch.

- [x] Read `unit-integration` log for run 38737121515 / job 116429137515: module loading fails on undeclared `applesauce-loaders/loaders`; the log ends with 1600 pass, 48 fail, and 46 errors.
- [x] Read `footprint` log for run 38737121258 / job 116429136786: 148 files import `@nostr-dev-kit`, above baseline 147.
- [x] Confirmed the existing diagnostic names `unit-integration`, `e2e-grep`, `footprint`, and `prettier`, with concrete fixes and the remaining compatibility blockers.
- [x] Confirmed PR #1425 is OPEN and MERGEABLE/CLEAN, with base OID exactly matching PR #1412's current head. Its bot-owned head is `eb3520f9d360cb7059c796fa119cde91d0bc5e90`.
- [x] Read the patch PR's remote branch back through `git ls-remote` and inspected its committed source diff and local test logs. It includes dependencies, NDK-boundary consolidation, Prettier changes, and a later event-helper compatibility fix.
- [x] Corrected stale report statements that described the three non-formatting failures as non-mechanical and claimed two new NDK importers.
- [x] No new tests, builds, services, workflow runs, or merges were triggered during this duplicate-work verification.

## Delivered

- Diagnostic: https://github.com/PlebeianApp/market/pull/1412#issuecomment-6424780444
- Fork patch: https://github.com/PlebeianApp/market/pull/1425
- Patch link on the source PR: https://github.com/PlebeianApp/market/pull/1412#issuecomment-6425137512
- Full final report: `REPORT.md` at the worktree root.

## Files Touched

- `PROGRESS.md` — replaced stale pending status with verified final state.
- `REPORT.md` — full diagnosis, live links, committed local verification, limitations, and remaining steps.

## Remaining Steps for the Author/Maintainers

1. Reconcile the deleted Core Nostr APIs and missing barrel exports with the app, including the remaining NIP-17/NIP-59 behavior mismatches described in the diagnostic.
2. Review and merge PR #1425 into `PlebeianApp:feat/architecutre` if desired; its current GitHub status-check rollup is empty, so no patch-PR CI pass is claimed.
3. Re-run the full unit and browser E2E gates in CI or an explicitly approved local-service environment after the compatibility work.
