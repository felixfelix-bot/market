# REPORT — PR #459 review re-fire at db60d4d7 — NO-OP dedup close (2026-11-28)

Full report: `artifacts/pr459_noop_20261128/REPORT.md` (this file). Worker:
fleet offload, worker-reviewer-glm (reviewer:glm gate2:ds).

## Task

Review PlebeianApp/market PR #459 "feat: add Open Graph meta tags for
product social previews" (author BenGWeeks, branch feat/product-social-preview)
at head `db60d4d7ec896944e79ed2734f42b7ec670a156e`, then cross-family review,
then gate 2.5 cold audit before posting, then publish via `gh pr review`
citing the head SHA and record `last_reviewed_sha` in gate state.

## Outcome: NO-OP — review-of-record already at the live head

The dispatch premise is already satisfied. This exact lane ran on 2026-10-29
(artifacts/pr459_review/) and posted the formal review-of-record; the PR has
not moved since. Per the fleet rule, a felixfelix-bot review at the PR's live
head IS the review-of-record — dedup, never re-post. **Zero GitHub writes this
run.** No new draft was produced, so gate 2.5 had no draft to audit; the prior
run's cold audit (CONFIRMED_W_AMENDMENTS) stands.

## The review-of-record (published 2026-10-29, re-verified live this run)

Review **5695870945** — felixfelix-bot, **CHANGES_REQUESTED**, commit_id ==
`db60d4d7ec896944e79ed2734f42b7ec670a156e` (the exact live head),
2026-10-29T09:57:54Z:

- [BLOCK] `products.$productId.tsx:390` — `useDocumentMeta` called after three
  conditional early returns (:258 loading, :267 error, :289 not-found):
  18 hooks on the first render, 19th on product arrival → React
  "Rendered more hooks than during the previous render" crash on the
  direct-link path this feature targets.
- [BLOCK] `products.$productId.tsx:231,396` vs `:117` — the head commit's
  "handle undefined price/currency" guard is dead code: price coerced to `0`,
  currency falls back to `'SATS'`, so `price !== undefined` is never false;
  unpriced products advertise "0 SATS".
- [RISK] `:393` og:image/twitter:image take untrusted relay `image[1]`
  unvalidated (relative/non-HTTP URLs → broken previews).
- [RISK] Client-side injection invisible to JS-less crawlers (the platforms the
  PR title targets); only Googlebot benefits. Author's PR note concedes SSR.
- [INFO] Superseded by MERGED #1232 (same title, SSR implementation); branch
  826 commits behind master, 1 conflict in the same file; maintainer
  maxime-tt: "Closing this in favor of #1232" → recommend close-as-superseded.
- [INFO] Corrects prior review 4745940450's "duplicate meta description" claim
  (no description meta exists in src/index.html at head).
- [NIT] `:99,108-109` og:type "product" not a valid OG type; product:price:\*
  is a retired FB commerce namespace.
- [NIT] `:387` `substring(0,157)` truncates UTF-16 code units — can split an
  emoji into a lone surrogate half.

The published body is preserved verbatim at
`artifacts/pr459_review/REVIEW.md`.

## First-hand re-verification this run (not carried from the record)

- `gh pr view 459 --json headRefOid,state,reviewDecision,mergedAt` → head
  `db60d4d7...` == pin, OPEN, REVIEW_REQUIRED, unmerged. Compare API
  `db60d4d7...feat/product-social-preview` → identical, ahead:0 behind:0.
- `gh api .../pulls/459/reviews` → exactly one review at the head SHA is ours
  (CHANGES_REQUESTED 5695870945); the four earlier felixfelix-bot entries at
  this head are COMMENTED-only (4745911927, 4745913371 byte-identical dup,
  4745927618, 4745940450); Copilot + five author self-reviews sit at older
  heads. No reviews after ours.
- Head bytes extracted via `git show db60d4d7ec89:src/routes/products.$productId.tsx`
  - `awk NR==<n>`: blocker lines confirmed — `:258` `if (!product && (productQuery.isLoading || productQuery.isFetching))`,
    `:267` `if (!product && productQuery.isError)`, `:289` `if (!product)`,
    `:390` `useDocumentMeta({`, `:391-:397` call-site fields,
    `:231` `const price = priceTag ? parseFloat(priceTag[1]) : 0`,
    `:396` `currency: priceTag?.[2] || 'SATS'`, `:117` guard
    `price !== undefined && currency ? ...`.
- `git rev-list --count db60d4d7ec89..origin/master` → 826.
- `gh pr view 1232` → MERGED 2026-09-14T06:19:46Z.
- `gh api .../issues/459/events` → zero events after 2026-08-30 (latest:
  a felixfelix-bot "referenced"). Zero comments after 2026-09-17 (latest:
  felixfelix-bot superseded-close pointer 5718262784).
- `gh pr checks 459` → single check-run "prettier" pass.
- Gate state read-back: `prs["459"].last_reviewed_sha` ==
  `db60d4d7ec896944e79ed2734f42b7ec670a156e` (present since 2026-10-29).

## Gate state (detector home)

`~/.hermes/profiles/manager/state/plebeian-pr-review-state.json` —
`prs["459"]` already carried `last_reviewed_sha == db60d4d7...` (the brief's
step 3, done by the 2026-10-29 run). This run refreshed `last_checked` →
`2026-11-28T20:46:14Z` and prefixed the NO-OP note (backup
`.bak_pr459_noop_20261128_*` taken first; atomic `os.replace`; read-back
printed KEY OK). Detector loop stays closed: pin == live head == recorded sha.

## Gate 2.5 status

Not re-dispatched — there is no new draft to audit and no new verdict
claimed. The prior run's cold audit (2026-10-29, CONFIRMED_W_AMENDMENTS:
hook count corrected 18/19, 590→826 behind-count fixed, surrogate-pair NIT
added, hook-body citations corrected) was discharged as a fresh-context
delegate because the named gate-2 profile `worker-reviewer-ds` is absent on
this node (same-family limitation, disclosed — never cited as cross-family).
That audit already gated the published review-of-record.

## Honesty notes

- The brief says "if there are NO change requests, state APPROVED in that
  body" — inapplicable here: the standing review-of-record raises changes
  (CHANGES_REQUESTED), and nothing was posted this run.
- `last_reviewed_sha` was NOT freshly written this run; it was already correct.
  This run verified it and refreshed `last_checked`/note only.
- No CI evidence claimed beyond the single prettier check-run at head.
- Cross-family: the published review-of-record and its cold audit are from
  this lane (glm family); the named `worker-reviewer-ds` gate-2 profile does
  not exist on this node — stated, not papered over.

## Remaining steps

None — task complete (NO-OP). Evidence: `artifacts/pr459_noop_20261128/`,
prior run `artifacts/pr459_review/`, mirror
`~/reports/reviews/plebeian-pr-reviews-pr459-noop-20261128-glm.md`, fork branch
`review/pr459-noop-glm-20261128`.
