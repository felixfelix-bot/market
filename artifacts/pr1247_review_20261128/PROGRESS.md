# PROGRESS.md — PR #1247 Review Card (2026-11-28)

Card: PR #1247 "Your Auctions & Previously Bid grids (maxime-tt, base auctions)" — worker lane kimi.

## Findings -> Status

1. **Head re-verified** → DONE. Live head is `3731b31044989b5db74594101e52ae5f3da3c57b`, unchanged from the card pin. But the PR is **MERGED** (2026-09-13T14:11:08Z, merged by c03rad0r, merge commit `bfd66fc7`). Base `auctions` merge-base equals the base SHA, so the delta is exactly the PR's 11 commits — no stacked contamination.

2. **Card premise stale** → VERIFIED FALSE. The card claims "no review by c03rad0r/felixfelix-bot at head 3731b310". Live API shows c03rad0r review **5190703940** (APPROVED, `commit_id == 3731b310`, submitted 2026-09-13T12:47:35Z, ~84 min before the merge). The card's 2026-09-13 "live check" must predate that approval. Review coverage at tip exists.

3. **Delta reviewed** → DONE. 19 files, +826/−244. Core change: auction read helpers migrate from NDK to the applesauce I/O seam (`src/lib/nostr/io-applesauce.ts`), a live-subscription hook `useSubscriptionEvents`, two home-page grids (`Your Auctions` / `You Previously Bid`) on `/auctions`, `toRawEvent` at all parse boundaries, and applesauce-side id dedup. Tests: `eventLike.test.ts` (regression for the CI render crash), 3 query-test files migrated to injected fetch, new e2e spec `auction-home-grids.spec.ts`.

4. **Focused tests at exact head** → DONE. Isolated worktree `/home/c03rad0r/repos/market-wt1247` at `3731b310`; `bun test --isolate` on the 5 PR-touched test files: **56 pass, 0 fail** (`eventLike`, `auctionVerdicts`, `auctionListHelpers`, `auctionPathReleases`, `io`).

5. **maximotodev post-merge P1 claims** → ADJUDICATED (see REPORT.md).
   - P1-a (mute filtering on protocol-critical auction events): behavior predates the PR (identical `filterBlacklistedEvents` calls exist at base 50199dce on the same bid/settlement/path-release paths); the norm it contradicts landed later in #1288 (merged 2026-09-13T14:10:44Z, 34 s before this PR). NOT a #1247 regression — pre-existing, still open at `auctions` tip (fix belongs in the #1288 remediation).
   - P1-b (raw applesauce reads lack explicit signature-admission boundary): real trust-posture regression vs the NDK default. NDK 3.0.3 verifies Schnorr signatures synchronously at ingestion with `initialValidationRatio = 1` (dist/index.js:12542, 9860–9883, 2457–2465); applesauce-relay 5.2.0 dist has **zero** signature-verification code. The migration makes every auction read path (bids at `auctions.tsx:400`, settlements at `:303`, path releases at `:353`, and streamed bids via `useSubscriptionEvents` → `useAuctionBidsByBidderStream:1030`) unverified until later gates. Mitigations checked and cited: verdicts stay signature-gated (`isVerifiedVerdictEvent:541`), the settlement publish path is quorum-gated (`classifyBid` requires `eligibleConfirms.length >= auditorQuorum`, bidValidation.ts:161 — a forged bid cannot reach `canonicalWinner` without quorum-signed verdicts, which ARE verified at `fetchAuctionVerdicts`), and #1368/#1402 landed a spec-invalid gate on the feed. Still an honest P1-class boundary issue at head; the corrective work belongs in the io seam (`io-applesauce.ts` verify-on-admit), which is exactly where maximotodev pointed.

6. **New findings from my review** → REPORTED (see REPORT.md §Findings).
   - RISK: `useSubscriptionEvents` grace-timer race (stale `setEvents` from a prior effect run can land after a resubscribe).
   - RISK/INFO: new e2e spec never runs in CI (`auction-home-grids` matches neither the e2e-grep allowlist nor the weekly e2e-full grep-invert exclusion — it IS scheduled to run in e2e-full, which is currently failing on infra, so the spec has never been observed green in CI).
   - NIT: placehold.co image not intercepted in the new spec (ADR-0005 zero-egress pattern exists in sibling `auction-bidding-mints.spec.ts:47-54`).
   - NIT: `AuctionSectionGrid` doesn't expose `ref` (nostr/AGENTS.md standard at head).
   - INFO: `io-applesauce.fetchEvents` rejects on observable error while the migration guide's port invariant #3 (added in this PR) says "must not reject on partial relay failure"; io.test.ts pins the reject behavior at head.
   - INFO: "Previously Bid" only surfaces auctions present in the main list (`auctions.index.tsx:115-121`) — off-list auctions the user bid on are invisible.

7. **Review posted** → DONE. One COMMENT review on PR #1247 at head `3731b310`, body file `artifacts/pr1247_review_20261128/review-body.md`, posted as felixfelix-bot. **Observed review id: 6099527301** (state COMMENTED, `commit_id == 3731b31044989b5db74594101e52ae5f3da3c57b`, submitted 2026-11-28T18:21:03Z — verified via `gh api repos/PlebeianApp/market/pulls/1247/reviews` after posting). In-thread replies: answered maximotodev's two P1s by adjudicating them against the base and NDK/applesauce source. Verdict label: APPROVE-grade content posted as COMMENT (merged PR; our approval at head already stands, duplicate noise avoided per AACR).

## Files touched
- `artifacts/pr1247_review_20261128/PROGRESS.md` (this file)
- `artifacts/pr1247_review_20261128/REPORT.md`
- `artifacts/pr1247_review_20261128/review-body.md`
- `artifacts/pr1247_review_20261128/raw/*.json` (pr metadata, reviews, review comments, issue comments, check runs)
- `PROGRESS.md`, `REPORT.md` (root, lane-log style)
- Review posted to PlebeianApp/market PR #1247 via `gh pr review 1247 --comment`.

## Reviewed head SHA (for the next sweep)
`3731b31044989b5db74594101e52ae5f3da3c57b` (PR merged; this review stands at that exact head; review id **6099527301**, felixfelix-bot COMMENTED, 2026-11-28T18:21:03Z).
