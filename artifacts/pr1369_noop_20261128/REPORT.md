# PR #1369 review dispatch — duplicate / merged (NO-OP)

Worker: fleet offload, worker-reviewer-kimi (tier/review-kimi).
Date: 2026-11-28.
Requested subject: PlebeianApp/market `fix/live-activity-a-tag-budget` at
`56258b55e280` (author maxime-tt).

## Decision

Do not publish a second review. This dispatch is already satisfied by an
APPROVED review at the exact requested commit and by later reviews at the live
head. The PR was merged on 2026-09-25. Gate 2.5 does not guard a nonexistent
new publication, so no fresh cold audit or cross-family verdict is claimed.

The missing `prs.1369` manager state entry has now been written. It records
the live head and existing review URLs using a fresh load, backup, atomic
replace, and read-back.

## Live GitHub facts observed

- PR #1369 state is MERGED; merged at 2026-09-25T16:05:40Z; merge commit
  `08d0e92e96f79a19d7f41be353beacab940c59ff`.
- Live head is `92bb788bd7098cd95e6ad25e55aa2ec25c7883a5`, not the brief's
  abbreviated pre-rebase pin `56258b55e280`.
- Full pinned head is `56258b55e2805895c941eb879f7a3ea1308bc0c5`; it is real
  and fetched from upstream, with behavior parent `58cb5844451a`.
- felixfelix-bot review 5259124263 is COMMENTED at the exact full pin, says
  APPROVED, and explicitly records a successful worker-reviewer-glm / glm-5.3
  Gate 2.5 audit. URL:
  https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5259124263
- At the live head, felixfelix-bot review 5340074258 is COMMENTED with no
  change requests; it separately discloses that its fresh Gate 2.5 attempt
  failed HTTP 401. This run does not misattribute that later review to the
  earlier successful audit. URL:
  https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5340074258
- Franchovy review 5318468385 is APPROVED at the exact live head; the PR's
  reviewDecision is APPROVED.
- plebibot review 5318675226 also exists at the live head; it found no
  correctness defect but listed maintainer/evidence concerns. The PR merged
  afterward. No closed-PR duplicate is posted to re-litigate that history.

## Independent pin/rebase verification

The pre-rebase behavior commit `58cb5844451a` and rebased behavior commit
`be2238c4a138` differ only in three e2e files: two spec fixtures gain the base
branch's newly required auction tags, and `e2e/test-config.ts` gains unrelated
base harness settings. The NIP-53 implementation, worker, reader, unit tests,
and handover content are not changed by that behavior-commit comparison.

All nine PR-owned blobs at live head `92bb788b` are byte-identical to merge
commit `08d0e92e` (matching `git ls-tree` blob IDs). The merge's second parent
is exactly `92bb788b`. Thus the addressed change actually landed, while the
requested pin belongs to the earlier lineage.

Read-only source spot checks at the pin confirmed:

- `src/lib/nip53.ts:31-56` defines the 100-character budget, 71-character
  coordinate overhead, and 29-character live-activity d-tag bound.
- `src/lib/nip53.ts:95-126` derives `auction:<12 hex>` from the full auction
  coordinate and uses that same coordinate as the activity's `a` tag.
- `src/queries/liveChat.tsx:39-55` filters on the derived d-tag and configured
  CVM author; `:73-103` revalidates kind, exact d-tag, and Schnorr signature.

This is a dedup/no-op verification, not a fresh test verdict. No unit tests or
e2e suites were executed in this run; historical counts in the old reviews are
not adopted as new execution evidence. Live PR checks at the merged head were
observed as seven successful checks plus e2e-full skipped.

## Gate 2.5 handling

No new review draft exists, and no new GitHub review should be posted on a
merged, already-reviewed subject. Per the cross-family gate workflow, Gate 2.5
is not dispatched for a no-draft NO-OP. The successful historical audit belongs
only to review 5259124263 at the requested pin; this run claims neither a new
audit nor retroactive audit coverage for review 5340074258.

## Publication and state actions

- GitHub review/comment writes this run: none (intentional AACR dedup).
- Gate state: written and read back at
  `/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json`.
  `prs.1369.last_reviewed_sha` is the live head; the state grew from 49 to 50
  PR keys with sibling `prs.1409` unchanged. The final idempotent run reported
  50 -> 50 keys and the same SHA.
- Backup:
  `/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json.bak-pr1369-noop-20261128T160811Z`.
- The manager detector itself returned `reviews_by_us_at(pin) = True`,
  `reviews_by_us_at(live_head) = True`, and `needs_review(live_head) = False`.
  Observed output is in `gate_state_verification.txt`.
- Evidence commits `3050792e6847ff279d2de99a1741fd8f4e9d4b5e`,
  `533a8fabd022b0361ff7e9844d2fb1bc5e92f846`, and
  `9c1c360a7d36f7f8ba77772b765d5db7bb304e84` were pushed and remote-read-back
  matched. A concurrent lane staged PR #1368/root files during `9c1c360a7`;
  that pushed history is retained without rewriting it. The next scoped
  close-out restores the final branch tree to this task's artifacts only.
- Root REPORT.md and PROGRESS.md for PR #1368 were restored to the common base
  in this detached close-out worktree; their shared-checkout working copies
  were not overwritten.
- The manager state was not modified during commit-race repair.

## REMAINING

1. Commit and push the scoped tree correction.
2. Read back the final SHA and report it.

No review, Gate 2.5 dispatch, test execution, or further state work remains.
