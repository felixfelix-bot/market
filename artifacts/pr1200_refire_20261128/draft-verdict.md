# DRAFT VERDICT — PR #1200 review re-fire (2026-11-28)

Task: Review PlebeianApp/market ci/staging-relay-readiness-gate at 6b8aeb6ea1b4 (PR #1200, author maximotodev). Fleet routing reviewer:glm gate2:ds. Method: linus-review. Card of record: plebeian-pr-reviews:t_3b93223b (completed 2026-10-29, NO-OP dedup close, evidence artifacts/pr1200_review/).

## Verdict

**NO-OP dedup — do NOT re-post a review; the review-of-record already sits at the live head.**

The PR head is unmoved (live headRefOid == pinned 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93, authored 2026-07-30T21:15:38Z). Our fleet identity's review-of-record — felixfelix-bot CHANGES_REQUESTED review id 4981547214 (2026-08-20, commit_id == head, body opens "Reviewed commit `6b8aeb6e`") plus felixfelix-bot consolidated issue comment id 5354414353 (8 consolidated items) — already stands at that head. Per the fleet rule (a felixfelix-bot review at a PR's live head IS the review-of-record), a second review post would duplicate the lane's own verdict. reviewDecision=CHANGES_REQUESTED already reflects the open items on the PR.

The task's "post via gh pr review" step is discharged by the existing review-of-record; no APPROVED statement is required because there ARE change requests already on the record at this head.

## Live state re-verified this run (2026-11-28, first-hand)

- gh pr view 1200: state=OPEN, headRefOid=6b8aeb6ea1b4... (== pin), mergedAt=null, reviewDecision=CHANGES_REQUESTED, changedFiles=3, +622/−83.
- Reviews on the PR (5 total, all at commit 6b8aeb6ea1b4): felixfelix-bot APPROVED 4851923082 (2026-08-04, superseded by the later CHANGES_REQUESTED); maxime-tt COMMENTED 4852408282 (2026-08-04, 8 items); Franchovy CHANGES_REQUESTED 4852771391 (2026-08-04, body "See comment"); felixfelix-bot COMMENTED 4936204000 (2026-08-14); felixfelix-bot CHANGES_REQUESTED 4981547214 (2026-08-20) — review-of-record.
- Issue comments: felixfelix-bot 5354414353 (2026-08-20, 8 consolidated items) and 5604800185 (2026-09-09, fixes offered via contribution PR maximotodev/market#10 — live check today: still OPEN, never merged, so the head never absorbed the fixes).
- CI at head (check-runs, --paginate, all 6): 5 success (e2e-pricing, footprint, prettier, security-scan, unit-integration) + 1 skipped (e2e-full). No failed/timed-out check-runs.
- Gate state ~/.hermes/profiles/manager/state/plebeian-pr-review-state.json: prs["1200"].last_reviewed_sha == 6b8aeb6ea1b4... recorded 2026-10-29, disposition open-changes-requested-dedup-noop, review_card t_3b93223b.

## First-party re-verification at head (worktree /tmp/wt1200b, fresh this run)

- bash -n installer + test file: clean.
- bash deploy-simple/relay/tests/install-staging-relay-readiness.test.sh: 33/33 ok, TAP plan 1..33, rc=0.
- All carried open items confirmed still present in code at head:
  - observe() uses bash SECONDS + bare sleep: install-staging-relay.sh:629 (deadline=$((SECONDS + OBSERVE_SECONDS))), :631/:651 (sleep "$SAMPLE_SECONDS"), zero observe_case in the 33-test file.
  - Workflow public-endpoint sleep 5: deploy-relay.yml:152 (staging) / :219 (production).
  - No upper bound on RELAY_READINESS_SECONDS: validate_config install-staging-relay.sh:53-58 (>0 only).
  - -n 1000 journal tails: :583/:589. Stale elapsed in timeout path: :572 (elapsed=$((now - start)) reuses last in-loop now).
  - Zero shellcheck references in .github/. Installer step deploy-relay.yml:146 has no step id / output capture (exit 75 vs 70 invisible to the workflow caller).
  - check_growth error messages lack context prefix: install-staging-relay.sh:471/:475 (and :479/:483-class) vs check_runtime_sample's prefixed messages.
  - rollback() storage reads before restart — measured reads inside the stopped-service window.

## New sweep (linus method) — nothing new beyond the recorded INFO

The one genuinely novel observation (from the 2026-10-29 run, cold-audit CONFIRMED as new then) remains INFO-grade and was deliberately NOT posted per the dedup rule: the readiness test suite is not wired into any pull_request-triggered workflow (deploy-relay.yml:55 runs it only on master push / workflow_dispatch; ci-unit.yml does not reference it), so the 33 tests never execute on PR branches. No further new issues found in this re-sweep: the diff is identical to the one the review-of-record covers (same 3 files, same SHA), and all defect classes (fixed-sleep replacement, bounded config, three-state rollback classification, journal evidence, growth gates, test wiring) are already enumerated across 4981547214 + 5354414353 + prior reviews.

## Actions this run

1. Live re-verification of head, reviews, comments, CI, contribution-PR status (above).
2. Isolated worktree at head: syntax, full test suite 33/33, carried-item line cites re-confirmed.
3. Gate state re-verified: prs["1200"] entry already correct (last_reviewed_sha == live head); detector should not re-create cards. No state write needed.
4. Zero GitHub writes. Evidence under artifacts/pr1200_review/ (2026-10-29) + this re-fire's artifacts dir.
