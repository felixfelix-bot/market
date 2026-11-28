# Cold audit — draft review of PR #1208 (Gate 2.5)

Auditor: worker-reviewer-glm, fresh-context cold audit, 2026-11-28.
Audited: draft-review.md (head 055b6575eab0d21cd098d5f13defa03796395309, worktree /tmp/wt1208, base /tmp/wt1208base).
Method: every load-bearing claim re-derived from the worktrees; no trust in draft numbers.

## STEP 1 — Citation verification (every file:line in the draft)

Commands: `awk 'NR==89||NR==108||NR==120'` on /tmp/wt1208/src/lib/__tests__/nip17Relays.test.ts; `awk 'NR>=120 && NR<=140'` on nip17Relays.ts at BOTH worktrees; `awk 'NR==74||NR==94'` at base; `awk 'NR>=160 && NR<=180'` on src/lib/orders/nip17OrderTransport.ts; `git -C /tmp/wt1208 diff 075def1f..055b6575 -- src/lib/__tests__/nip17Relays.test.ts`; read of nip17Relays.ts 1-125.

All six citations resolve exactly:
- nip17Relays.test.ts:89 `expect(result.event).toBe(lowerId)`, :108 `expect(result.event).toBe(presentId)`, :120 `expect(result.event).toBe(newerHigherId)` — all are `.event` accesses on `Nip17DmRelayListResult` (union of ready/missing/empty at nip17Relays.ts:38; 'missing' variant has no `event` field), so TS2339 candidates. The diff hunk `@@ -75,6 +75,52 @@` confirms all three lines are PR-added (new lines 78-126); base lines 74 (`expect(result.event).toBe(newer)`) and 94 (`expect(result.event).toBe(emptyList)`) carry the same pre-existing pattern, as the draft states.
- nip17Relays.ts:128-131 at head is the tie-break flip: head returns `a.id.localeCompare(b.id)` with explicit undefined handling (`if (a.id === undefined) return b.id === undefined ? 0 : 1`), base (lines 128-130) was `const aId = a.id ?? ''` / `return bId.localeCompare(aId)` (highest-id). Draft's "highest→lowest, undefined-id ordered last instead of coerced to ''" is accurate.
- nip17OrderTransport.ts:171 is exactly `const relayTargets = resolveNip17RelayTargetsFromEvents({`, and nip17Relays.ts:108-117 shows that function calls `resolveNip17DmRelayListFromEvents` → `latestNip17DmRelayListEvent` → the flipped comparator — the shared-helper/publish-path claim holds.

Also re-derived: cumulative diff vs merge-base = 6 files +3439/−3; L2 range fb9e2919..055b6575 = 2 files +1651. Both match the draft verbatim. Worktree HEAD == 055b6575eab0d21cd098d5f13defa03796395309, clean status.

Citation check: PASS (no wrong citations).

## STEP 2 — Load-bearing tests re-run

Commands: `cd /tmp/wt1208 && bun test src/lib/__tests__/nip17OrderChatReadOrchestration.test.ts src/lib/__tests__/nip17OrderChatInbox.test.ts src/lib/__tests__/nip17Relays.test.ts 2>&1 | tail -4`; `cd /tmp/wt1208 && bun run test:unit 2>&1 | tail -4`.

Focused run: `123 pass / 0 fail / 453 expect() calls / 3 files` — matches the expected 123/453 exactly.
Full suite: `322 pass / 0 fail / 1211 expect() calls / 21 files [6.93s]` — matches the draft and PR body exactly (exit 0).

Test claims: CONFIRMED.

## STEP 3 — tsc delta claim

Commands: `cd /tmp/wt1208base && NODE_OPTIONS=--max-old-space-size=6144 timeout 480 ./node_modules/.bin/tsc --noEmit 2>&1 | grep -c "error TS"`; same at /tmp/wt1208; plus `grep "nip17Relays.test.ts"` filtered output at both.

Base 075def1f: **206** errors (expected 206 ✓). Head 055b6575: **209** errors (expected 209 ✓). Delta = +3.
Error-location breakdown confirms attribution: base nip17Relays.test.ts errors at (74,17) and (94,17); head at (74,17), (89,18), (108,18), (120,17), (140,17). Head:140 is base:94 shifted +46 by the `@@ -75,6 +75,52 @@` hunk (verified: line 140 is `expect(result.event).toBe(emptyList)` == base line 94 content). The three NEW errors (89, 108, 120) are all TS2339 `Property 'event' does not exist on type 'Nip17DmRelayListResult'` on PR-added lines — the draft's [NIT] cites the exact right lines and the [INFO] "+3 delta is exactly the [NIT]" claim is correct. The PR-body "byte-identical diagnostics" claim is therefore refuted as the draft states.

tsc delta claim: CONFIRMED (206 → 209, +3 all on cited PR-added lines).

## STEP 4 — Security spot-check of the two new source files

Commands: `cd /tmp/wt1208 && grep -n "verifyEvent\|assertGiftWrap\|assertSeal" src/lib/nostr/nip59.ts | head -12`; `awk 'NR>=443 && NR<=492'` and `awk 'NR>=387 && NR<=426'` on src/lib/orders/nip17OrderChatReadOrchestration.ts; full reads of nip17OrderChatInbox.ts (431 ln), nip17OrderChatReadOrchestration.ts (573 ln), nip59.ts assert/unwrap bodies, nip17OrderRead.ts unwrap loop, nip17OrderReadIntegration.ts legacy verification.

(a) CONFIRMED: `assertGiftWrap` (nip59.ts:344-352; called at :140/:172 in both unwrap paths) and `assertSeal` (:354-359; called at :119/:146/:178) both call `verifyEventSignature` (:361-370), which passes the canonical event to nostr-tools `verifyEvent` (import :2). assertGiftWrap also pins kind 1059 + exactly one `p` tag == expected recipient; assertSeal pins kind 13 + empty tags. Both unwrap paths enforce `seal.pubkey === rumor.pubkey` and canonical unsigned rumor id (`normalizeUnsignedRumorId` recomputes getEventHash, rejects mismatch). Constants match the draft: kind 14 (src/lib/schemas/order.ts:6), seal 13, gift wrap 1059, relay list 10050.

(b) CONFIRMED: `mergeAuthorizedRecords` (orchestration.ts:387-426) filters legacy candidates through `isAuthorizedRecord` (:445-459 — kind 14, exactly one canonical non-self `p` tag via `authorizedRecipient` :461-473) and nip17 candidates through `isAuthorizedRecord` AND `isAuthorizedNip17Context` (:475-491 — transport userPubkey/counterpartyPubkey/recipientPubkey, `transport.rumorId === record.id`, direction-consistent pubkey pair) BEFORE any dedup map. `legacyById` (:404) and `nip17ById` (:409) are built from authorized-only lists; the nip17 overlay is applied last (:417-418). The inbox's post-unwrap kind-14 + counterparty filter (inbox.ts:155-158) is also as described.

(c) Nothing BLOCKING missed. Extra sweep of the new read path: relay-list candidates re-verified (verifyEvent + pubkey == active user, inbox.ts:275) before use; per-gift-wrap poison isolation in the unwrap loop (nip17OrderRead.ts:62-84, pre-existing layer file the inbox calls); exact-duplicate collapse before the limit slice (inbox.ts:307-336); identity-bound signer re-checks identity on every `user()` call and latches failure (inbox.ts:207-240); fail-closed post-unwrap `userPubkey !== activeUserPubkey → signer_pubkey_mismatch` (inbox.ts:151-153); error results carry codes only — no payload/ciphertext leakage; no eval/dynamic import; no console/TODO residue in the new sources; zero hardcoded 64-hex literals in the three test files; no `@nostr-dev-kit`/`applesauce` imports in any of the 6 changed files, relay I/O only via the injected `NostrIo['fetchEvents']` seam (inbox.ts:58/106/124). Legacy events verifyEvent-checked (nip17OrderReadIntegration.ts:167). No security or correctness defect found in the two new source files.

## STEP 5 — PR-body numeric claims (footprint + prettier)

Commands: `bash /tmp/wt1208/scripts/check-ndk-footprint.sh`; `cd /tmp/wt1208 && timeout 120 bun run format:check 2>&1 | tail -2`; plus the draft's layer-split line: `bun test src/lib/__tests__/nip17OrderChatInbox.test.ts src/lib/__tests__/nip17Relays.test.ts` and `bun test src/lib/__tests__/nip17OrderChatReadOrchestration.test.ts`.

Footprint: `NDK footprint: 127 file(s) import @nostr-dev-kit (baseline: 127)` + `OK` — matches "127/127 OK". Prettier: `All matched files use Prettier code style!` — clean. Layer split also re-derived: inbox+relays tests = 48 pass / 203 assertions / 2 files; orchestration = 75 pass / 250 assertions; together they reproduce STEP 2's focused 123/453, and since L2 (fb9e2919..055b6575) touches only the orchestration pair, the L1 figures equal these — consistent with the draft. Full-suite and tsc numbers were re-derived in STEPs 2-3.

Numeric claims: CONFIRMED (footprint 127/127 OK, prettier clean, layer split consistent).

## STEP 6 — Prior-review characterization

Commands: `gh api repos/PlebeianApp/market/pulls/1208/reviews --jq '[.[]|{id,user:.user.login,state,commit:(.commit_id[0:10]),at:.submitted_at}]'`; same API filtered to ids 4936193369/4981203529 with full commit_id + bodies; `gh api repos/PlebeianApp/market/issues/1208/comments`; `gh pr view 1208 --json headRefOid,state,mergeStateStatus,mergedAt`; `gh pr view 1136 --json state,mergedAt,mergeCommit`; `gh api .../commits/<head>/check-runs --paginate`.

CONFIRMED: 4936193369 = felixfelix-bot COMMENTED 2026-08-14T10:11:04Z, body = exactly the 7 numbered points ("7-point"); 4981203529 = felixfelix-bot APPROVED 2026-08-20T09:32:26Z. Both carry commit_id = 055b6575eab0d21cd098d5f13defa03796395309 — the full head SHA, not a shorter SHA of something else. Franchovy APPROVED 4876636520 2026-08-06T16:15:44Z (empty body; his "needs to rebase for the new CI" is issue comment 5354172479). Live state re-checked: head still 055b6575 (no drift), state OPEN, mergeStateStatus BLOCKED — the draft's note is accurate. Stack dep #1136 MERGED 2026-08-06T16:11:07Z, mergeCommit 1126172bca — matches. CI at head (paginated): 5 success + 1 skipped (e2e-full) — matches. NOTED (non-blocking): a 4th review exists at this head — c03rad0r APPROVED 4962926002 (2026-08-18, empty body) — omitted from the draft's "prior reviews-of-record" header; also an APPROVED, changes no conclusion, and the draft text is not a duplicate of any published review body or comment.

Prior-review characterization: CONFIRMED.

## AUDIT VERDICT

AUDIT_VERDICT: CONFIRMED

CONFIRMED: all draft citations resolve (STEP 1); tests 322/0/1211/21 full suite, 123/453 focused (STEP 2); tsc 206→209 with the +3 exactly on cited PR-added lines nip17Relays.test.ts:89/108/120 (STEP 3); gift-wrap/seal verifyEvent-checked in nip59.ts and authorization-before-dedup ordering in the new orchestration, no missed blocking defect in the new sources (STEP 4); footprint 127/127 OK + prettier clean (STEP 5); felixfelix-bot 4936193369 COMMENTED 2026-08-14 and 4981203529 APPROVED 2026-08-20, both at full head commit_id 055b6575eab0d21cd098d5f13defa03796395309 (STEP 6); every remaining load-bearing draft claim re-derived first-hand (no head drift, mergeStateStatus BLOCKED via Franchovy rebase comment, CI 5 pass + 1 skipping, dep #1136 MERGED 1126172bca, 6-file +3439/−3 delta, ADR-0002 seam compliance, snapshot/degraded/representative/all_sources_failed pinned by named tests).

AMEND: none required. (Optional completeness only: the header could mention c03rad0r APPROVED 4962926002, 2026-08-18, at this head; does not affect accuracy or the verdict.)

REFUTED: nothing — no wrong citation, wrong number, wrong characterization, or missed blocking defect found.

Draft is accurate; post as-is. Same-family fresh-context audit (primary reviewer family glm); satisfies fresh-context re-derivation but is not cross-family evidence.


