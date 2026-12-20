# PR #1412 CI unblock — REPORT (verification pass)

- **PR:** [PlebeianApp/market#1412](https://github.com/PlebeianApp/market/pull/1412) — "feat: sdk port" by `hkarani`
- **Head examined:** `9172219ef2c59e21a79fb5fc9a81706ef36b3f52` (`feat/architecutre` → `auctions`), 48 commits, 415 files
- **Worker:** worker-reviewer-kimi, fleet offload from `c03rad0r-DQ05proplus`
- **Date:** 2026-12-20
- **Status:** DONE — comment-only. No patch PR possible. No push to any branch we do not own.

## TL;DR

The brief was stale: **#1412 is closed and unmerged, and both its refs are
deleted.** The fleet already posted a full CI diagnosis on it earlier in this
same session (`7893535188`). This pass therefore did not re-diagnose — it
**audited every claim in that published comment and empirically tested its
prescribed fix**. All eight factual claims held. The one thing that did not was
**my own fix recipe**, which I proved wrong and corrected in a follow-up comment.

## What was shipped to GitHub

| Action                 | Detail                                                                                                                                                    |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Comment (new)          | [7893876994](https://github.com/PlebeianApp/market/pull/1412#issuecomment-7893876994) — correction to the footprint fix recipe, with a tested 1-line diff |
| Comment (pre-existing) | 7893535188 — verified live and byte-identical to its artifact; content re-derived and confirmed                                                           |
| PR state after         | `state=closed`, `merged=false`, `closed_at=2026-12-11T14:00:58Z`, `head sha 9172219ef2` — **all unchanged**; comments 4 → 5 (only my new one)             |
| Head branch after      | still 404 deleted (not recreated)                                                                                                                         |

Every write went through **x280**, which holds the only live `felixfelix-bot`
session. Nothing was pushed to `feat/architecutre`, `auctions`, or any hkarani ref.

## Why step 2 of the brief was not executable

A fork→PR-head patch PR needs the target ref to exist. Both are gone:

- `GET /branches/feat/architecutre` → **404**
- `GET /branches/auctions` → **404**
- `GET /pulls?state=open` → **0**; hkarani has **no** open PR (1412/1413/1420/1426 all closed)
- `GET /contents/sdk/core/index.ts` → **404** — the SDK never landed on `master`

There is therefore no branch and no open PR anywhere in this repo to carry a
patch for this work. Per the brief, the diagnosis goes in the comment, which is
where it is. This is recorded as a blocker, not a skipped option.

## Verified findings (first-hand, this pass)

### Footprint — the substantive correction

Guard-exact recount (`git grep -l @nostr-dev-kit` over `src/`, `contextvm/`,
`*.ts`/`*.tsx`): **148 at head vs 147 at base**, `scripts/ndk-baseline.txt` = `147`.
Set delta **+2 / −1**:

```
+ src/lib/nostr/ndkEncryptingSigner.ts   (NDKUser, NDKSigner)
+ src/lib/orders/nip17OrderTransport.ts  (type NDKSigner)
- src/lib/schemas/order.ts               (type NDKKind)
```

`bash scripts/check-ndk-footprint.sh` in a worktree at `9172219` → `148 … (baseline: 147)`, **exit 1**. Reproduced.

**The published fix recipe was wrong.** I applied it verbatim (move
`toEncryptingSigner` into `ndk-events.ts` + re-export, and repoint
`nip17OrderTransport.ts`): result **146**, guard exit 0 — but via the _decrease_
branch, which instructs you to lower `scripts/ndk-baseline.txt`. That is churn
the PR does not need, and it is not what a fix should do.

**The minimal fix lands exactly 147 with zero baseline change:**

```diff
--- a/src/lib/orders/nip17OrderTransport.ts
+++ b/src/lib/orders/nip17OrderTransport.ts
@@
-import type { NDKSigner } from '@nostr-dev-kit/ndk'
+import type { NDKSigner } from '../nostr/ndk-events'
```

`ndk-events.ts` already does `export type { … NDKSigner }` at line 7, so this is
a one-line import move. Measured: **147, exit 0**.

Typecheck safety: full `tsc --noEmit` on this head gives **381 errors both with
and without the patch** (byte-neutral), and `nip17OrderTransport.ts` contributes
**zero** errors. Note `tsc` needs `--max-old-space-size=8000` here or it OOMs.

Patch saved at `artifacts/pr1412_ci/minimal-footprint-fix.patch`.

Secondary wording error corrected: `toEncryptingSigner` **did not exist at base
`6be7496cc2`** — it is new in `ndkEncryptingSigner.ts` at head. "Keep it in
`ndk-events.ts`" was the wrong verb; it was never there.

### unit-integration / e2e-grep — published claim confirmed

Counts re-derived from the real job log (`raw/logs/unit-integration.log`):

| Count | Specifier                              |
| ----- | -------------------------------------- |
| 23    | `applesauce-loaders/loaders`           |
| 17    | `@sdk/core/nostr/eventLike`            |
| 5     | `applesauce-common/helpers/gift-wrap`  |
| 2     | `@sdk/core/nostr/nip17Relays`          |
| 1     | `applesauce-common/helpers/relay-list` |

Head `package.json` declares only `applesauce-core`, `-relay`, `-signers` —
**no `applesauce-common`, no `applesauce-loaders`**. And `sdk/core/nostr/` does
**not exist** at head while `src/lib/nostr/eventLike.ts` is a 3-line
`@deprecated` re-export of `@sdk/core/nostr/eventLike`. So the published
two-halves framing is correct: declaring the two missing packages clears
23+5+1, and **cannot** fix the 17+2, which is a deleted-module problem requiring
the Core Nostr layer restored or the `src/` consumers re-homed. The dep bump
alone leaves the suite red.

### prettier — published claim confirmed

`[warn] Code style issues found in 99 files` — distribution **93 `sdk/` + 6
`method/`**, matching the comment. All are files this PR adds.

Counting caveat worth recording: `prettier.log` embeds ANSI escapes _inside_ the
`[warn]` marker, so `grep -c '[warn] sdk/'` returns 0 and a naive
`grep -oE 'sdk/[^ ]*\.ts'` returns 84 (it silently drops the `.md` files under
`method/`). You must strip `\x1b\[[0-9;]*[A-Za-z]` before counting. I initially
got 84 and had to correct myself; the 99/93/6 figures are from the ANSI-stripped
pass.

## Judgement call: posting a second comment

The PR is closed and abandoned, so a second comment is inert — but the wrong fix
recipe carries our bot identity and a future reader would act on it. I posted one
concise self-correction (7893876994) and kept it to the single wrong item rather
than restating the diagnosis. No new diagnosis was posted, and nothing was
duplicated from 7893535188.

## Verification

This delta is **evidence artifacts only** — no file under `src/`, `contextvm/`,
`e2e/`, or `scripts/` is touched (`git diff --name-only 8025f2dc5 HEAD` filtered
to non-`artifacts/pr1412_ci/` paths is empty). All of the following were run:

| Check                   | Command                                   | Result                                            |
| ----------------------- | ----------------------------------------- | ------------------------------------------------- |
| **Build**               | `bun run build` (pristine worktree @HEAD) | **PASS** — exit 0, "Build completed in 3951.98ms" |
| **Build (recorded)**    | `hermes verify --json --phase build`      | **PASS** — `ok: true`, exit 0, 3.496s             |
| Whitespace              | `git diff --check`                        | **PASS** (clean)                                  |
| Formatting, my dir      | `prettier --check artifacts/pr1412_ci/`   | **PASS**                                          |
| Format delta vs my base | warn-list diff, `8025f2dc5` → `8a8d589d1` | **PASS — added 0, removed 5**                     |
| Patch applies           | `git apply` on pristine `9172219`         | **PASS** — plain apply, no flags                  |
| Guard after patch       | `bash scripts/check-ndk-footprint.sh`     | **PASS** — `147 … (baseline: 147)`, exit 0        |
| JSON validity           | `json.load` on all artifacts              | **PASS**                                          |

### The formatting claim, measured not asserted

`bun run format:check` exits 1 in this repo, and it did so **before I touched
anything**: at my starting commit `8025f2dc5` it already failed on **128** files.
Rather than call that "pre-existing" from memory, I diffed the warn lists between
my base and my HEAD in two clean worktrees:

```
ADDED by my commit:    (none)
REMOVED by my commit:  artifacts/pr1412_ci/PROGRESS.md
                       artifacts/pr1412_ci/REPORT.md
                       artifacts/pr1412_ci/outcome.json
                       artifacts/pr1412_ci/raw/annotations.json
                       artifacts/pr1412_ci/raw/check_runs.json
```

**I contribute zero formatting failures and clear five.** The 123 remaining are
other lanes' committed artifacts (`pr399_review/`, `pr1200_review/`,
`pr1413_noop_20261220/`, plus `MANIFEST.md` and generated code) — not mine to
reformat.

Trap worth knowing: the warn diff first showed `src/routeTree.gen.ts` as _added by
me_. It was not — `bun run build` regenerates it, so building in a worktree makes
it dirty. I confirmed it is absent from my commit, then restored it. Same in the
main checkout: the recorded `hermes verify` build dirtied it there too (126 → 127
dirty files) and I reverted it to the 126 I inherited.

### `hermes verify` caveat

Its auto-detected recipe is **wrong for this repo**: it maps the test phase to
`bun run format` (i.e. `prettier --write`, which would rewrite 128 files belonging
to other lanes) and start to `bun run dev` (a long-running server). I ran
`--phase build` only. Do not run the full command here without overriding the
recipe.

Two fixes came out of running these checks:

1. **`.prettierignore`** — the verbatim records of posted comments
   (`comment.md`, `posted_comment_*.md`, `correction_comment.md`) are exempted.
   Prettier rewrites `*decrease*` → `_decrease_`; harmless in Markdown, but it
   silently breaks a byte-identity claim about text a reviewer reads on GitHub.
   A faithful record should stay faithful. The already-committed
   `posted_comment_7893535188.md` was in this same state.
2. **Patch context** — `minimal-footprint-fix.patch` was regenerated with 1 line
   of context. The original had 3 lines, one of which is a tab-indented
   continuation (`\tpublishNip17OrderTransportMessage…`), so the stored diff
   tripped `git diff --check`'s "space before tab" check on its _context_ marker.
   `-U0` would have avoided that too but needs `git apply --unidiff-zero`, which
   is friction for whoever applies it; 1 line of space-only context applies with
   plain `git apply` and is clean.

Not run, deliberately: `bun run build` / unit tests. They cannot exercise this
delta (no source changed), and this checkout carries 118 unrelated modified files
from other lanes, so any failure would be noise about someone else's work. Say
the word if you want them run anyway.

## Auth / access

`gh` on this node is dead (`401 Bad credentials`; the `felixfelix-bot` token in
`~/.config/gh/hosts.yml` is invalid, and no `GH_TOKEN`/`GITHUB_TOKEN` is in env).
OpenBao is down, so `fleet_secret.py` is unavailable. All GitHub reads and both
writes were executed on **x280**, which holds a live `felixfelix-bot` session.

**For the operator:** the fleet's GitHub credential on dq05 is still expired.
Any lane needing GitHub writes from this host will fail until it is refreshed.

## Evidence durability

Committed and pushed to our own evidence branch (`felixfelix-bot` fork), then
verified by readback rather than assumed:

- Branch `review/pr459-noop-glm-20261128` on `felixfelix-bot/market`
- Remote sha `fb36fab46f42eda5a72f3e9da9ea66c5195c65ab` == local `HEAD`
- `artifacts/pr1412_ci/verification-pass.md` reads back from GitHub at **3129
  bytes**, matching local

## Files touched

- `artifacts/pr1412_ci/PROGRESS.md` — finding → status → files
- `artifacts/pr1412_ci/REPORT.md` — this report
- `artifacts/pr1412_ci/verification-pass.md` — claim-by-claim audit table
- `artifacts/pr1412_ci/correction_comment.md` — text of the posted correction
- `artifacts/pr1412_ci/minimal-footprint-fix.patch` — tested 1-line fix
- `artifacts/pr1412_ci/outcome.json` — machine-readable outcome

Scratch worktrees live in `/tmp/wt1412` and `/tmp/wt1412b` (throwaway; not part of
the evidence). Nothing was written outside this repo except `/tmp` and the two
GitHub comments.
