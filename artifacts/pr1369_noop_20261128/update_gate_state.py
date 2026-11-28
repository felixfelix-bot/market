import datetime
import importlib.util
import json
import os
import shutil

STATE = "/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json"
DETECTOR = "/home/c03rad0r/.hermes/profiles/manager/scripts/plebeian-pr-review-gate.py"
HEAD = "92bb788bd7098cd95e6ad25e55aa2ec25c7883a5"
PIN = "56258b55e2805895c941eb879f7a3ea1308bc0c5"
now = datetime.datetime.now(datetime.UTC)
stamp = now.strftime("%Y%m%dT%H%M%SZ")
backup = STATE + ".bak-pr1369-noop-" + stamp
shutil.copy2(STATE, backup)
print("backup:", backup)

# Re-load immediately before writing: the manager may mutate this file in parallel.
with open(STATE, encoding="utf-8") as f:
    state = json.load(f)
before_keys = set(state["prs"])
before_1409 = json.dumps(state["prs"].get("1409"), sort_keys=True)
state["prs"]["1369"] = {
    "disposition": "merged-reviewed-approved-dedup-noop",
    "issues_raised": [],
    "last_checked": now.isoformat(),
    "last_reviewed_at": "2026-09-20",
    "last_reviewed_sha": HEAD,
    "note": (
        "NO-OP duplicate/merged dispatch 2026-11-28. Brief pin 56258b55e2805895c941eb879f7a3ea1308bc0c5 "
        "is a real pre-rebase head already covered by felixfelix-bot COMMENTED review 5259124263: body states "
        "APPROVED and records successful worker-reviewer-glm/glm-5.3 Gate 2.5. PR #1369 MERGED 2026-09-25T16:05:40Z "
        "via 08d0e92e96f79a19d7f41be353beacab940c59ff at live head 92bb788bd7098cd95e6ad25e55aa2ec25c7883a5. "
        "At-head lane review 5340074258 (COMMENTED, no change requests) separately discloses its fresh Gate 2.5 "
        "attempt failed HTTP 401; this record does not attribute that later review to the earlier successful audit. "
        "Franchovy APPROVED review 5318468385 at live head. Nine PR-owned blobs byte-identical between live head and "
        "merge commit. No new review/comment posted (AACR dedup). Gate 2.5 not dispatched this run: no new draft, no "
        "new verdict claimed. Evidence: /home/c03rad0r/repos/market/artifacts/pr1369_noop_20261128/REPORT.md"
    ),
    "review_card": "fleet-offload PR #1369 duplicate review 2026-11-28 (no card id supplied)",
    "review_id": 5340074258,
    "review_url": "https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5340074258",
    "review_urls": [
        "https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5259124263",
        "https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5340074258",
        "https://github.com/PlebeianApp/market/pull/1369#pullrequestreview-5318468385",
    ],
    "pin_sha": PIN,
    "reviewer_model": "kimi-k3.1 (configured review-kimi fallback); historical Gate 2.5 at pin: glm-5.3",
}
tmp = STATE + ".tmp-pr1369-" + str(os.getpid())
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(state, f, indent=2)
    f.write("\n")
os.replace(tmp, STATE)

with open(STATE, encoding="utf-8") as f:
    verify = json.load(f)
after_keys = set(verify["prs"])
assert not (before_keys - after_keys), sorted(before_keys - after_keys)
assert json.dumps(verify["prs"].get("1409"), sort_keys=True) == before_1409
assert verify["prs"]["1369"]["last_reviewed_sha"] == HEAD
print("state read-back: PASS; PR keys", len(before_keys), "->", len(after_keys))
print("last_reviewed_sha:", verify["prs"]["1369"]["last_reviewed_sha"])

spec = importlib.util.spec_from_file_location("review_gate", DETECTOR)
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
at_pin = module.reviews_by_us_at(1369, PIN)
at_head = module.reviews_by_us_at(1369, HEAD)
needs = module.needs_review(verify["prs"]["1369"], HEAD, at_head, False, now.timestamp(), 3600)
print("reviews_by_us_at(pin):", at_pin)
print("reviews_by_us_at(live_head):", at_head)
print("needs_review(live_head):", needs)
assert at_pin is True and at_head is True and needs is False
