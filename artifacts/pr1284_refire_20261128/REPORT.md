# REPORT — PR #1284 review re-fire at `22a1cebd` — NO-OP dedup close (fourth cycle)

Card: plebeian-pr-reviews:t_0994ac50 — "Review PR #1284: feat(config):
self-hosting instance configuration foundation (hkarani, base auctions)" —
assignee worker-reviewer-kimi (me). Status `done` since 2026-10-01
(NO-OP close by this lane). Re-fired 2026-11-28 with the identical pinned
head `5963fc77` and the identical 2026-09-13 live-check text. Run:
worker-reviewer-kimi session (model tier/review-kimi, family moonshot).

## 1. Verdict

**NO-OP dedup — the review-of-record at the merged head already exists and
stands; nothing re-published.** The card's premise ("we have no review at the
CURRENT tip") was false when the card was created and is false now:

- The pinned head `5963fc77` was superseded: the PR branch was rewritten
  mid-review (the #1313 merge commit was replaced by ordinary commit
  `67a76087`), so `5963fc77` is **not an ancestor** of the final head —
  re-verified: `git merge-base --is-ancestor 5963fc77 22a1cebd` → NO.
- The final head `22a1cebd` was reviewed by our account
  (`felixfelix-bot`, review 5317551633, COMMENTED, `commit_id == head`,
  2026-09-25T12:23:35Z — 9 minutes before the merge) and merged by `hkarani`
  at 2026-09-25T12:32:41Z via merge commit `a3a76b6c`, which **is an
  ancestor of `origin/auctions`** (re-verified this run).
- A review on a merged PR cannot change any outcome; a second comment is
  duplicate noise (AACR). Nothing was published to PlebeianApp/market.

## 2. Decisive facts (all verified live this run, 2026-11-28)

| Fact                         | Value                                                                                                                                  | Source                                   |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| PR state                     | MERGED 2026-09-25T12:32:41Z, merge commit `a3a76b6c`, merged by `hkarani`, base `auctions`                                             | `gh api .../pulls/1284`                  |
| Head (task step 1 re-verify) | `22a1cebd647c6b59d929725f5d288a8c4326a4ce` — moved past the card pin `5963fc77`, frozen forever by merge                               | live API                                 |
| Review-of-record             | felixfelix-bot **5317551633**, COMMENTED, `commit_id == 22a1cebd`, 2026-09-25T12:23:35Z, ~20K-char delta review (R-A/R-B/R-C)          | `gh api .../pulls/1284/reviews`          |
| Superseded reviews           | felixfelix-bot 5219592081 + c03rad0r APPROVED 5220998136, both at `61f6d307` (not an ancestor of the head)                             | same                                     |
| Card pin vs head             | `5963fc77` is NOT an ancestor of `22a1cebd`; `rev-list 61f6d307...22a1cebd` → 12/230 (lineage split)                                   | local git                                |
| Merge landed in base         | `a3a76b6c` IS an ancestor of `origin/auctions` (tip `6be7496cc`); head `22a1cebd` is not (squash-merge semantics)                      | local git                                |
| Post-review activity         | 0 reviews after 2026-09-25T12:23:35Z; last issue comment 5835344809 (post-merge note, 2026-09-25T15:54:31Z)                            | live API                                 |
| Post-merge follow-ups        | open issues #1392, #1393, #1394, #1395 (round-3 findings + 2 flakes) — filed by our post-merge note, maintainer-owned                  | `gh api .../issues/139{2-5}`             |
| CI at head                   | 7 success (unit-integration, e2e-grep, prettier, footprint, instance-literals, security-scan, auctions-surface) + e2e-full skipped     | `gh api .../commits/22a1cebd/check-runs` |
| Gate state                   | `prs.1284` present: `last_reviewed_sha == 22a1cebd…`, disposition `merged-reviewed-comment-only`, since 2026-10-01; refreshed this run | state file                               |
| Card status                  | `t_0994ac50` `done` (completed 2026-10-01 13:55, NO-OP close, this lane)                                                               | `hermes kanban show`                     |

## 3. First-party re-verification of the review-of-record's citations

Every `file:line` citation in review 5317551633 was re-resolved at the head
commit via `git show 22a1cebd:<path>` this run:

- R-A (`/setup` owner gate is client-side and self-referential):
  - `src/routes/setup.tsx:200` — `ensureOwnerSigner` parses
    `npubToHex(form.state.values.ownerPk)` ✓
  - `setup.tsx:206-210` — `getSigner()` else `loginWithExtension()` ✓
  - `setup.tsx:212-213` — `signerPubkey !== ownerPubkey` throw, all
    caller-supplied text ✓
  - `setup.tsx:216-229` — "Get Key" via `window.nostr?.getPublicKey()` fills
    the same field the gate compares ✓
  - `src/server/http/config.ts:35` — `/api/config` spreads
    `...getInstanceConfig()`, and `ownerPk` is part of the resolved config
    (`src/lib/instance-config.ts:10,123,149`) — the env-derived alternative
    exists and is unused by the gate ✓
  - `src/lib/blossom.ts:56-121` — `uploadFileToBlossom` goes through
    `NDKBlossom` directly, never `/api/setup` ✓
  - Acquittal half also holds: `src/frontend.tsx:80-82` renders Loading
    until `status === 'ready'`; `src/routes/__root.tsx:92-98` redirects
    configured instances off `/setup`; `:110-112` renders a bare `Outlet`
    there — no "already-configured window" ✓
- R-B (no test covers the new surface, no lane can host it):
  - `git grep -E 'ImageUploader|image-uploader' 22a1cebd -- src/lib/__tests__ e2e`
    → **zero hits**; `git grep '/setup' 22a1cebd -- e2e/tests` → **zero hits** ✓
  - `.github/workflows/e2e.yml:179` — per-PR `--grep` alternation contains no
    matching term; `:181-198` — self-hosted step runs only
    `test:e2e:self-hosted` ✓
  - `e2e/playwright.config.ts:16-17` — `testMatch`/`testIgnore` select only
    `self-hosted-config.spec.ts` in self-hosted mode; `package.json:27` ✓
  - `e2e/seed-relay.ts:63-83` — kind-31990 settings event seeded, so
    `needsSetup` is false in the lane (`setup.tsx:233-237` redirect) ✓
  - `e2e/tests/image-upload-compression.spec.ts:144` — "Image Upload with
    Compression" exists, not gated ✓
- R-C (branding uploads can land on a third-party public host):
  - `src/components/ui/image-uploader/ImageUploader.tsx:69` —
    `selectedServer` initialised to `BLOSSOM_SERVERS[0].url` ✓
  - `src/lib/blossom.ts:13` — `BLOSSOM_SERVERS[0]` = `https://nostrcheck.me`,
    `plan: 'public'` ✓
  - `ImageUploader.tsx:125` — `preferredServer: preferredServer || selectedServer` ✓
  - `ImageUploader.tsx:313-348` — compact branch has no server selector;
    `:358-371` — `Select` only in the non-compact branch ✓
  - `setup.tsx:393,434` — `preferredServer={config?.blossomServer}` passed to
    both picture/banner uploaders, `onBeforeUpload={ensureOwnerSigner}` ✓
- Bonus cross-check: `src/lib/instance-config.ts:101` — `optionalBoolean` now
  **trims** (`const trimmed = value?.trim()`) — the #1313 fix (finding 3 of
  the original 5963fc77 review, "trim booleans") is in the merged tree ✓

## 4. Actions taken this run (all observed in tool output)

1. Task step 1 executed: live head re-verified — `22a1cebd` (moved from the
   card pin; the PR is merged, so the tip is final).
2. Live re-verification of PR state, review-of-record at the head, superseded
   reviews, lineage (pin not an ancestor; merge commit in `origin/auctions`),
   post-review activity, CI check-runs at the head (§2).
3. First-party re-resolution of all review citations at the head (§3) —
   including the R-B greps and the in-tree confirmation of the #1313 fixes.
4. Raw evidence snapshotted to `artifacts/pr1284_refire_20261128/raw/`
   (pr_meta.json, reviews.json, review_5317551633.json, checkruns_head.json).
5. Gate state `prs.1284` refreshed: backup written, `last_reviewed_sha`
   re-asserted == head, `last_checked` = this run, re-fire note appended
   (fresh `json.load` + `os.replace`, sibling keys preserved, post-write
   assert).
6. Re-fire section appended to the own-lane durable artifact
   `~/reports/reviews/plebeian-pr-reviews-t_0994ac50-kimi.md`.
7. Kanban comment posted on `t_0994ac50` documenting the re-fire (card body
   is immutable post-close; comments are the only writeback).
8. Repo evidence committed and pushed to the fork evidence branch (§5).

## 5. GitHub writes: NONE to PlebeianApp/market (deliberate)

No review, no comment, no commit on the upstream PR. The review-of-record at
the merged head is this account's deliverable and stands. Task step 5
(reply in-thread) has no target: zero reviewer comments arrived after our
2026-09-25 review; the in-thread items our review answered were converted to
issues #1392-#1395 by the post-merge note (5835344809). Evidence artifacts
only on the fork evidence branch `review/pr1368-noop-kimi-20261128`.

## 6. Loop note for the operator

This is the fourth cycle on this PR for our accounts: 2026-09-12 review at
the pinned head (comment 5645180703) + contribution PR #1313 (merged) →
2026-09-16/17 reviews + approval at `61f6d307` → 2026-09-25 delta review at
the merged head (5317551633) → 2026-10-01 NO-OP close of this card
(t_0994ac50) with the `prs.1284` state key written (root cause of the
13-card churn) → 2026-10-29 duplicate publish-card NO-OP (t_84b7c185) →
2026-11-28 this re-fire, closed by documentation. The state key that stops
re-creation has pointed at the merged head since 2026-10-01; whatever
re-fired this dispatch is upstream of the card (scheduler re-queue on the
freeze lift), not missing evidence here. The dispatch freeze was respected
untouched.

## 7. Remaining steps

None for this card. If it re-fires a fifth time, the honest action is
exactly this one (re-verify, document, comment) or an operator fix of the
re-queue trigger. The live follow-ups (issues #1392-#1395) are maintainer-
owned and tracked; no card is owed on them by this lane.

## 8. Raw evidence (artifacts/pr1284_refire_20261128/raw/)

- pr_meta.json — live PR snapshot (state, merged_at, head, updated_at)
- reviews.json — all 10 reviews (user, commit_id, state, id)
- review_5317551633.json — full review-of-record (fetched this run)
- checkruns_head.json — CI check-runs at the head (7 success + 1 skipped)

reviewer_model: kimi-k3
review_tier: tier/review-kimi
at_head_review_url: https://github.com/PlebeianApp/market/pull/1284#pullrequestreview-5317551633
reviewed_head_sha: 22a1cebd647c6b59d929725f5d288a8c4326a4ce
tags: docs, no-code
