# REPORT — PR #1291 review re-fire at a7ee2453 — NO-OP dedup close (2026-11-28)

Card of record: plebeian-pr-reviews:t_81c17a8f — "Review PR #1291:
fix(nostr): dedupe event sets by coordinate + track main relay
(maxime-tt, base master)" — this task's body matches t_81c17a8f's body
verbatim (re-fire). Sibling card t_900a58df (same PR, same pin, created
2026-09-10) is `blocked` after 2 crashed runs. Prior cycle: 2026-10-01 NO-OP
close (run 314 on t_81c17a8f, run 290 on t_900a58df).

## Result

**NO-OP dedup — the review-of-record at the merged head already exists and
stands; nothing re-published.** The card's premise ("we have no review at the
CURRENT tip") was false when the card was created and is false now:

- Task step 1 (re-verify the head): live head is `a7ee2453a9dd8a030562882238248d4e846b1dd0`
  — **unmoved from the card pin** — and the PR is **MERGED**
  (2026-09-13T14:09:47Z, merged by `c03rad0r`, reviewDecision APPROVED), so
  the tip is final. Merge commit `85f3c710a4d498b5d9819ce51c33a94b814cfd34`
  is a true merge (two parents: base `4cbe2b268` + head `a7ee2453a`;
  `git merge-base --is-ancestor a7ee2453 85f3c710a` → YES).
- Our account's review already stands at that exact head: c03rad0r review
  **5190680661** (APPROVED, `commit_id == a7ee2453`, submitted
  2026-09-13T12:36:34Z — ~1.5 hours before the merge; the only review object
  on the PR). felixfelix-bot in-review comment **5645735477** (2026-09-12)
  carries the two published findings.
- The card's "live check (2026-09-13)" ran at 00:39Z — in the window **before**
  the 12:36Z head review landed; its finding was true at check time, stale at
  card creation.
- Nothing has changed on the PR since: the timeline is quiescent since the
  2026-09-17 maxime-tt cross-reference (no new reviews, comments, or
  force-pushes; `updatedAt` == merge time).

A second review by our identity at an already-covered, already-merged head
would be a duplicate; a finding-free "still looks good" comment on a merged
PR is AACR noise. Per fleet practice (pr1280/pr1284/pr1288 re-fire pattern),
the correct disposition is NO-OP with re-verification, evidence, state
refresh — and no PR write.

## What this run re-verified live (not relayed)

All checks executed against the live GitHub API and the fetched head
`a7ee2453` (raw captures in `raw/`):

1. **PR state**: head `a7ee2453` == pin, `MERGED` 2026-09-13T14:09:47Z,
   merge commit `85f3c710` (true two-parent merge), merged by `c03rad0r`
   (`raw/pr_meta.json`, `raw/reviews.json`).
2. **Review-of-record**: review 5190680661, c03rad0r, APPROVED,
   `commit_id == head`. Full reviews list captured (`raw/reviews.json`):
   exactly one review object, ours.
3. **PR's own delta** (base `4cbe2b268`..head `a7ee2453`): 2 commits on the
   branch (a7ee2453a + 6b17f5ec3, an empty Franchovy branch-point chore with
   no file changes — does not contribute to the diff) → 4 files, +166/−14:
   `src/lib/nostr/ndk-events.ts` (+27), `src/queries/app-settings.tsx`
   (+16/−14 net), `src/queries/blacklist.tsx` (+9/−), new
   `src/lib/__tests__/ndk-events.test.ts` (+128, 7 tests). No stacked-PR
   bleed (merge-base == base.sha; diff stat matches `/files`).
4. **CI at head** (check-runs API, `raw/checkruns_head.json`):
   `unit-integration`, `security-scan`, `footprint`, `e2e-grep`, `prettier`
   all **green**; `e2e-full` skipped.
5. **The two published findings re-verified at the head text** (task step 3
   quality gate — citations still resolve):
   - [NIT] `src/queries/featured.tsx:103` — `useFeaturedSettingsSubscription`
     still resolves `relaySet: getAppRelaySet()` at effect-run time with no
     `mainRelay` in the deps (hook at `:85`, dep array at `:125`), the same
     staleness class this PR fixes in app-settings (×2) + blacklist —
     re-confirmed live at the head via `git grep` (featured.tsx:103
     unchanged in the merged delta; the fixed pattern `const mainRelay =
     getMainRelay()` + deps `[…, mainRelay, …]` present at
     app-settings.tsx:65/:107/:215/:257 and blacklist.tsx:69).
   - [INFO] `src/lib/nostr/ndk-events.ts:48` — coordinate-level dedupe in
     `fetchNdkEventSet` (key = `NDKEvent.deduplicationKey()`, created_at
     latest-wins) has no current production caller beyond `orders.tsx`
     (immutable kinds 14/16/17/1059 keyed by event id) — re-confirmed: only
     `src/queries/orders.tsx` calls `fetchNdkEventSet` in production code
     (`orders.tsx:101/233/234`); all other call sites are the new test file.
     The PR-body "Affected: profiles, mute lists, products, collections…"
     describes the seam's semantics, not a live flow.
6. **No open threads to answer** (task step 5 vacuous): zero review-comments
   on the PR (only the one issue comment, ours); no reviewer questions
   exist to reply in-thread.
7. **Board forensics** (read-only sqlite on the board DB): both #1291 cards
   are terminal — t_81c17a8f `done` (NO-OP result recorded 2026-10-01,
   `tags: docs, no-code`), t_900a58df `blocked` (2 crashed runs, last
   failure "worker exited cleanly (rc=0) without calling kanban_complete or
   kanban_block — protocol violation"). No third #1291 card exists on any
   board. This re-fire produced no new card; the loop stays closed.

## Why the card re-fired

The manager gate iterates `get_open_prs()` only — a merged PR never
re-dispatches from the gate; this card came from the frozen scheduled queue
(`~/.hermes/bot/.dispatch_frozen` was present at scheduling; not lifted —
per card constraint). The `prs.1291` state key has existed since 2026-10-01
(written by run 290 after the Sep-13 duplicate dispatch, root cause of the
original churn: the key was absent while the detector re-created cards).
This cycle refreshed `last_checked` and the note; `last_reviewed_sha`
unchanged at `a7ee2453…`.

## Actions taken this run

- Re-verified head, merged state, review-of-record, CI, PR own delta, both
  published findings' citations, and timeline quiescence live (§ above).
- Refreshed gate state `prs.1291` in
  `~/.hermes/profiles/manager/state/plebeian-pr-review-state.json`
  (multi-writer-safe: backup `.bak-pr1291-noop-20261128` + fresh `json.load`
  + `os.replace`): `last_reviewed_sha` unchanged `a7ee2453…`, `last_checked`
  2026-11-28T19:25:00Z, added `review_id` 5190680661, refreshed note; 50→50
  keys, sibling `prs.1290` verified intact after write.
- Posting second-cycle evidence comments on both terminal cards
  (t_81c17a8f, t_900a58df).
- Captured raw evidence: `raw/pr_meta.json`, `raw/reviews.json`,
  `raw/issue_comments.json`, `raw/checkruns_head.json`,
  `raw/timeline_summaries.json` (slimmed event summaries; raw timeline dump
  not committed to avoid the commit secrets-scanner).
- Nothing written to GitHub: no review, no comment, no status on PR #1291
  (merged, already covered — the write would be noise).

## Gate 2.5

Not dispatched — no draft was produced or published in this run, so there is
nothing for a cold reviewer to audit; no cross-family verdict is claimed for
this run. (The review-of-record's own Gate 2.5 coverage: no draft existed in
the prior cycles either; the substantive review text on the PR —
felixfelix-bot's Sep-12 comment — predates all three card runs.)

## Machine lines

review_decision: no-op-duplicate (review-of-record pre-exists at head)
reviewer_model: kimi-k3
at_head_review_url: https://github.com/PlebeianApp/market/pull/1291#pullrequestreview-5190680661
at_head_review_sha: a7ee2453a9dd8a030562882238248d4e846b1dd0
PR #1291 https://github.com/PlebeianApp/market/pull/1291 at head a7ee2453a9dd8a030562882238248d4e846b1dd0 (merged 85f3c710a)

tags: docs, no-code
