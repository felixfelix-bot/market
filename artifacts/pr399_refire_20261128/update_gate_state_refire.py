import json, shutil, datetime

p = "/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json"
b = p + ".bak-pr399-refire-20261128"
shutil.copyfile(p, b)
d = json.load(open(p))

e = d["prs"]["399"]
assert e["last_reviewed_sha"] == "f0bf563f80fa126da83226b6181716f0c68a1b32", "head moved — do NOT noop"
assert e["review_id"] == "5696417699", "review-of-record id changed"

e["last_checked"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
refire = (
    "RE-FIRE NO-OP 2026-11-28 (reviewer:glm gate2:ds re-dispatch): re-verified live before any write — "
    "head f0bf563f80fa126da83226b6181716f0c68a1b32 unmoved (gh pr view), state OPEN/reviewDecision REVIEW_REQUIRED, "
    "review-of-record 5696417699 (felixfelix-bot CHANGES_REQUESTED, commit_id == head, 2026-10-29T10:43:36Z) still the "
    "only formal verdict; zero comments/reviews on the PR after it; supersession intact (8841cc8d #1231 merge is an "
    "ancestor of origin/master, re-verified via merge-base). Per fleet dedup rule a felixfelix-bot review at the live "
    "head IS the review-of-record — no re-post. ZERO GitHub writes this run. last_reviewed_sha unchanged. "
    "Re-verification evidence: artifacts/pr399_refire_20261128/ (branch review/pr399-refire-glm-20261128)."
)
marker = "RE-FIRE NO-OP 2026-11-28"
if marker not in e["note"]:
    e["note"] = e["note"] + " || " + refire
else:
    e["note"] = e["note"][: e["note"].index(" || RE-FIRE NO-OP")] + " || " + refire

json.dump(d, open(p, "w"), indent=2)

c = json.load(open(p))["prs"]["399"]
assert c["last_reviewed_sha"] == "f0bf563f80fa126da83226b6181716f0c68a1b32"
assert c["review_id"] == "5696417699"
assert marker in c["note"]
print("backup:", b)
print("prs['399'].last_checked =", c["last_checked"])
print("prs['399'].last_reviewed_sha =", c["last_reviewed_sha"])
print("prs['399'].review_id =", c["review_id"])
print("note carries refire marker:", marker in c["note"])
print("disposition:", c["disposition"])
