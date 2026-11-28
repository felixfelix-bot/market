#!/usr/bin/env python3
"""Refresh evidence for the already-covered PR #1368; never change reviewed SHA."""
import json
import os
import shutil
from datetime import datetime, timezone

STATE = '/home/c03rad0r/.hermes/profiles/manager/state/plebeian-pr-review-state.json'
HEAD = '2ed11f669a318144607c5b7bf6ac721016d0eeb9'
URL = 'https://github.com/PlebeianApp/market/pull/1368#pullrequestreview-5259190225'
now = datetime.now(timezone.utc).isoformat()
backup = STATE + '.bak-pr1368-noop-20261128'
shutil.copy2(STATE, backup)

with open(STATE) as stream:
    data = json.load(stream)
entry = data['prs']['1368']
assert entry['last_reviewed_sha'] == HEAD
assert entry['review_url'] == URL
sibling = json.dumps(data['prs']['1138'], sort_keys=True)
entry['last_checked'] = now
entry['note'] = (
    'Duplicate fleet offload 2026-11-28 (worker-reviewer-kimi): NO-OP. PR #1368 is MERGED at '
    '2ed11f669a318144607c5b7bf6ac721016d0eeb9. felixfelix-bot review 5259190225 (COMMENTED, '
    'commit_id == head, body APPROVED, no change requests) was published 2026-09-20T03:00:22Z '
    'and records the prior Gate 2.5 glm-5.3 APPROVED-WITH-NITS audit. Original card t_30d10b56 '
    'is done; no new draft existed, so Gate 2.5 was not redispatched and no duplicate review was '
    'posted. Manager reviews_by_us_at(head)=true and needs_review=false. This run inspected the '
    'actual 09e42ae46..2ed11f66 delta, confirmed the existing non-blocking byPubkeyAll nit, and '
    'observed the non-skipped head checks green. Evidence: '
    '/home/c03rad0r/repos/market/artifacts/pr1368_noop_20261128/PROGRESS.md and root REPORT.md.'
)
tmp = STATE + '.tmp-pr1368-noop-20261128'
with open(tmp, 'w') as stream:
    json.dump(data, stream, indent=2)
    stream.write('\n')
os.replace(tmp, STATE)
with open(STATE) as stream:
    check = json.load(stream)
assert check['prs']['1368']['last_reviewed_sha'] == HEAD
assert check['prs']['1368']['review_url'] == URL
assert json.dumps(check['prs']['1138'], sort_keys=True) == sibling
print(json.dumps({'backup': backup, 'pr1368': check['prs']['1368'], 'sibling_1138_preserved': True}, indent=2))
