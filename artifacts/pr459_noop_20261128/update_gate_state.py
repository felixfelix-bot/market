#!/usr/bin/env python3
"""Refresh prs.459 in plebeian-pr-review-state.json for the 2026-11-28 NO-OP re-fire.

The entry already carries last_reviewed_sha == live head db60d4d7... (written by the
2026-10-29 run, card lane artifacts/pr459_review/). This refresh updates
last_checked and prefixes a NO-OP note so the detector sees the loop is closed.
"""
import json, os, shutil, time

P = "/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json"
TS = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

shutil.copy2(P, P + ".bak_pr459_noop_20261128_" + str(int(time.time())))

with open(P) as f:
    d = json.load(f)

e = d["prs"]["459"]
assert e["last_reviewed_sha"] == "db60d4d7ec896944e79ed2734f42b7ec670a156e", e["last_reviewed_sha"]
e["last_checked"] = TS
e["note"] = (
    "[2026-11-28 re-fire NO-OP] Fleet offload reviewer:glm gate2:ds re-dispatched PR #459 "
    "(brief pin db60d4d7ec89 == live head, compare identical ahead:0 behind:0). Lane "
    "review-of-record 5695870945 (felixfelix-bot, CHANGES_REQUESTED, commit_id==head "
    "db60d4d7, 2026-10-29T09:57:54Z, body cites head SHA, 2 BLOCK + 2 RISK + 2 INFO + 2 NIT) "
    "re-verified live this run via REST. First-party re-verification at head bytes: blocker 1 "
    "holds — useDocumentMeta called at products.$productId.tsx:390 AFTER conditional early "
    "returns :258 (loading) / :267 (error) / :289 (not-found), rules-of-hooks violation on "
    "direct-link; blocker 2 holds — head commit db60d4d7's price/currency guard :117 is dead "
    "code because :231 coerces price to 0 and :396 falls back currency to 'SATS' (unpriced "
    "products still advertise '0 SATS'); og:image untrusted-relay-data risk :393 and UTF-16 "
    "truncation NIT :387 unchanged. Superseder #1232 still MERGED 2026-09-14T06:19:46Z; branch "
    "826 commits behind master with 1 conflict in the same file; maintainer maxime-tt comment "
    "5310184633 recommends close. Thread quiescent: zero events after 2026-08-30, zero reviews "
    "after ours 2026-10-29, zero comments after 2026-09-17. Nothing published this run (OPEN "
    "PR, live head already carries our formal review-of-record; fleet dedup rule — never "
    "re-post; AACR). Gate 2.5 not re-dispatched: no new draft, no new verdict claimed; prior "
    "run's cold audit CONFIRMED_W_AMENDMENTS (disclosed same-family delegate, "
    "worker-reviewer-ds profile absent on node) stands. Evidence: "
    "artifacts/pr459_noop_20261128/ (fork branch review/pr459-noop-glm-20261128). " + e["note"]
)

tmp = P + ".tmp"
with open(tmp, "w") as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write("\n")
os.replace(tmp, P)

with open(P) as f:
    check = json.load(f)
print("KEY OK:", check["prs"]["459"]["last_reviewed_sha"], "| last_checked:", check["prs"]["459"]["last_checked"])
print("note starts:", check["prs"]["459"]["note"][:80])
print("total prs keys:", len(check["prs"]))
