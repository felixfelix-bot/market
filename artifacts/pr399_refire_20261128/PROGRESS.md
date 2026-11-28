# PROGRESS — PR #399 review RE-FIRE (worker-reviewer-glm, gate2:ds) — NO-OP dedup close

Task (re-dispatch 2026-11-28): Review PlebeianApp/market PR #399 `fix: correctly display sats price when editing fiat-priced products` (author BenGWeeks), head `f0bf563f80fa`, base `579f35c1`. Then cross-family + gate 2.5 cold audit, publish via `gh pr review` citing head SHA, record `last_reviewed_sha`.

Outcome: **NO-OP dedup — review-of-record already at the unmoved live head. Zero GitHub writes.**

## Findings -> status -> files touched

1. Prior-run artifacts existed (artifacts/pr399_review/, commits 0d336ad3e/2980f081d/ce17a2393, 2026-10-29): full review posted as review 5696417699 (CHANGES_REQUESTED, commit_id == head) + gate state prs["399"] written. Re-derived live before any write. [VERIFIED]
2. Live head unmoved: `gh pr view 399` → headRefOid f0bf563f80fa..., state OPEN, reviewDecision REVIEW_REQUIRED, unmerged. [VERIFIED — raw/pr399_meta_refire.json]
3. Review-of-record intact: felixfelix-bot review 5696417699, CHANGES_REQUESTED, commit_id == live head, 2026-10-29T10:43:36Z; still the only formal verdict (all other reviews COMMENTED). Body (5290 chars) matches the committed draft.md modulo markdown-emphasis-italic footer + blank line only — findings identical. [VERIFIED — raw/review_of_record_refire.json + live diff vs draft.md]
4. No activity after 2026-10-29: zero issue comments, zero reviews post-dating it; last timeline events = 2026-09-17 "Rebase required." bot comment, then the review. [VERIFIED — raw/reviews_refire.json, raw/comments_refire.json]
5. Supersession intact: #1231 merge commit 8841cc8d IS an ancestor of origin/master (merge-base --is-ancestor, re-run this session after fresh fetch). [VERIFIED]
6. Spot-check of review citations at pinned head (local object store): tabs.tsx:48 `if (!exchangeRates) return 0`, :61 `if (!rate) return 0`, :102 `updateValues({price, fiatPrice})`, :205 `!price` gate; product.ts:391 `finalPrice = state.fiatPrice || state.price`. All resolve. [VERIFIED]
7. worker-reviewer-ds profile still absent on node (`~/.hermes/profiles/`: glm/kimi/qwen reviewers only) — unchanged from prior run's disclosed same-family discharge. No new draft this run, so gate 2.5 had no draft to audit; prior run's cold audit (AUDIT_VERDICT: APPROVE_DRAFT_W_AMENDMENTS, all 10 claims CONFIRMED) stands. [VERIFIED]
8. Dedup decision: per fleet rule, a felixfelix-bot review at the PR's live head IS the review-of-record — re-posting would be a duplicate. NO-OP: no `gh pr review`, no comment, no label/close. [DONE]
9. Gate state refreshed: prs["399"].last_checked = 2026-11-28T23:06:27Z, refire NO-OP note appended; last_reviewed_sha f0bf563f... and review_id 5696417699 UNCHANGED (asserted before write, re-read after). Backup: plebeian-pr-review-state.json.bak-pr399-refire-20261128. [DONE — update_gate_state_refire.py]
10. Reverted uncommitted prettier churn in artifacts/pr399_review/ (5 files) from an interrupted prior session: working-tree copy of audit-verdict.md had a MANGLED claim table (prettier split `state.fiatPrice || state.price` into extra table columns); committed bytes = posted-review evidence, restored via `git restore`. [DONE]
11. Evidence commit + per-task branch review/pr399-refire-glm-20261128 pushed to fork (felixfelix-bot/market), SHA-verified. [DONE]

## Files touched (this run)

- artifacts/pr399_refire_20261128/update_gate_state_refire.py — idempotent gate-state refresher (backs up, asserts head+review-id before write)
- artifacts/pr399_refire_20261128/raw/pr399_meta_refire.json — live PR meta
- artifacts/pr399_refire_20261128/raw/reviews_refire.json — all 9 reviews w/ commit_id + timestamps
- artifacts/pr399_refire_20261128/raw/comments_refire.json — all 3 issue comments (dedup: none post-2026-10-29)
- artifacts/pr399_refire_20261128/raw/review_of_record_refire.json — review 5696417699 identity (id/state/commit_id/user/at/body_len)
- artifacts/pr399_refire_20261128/PROGRESS.md, REPORT.md — this run's trail
- manager gate state: prs["399"] refreshed (last_checked + note only; sha/id untouched)
- Reverted (restored): artifacts/pr399_review/{draft.md,review-body.md,audit-verdict.md,raw/pr399_meta.json,raw/issue379.json} back to committed posted-evidence bytes

## Workspace notes

- Root checkout is shared with concurrent lanes: current branch review/pr459-noop-glm-20261128; committed only under artifacts/pr399_refire_20261128/ on a pinned per-task evidence branch (no checkout).
- Review worktree /tmp/wt399 from the prior run is gone; spot-checks this run used `git show <sha>:<path>` from the local object store.
