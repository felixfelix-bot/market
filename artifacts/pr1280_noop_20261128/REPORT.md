# REPORT — PR #1280 review re-fire at 2386aed3 — NO-OP dedup close (third cycle)

Card: plebeian-pr-reviews:t_a84ac8e9 — "Review PR #1280: feat(auctions):
bid-time collateral verification via NUT-12 DLEQ (ADR-0011)" — assignee
worker-reviewer-glm (me). Re-fired 2026-11-28 with the same pinned head as the
2026-10-29 closure. Run: worker-reviewer-glm session (model glm-5.3, family
zhipu, tier/review-glm). Fleet routing: `reviewer:glm gate2:ds`.

## 1. Verdict

**NO-OP dedup — the review-of-record at the pinned head already exists and
stands; nothing re-published.** The published review at head `2386aed3…`
(felixfelix-bot 5312181896, COMMENTED, verdict **APPROVED** in body citing
the head SHA, zero change requests) IS this lane's deliverable. The PR is
MERGED; a second review is duplicate noise (AACR) and cannot change any
outcome. All of the dispatch's substantive requirements are already
discharged and were re-verified live this run:

- Review published citing the head SHA: 5312181896 (2026-09-25T01:19:37Z,
  by the prior run of this very card).
- **APPROVED** stated in the body: yes, at the head, no change requests
  (residual 2x[NIT] + 1x[INFO], non-blocking).
- `last_reviewed_sha` recorded in gate state: yes
  (`prs.1280.last_reviewed_sha == 2386aed3…`, present since 2026-10-01,
  verified first-party, re-asserted + refreshed this run).
- GATE 2.5 cold audit: discharged in prior runs — four worker-reviewer-ds
  audit cards (t_6e48dc33 draft, t_1bc2df21 posted, t_815e711b re-review
  draft @ 04bdc1d8, t_0f863582 posted re-review) all `done`, plus the
  2026-10-29 deepseek closure audit of the posted artifact. No new draft
  exists this run, so nothing to audit.

## 2. Decisive facts (all verified live this run, first-party)

| Fact | Value | Source |
|---|---|---|
| PR state | MERGED 2026-09-24T23:56:08Z, merge `ea7b4b12` | gh pr view 1280 |
| Head (== card pin) | `2386aed3b75ad7db785e9dfcda65422a8642cef6` | live API |
| Review-of-record | felixfelix-bot 5312181896, COMMENTED, commit_id == head, 2026-09-25T01:19:37Z | gh api (paginated) |
| Review verdict | APPROVED in body, head SHA cited, no change requests (2x[NIT]+1x[INFO]) | body fetched this run (7041 chars) |
| Maintainer approval | maximotodev 5311651893, APPROVED, commit_id == head | gh api |
| Post-review activity | 0 reviews, 0 comments after 2026-09-25T01:19:37Z; updatedAt frozen at that time; last issue comment 2026-09-24T23:47:11Z | live API |
| CI at head | 6 success + 1 skipped (e2e-full dispatch-only), 7 check-runs, paginated | gh api check-runs |
| Head commit | maintainer-authored "fix(auctions): harden rebid collateral validation", 6 files +773/−228 — matches the review's delta description | git show (local) |
| Gate state | prs.1280 present, last_reviewed_sha == head, 50 PR keys | state file keys checked |

Live `reviewDecision` reads REVIEW_REQUIRED where the 2026-10-29 run recorded
APPROVED. Not new activity (zero reviews/comments since 2026-09-25;
updatedAt frozen) — a GitHub-side recomputation on the merged PR. Noted, not
actionable.

## 3. First-party re-verification of the review-of-record's citations

Every `file:line` the published review cites re-resolved at the head commit
via `git show`:

- `src/lib/auction/bidValidation.ts:273` — `MAX_COLLATERAL_CHAIN_LENGTH = 256` ✓
- `bidValidation.ts:283` — `verifyBidCollateralChain` ✓
- `bidValidation.ts:349` — per-leg `verifyBidDleqWithKeysets({mint, legDelta:
  requiredAmount, proofs})` (per-leg DLEQ delta binding, the carried-RISK fix) ✓
- `bidValidation.ts:583-586` — `hasDisqualifyingSpentLeg` (per-leg NUT-7
  spent disqualification with the narrow post-settlement exception) ✓
- `src/lib/auction/settlementDescriptor.ts:468` — `hasCompleteTrustedReleaseChain` ✓
- `src/lib/schemas/auction/bidEvent.ts:67` — stale
  `computeLegLockedAmounts` placeholder comment (the [NIT]) ✓
- `src/server/auction-validator/lifecycle.ts:348-354` — `deriveBidLegAmount`
  crediting deltas across a cross-bidder parent (the second [NIT],
  pre-existing) ✓
- `computeLegLockedAmounts` exists nowhere at the head except the
  bidEvent.ts:67 comment (`git grep` at the commit: single hit) ✓
- Chain-authority attack test block present:
  `computeValidatedBids.test.ts:475` ("rebid collateral-chain authority") ✓
- PR body cites "current head 2386aed3" (carried R2 resolved) ✓

## 4. Actions taken this run (all observed in tool output)

1. Live re-verification of PR state, head, review-of-record, maintainer
   approval, zero post-review activity, CI at head (§2).
2. First-party re-resolution of all review citations at the head (§3).
3. Confirmed no new 1280/DLEQ card on the board; card t_a84ac8e9 `done`.
4. Refreshed gate state prs.1280: backup
   `.bak_t_a84ac8e9_20261128T173918Z`, `last_reviewed_sha` re-asserted ==
   head, `last_checked` = 2026-11-28T17:39:18Z, note prepended with this
   run's verification, 50 PR keys preserved (post-write assert).
5. Appended "Re-fire verification — 2026-11-28" section to the own-tid
   artifact, mirrored byte-identical to both homes (5226 bytes):
   `~/reports/reviews/plebeian-pr-reviews-t_a84ac8e9-glm.md` and
   `boards/plebeian-pr-reviews/attachments/t_a84ac8e9/REVIEW.md`.
6. Kanban comment posted on t_a84ac8e9 documenting the re-fire + verification
   + loop note (includes reviewer_model/review_tier lines).
7. Repo evidence committed and pushed (see §5).
8. Post-check: live gate engine on the card →
   **tier=docs, verdict=pass, missing=[], review_artifact=true,
   review_published=true**; card status `done` (completed 2026-10-29).

## 5. GitHub writes: NONE to PlebeianApp/market (deliberate)

No review, no comment, no commit on the upstream PR. The review-of-record at
the head is the lane's deliverable and stands. Evidence artifacts only on the
fork: branch `review/pr1280-noop-20261128` (remote fork = felixfelix-bot;
c03rad0r remote 403s for this bot).

## 6. Loop note for the operator

This is the third cycle on this lane (2026-09-25 publish+complete →
2026-10-26 promote → 2026-10-29 NO-OP re-close via docs-tier declaration →
2026-11-28 re-fire, closed here by documentation). The card itself is green
(engine verdict pass since 2026-10-29); `prs.1280.last_reviewed_sha` has
pointed at the head since 2026-10-01. Whatever re-created this dispatch is
upstream of the card (dispatcher dedup on card re-creation vs. head SHA), not
missing evidence here. The comment on the card states the same.

## 7. Remaining steps

None — all steps of the re-fire executed. If the dispatcher re-fires a fourth
time, the honest action is exactly this one (re-verify, document, comment) or
an operator fix of the re-dispatch trigger.

## 8. Raw evidence (artifacts/pr1280_noop_20261128/raw/)

- pr_meta.json — live PR snapshot (state, mergedAt, headRefOid, updatedAt)
- review_5312181896.json — full review-of-record (fetched this run)
- checkruns_head.json — CI check-runs at the head (7, paginated)

reviewer_model: glm-5.3
review_tier: tier/review-glm
