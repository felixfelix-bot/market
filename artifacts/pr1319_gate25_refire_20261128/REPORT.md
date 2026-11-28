# Gate 2.5 Cold Audit — stale re-fire re-verification (2026-11-28)

PR: PlebeianApp/market #1319 (docs: NIP-46 remote signer identity separation invariants, ref #1290)
Pinned head: 5067affba283597207a628cec177535a0d9ecf28 | Author: maxime-tt
Parent card: plebeian-pr-reviews:t_be3205cc (archived) | Audit card: t_5218c4d6 (done, run 323, 2026-10-29)

## Session finding

This session received the Gate 2.5 cold-audit card prompt again (stale re-fire). Evidence:

- `$HERMES_KANBAN_TASK` empty; no live claim on any 1319 card (board events show zero 1319 activity since
  2026-10-29; runs table has no non-terminal run for t_5218c4d6 or t_be3205cc).
- The prompt's card body is byte-for-byte the body of t_5218c4d6, which completed 2026-10-29 (run 323) with
  verdict APPROVE; its full report lives at the canonical homes (see below).
- The prompt's stated workspace /home/c03rad0r/worktrees/t_be3205cc/ was reclaimed and does not exist.

Per the gate25-review-loop-triage skill: prior run delivered the verdict; the card was NOT re-promoted
(no gate-tick block after run 323); decisive facts were re-derived fresh rather than rubber-stamped.

## Fresh re-verification (2026-11-28, all commands re-run)

Live GitHub state (gh API, felixfelix-bot auth):

- PR #1319: OPEN, headRefOid == pinned head (no drift), reviewDecision REVIEW_REQUIRED, author maxime-tt.
- PR #1290: CLOSED, mergedAt null (closed-without-merge confirmed).
- Exactly one review on PR #1319: felixfelix-bot 5258236911 (COMMENTED, commit_id == pinned head,
  2026-09-19T23:10:12Z). Recovered draft bytes at
  /home/c03rad0r/audit-scratch/t_5218c4d6/review_5258236911.md are byte-identical to the live review body
  (4663 bytes, git diff --no-index empty).

Citation spot-checks (first-party, at the SHAs the draft itself names):

- auth.ts @ 2817bb5a (PR #1290 head): Pattern A anchors :119-120 (expectedPubkeys built from the explicit
  param only), :129 (signer.userPubkey = undefined), :143-144 (mismatch check vs expectedPubkeys),
  :150-153 (restore configuredUserPubkey) — all CONFIRMED. Pattern B :98-103 (_user cast + NDK 3.0.3 pin
  comment) CONFIRMED. Pattern C :158/:184/:212 (cancelNip46HandshakeListeners) CONFIRMED. Pattern D
  :489-498 (await setSigner before isAuthenticated:true) CONFIRMED. Pattern E :516-521 (5 keys cleared incl.
  NOSTR_USER_PUBKEY) CONFIRMED. Pattern F :32 (single getAuthStorage seam) CONFIRMED.
- nip46-mock.ts @ 2817bb5a: :53-57 distinct remoteSignerSk/userSk keypair constructor; :292-293
  get_public_key returns this.userPk — CONFIRMED. (Anchors valid at 2817bb5a, NOT at the PR #1319 branch
  head — the draft's claims are about PR #1290's code, so this is correct as written.)
- auth.spec.ts @ 2817bb5a: :437-438, :474-475, :542-543 assert mock.pk !== mock.userPk and
  nostr_user_pubkey === mock.userPk — CONFIRMED (all three timeout-recovery assertions present).
- Handover doc @ 5067affb: the cited stale hash "272839a4" sits at :42 (not the draft's :39 — known
  non-blocking off-by-3); "Code patterns (A-F)" sections at :44/:58/:70/:77/:82/:88; Must-preserve table 8
  rows at :108-117. git diff 272839a4:auth.ts 2817bb5a:auth.ts is EMPTY — NIT#1 substance exact.
- Master absence (NIT#2): all five symbols (recoverNip46UserPubkey, cacheResolvedNip46User,
  cancelNip46HandshakeListeners, getAuthStorage, persistAuthenticatedLoginState) 0 hits on
  origin/master:src/lib/stores/auth.ts — CONFIRMED.
- ADR INFO: git diff -w master..PR-head ADR-0002 leaves exactly 1 changed line (the I2 update blockquote);
  raw diff 3 lines (a re-wrapped paragraph of identical text). "Delta much smaller than the +82 stat
  suggests" holds; strictly the re-wrap is also part of the raw delta.
- PR body: claims "7 code patterns #1252 must preserve"; the doc's table has 8 rows / 6 lettered patterns —
  the count mismatch is real but trivial; the draft's characterization otherwise matches the PR body
  verbatim where quoted.
- Diff scope: 2 files, +225 (ADR-0002 +82, handover +143) — matches the draft.

Tone / confidence / attribution sweep: no BLOCK/RISK hiding behind the NIT/INFO labels; no hallucinated
citations in the sample (24 anchors re-checked); no paraphrase-in-quote-marks; the closing attribution
("verified against PR #1290 head 2817bb5a") is accurate. The APPROVED-with-2-NITs+1-INFO verdict is
correctly scoped for a docs-only diff.

## Verdict

APPROVE — unchanged from run 323. Prior discrepancies stand as non-blocking (draft NIT#1 anchor off-by-3;
PR-body "7 patterns" vs doc's 8 rows unflagged). No publish performed (review-of-record 5258236911
already stands at the pinned head; a re-post would be duplicate noise). No kanban lifecycle tool invoked
by this re-fire — the card is already terminal (done, run 323) and this session has no live card.

## Canonical report homes (updated with 2026-11-28 addendum)

- /home/c03rad0r/.hermes/kanban/boards/plebeian-pr-reviews/attachments/t_5218c4d6/REPORT.md
- /home/c03rad0r/reports/reviews/plebeian-pr-reviews-t_5218c4d6-glm.md

Raw evidence preserved at /home/c03rad0r/audit-scratch/t_5218c4d6/ (draft bytes + file snapshots +
PROGRESS.md from run 323; verified byte-identical to live sources this run).
