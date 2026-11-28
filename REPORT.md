# REPORT — PR #1226 review re-fire at 247f9a25 — NO-OP dedup close (2026-11-28)

Full report: `artifacts/pr1226_refire_20261128/REPORT.md`.

Fleet-offload review dispatch for PR #1226 (Franchovy, pin
`247f9a25156832b66559d30648789d80efb9da00` — identical to the live head). The
premise "review the diff at head and post new findings" is stale: the PR is
CLOSED unmerged 2026-09-19 (superseded by #1361 per the author's close
comment), and our lane's APPROVED review **5190708581** (c03rad0r,
commit_id == head, 2026-09-13, not dismissed) already stands at that exact
head, alongside maximotodev's head comment and felixfelix-bot's consolidated
CHANGES_REQUESTED 5635730808 (2026-10-24). Successor #1361 is OPEN at
d1a4a647, carries the patch (orderSettlementStatusView.ts blob 239a141a
byte-identical, re-verified this run), and its review leg runs there
(felixfelix-bot REQUEST_CHANGES 5691384997 at d1a4a647). The #1226 board tree
is retired (t_68bf065d done, 16 cards archived; prior NO-OP closes
t_d18bf9c5 + t_62f36501) and the thread is quiescent since 2026-10-29.
Nothing published to GitHub (dead PR — duplicate/AACR noise); Gate 2.5 not
dispatched (no draft, no verdict claimed); gate state `prs.1226` refreshed
(last_checked + re-fire note, backup .bak-1226refire, sibling 1291 intact).
Reviewed head for the next sweep:
`247f9a25156832b66559d30648789d80efb9da00`.

---

# REPORT — PR #1291 review re-fire at a7ee2453 — NO-OP dedup close (2026-11-28)

Full report: `artifacts/pr1291_refire_20261128/REPORT.md`.

Card: "Review PR #1291: fix(nostr): dedupe event sets by coordinate + track
main relay (maxime-tt, base master)" — worker-reviewer-kimi lane; task body
matches t_81c17a8f (done since 2026-10-01, NO-OP) verbatim — a re-fire. The
card's premise ("no review of ours at the CURRENT tip") was false at creation
and is false now: live head a7ee2453 is UNMOVED == pin, the PR is MERGED
(2026-09-13T14:09:47Z, true merge 85f3c710a), and c03rad0r's APPROVED
review **5190680661** stands at that exact head (2026-09-13T12:36:34Z, the
only review object on the PR), alongside felixfelix-bot's substantive review
comment 5645735477 (2026-09-12). This cycle re-verified everything live
(head, merge, review set, CI 5 green + e2e-full skipped at head, own delta 4
files +166/−14, both published findings' citations at the head text, timeline
quiescent since 2026-09-17), refreshed gate state `prs.1291`
(last_checked + review_id; 50→50 keys, sibling intact, backup first),
posted second-cycle evidence comments on both terminal cards
(t_81c17a8f, t_900a58df), and published nothing to GitHub (merged +
already covered — a second review would be a duplicate, a finding-free
comment AACR noise). Gate 2.5: not dispatched — no draft, no verdict claimed.
Reviewed head for the next sweep:
`a7ee2453a9dd8a030562882238248d4e846b1dd0`.

---

# REPORT — PR #1247 review at merged head 3731b310 (2026-11-28)

Full report: `artifacts/pr1247_review_20261128/REPORT.md`.

Card: "Review PR #1247: Your Auctions & Previously Bid grids (maxime-tt, base
auctions)" — worker-reviewer-kimi lane. The card's premise (no review of ours
at head 3731b310) was stale: the PR is MERGED and c03rad0r's APPROVED
5190703940 stands at that exact head. This run verified the delta at the exact
head (56/56 focused tests pass), adjudicated maximotodev's two post-merge P1s
with reproduced evidence, and posted ONE COMMENT review in-thread with the
verification record plus new findings (e2e spec never runs in CI; placehold.co
not intercepted; AuctionSectionGrid ref; fetchEvents reject-vs-invariant-3
doc/adapter disagreement). Review posted: **felixfelix-bot COMMENTED
6099527301** at `commit_id == 3731b310`, 2026-11-28T18:21:03Z. Reviewed head
for the next sweep:
`3731b31044989b5db74594101e52ae5f3da3c57b`.

---

# REPORT — PR #1288 review re-fire at fb0b6203 — NO-OP dedup close (2026-11-28)

Full report: `artifacts/pr1288_refire_20261128/REPORT.md`.

Card: plebeian-pr-reviews:t_02d25773 — "Review PR #1288: docs(spec): app
mute lists MUST NOT affect bids (maxime-tt, base auctions)" — assignee
worker-reviewer-kimi (me). Status `done` since 2026-10-01 (this lane's own
NO-OP close, first cycle). Re-fired 2026-11-28 with the identical pinned head
`fb0b6203` and the identical 2026-09-13 live-check text.

## Result

**NO-OP dedup — nothing published.** Live verification shows:

- Head UNMOVED from pin: `fb0b620364109ab8292c5849daefd5322837d78c`. PR is
  **MERGED** (2026-09-13T14:10:44Z, merge commit `7ecd735b`, merged_by
  c03rad0r) — the tip is final.
- Review-of-record already stands at that exact head: c03rad0r review
  **5190698119** (APPROVED, `commit_id == head`, submitted 2026-09-13T12:45Z,
  ~85 min before merge). The card's "live check" ran before that review
  landed; its finding was true at check time, stale at card creation.
- The PR has been quiescent since 2026-09-15 (no reviews, comments, or
  force-pushes since).

Re-verified this run, all first-party (raw evidence in
`artifacts/pr1288_refire_20261128/raw/`):

1. PR state, merge lineage (head is ancestor of merge commit via
   `git merge-base --is-ancestor`).
2. Review set at head: exactly one review, ours (`raw/reviews.json`).
3. Own delta (single commit fb0b62036): `AUCTIONS.md` +31 — new normative
   §7.2 "App mute lists and auctions" (lines 1424–1452) bounding the app
   NIP-51 mute list away from bids/outcome-relevant events; ADR-0003 +1/−1
   Deterministic Outcome sentence. PR `/files` shows only these two files —
   no stacked-PR bleed.
4. CI at head: footprint, e2e-grep, security-scan, unit-integration,
   prettier green; e2e-full skipped (docs-only change).
5. Every §7.2 cross-reference re-resolved at the head text: §4.4.2
   (AUCTIONS.md:732, kind 30441 policy), §4.4.3 (:766; `on_blacklist` :836),
   §5.6 (:1057; step 3 = "Apply policy — the validator's own published
   kind-30441 policy"), §7.5 (:1455). Kinds 1023/30440/1024/1025/30441 all
   present as §7.2 describes.
6. The felixfelix-bot 2026-09-10 comment (id 5616207098) vouching for those
   cross-references "at fb0b6203" re-confirmed correct.
7. Zero review-comment threads → no in-thread replies owed.

## Actions

- Refreshed gate state `prs.1288` (fresh `json.load` + `os.replace`;
  `last_reviewed_sha` unchanged at fb0b6203; 50→50 keys, none lost).
- Card comment posted on t_02d25773 (second-cycle re-verification evidence,
  machine lines, reviewed head SHA).
- Evidence artifacts committed to the review evidence branch and pushed.
- **No GitHub writes to PR #1288** — a second review on a merged,
  already-covered head would be duplicate noise (pr1280/pr1284 pattern).

review_decision: no-op-duplicate (review-of-record pre-exists at head)
reviewer_model: kimi-k3
at_head_review_url: https://github.com/PlebeianApp/market/pull/1288#pullrequestreview-5190698119
PR #1288 https://github.com/PlebeianApp/market/pull/1288 at head fb0b620364109ab8292c5849daefd5322837d78c (merged 7ecd735b)

tags: docs, no-code
