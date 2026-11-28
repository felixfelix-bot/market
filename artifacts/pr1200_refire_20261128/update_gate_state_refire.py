#!/usr/bin/env python3
"""Refresh prs['1200'] in plebeian-pr-review-state.json (re-fire cycle 2026-11-28).

Multi-writer-safe: backup copy, fresh json.load, os.replace atomic write.
last_reviewed_sha unchanged (already == live head); refresh last_checked +
note to record this re-fire's re-verification and cold audit.
"""

import json
import os
import shutil
import time

STATE = os.path.expanduser(
    "~/.hermes/profiles/manager/state/plebeian-pr-review-state.json"
)
TS = "20261128T212900Z"
BAK = STATE + ".bak-pr1200-refire-" + TS

shutil.copy2(STATE, BAK)

with open(STATE) as f:
    d = json.load(f)

prs = d["prs"]
entry = prs["1200"]
before_keys = sorted(prs.keys())
before_sha = entry["last_reviewed_sha"]

entry["last_checked"] = "2026-11-28T20:55:00Z"
entry["last_reviewed_at"] = "2026-11-28"
entry["disposition"] = "open-changes-requested-dedup-noop"
entry["note"] = (
    "NO-OP dedup close, cycle 2 (fleet re-fire 2026-11-28, no new card — "
    "direct dispatch re-running done card t_3b93223b's brief): head unmoved "
    "at 6b8aeb6ea1b4 (live headRefOid re-verified), review-of-record "
    "felixfelix-bot CHANGES_REQUESTED 4981547214 (commit_id == full head) "
    "+ consolidated 8-item comment 5354414353 + superseded APPROVED "
    "4851923082 all still on the record; no reviews/comments by anyone "
    "after 2026-09-09; contribution PR maximotodev/market#10 still OPEN "
    "(never merged) so the head never absorbed the fixes; CI at head "
    "5 success + 1 skipped; 33/33 readiness tests re-run at head rc=0; all "
    "12 carried open items re-confirmed at their cited lines. Per fleet "
    "rule a felixfelix-bot review at the live head IS the review-of-record "
    "— dedup, never re-post: zero GitHub writes this cycle. Gate 2.5 cold "
    "audit of the re-fire draft: AUDIT_VERDICT CONFIRMED, zero amendments "
    "(artifacts/pr1200_refire_20261128/audit-1200-refire.md; auditor: "
    "fresh-context delegate, family glm — same-family audit, not "
    "cross-family evidence; named gate-2 profile worker-reviewer-ds absent "
    "on this node). Evidence: fork branch review/pr1200-refire-glm-20261128."
)
entry["review_card"] = "plebeian-pr-reviews:t_3b93223b"
entry["reviewer"] = (
    "felixfelix-bot (review-glm, glm-5.3); gate-2.5 fresh-context delegate "
    "audit (disclosed same-family)"
)
entry["reviewer_model"] = "glm-5.3"

tmp = STATE + ".tmp-" + TS
with open(tmp, "w") as f:
    json.dump(d, f, indent=2)
    f.write("\n")
os.replace(tmp, STATE)

with open(STATE) as f:
    d2 = json.load(f)

e2 = d2["prs"]["1200"]
assert d2["prs"].keys() == set(before_keys) or sorted(d2["prs"].keys()) == before_keys, (
    "prs key set changed!"
)
assert e2["last_reviewed_sha"] == before_sha == "6b8aeb6ea1b4f2d7f9704e2d2d34e43cc87eff93"
print("backup:", BAK)
print("keys: %d -> %d" % (len(before_keys), len(d2["prs"])))
print("last_reviewed_sha:", e2["last_reviewed_sha"])
print("last_checked:", e2["last_checked"])
print("last_reviewed_at:", e2["last_reviewed_at"])
print("note starts:", e2["note"][:100])
