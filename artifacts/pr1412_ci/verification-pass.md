# Claim-by-claim audit of posted comment 7893535188

Every factual claim in the comment already on PR #1412 was independently
re-derived this pass. "Verified" means measured first-hand, not read from the
prior run's artifacts.

| #   | Claim in comment                                                         | Method                                                                                     | Result                                         |
| --- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ---------------------------------------------- |
| 1   | PR closed, both refs deleted                                             | `GH /pulls/1412`, `/branches/*`                                                            | **verified** — closed+unmerged; both 404       |
| 2   | no patch PR can target `feat/architecutre`                               | branch 404                                                                                 | **verified**                                   |
| 3   | footprint is +2/−1, net 147→148                                          | guard-exact set diff of `git grep -l @nostr-dev-kit` over `src/`,`contextvm/` `*.ts,*.tsx` | **verified** — 148 vs 147                      |
| 3a  | added `src/lib/nostr/ndkEncryptingSigner.ts`                             | set diff                                                                                   | **verified** (imports `NDKUser`, `NDKSigner`)  |
| 3b  | added `src/lib/orders/nip17OrderTransport.ts`                            | set diff                                                                                   | **verified** (`type NDKSigner`)                |
| 3c  | removed `src/lib/schemas/order.ts`                                       | set diff                                                                                   | **verified** (`type NDKKind`)                  |
| 4   | guard exits 1 at head                                                    | ran script in worktree @`9172219`                                                          | **verified** — `148 … (baseline: 147)`, exit 1 |
| 4a  | baseline file is 147                                                     | `git show 9172219:scripts/ndk-baseline.txt`                                                | **verified** — `147`                           |
| 5   | dep fix clears 23+5+1 errors                                             | counts from real job log                                                                   | **verified** counts                            |
| 5a  | `applesauce-common` and `-loaders` undeclared                            | head `package.json`                                                                        | **verified** — only core/-relay/-signers       |
| 6   | 17×`@sdk/core/nostr/eventLike`, 2×`…/nip17Relays` unaffected by dep bump | counts + module existence                                                                  | **verified**                                   |
| 6a  | `sdk/core/nostr/` does not exist at head                                 | `ls sdk/core/nostr`                                                                        | **verified** — ENOENT                          |
| 6b  | `src/lib/nostr/eventLike.ts` re-exports it                               | file read                                                                                  | **verified** — 3-line re-export, `@deprecated` |
| 7   | prettier 99 files, 93 `sdk/` + 6 `method/`                               | ANSI-strip then count `[warn]` paths                                                       | **verified** — 99/93/6                         |
| 8   | all 99 added by this PR (`method/` absent at base)                       | base tree                                                                                  | **verified**                                   |

## Claims requiring correction

| #   | Claim                                                            | Problem                                                                                                                            | Correct statement                                                                        |
| --- | ---------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| A   | "keep `toEncryptingSigner` inside `src/lib/nostr/ndk-events.ts`" | `toEncryptingSigner` **never existed at base**; it is new at head in `ndkEncryptingSigner.ts`                                      | It is **new**, not relocated. "Keep" is the wrong verb.                                  |
| B   | fix both additions → guard passes at 147                         | applying both drops count to **146**, which trips the guard's _decrease_ branch (`::notice:: Lower the baseline … within this PR`) | The second addition does **not** need moving. Only `nip17OrderTransport.ts` must change. |
| C   | (implied) both footprint additions must be fixed                 | measured: moving only the `NDKSigner` type import lands **exactly 147**, exit 0, no baseline edit                                  | **One-line** fix, not a two-file refactor                                                |

## Provenance note on counting

`prettier.log` embeds ANSI color escapes _inside_ the `[warn]` marker, so
`grep -c '[warn] sdk/'` returns 0 and `grep -oE 'sdk/[^ ]*\.ts'` returns 84
(dropping the `.md` entries under `method/`). Counts in this table come from
stripping `\x1b\[[0-9;]*[A-Za-z]` first, which yields the log's own summary
figure of 99. Anyone re-checking these numbers must strip ANSI first.
