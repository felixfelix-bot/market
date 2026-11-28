# Draft review — PR #1208 (feat(orders): add NIP-17 order chat read pipeline)

Reviewed head: 055b6575eab0d21cd098d5f13defa03796395309 (verified == live PR head at review time)
Author: maximotodev. Stack dependency #1136: MERGED (1126172bca, 2026-08-06).
Prior reviews-of-record at this head: felixfelix-bot COMMENTED 4936193369 (2026-08-14, 7-point),
felixfelix-bot APPROVED 4981203529 (2026-08-20), maintainer Franchovy APPROVED (2026-08-06).

## Verified first-hand at 055b6575 (worktree /tmp/wt1208)

- Layer-2 narrow delta fb9e2919..055b6575 = 2 files, +1651 (orchestration + its tests).
  Cumulative delta vs merge-base 075def1f = 6 files, +3439/−3.
- Full unit suite (bun run test:unit): 322 pass / 0 fail / 1211 assertions / 21 files — matches PR body exactly.
- Layer tests: L1 commit fb9e2919 → 48 pass / 203 assertions; orchestration file at head → 75 pass / 250 assertions.
- prettier --check: clean. CI at head: 5 pass + 1 skipping (e2e-full). NDK footprint guard: 127/127 (scripts/check-ndk-footprint.sh OK).
- Security chain (read path): gift-wrap kind 1059 and seal kind 13 are verifyEvent-checked
  (src/lib/nostr/nip59.ts assertGiftWrap/assertSeal), seal.pubkey must equal rumor.pubkey,
  rumor must be unsigned with canonical id (normalizeUnsignedRumorId), inbox filters kind-14 +
  counterparty, orchestration re-authorizes (participant pair, exactly one 'p' tag, transport
  direction) BEFORE cross-source dedup. Legacy path requires verified signed events.
- No new @nostr-dev-kit imports in changed files; relay I/O goes through the injected
  NostrIo['fetchEvents'] seam (ADR-0002 compliant). No console/TODO residue. Test keys generated, none hardcoded.
- Snapshot-before-invoke (readers/signer captured before Promise.all), degraded mode, deterministic
  representative selection (lowest canonical giftWrapId), and all_sources_failed isolation all hold
  in code and are pinned by named tests.

## Findings

[NIT] src/lib/__tests__/nip17Relays.test.ts:89,108,120 — three NEW `tsc --noEmit` errors
(TS2339: Property 'event' does not exist on type 'Nip17DmRelayListResult'; the union is not
narrowed before `.event` access). The file already carried this pattern at base (lines 74, 94), but
these three sites are on lines this PR adds. Runtime is unaffected (bun test passes; no CI
typecheck gate exists). Fix: narrow with `if (result.status !== 'ready')` (or a type predicate)
before asserting `.event`.

[INFO] PR body validation claim "TypeScript project diagnostics: byte-identical to the
pre-existing baseline, with no diagnostics attributable to the added files" is inaccurate.
Measured: merge-base 075def1f → 206 errors; head 055b6575 → 209; the +3 delta is exactly the
[NIT] above. Please correct the validation section so it stays trustworthy.

[NIT] src/lib/nostr/nip17Relays.ts:128-131 — equal-created_at tie-break for kind-10050
replacements flipped from highest-id to lowest-id (undefined-id now ordered last instead of
coerced to ''). Deliberate and test-pinned, but it also affects the already-merged publish path
(nip17OrderTransport.ts:171 resolveNip17RelayTargetsFromEvents): a behavior change to a shared
helper shipped inside a "read pipeline" PR. Worth a line in the PR body next time.

## Notes

- mergeStateStatus=BLOCKED (maintainer Franchovy: needs rebase for new CI). This review pins
  055b6575; after rebase the head moves and the type-check delta should be re-verified.

Verdict: APPROVED — no blocking issues. The three findings are test-file type warts and
description accuracy, not shipped-behavior defects.
