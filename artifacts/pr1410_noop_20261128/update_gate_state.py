#!/usr/bin/env python3
"""Refresh prs.1410 in plebeian-pr-review-state.json for the 2026-11-28 NO-OP re-fire."""
import json, os, shutil, time

P = "/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json"
TS = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

shutil.copy2(P, P + ".bak_pr1410_noop_" + str(int(time.time())))

with open(P) as f:
    d = json.load(f)

e = d["prs"]["1410"]
assert e["last_reviewed_sha"] == "bbe43a56598c8d0dd6adb1bfba75a3f55d6f1b9d", e["last_reviewed_sha"]
e["last_checked"] = TS
e["note"] = (
    "[2026-11-28 re-fire NO-OP] Fleet offload reviewer:glm gate2:ds re-dispatched PR #1410 "
    "(brief pin e989381b1388 = original reviewed hotfix; ANCESTOR of live head bbe43a56; "
    "diff across all 4 changed files is EMPTY — merge-forward unchanged). PR MERGED "
    "2026-10-06T15:59:59Z via true merge 68b1b7b9d459 (parents 09b420e0 + bbe43a56). "
    "Lane review-of-record 5694825411 (felixfelix-bot, COMMENTED, commit_id==head bbe43a56, "
    "2026-10-29T08:32:13Z, body APPROVED, cites head SHA, 2 non-blocking INFO) re-verified live "
    "this run. First-party re-verification: guard test 32 pass/0 fail/97 expect() at head "
    "(detached worktree /tmp/wt1410); staging incident closed — Deploy to Staging run 37493417057 "
    "at merge commit 68b1b7b9d459 success 2026-10-06T16:09Z, 'Couldn't find patch file' 0 hits in "
    "run log; zero .yaml files under .github/workflows/ (INFO item 1 still latent-only); "
    "deploy-relay.yml correctly out of guard scope (0 package.json/bun.lock refs); CI at head "
    "5 success + skips + 1 pre-existing Tear-down-preview failure unrelated to diff; thread "
    "quiescent since 2026-10-06 merge. Nothing published (merged PR; fleet dedup rule; AACR). "
    "Gate 2.5 not re-dispatched: no new draft, no new verdict claimed; prior run's cold audit "
    "(APPROVE_DRAFT_W_AMENDMENTS, disclosed same-family delegate, worker-reviewer-ds profile "
    "absent on node) stands. Evidence: artifacts/pr1410_noop_20261128/ (fork branch "
    "review/pr1410-noop-glm-20261128). " + e["note"]
)

tmp = P + ".tmp"
with open(tmp, "w") as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write("\n")
os.replace(tmp, P)

with open(P) as f:
    check = json.load(f)
print("KEY OK:", check["prs"]["1410"]["last_reviewed_sha"], "| last_checked:", check["prs"]["1410"]["last_checked"])
print("note starts:", check["prs"]["1410"]["note"][:60])
print("total prs keys:", len(check["prs"]))
