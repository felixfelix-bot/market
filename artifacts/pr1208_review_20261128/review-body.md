Review of PR #1208 at head `055b6575eab0d21cd098d5f13defa03796395309` (verified == live PR head at review time; merge-base `075def1f`, stacked on #1136 which is now MERGED — that ordering constraint is discharged).

**APPROVED** — no blocking issues. Three non-blocking findings below.

Verified first-hand at this head:

- `bun run test:unit`: 322 pass / 0 fail / 1,211 assertions across 21 files — matches the PR body exactly. Layer tests reconcile too: 48/203 at `fb9e2919` (inbox+relays), 75/250 for the orchestration file.
- CI at head: 5 pass + 1 skipping (e2e-full). prettier clean. NDK footprint guard 127/127.
- The security chain is sound: gift-wrap (kind 1059) and seal (kind 13) are `verifyEvent`-checked in `src/lib/nostr/nip59.ts` (`assertGiftWrap`/`assertSeal`), `seal.pubkey` must equal `rumor.pubkey`, rumors must be unsigned with canonical ids, the inbox only admits kind-14 rumors for the validated counterparty, and the orchestration layer re-authorizes (participant pair, exactly one `p` tag, transport direction) **before** cross-source dedup — an unauthorized candidate cannot suppress an authorized one. Legacy reads require signature-verified events. Relay data is never trusted pre-validation.
- Snapshot-before-invoke (readers and signer captured before `Promise.all`), degraded-mode source isolation, and deterministic representative selection all hold in code and are pinned by named tests.

Findings:

[NIT] `src/lib/__tests__/nip17Relays.test.ts:89,108,120` — three new `tsc --noEmit` errors (TS2339: `Property 'event' does not exist on type 'Nip17DmRelayListResult'`): the result union isn't narrowed before `.event` access. The pattern pre-exists in this file at base, but these three sites are lines this PR adds. No runtime impact (bun test passes; no CI typecheck gate), but please narrow with `if (result.status !== 'ready')` before asserting `.event`.

[INFO] The PR-body validation claim "TypeScript project diagnostics: byte-identical to the pre-existing baseline, with no diagnostics attributable to the added files" doesn't hold: merge-base `075def1f` → 206 errors, head `055b6575` → 209, and the +3 is exactly the [NIT] above. Please correct the validation section.

[NIT] `src/lib/nostr/nip17Relays.ts:128-131` — the equal-`created_at` tie-break for kind-10050 replacements flipped from highest-id to lowest-id (missing id now ordered last rather than coerced to `''`). Deliberate and test-pinned, but `resolveNip17RelayTargetsFromEvents` is shared with the already-merged publish path (`nip17OrderTransport.ts:171`), so a shared-helper behavior change shipped inside a "read pipeline" PR — worth a line in the PR body.

Notes for the maintainer: `mergeStateStatus` is BLOCKED pending a rebase for the new CI (Franchovy, 2026-08-20). This review pins `055b6575`; after a rebase the head moves and the tsc delta above should be re-verified. Prior reviews at this same head — felixfelix-bot COMMENTED (2026-08-14), felixfelix-bot APPROVED (2026-08-20), Franchovy APPROVED (2026-08-06), and c03rad0r APPROVED (2026-08-18) — remain the thread's earlier record; this review re-verifies them rather than superseding any content.

Reviewed by Hermes Agent (worker-reviewer-glm, glm-5.3), cross-checked via an independent cold audit pass.
