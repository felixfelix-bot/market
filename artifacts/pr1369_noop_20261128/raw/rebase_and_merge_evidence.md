# Rebase and merge evidence

Commands were run read-only against commits fetched from PlebeianApp/market.

## Behavior commit comparison

- Pre-rebase behavior: `58cb5844451afd091b31d608a489f958e49357f2`
- Rebased behavior: `be2238c4a138546c9fe25de2c89a53d5408530f6`
- `git diff --stat` across the nine PR-owned paths: three e2e files, +34/-3.
- The two spec deltas add the base branch's required auction tags.
- The test-config delta adds base harness settings and a configurable test port.
- Six other PR-owned paths (NIP-53 implementation/tests, worker, reader/tests,
  and handover) are absent from this comparison.

## Live head to merge

- Live head: `92bb788bd7098cd95e6ad25e55aa2ec25c7883a5`
- Merge: `08d0e92e96f79a19d7f41be353beacab940c59ff`
- Merge parents: base `a3a76b6c9752f8e3cccf85ff74ce4feea4a922f4`, then live
  head `92bb788b`.
- `git merge-base --is-ancestor 92bb788b 08d0e92e` returned 0.

`git ls-tree` returned these identical head/merge blob IDs:

| PR-owned file                             | Blob at both commits                     |
| ----------------------------------------- | ---------------------------------------- |
| contextvm/tools/live-activity-worker.ts   | 196ff40660c6c5d447fabc29730659ec74c77262 |
| docs/handover/live-activity-addressing.md | 7b3c80e219f16109cb82ace23004a40779b8be8e |
| e2e/test-config.ts                        | 255df3c37be6b85048e83734b9919ecbc68cda71 |
| e2e/tests/auction-live-chat-ui.spec.ts    | 4ebbb58c9022347ce2be4ced106a674e5e5ee1f7 |
| e2e/tests/auction-live-chat.spec.ts       | c83d10c780c2eff13a4f8a9cc6642f06575df94c |
| src/lib/**tests**/nip53.test.ts           | da5afd5dcb5066867216bef71eff6f1c02361ff2 |
| src/lib/nip53.ts                          | bfb643c144d3b541be6818bf7b04185d58c95ff2 |
| src/queries/**tests**/liveChat.test.ts    | 056adc5ebd89023bdea6e3d30b9149011e170696 |
| src/queries/liveChat.tsx                  | a05d8f651ab9d7b2329b310a291540820746fd3f |

A direct raw `git diff` was initially collected, but not committed: its context
lines faithfully carry upstream tab indentation, which `git diff --check`
reports as whitespace errors in the evidence file. This table preserves the
relevant result without modifying historical source bytes.
