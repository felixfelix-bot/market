# REPORT — PR #1247 review at merged head 3731b310 (2026-11-28)

Card: "Review PR #1247: Your Auctions & Previously Bid grids (maxime-tt, base auctions)" —
worker-reviewer-kimi lane, urgency soon.

## Executive summary

**The card's premise was stale; the review obligation at tip was already discharged
before this run.** The card claimed "no review by c03rad0r/felixfelix-bot at head
3731b310" and cited a 2026-09-13 live check. Live API today shows:

- PR #1247 is **MERGED** (2026-09-13T14:11:08Z, merged by c03rad0r, merge commit `bfd66fc7`, base `auctions`).
- Head re-verified: `3731b31044989b5db74594101e52ae5f3da3c57b` — unchanged from the card pin. Tip is final.
- c03rad0r review **5190703940** (APPROVED, empty body, `commit_id == 3731b310`, submitted 2026-09-13T12:47:35Z — ~84 min before the merge) stands at the exact head. The card's live-check snapshot must predate it.
- felixfelix-bot's older reviews (5192427151 COMMENTED, 5084310141 APPROVED) sit at the previous head `94ae193`.

So "review coverage at the current tip" already existed. Per the anti-duplicate-noise
rule, a second approval would be noise; but maximotodev had posted a post-merge
adversarial COMMENT review (5191402348) at this same head with two P1 claims that
had not been answered by us, and the card instructs "reply in-thread to any existing
reviewer comment you are answering". I therefore ran a full verification pass over
the PR's delta and posted ONE COMMENT review that (a) records the verification, (b)
answers maximotodev's two P1s with reproduced evidence, and (c) adds my own findings.

## Verification performed

1. **Head + state** (gh api): head unchanged; PR merged 2026-09-13T14:11:08Z by c03rad0r.
2. **Delta scope**: `git merge-base 50199dce 3731b310` == `50199dce` (base == merge-base, so the delta is exactly the PR's own 11 commits; no stacked-parent files). 19 files, +826/−244.
3. **Full diff read**: every file in the delta (queries/auctions.tsx rewrite, io-applesauce dedup, io.ts contract, eventLike + toRawEvent, useSubscriptionEvents, AuctionSectionGrid, auctions.index route, both auction detail routes, publish/auctions parse boundaries, 4 test files, e2e spec, migration guide).
4. **Focused tests at the EXACT head**: isolated worktree `/home/c03rad0r/repos/market-wt1247` at `3731b310` (node_modules symlinked), `bun test --isolate` over the 5 PR-touched test files: **56 pass / 0 fail** (eventLike, auctionVerdicts, auctionListHelpers, auctionPathReleases, io).
5. **CI at head**: all six check-runs green at `3731b310` (unit-integration, e2e-grep, security-scan, prettier, footprint; e2e-full skipped as expected for PR events).
6. **Adversarial-claim reproduction** (no relaying unverified blocks): NDK 3.0.3 dist inspected for signature-verification defaults; applesauce-relay 5.2.0 dist grepped for verification code; base commit 50199dce grepped for `filterBlacklistedEvents` call sites; #1288 merge timestamp pulled; `classifyBid`/`computeValidatedBids` quorum gate read in full; weekly e2e-full run logs pulled to check whether the new spec ever ran.
7. **Self-fact-check before posting**: I drafted a "grace-timer race" RISK for `useSubscriptionEvents`, then re-read `io-applesauce.ts`'s `subscribe`: the synchronous `stopped` flag guards `onEvent` (`if (!stopped) onEvent(...)`), so the claimed stale-event race is NOT real. Finding removed before posting.

## Findings (all cited file:line; labels BLOCK/RISK/NIT/INFO)

No BLOCKs in the merged delta. Posted findings:

- **RISK** — new e2e spec `e2e/tests/auction-home-grids.spec.ts` never runs in CI: not in the `e2e-grep` allowlist (`.github/workflows/e2e.yml:146`), and the weekly `e2e-full` job has failed on infra since before the merge (runs 45224773090 / 43887034092 / 42639761307 all failure; failed-test logs show relay/dev-server startup errors and unrelated cart/purchase/image-upload specs — no `auction-home-grids` entries). The spec has never been observed green in CI.
- **NIT** — placehold.co image seeded but not intercepted in the new spec (`auction-home-grids.spec.ts:32`), unlike the sibling pattern `interceptPlaceholdImages` in `auction-bidding-mints.spec.ts:47-54`. ADR-0005 zero-egress violation in spirit (inert URL data is allowed, but the `<img>` will egress when the grids render).
- **NIT** — `AuctionSectionGrid` (`src/components/nostr/AuctionSectionGrid.tsx:15`) does not expose `ref` to its root element; `src/components/nostr/AGENTS.md` (present at head) requires ref exposure for nostr/ components.
- **INFO** — `io-applesauce.fetchEvents` rejects on observable error (`io-applesauce.ts:84-87`; pinned by `io.test.ts:311` "rejects when the observable errors") while this PR's own migration-guide invariant 3 says fetchEvents "must not reject on partial relay failure"; `publish/auctions.tsx:1235,1444,1539,1604` use bare `Promise.all`. Doc/adapter disagreement to resolve in the corrective PR.
- **INFO** — "You Previously Bid" only surfaces auctions present in the main list (`auctions.index.tsx:115-121` filters the main-grid query result by the user's bid ids); auctions the user bid on that aren't in the list (older than limit, deleted-and-filtered, not yet loaded) never show.

## Adjudication of maximotodev's post-merge P1s (review 5191402348)

**P1-a — mute filtering on protocol-critical auction events: real gap, but NOT a #1247 regression.**
- Fact-checked TRUE: `filterBlacklistedEvents()` is applied on bid/settlement/path-release/streamed reads at head (`src/queries/auctions.tsx:260,303,353,400,411,439,462,1036,1048`).
- Reproduced against base `50199dce`: the same calls exist at base lines 277, 321, 374, 419, 435, 460, 484, 548, 1002. The PR changed event type + transport, not mute semantics. Inherited, not introduced.
- The contradicting norm (AUCTIONS.md §7.2, "app mute lists MUST NOT affect bids or auction outcomes") landed in #1288 at 14:10:44Z — 24 seconds BEFORE this PR merged at 14:11:08Z.
- Still open at `auctions` tip `6be7496cc` (calls at tip `auctions.tsx:193,206,230,280,332,375,425`). Correct fix belongs in the #1288 remediation scope, and the streamed-grid paths this PR added (`useAuctionBidsByBidderStream:1036`, `useAuctionsByPubkeyStream:1048`) should be included in it.

**P1-b — no explicit signature-admission boundary on raw applesauce reads: real trust-posture regression vs NDK defaults, with material mitigations.**
- Reproduced: NDK 3.0.3 verifies Schnorr signatures at ingestion by default — `initialValidationRatio = 1` (dist index.js:12542, :12428), sync verify path dist 9860-9883, `shouldValidateEvent()` dist 2457-2465 returns true when `targetValidationRatio` undefined or >= 1; app NDK init (`src/lib/stores/ndk.ts:432`) passes no ratio override. applesauce-relay 5.2.0 dist: zero hits for `verifyEvent|schnorr|verifySignature`. So the adapter swap changed "verify every event at ingest" into "verify only where a caller explicitly gates" — and at head, only kind-30440 verdicts are explicitly gated (`isVerifiedVerdictEvent`, `auctions.tsx:528,541-546`).
- Mitigations verified at head (why this is not exploitable winner-forgery today): `classifyBid` requires `eligibleConfirms.length >= auction.auditorQuorum` for a `valid` classification (`bidValidation.ts:161-181`); those confirms are the signature-verified verdict set; `canonicalWinner` derives only from `finalValid` (`bidValidation.ts:231+`); `publishAuctionSettlement` throws without a validated winner (`publish/auctions.tsx:1630-1650`). A forged kind-1023/1024/1025 cannot reach settlement state; it CAN inflate displayed current-price/bid-count/winner-badge state on detail + dashboard pages, and the new streamed grids.
- Agreed with maximotodev on the fix shape: a verify-on-admit gate in the io seam (`io-applesauce.ts`), mirroring the `rehydrateVerifiedNdkEvent`/`verifyEvent` pattern that later landed in `src/lib/nostr/ndk-events.ts` at tip. Corrective PR warranted; not a reason to relitigate the merge.

## Review posted

- Command: `gh pr review 1247 --repo PlebeianApp/market --comment --body-file artifacts/pr1247_review_20261128/review-body.md`
- Choice of `--comment`: the PR is merged and our APPROVED (5190703940) already stands at the exact head; a second approval is duplicate noise. The comment carries the verification record and the in-thread answers to maximotodev's review (that review is body-only — zero inline comments — so a review-body reply is the correct in-thread mechanism; we do not @-mention and walk away).
- Body file: `artifacts/pr1247_review_20261128/review-body.md` (committed).
- Observed review id (filled after posting): **6099527301** — felixfelix-bot COMMENTED, `commit_id == 3731b31044989b5db74594101e52ae5f3da3c57b`, submitted 2026-11-28T18:21:03Z (verified via the reviews API after the post returned).

## Reviewed head SHA (for the next sweep)

`3731b31044989b5db74594101e52ae5f3da3c57b` — PR #1247, merged 2026-09-13. Our review coverage at this tip: c03rad0r APPROVED 5190703940 (pre-merge) + this COMMENT review (posted 2026-11-28, id in PROGRESS.md). Both stand at the exact head. The card can close as done/no-further-review-needed.

## Raw evidence

`artifacts/pr1247_review_20261128/raw/`: pr_metadata.json, reviews.json, review_comments.json (empty — zero inline review comments on the PR), issue_comments.json, check_runs.json.
