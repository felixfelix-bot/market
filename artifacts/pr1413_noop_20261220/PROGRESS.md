# PROGRESS.md — PR #1413 instance-literals CI unblock (fleet offload, 2026-12-20)

## Finding

#1413 (hkarani, "feat:cms spike") failing check `instance-literals` — CONFIRMED
first-hand at head `f9265c63`: `scripts/check-instance-literals.sh` reports
`76 occurrence(s) (baseline: 71)` → ADR-018 guard fails.

## Status: NO-OP — premise already satisfied; zero GitHub writes

Two independent reasons the requested action cannot/should not be performed:

1. **Already done.** Our lane (felixfelix-bot) posted both required items on
   2026-11-28, before this run:
   - diagnostic comment (check name + exact fix): issuecomment-**7242605052**
   - fenced-diff patch fallback: issuecomment-**7242663126**
     Per fleet dedup rule: never re-post.
2. **PR is CLOSED** (2026-12-11T14:00:58Z, by ChiefmonkeyArt; not merged) and the
   head branch `feat/cms-spike` is gone from the remote (only
   `refs/pull/1413/head` survives). No comment channel is meaningful and no
   cross-fork PR can target a deleted branch.
3. **No write credentials in this environment**: gh token 401, all three
   remotes reject HTTPS push (`Invalid username or token`), unauthenticated
   comment POST → 401. So no comment and no fork PR were attempted as writes.

## Verified this run

- Guard at head `f9265c63` (clean `git archive` extract to /tmp/head1413):
  `76 occurrence(s) (baseline: 71)` + `::error::ADR-018 ... increased from 71 to 76`
- Existing patch `artifacts/pr1413-instance-literals.patch` applies cleanly
  (`patch -p1` on the head tree, 3/3 files) and takes the guard to
  `71 occurrence(s) (baseline: 71)` / `OK`.
- Also failing at this head (out of scope of this card, recorded for honesty):
  - `footprint`: NDK imports 150 vs baseline 147 (separate ADR-0002 guard)
  - `e2e-grep`: failed at step "Install Playwright browsers" — infra, not code

## Files touched (this run, local only)

- artifacts/pr1413_noop_20261220/REPORT.md
- artifacts/pr1413_noop_20261220/PROGRESS.md
- artifacts/pr1413_noop_20261220/raw/\*.json (head guard output, PR/comment/job metadata)
- PROGRESS.md, REPORT.md (root) — pointer stubs
