# REPORT — PR #399 review re-fire at f0bf563f — NO-OP dedup close (2026-11-28)

Full report: `artifacts/pr399_refire_20261128/REPORT.md` (this file). Worker: fleet offload, worker-reviewer-glm (reviewer:glm gate2:ds).

## Task

Review PlebeianApp/market PR #399 "fix: correctly display sats price when editing fiat-priced products" (author BenGWeeks, branch fix/sats-price-displayed-as-fiat) at head `f0bf563f80fa126da83226b6181716f0c68a1b32`, apply linus-review, cross-family + gate 2.5 cold audit, then publish via `gh pr review` citing the head SHA, and record `last_reviewed_sha` in gate state.

## Outcome: NO-OP — review-of-record already at the live head

The dispatch premise is already satisfied. This exact lane ran on 2026-10-29 (artifacts/pr399_review/) and posted the formal review-of-record; the PR has not moved since. Per the fleet rule, a felixfelix-bot review at the PR's live head IS the review-of-record — dedup, never re-post. **Zero GitHub writes this run.** No new draft was produced, so gate 2.5 had no draft to audit; the prior run's cold audit (AUDIT_VERDICT: APPROVE_DRAFT_W_AMENDMENTS, all 10 claims CONFIRMED) stands.

## The review-of-record (published 2026-10-29, re-verified live this run)

Review **5696417699** — felixfelix-bot, **CHANGES_REQUESTED**, commit_id == `f0bf563f80fa126da83226b6181716f0c68a1b32` (the exact live head), 2026-10-29T10:43:36Z, body 5290 chars:

- **[BLOCK] `src/components/sheet-contents/products/tabs.tsx:97-105`** — the new sats→fiat sync in `handleBitcoinPriceChange` writes `fiatPrice: "0.00"` into the store when exchange rates are unavailable (`convertSatsToCurrency` returns 0 at :48/:51-52); fiat-mode publish prefers it via string-truthiness (`finalPrice = state.fiatPrice || state.price`, `src/lib/stores/product.ts:391`) and nothing downstream rejects it (`src/publish/products.tsx:117-118/:169-170` non-empty+numeric only; `ProductFormContent.tsx:47-53` gating has no price check) — the product goes live as free. Introduced by this diff; merged takeover #1231 added the `hasExchangeRates` guard (commit 480410ec) for this exact hole.
- **[RISK] `tabs.tsx:204-212`** — load effect gates only on `exchangeRates` truthiness; an empty/partial rates map passes and `convertCurrencyToSats` returns 0 (:61) storing `price: "0"`. Gate is `!price` (:205) so a landed "0" is truthy forever and never repaired. Master's successor: `Object.keys().length > 0` gate + `deriveSatsPriceFromFiat` (`src/lib/utils/productPriceResolution.ts`).
- **[INFO] `src/lib/stores/product.ts:391`** — string-truthiness fallback is the BLOCK enabler; successor's `resolvePublishPrice` (productPriceResolution.ts:119-137) fails closed.
- **[INFO]** Superseded: cherry-picked takeover #1231 MERGED 2026-08-18 (8841cc8d) carrying Ben's commits (c8b4d646, 7915135a) plus hardenings 480410ec + 2b51b504; issue #379 closed; maxime-tt directed closure in favor of #1231. Recommend close-as-superseded — a rebase would drop both hardenings and reintroduce the BLOCK into master's lineage.

The published body is preserved verbatim at `artifacts/pr399_review/review-body.md` (posted copy) and `artifacts/pr399_review/draft.md` (differs from posted bytes only in footer emphasis/blank line — findings identical).

## First-hand re-verification this run (not carried from the record)

- `gh pr view 399 --json state,headRefOid,author,reviewDecision,mergedAt,closedAt` → head `f0bf563f80fa...` == pin, OPEN, reviewDecision REVIEW_REQUIRED, unmerged (raw/pr399_meta_refire.json).
- `gh api .../pulls/399/reviews` → 9 reviews; exactly one formal verdict, review 5696417699, CHANGES_REQUESTED, commit_id == head; the other 8 are COMMENTED (copilot ×1, BenGWeeks ×3, felixfelix-bot ×4) (raw/reviews_refire.json).
- Fetched the review body live (`pulls/399/reviews/5696417699`): diff vs on-disk review-body.md/draft.md shows only (a) a blank line after "Trace, all at the reviewed head:" and (b) the footer line wrapped in `*...*` vs `_..._` — no substantive divergence; all findings/citations byte-identical.
- `gh api .../issues/399/comments` → 3 comments, none after 2026-10-29; `issues/399/timeline` last 5 events end with the 2026-09-17 "Rebase required." bot comment then the reviewed event — no new activity (raw/comments_refire.json).
- Head commit dated 2026-02-03; branch unchanged since (mergeable CONFLICTING) — the review is not stale relative to the branch.
- Spot-check citations at the pinned head via `git show f0bf563f:...`: tabs.tsx:48 `if (!exchangeRates) return 0`, :61 `if (!rate) return 0`, :102 `updateValues({ price: satsValue.toString(), fiatPrice: fiatValueStr })`, :205 `!price` gate, product.ts:391 `finalPrice = state.fiatPrice || state.price` — all resolve exactly.
- Supersession re-verified: fresh `git fetch origin master` then `git merge-base --is-ancestor 8841cc8d origin/master` → exit 0 (the #1231 merge is in master's lineage; the fix this PR proposes is already shipped, hardened).

## Gate 2.5 status (re-fire)

No new draft exists this run, so there is no draft to cold-audit. The 2026-10-29 run's gate 2.5 record stands: `worker-reviewer-ds` is not provisioned on this node (`~/.hermes/profiles/` holds glm/kimi/qwen reviewers only — re-checked this session), so the gate was discharged then as an independent fresh-context delegate cold audit (same family as the drafting lane — disclosed, no cross-family token claimed), verdict APPROVE_DRAFT_W_AMENDMENTS with all 10 claims CONFIRMED and amendments applied before posting. Verbatim copy: `artifacts/pr399_review/audit-verdict.md`.

## Gate state (step 3 of the dispatch)

`~/.hermes/profiles/manager/state/plebeian-pr-review-state.json` prs["399"] refreshed:

- disposition: open-changes-requested-blocked-findings (unchanged)
- **last_reviewed_sha: f0bf563f80fa126da83226b6181716f0c68a1b32 (unchanged — already recorded; detector stops re-creating the card)**
- review_id: 5696417699 (unchanged), review_url: https://github.com/PlebeianApp/market/pull/399#pullrequestreview-5696417699
- last_checked: 2026-11-28T23:06:27Z (refreshed), refire NO-OP note appended
- Backup: plebeian-pr-review-state.json.bak-pr399-refire-20261128
- Written by `artifacts/pr399_refire_20261128/update_gate_state_refire.py` — asserts head+review-id BEFORE writing, re-reads to verify AFTER.

## Housekeeping

Uncommitted prettier churn from an interrupted prior session existed in `artifacts/pr399_review/` (5 files). The working-tree `audit-verdict.md` had a **mangled FINAL CLAIM TABLE** — prettier split row 3's `state.fiatPrice || state.price` across extra `|` columns, corrupting the evidence shape. Reverted via `git restore artifacts/pr399_review` so the committed bytes (= posted-review evidence) remain canonical. No shared-tree files touched.

## Artifacts (this run)

- artifacts/pr399_refire_20261128/PROGRESS.md — finding->status->files trail
- artifacts/pr399_refire_20261128/REPORT.md — this file
- artifacts/pr399_refire_20261128/update_gate_state_refire.py — idempotent gate-state refresher
- artifacts/pr399_refire_20261128/raw/pr399_meta_refire.json, reviews_refire.json, comments_refire.json, review_of_record_refire.json — live API evidence
- Evidence branch: review/pr399-refire-glm-20261128 on fork (felixfelix-bot/market), SHA-verified after push

## Verdict

**NO-OP (dedup).** The CHANGES REQUESTED review-of-record stands at the unmoved head `f0bf563f80fa126da83226b6181716f0c68a1b32`. `last_reviewed_sha` is recorded in the gate state. Not APPROVED — the open PR still carries the BLOCK/RISK/INFO findings; the standing recommendation is close-as-superseded (takeover #1231 already ships this fix, hardened).
