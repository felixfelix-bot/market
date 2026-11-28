# REPORT — PR #1208 review (worker-reviewer-glm, glm-5.3), 2026-11-28

Task: Review PlebeianApp/market PR #1208 "feat(orders): add NIP-17 order chat read pipeline"
(author maximotodev) at head `055b6575eab0d21cd098d5f13defa03796395309`, apply linus-review
method, Gate 2.5 cold audit, post via `gh pr review`, record `last_reviewed_sha`.

## Outcome (all steps completed)

1. **Review POSTED**: felixfelix-bot APPROVED review **id 6099910218** at head
   `055b6575eab0d21cd098d5f13defa03796395309` (verified live via API post-post:
   state APPROVED, commit_id = full head SHA, body 3,275 chars citing the head SHA).
   Body states **APPROVED**; 3 non-blocking findings ([NIT]×2, [INFO]×1).
2. **Gate state recorded**: `~/.hermes/profiles/manager/state/plebeian-pr-review-state.json`
   `prs["1208"].last_reviewed_sha = 055b6575eab0d21cd098d5f13defa03796395309`,
   disposition `open-reviewed-approved-posted`, review_id 6099910218, reviewer_model glm-5.3.
   Verified by re-read after atomic os.replace write. Backup:
   `plebeian-pr-review-state.json.bak_pr1208_review_20261128_20261128_211221`.
3. **Gate 2.5 cold audit: AUDIT_VERDICT: CONFIRMED** (6/6 steps, zero amendments required).
   Named profile worker-reviewer-ds is ABSENT on this node (checked ~/.hermes/profiles/) —
   discharged as an independent fresh-context delegate audit, disclosed as same-family
   (glm) in both the audit file and the gate state. Two delegates needed: the first died on
   provider HTTP 503 after STEPs 1-3 (all CONFIRMED; survived thanks to incremental-file
   instruction), the second finished STEPs 4-6.
4. **Artifacts pushed** to fork branch `review/pr1208-review-glm-20261128` (tip 77dc8466c).

## Verdict and findings (as posted)

**APPROVED — no blocking issues.** The read pipeline is defensively correct: gift-wrap
(kind 1059) and seal (kind 13) are `verifyEvent`-checked in `src/lib/nostr/nip59.ts`
(`assertGiftWrap`/`assertSeal`), `seal.pubkey` must equal `rumor.pubkey`, rumors must be
unsigned with canonical ids, the inbox admits only kind-14 rumors for the validated
counterparty, and the orchestration layer re-authorizes (participant pair, exactly one
`p` tag, transport direction) **before** cross-source dedup — an unauthorized candidate
cannot suppress an authorized one. Legacy reads require signature-verified events.
Dependency snapshotting before `Promise.all`, degraded-mode isolation, and deterministic
representative selection all hold and are test-pinned.

- [NIT] `src/lib/__tests__/nip17Relays.test.ts:89,108,120` — three NEW tsc errors
  (TS2339 `.event` on unnarrowed `Nip17DmRelayListResult`) on PR-added lines. Pattern
  pre-exists at base lines 74/94, but the PR adds three more sites. No runtime impact
  (bun test passes; no CI typecheck gate).
- [INFO] PR-body claim "TypeScript project diagnostics: byte-identical to the
  pre-existing baseline" is inaccurate: measured base `075def1f` 206 → head `055b6575`
  209; the +3 delta is exactly the [NIT] above (diffed error lists, not just counts).
- [NIT] `src/lib/nostr/nip17Relays.ts:128-131` — equal-`created_at` tie-break for
  kind-10050 replacements flipped highest-id→lowest-id (undefined-id last). Deliberate
  and test-pinned, but `resolveNip17RelayTargetsFromEvents` is shared with the merged
  publish path (`nip17OrderTransport.ts:171`) — a shared-helper behavior change shipped
  inside a "read pipeline" PR deserved a PR-body line.

## Verification log (first-hand, at /tmp/wt1208 = detached head 055b6575)

- Live head == pinned SHA (no drift), OPEN, reviewDecision APPROVED, mergeStateStatus
  BLOCKED (Franchovy 2026-08-20: needs rebase for new CI) — disclosed in review.
- Delta vs merge-base `075def1f`: 6 files +3439/−3. Layer-2 narrow range
  `fb9e2919..055b6575`: 2 files +1651.
- `bun run test:unit`: **322 pass / 0 fail / 1211 assertions / 21 files** — matches PR body.
  Focused: 123 pass / 453 assertions. Layer split: L1 48/203 (at fb9e2919), L2 75/250.
- `bun run format:check`: clean. CI at head: 5 pass + 1 skipping (e2e-full).
- NDK footprint guard `scripts/check-ndk-footprint.sh`: 127/127 OK (matches PR body;
  my first awk count of 128 was a counting-method artifact, reconciled to the official
  script). No `@nostr-dev-kit`/`applesauce` imports in changed files; relay I/O via the
  injected `NostrIo['fetchEvents']` seam (ADR-0002 compliant).
- tsc: base 206 → head 209 (sorted error lists diffed; the only new entries are the three
  nip17Relays.test.ts TS2339s; base:94 shifted to head:140 by the +46-line hunk).
- Stack dep #1136: MERGED 2026-08-06 (1126172bca) — must-merge-before constraint discharged.
- Prior reviews-of-record at the same head (disclosed, not duplicated): felixfelix-bot
  COMMENTED 4936193369 (2026-08-14, 7-point), felixfelix-bot APPROVED 4981203529
  (2026-08-20), Franchovy APPROVED 4876636520 (2026-08-06), c03rad0r APPROVED 4962926002
  (2026-08-18). The gate-state disposition was a 2026-10-29 dedup-noop at the same head;
  this run's explicit operator instruction to post a review citing the head SHA
  superseded it, and the review body discloses that lineage rather than duplicating
  prior content.
- Cold audit re-derived every load-bearing claim independently (citations, tests, tsc
  delta, security chain, footprint, prior-review characterization) — zero REFUTED items;
  one optional completeness note (c03rad0r's prior APPROVED) applied before posting.

## Deviations / disclosures

- **worker-reviewer-ds absent**: cross-family Gate 2.5 could not run as named; fresh-context
  same-family delegate audit used instead, disclosed in audit file, gate state, and this
  report. Not cited as `cold_cross_family_review` evidence anywhere.
- **Contended checkout**: at 20:25 a concurrent lane (pr1410) switched the shared checkout
  from `review/pr1368-noop-kimi-20261128` to `review/pr1410-noop-glm-20261128` mid-session.
  My artifacts commits (d963acf0a, 77dc8466c) therefore sit on the pr1410 local branch;
  I pinned the work to a dedicated evidence branch `review/pr1208-review-glm-20261128`
  (via `git branch <name> <sha>` — no checkout, no disturbance to the concurrent lane) and
  pushed it to the fork. Remote `review/pr1368-noop-kimi-20261128` at tip 25fc2b30a carries
  the pr1410 lane's first commit — state as it stood when my 20:48 push landed; flagged
  for that lane's owner to reconcile.
- E2E not run (approved validation scope excludes it; PR adds no live/UI wiring) — matches
  PR body's own scope statement.

## Artifacts

- `artifacts/pr1208_review_20261128/draft-review.md` — draft under audit
- `artifacts/pr1208_review_20261128/review-body.md` — posted body (verbatim)
- `artifacts/pr1208_review_20261128/audit-1208.md` — Gate 2.5 cold audit, CONFIRMED
- `artifacts/pr1208_review_20261128/PROGRESS.md` — step log
- `artifacts/pr1208_review_20261128/update_gate_state.py` — gate-state writer (run, verified)
- Fork branch `review/pr1208-review-glm-20261128`, tip `77dc8466c`
- Posted review: https://github.com/PlebeianApp/market/pull/1208#pullrequestreview-6099910218
