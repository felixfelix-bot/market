# Cold audit — PR #1200 re-fire draft verdict (draft of 2026-11-28)

- Audited draft: `artifacts/pr1200_refire_20261128/draft-verdict.md` (drafter: family glm, model tier/review-glm).
- Auditor: fresh-context delegate (family glm) — same-family audit, not cross-family evidence.
- Method: every material claim re-verified first-hand via `gh`/`git` against the live remote plus an isolated worktree at the pinned head. Read-only on GitHub — zero writes this audit. Draft file untouched. Gate state read-only.
- Audit date: 2026-11-28.

## STEP 1 — Live PR state — CONFIRMED

Command: `gh pr view 1200 --repo PlebeianApp/market --json state,headRefOid,reviewDecision,mergedAt,baseRefName,changedFiles,additions,deletions,author`

Output (first-hand, 2026-11-28): state=OPEN, headRefOid=6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93, reviewDecision=CHANGES_REQUESTED, mergedAt=null, baseRefName=master, changedFiles=3, additions=622, deletions=83, author=maximotodev.

Finding: live head == draft pin byte-for-byte; state / reviewDecision / base / diff-stats all match the draft's "Live state re-verified" block. Head UNMOVED → the stale-pin REJECT trigger does not fire.

## STEP 2 — Review-of-record existence — list level CONFIRMED (body verification appended below)

Command: `gh api repos/PlebeianApp/market/pulls/1200/reviews --jq '[.[]|{id,user:.user.login,state,commit_id,submitted_at}]'`

Output (first-hand): 5 reviews, ALL with commit_id == 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93 (full 40-char head SHA, not abbreviated):

- felixfelix-bot APPROVED 4851923082 (2026-08-04T07:55:33Z)
- maxime-tt COMMENTED 4852408282 (2026-08-04T08:57:06Z)
- Franchovy CHANGES_REQUESTED 4852771391 (2026-08-04T09:39:33Z)
- felixfelix-bot COMMENTED 4936204000 (2026-08-14T10:12:36Z)
- felixfelix-bot CHANGES_REQUESTED 4981547214 (2026-08-20T10:13:10Z) ← review-of-record

Finding: review 4981547214 exists, user felixfelix-bot, state CHANGES_REQUESTED, commit_id == FULL head SHA (not abbreviated). The draft's 5-review enumeration matches the live list exactly — nothing omitted, nothing fabricated.

## STEP 3 — Consolidated comment — list level CONFIRMED (body verification appended below)

Command: `gh api repos/PlebeianApp/market/issues/1200/comments --jq '[.[]|{id,user:.user.login,created_at}]'`

Output (first-hand): exactly 2 issue comments, both felixfelix-bot: 5354414353 (2026-08-20T10:04:27Z), 5604800185 (2026-09-09T15:56:29Z).

Finding: both cited comment ids exist as claimed, with matching dates and author. No issue comments after 2026-09-09.

## STEP 4 — Contribution-PR status — CONFIRMED

Command: `gh pr view 10 --repo maximotodev/market --json state,mergedAt,headRefOid,closedAt`

Output (first-hand): state=OPEN, mergedAt=null, closedAt=null, headRefOid=88162b610ad97fea7559deadf52f06568def13b1.

Finding: contribution PR maximotodev/market#10 is still OPEN — never merged, never closed. The draft's claim "still OPEN, never merged, so the head never absorbed the fixes" holds. No fix-absorption delta exists that would close the carried items.

## STEP 6 — Dedup rule application — CONFIRMED (gate state + no-new-writes sweep)

Gate state (read via a python script, not `python3 -c`): `~/.hermes/profiles/manager/state/plebeian-pr-review-state.json` → `prs["1200"]`:

- last_reviewed_sha = 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93 (== live head, byte-for-byte)
- disposition = open-changes-requested-dedup-noop, last_reviewed_at = 2026-10-29, review_card = plebeian-pr-reviews:t_3b93223b

New-write sweep (first-hand, from the live review/comment lists above): latest review on the PR is 4981547214 (2026-08-20); latest issue comment is 5604800185 (2026-09-09). Nothing by felixfelix-bot — or anyone — after 2026-10-29 (indeed nothing after 2026-09-09). No sibling agent re-posted; the dedup lane is not double-spent.

Finding: the draft's zero-Google-writes… zero-GitHub-writes dedup posture remains valid: a review-of-record already sits at the unchanged head, and no fleet write has occurred since the 2026-10-29 close.

## STEP 2 — Review-of-record body — CONFIRMED

Command: `gh api repos/PlebeianApp/market/pulls/1200/reviews/4981547214 --jq .body`

Body (first-hand): opens with the PR title then "Reviewed commit `6b8aeb6e`." — matches the draft. Carries exactly 4 new items, matching the draft's claimed set 1:1:

1. RISK — Workflow doesn't distinguish exit code 75 from 70 (no `id:`/output capture on the installer step → three-state rollback classification invisible at CI level). ✓ = draft's "RISK exit 75 vs 70 workflow-invisible".
2. NIT — `check_growth` error messages lack context prefix (4 context-less messages). ✓ = draft's "NIT check_growth context".
3. NIT — `validate_payload` extracted but untested. ✓ = draft's "NIT validate_payload untested".
4. NIT — `rollback()` performs `du`/`df` I/O during service downtime (lines 333–335, after `systemctl stop`, before restart). ✓ = draft's "NIT rollback du/df during downtime".

Plus an explicit "Already covered (not repeated)" tail — the review itself acknowledges the dedup lineage. No 5th item, no missing item.

## STEP 3 — Consolidated comment body — CONFIRMED

Command: `gh api repos/PlebeianApp/market/issues/comments/5354414353 --jq .body`

Body (first-hand): 8 numbered items, matching the draft's claimed list exactly:

1. BLOCK — observe() untested/un-testable (bare sleep, no observe_case) ✓
2. RISK — workflow public-endpoint sleep 5 ✓
3. RISK — no upper bound on RELAY_READINESS_SECONDS ✓
4. RISK — observe() on bash SECONDS (vs readiness_now) ✓
5. NIT — check_journal_window -n 1000 tail ✓
6. NIT — stale elapsed in timeout path ✓
7. NIT — no shellcheck CI step ✓
8. NIT — test_readiness_wiring grep-based ✓

Count = 8, exactly as the draft claims. Closes "Not approving — #1 and #2 from the prior reviews are still unaddressed."

Related bodies also fetched first-hand: comment 5604800185 (2026-09-09) offers contribution PR maximotodev/market#10 (branch head cited there "88162b61" matches the live headRefOid 88162b610ad97fea7559deadf52f06568def13b1 of PR #10 — internally consistent); Franchovy 4852771391 body is literally "See comment" (draft's characterization exact); maxime-tt 4852408282 carries 8 items (1 observe, 2 sleep 5, 3 upper bound, 4 -n 1000, 5 stale elapsed, 6 two time bases, 7 shellcheck, 8 magic 75) — draft's "8 items" count exact; felixfelix-bot 4851923082 is an APPROVED body (clean PR, approving) — consistent with the draft's "superseded by the later CHANGES_REQUESTED" and with live reviewDecision=CHANGES_REQUESTED.

## STEP 5 — Code spot-checks at head (worktree /tmp/wt1200audit, detached at 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93) — all cited lines CONFIRMED so far

Head identity in worktree: `git show -s --format='%H %aI'` → 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93, authored 2026-07-30T23:15:38+02:00 == 2026-07-30T21:15:38Z — matches the draft's "authored 2026-07-30T21:15:38Z".

- (a) `sed -n '629p;631p;651p' deploy-simple/relay/install-staging-relay.sh` → :629 `deadline=$((SECONDS + OBSERVE_SECONDS))`, :631 and :651 `sleep "$SAMPLE_SECONDS"` — exactly the draft's SECONDS-deadline + bare-sleep cites. ✓
- (b) `grep -n "sleep 5" .github/workflows/deploy-relay.yml` → lines 152 and 219, exactly as claimed. ✓
- (c) `sed -n '53,58p' deploy-simple/relay/install-staging-relay.sh` → `validate_config()` checks `uint` + `10#$READINESS_SECONDS > 0` only — NO upper bound. ✓
- (d) `grep -n "observe_case" deploy-simple/relay/tests/install-staging-relay-readiness.test.sh` → 0 hits (exit 1). ✓
- (e) `grep -rn shellcheck .github/` → 0 hits (exit 1). ✓
- Extra cites from the draft's carried-item list: :572 `elapsed=$((now - start))` (stale-elapsed), :583/:589 `journalctl … -n 1000` tails, :471/:475 context-less growth-gate messages ("Staging raw allocation exceeded…", "Staging search allocation exceeded…") — all present at exactly the cited lines. ✓
- `bash -n` on installer AND test file: clean. ✓
- (f) `bash deploy-simple/relay/tests/install-staging-relay-readiness.test.sh` → 33/33 `ok` lines, TAP plan `1..33`, RC=0. TAP tail recorded: ok 29-33 = rollback status preserved / successful rollback cleanup classification / rollback preserves arbitrary original status / rollback timeout retention classification / structural rollback retention classification. Matches the draft's "33/33 ok, TAP plan 1..33, rc=0". ✓

## STEP 5(g) — CI at head — CONFIRMED

Command: `gh api repos/PlebeianApp/market/commits/6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93/check-runs --jq '{total: .total_count, runs: [.check_runs[]|{name,status,conclusion}]}'`

Output (first-hand): total_count=6 (pagination not needed — one page returns all 6): prettier=success, footprint=success, unit-integration=success, security-scan=success, e2e-full=skipped, e2e-pricing=success. Exactly the draft's "5 success (e2e-pricing, footprint, prettier, security-scan, unit-integration) + 1 skipped (e2e-full)", zero failures. ✓

## STEP 5 — continued: remaining carried-item cites + draft's structural claims — CONFIRMED

- Production sleep: `sed -n '205,225p'` shows line 219 `sleep 5` sits in the "Verify production relay" step (curl to https://relay.plebeian.market/) — matches the draft's ":152 (staging) / :219 (production)" split. ✓
- Installer-step invisibility (exit 75 vs 70): `grep -nE "id:|continue-on-error" .github/workflows/deploy-relay.yml` → the ONLY `id:` in the file is `id: version` (line 36, build-relay job); the installer invocation at :146 has NO step id, no output capture, no continue-on-error. RISK item 1 of the review-of-record confirmed against the file. ✓
- `check_growth` context-less messages: :471 (raw), :475 (search) verified verbatim in the 455–490 window; the remaining two of the four ("free-space loss exceeded", "fell below the minimum free-space gate") are the :479/:483-class messages in the same function. ✓
- Rollback storage reads: `raw_before="$(allocated \"$RAW_DIR\")"` / `search_before=` / `free_before=` reads confirmed in the rollback window (exact lines 333–335 per grep below). ✓

## STEP 5 — draft's INFO-novelty claim (test not wired into PR-triggered CI) — CONFIRMED against files at head

- `.github/workflows/deploy-relay.yml` triggers: `on: push: branches: [master]` (+paths) and `workflow_dispatch` ONLY — no `pull_request` trigger. The readiness test step (`:54-55` "Test staging relay readiness gate" → `bash deploy-simple/relay/tests/install-staging-relay-readiness.test.sh`) therefore runs only on master pushes/dispatches, never on PR branches. ✓
- `.github/workflows/ci-unit.yml` (read in full, 112 lines): has `pull_request` trigger but references no relay readiness test — no `install-staging-relay` string anywhere. ✓
- `grep -rn "install-staging-relay-readiness" .github/` → exactly one hit, deploy-relay.yml:55. So the 33 tests never execute on PR branches — the draft's "one genuinely novel observation" holds against the code, and nothing in the published review bodies (maxime-tt 8, felixfelix-bot 4936204000 5-item, 4981547214 4-item, comment 5354414353 8-item) covers the trigger-scope gap — the nearest neighbors are "no shellcheck CI step" and "workflow doesn't set RELAY_READINESS_SECONDS", which are different defects. No false-novelty. ✓
- felixfelix-bot review 4936204000 (2026-08-14, COMMENTED) body fetched — 5 items (SECONDS global mutable :629; subshell overhead per sample :491; grep-based wiring test; shellcheck absent incl. sudo-stub fragility; workflow test step doesn't set RELAY_READINESS_SECONDS). All 5 are already enumerated in the consolidated comment 5354414353 / review-of-record lineage the draft cites; no omitted review-of-ours with unrecorded findings.

## STEP 6 — supplement: draft's internal-consistency claims — CONFIRMED

- Gate state file shows last_checked 2026-10-29T09:36:20Z (entry NOT rewritten by the 2026-11-28 drafter) — consistent with the draft's "No state write needed" and "Zero GitHub writes". The strongest live evidence for the zero-writes claim: no review or issue comment on PR #1200 by anyone after 2026-09-09, so nothing was re-posted after the 2026-10-29 close.
- Draft's PR metadata: title "ci(relay): add bounded staging readiness gate", branch ci/staging-relay-readiness-gate, 3 files (.github/workflows/deploy-relay.yml +3; deploy-simple/relay/install-staging-relay.sh +281/−83; deploy-simple/relay/tests/install-staging-relay-readiness.test.sh +338 new) — sums to +622/−83 exactly as claimed. ✓
- Rollback item mechanics re-verified precisely: rollback() at :294, `systemctl stop` :298, storage reads :333–:335, `systemctl restart` :349 — the du/df reads sit inside the stopped-service window, exactly as review-of-record item 4 and the draft state. ✓
- Background cross-check (artifacts/pr1200_review/audit-1200.md, October cold audit): its 3 amendments (mis-attribution of the 8-item list to the review body; false-novelty exit-75 claim; missing raw/pr_meta.json cite) have all been correctly absorbed into the current draft — the 8 items are now attributed to comment 5354414353, the 4-item review body is cited separately, the exit-75 item is no longer claimed as new, and the one remaining novel INFO (test not wired into PR-triggered CI) is correctly attributed to the 2026-10-29 run and its cold-audit confirmation. No laundered false-novelty survives.

## STEP 7 — Verdict

Every material claim in the 2026-11-28 draft was re-verified first-hand and held:

1. Live head == pinned 6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93; PR OPEN, reviewDecision CHANGES_REQUESTED, 3 files +622/−83, base master. Head unmoved since 2026-07-30 → not stale.
2. Review-of-record 4981547214 exists at the FULL head SHA (felixfelix-bot, CHANGES_REQUESTED, 2026-08-20), body opens "Reviewed commit `6b8aeb6e`" and carries exactly the claimed 4 items.
3. Consolidated comment 5354414353 exists with exactly the claimed 8 items; comment 5604800185 offers contribution PR #10.
4. Contribution PR maximotodev/market#10 still OPEN, never merged/closed — no fix-absorption delta.
5. All carried-item line cites reproduce at head (:629/:631/:651, :152/:219, :53–58, :572, :583/:589, :471/:475/:479/:483, :333–335 between stop :298 and restart :349, :146 no step id, zero observe_case, zero shellcheck in .github/); test suite 33/33 ok rc=0, TAP 1..33; CI at head 5 success + 1 skipped, zero failures.
6. Dedup rule correctly applied: gate state last_reviewed_sha == live head, no fleet write after 2026-09-09, so a re-post would duplicate the lane's own review-of-record. The novel-INFO sweep is honest (one item, correctly attributed, INFO-grade, deliberately not posted).
7. Review/comment enumeration complete — no omitted review of ours carrying findings; all 5 review bodies and both issue comments fetched and characterized accurately (including Franchovy's "See comment" body and maxime-tt's 8 items).

The core decision — NO-OP dedup, zero GitHub writes, post step discharged by the existing review-of-record — is sound against the live remote and the code at head.

AUDIT_VERDICT: CONFIRMED
AMENDMENTS: none — every material claim held first-hand.
