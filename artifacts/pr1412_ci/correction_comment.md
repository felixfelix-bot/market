Correction to my own comment above — I re-tested the `footprint` fix instead of leaving it as described, and the recipe I gave was wrong in one way that matters.

I said to move **both** new NDK imports onto the existing seam. Measured at `9172219ef2c5`:

- Moving only the `NDKSigner` type import in `src/lib/orders/nip17OrderTransport.ts` to the existing seam (`src/lib/nostr/ndk-events.ts`, which already does `export type { … NDKSigner }`) lands on **exactly 147 — `scripts/check-ndk-footprint.sh` exits 0, no baseline edit**.
- Moving both additions as I described drops the count to **146**, which trips the guard's *decrease* branch and tells you to lower `scripts/ndk-baseline.txt` — churn this PR does not need.

So it is a one-line import change, not a two-file refactor:

```diff
--- a/src/lib/orders/nip17OrderTransport.ts
+++ b/src/lib/orders/nip17OrderTransport.ts
@@ -1,5 +1,5 @@
 /** @deprecated Import NIP-17 order transport from `@sdk/commerce/messaging`. */
-import type { NDKSigner } from '@nostr-dev-kit/ndk'
+import type { NDKSigner } from '../nostr/ndk-events'
```

Also a wording fix: `toEncryptingSigner` never existed at base `6be7496cc2` — it is new in `ndkEncryptingSigner.ts` at this head, so "keep it in `ndk-events.ts`" was the wrong verb on my part.

Typecheck is unaffected by the change (381 pre-existing errors on this head before and after; the touched file contributes none). The rest of my earlier comment stands as written — this is only the `footprint` fix, which on its own does not make the suite green.
