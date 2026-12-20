# REPORT — PR #1413 `instance-literals` CI unblock — NO-OP (2026-12-20)

Full report: `artifacts/pr1413_noop_20261220/REPORT.md`.

Fleet-offload dispatch (external author hkarani): unblock CI on PR #1413
"feat:cms spike", failing check `instance-literals`. Head
`f9265c6326980bace998dbe31d18e41da1b3909d`.

The premise "diagnose and post a fix" is already satisfied, and the PR is
closed — so this run made **zero GitHub writes**.

- Finding CONFIRMED first-hand at the head, not carried from the earlier
  report: a clean `git archive` extract of `f9265c63` makes
  `scripts/check-instance-literals.sh` exit 1 with `76 occurrence(s)
(baseline: 71)` / `::error::ADR-018 instance-literal footprint increased from
71 to 76.` The five additions are 1x `Plebeian Market` in
  `src/config/storefrontThemes.ts` and 2x `plebeian-market` in each of
  `src/queries/nip05.tsx` and `src/queries/vanity.tsx`.
- Exact fix (unchanged from what was published): make the default theme
  description instance-neutral, and replace the four
  `handlerId || 'plebeian-market-handler'` fallbacks with
  `handlerId || DEFAULT_INSTANCE_CONFIG.handlerId` imported from
  `@/lib/instance-config`. `DEFAULT_INSTANCE_CONFIG.handlerId` is
  `'plebeian-market-handler'` (`src/lib/instance-config.ts:80`), so behavior is
  identical and the guard returns to 71. Do not raise the baseline.
- Already delivered by this lane on 2026-11-28, before this run: diagnostic
  comment **7242605052** (check name + exact fix) and fenced-diff patch
  fallback **7242663126**. Per the fleet dedup rule, no re-post.
- PR is **CLOSED** (2026-12-11T14:00:58Z, ChiefmonkeyArt, not merged) and head
  branch `feat/cms-spike` was deleted at 14:01:14Z; `git ls-remote origin
refs/heads/feat/cms-spike` returns empty and only `refs/pull/1413/head`
  survives. The brief's `hkarani:<headRef>` target never existed — the head
  always lived in `PlebeianApp/market` — and a cross-fork PR cannot target a
  deleted branch.
- No write credentials in this environment, verified rather than assumed: `gh
auth status` reports the stored felixfelix-bot token invalid (both
  `oauth_token`s → API 401), `git push --dry-run` is rejected by all three
  remotes (`origin`, `c03rad0r`, `fork`) with "Invalid username or token", and
  an unauthenticated comment POST returns 401. No hook bypass was attempted.
- Re-validated the published patch instead of trusting it: it applies cleanly
  (`patch -p1`, 3/3 files, no fuzz or rejects) to a fresh extract of the head
  and takes the guard to `71 occurrence(s) (baseline: 71)` / `OK`.
- Sibling failures at the same head, explicitly out of this card's scope:
  `footprint` (NDK imports 147→150, a separate ADR-0002 guard, reproduced
  locally) and `e2e-grep` (failed at the "Install Playwright browsers" step —
  CI infrastructure, not code). `prettier`, `unit-integration`,
  `security-scan`, `auctions-surface` passed; `e2e-full` was skipped.

Evidence: `artifacts/pr1413_noop_20261220/` (guard output at head and after
patch, slimmed PR/comment/check-run metadata). The earlier patch workspace is
untouched at `/home/c03rad0r/repos/market-pr1413-ci` (branch
`ci/pr1413-instance-literals-felixfelix`).

Nothing further can be done by this worker while the PR is closed. If it is
ever reopened: apply `artifacts/pr1413-instance-literals.patch`, re-run
`instance-literals`, then address `footprint` and the `e2e-grep` Playwright
install failure separately.
