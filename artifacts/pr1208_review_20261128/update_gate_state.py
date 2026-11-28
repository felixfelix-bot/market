import json, os, shutil, datetime

GP = os.path.expanduser('~/.hermes/profiles/manager/state/plebeian-pr-review-state.json')
TID = 'pr1208_review_20261128'
SHA = '055b6575eab0d21cd098d5f13defa03796395309'
NOW = '2026-11-28'

# backup
bak = f'{GP}.bak_{TID}_{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}'
shutil.copy2(GP, bak)
print('backup:', bak)

with open(GP) as f:
    d = json.load(f)

prs = d.setdefault('prs', {})
prs['1208'] = {
    'disposition': 'open-reviewed-approved-posted',
    'last_checked': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'last_reviewed_at': NOW,
    'last_reviewed_sha': SHA,
    'note': 'Fresh full review POSTED at unmoved head 055b6575 (felixfelix-bot review 6099910218 APPROVED, 2026-11-28; card re-dispatch with explicit operator instruction to post citing head SHA; supersedes the 2026-10-29 dedup-noop disposition which held the same head). Verdict APPROVED, 3 non-blocking findings: +3 tsc errors in nip17Relays.test.ts added lines (89,108,120), PR-body byte-identical-diagnostics claim inaccurate (206->209 measured), nip17Relays tie-break flip affects shared publish path. Verified: unit suite 322/0/1211/21f, L1 48/203, L2 75/250, prettier clean, CI 5 pass+1 skip, footprint 127/127, gift-wrap/seal verifyEvent chain intact, auth-before-dedup. Stack dep #1136 MERGED 1126172bca. Prior reviews-of-record at same head: felixfelix-bot COMMENTED 4936193369 + APPROVED 4981203529, Franchovy APPROVED 4876636520, c03rad0r APPROVED 4962926002. mergeStateStatus=BLOCKED (needs rebase for new CI). Gate 2.5: worker-reviewer-ds profile absent on node, discharged as independent fresh-context delegate audit (disclosed same-family), AUDIT_VERDICT: CONFIRMED 6/6 steps zero amendments (artifacts/pr1208_review_20261128/audit-1208.md, fork branch review/pr1208-review-glm-20261128).',
    'review_card': 'operator re-dispatch 2026-11-28 (plebeian-pr-reviews pr1208_review_20261128 lane)',
    'review_id': '6099910218',
    'reviewer': 'felixfelix-bot (worker-reviewer-glm, glm-5.3); gate-2.5 fresh-context delegate audit (disclosed same-family)',
    'reviewer_model': 'glm-5.3',
}

tmp = GP + '.tmp'
with open(tmp, 'w') as f:
    json.dump(d, f, indent=2)
os.replace(tmp, GP)

# verify
with open(GP) as f:
    check = json.load(f)
entry = check['prs']['1208']
assert entry['last_reviewed_sha'] == SHA, 'SHA mismatch'
print('verified: prs[1208].last_reviewed_sha =', entry['last_reviewed_sha'])
print('verified: disposition =', entry['disposition'])
print('OK')
