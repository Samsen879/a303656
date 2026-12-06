# Native j=10 (1,1) disjoint continuation

This continuation admits exactly the two prospective original clip
ranges [960,2400) and [2400,3840). The predecessor is the separate
raw archive for [0,960), SHA-256
`507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27`.
The predecessor passed its detached read-only audit and its
original receipt bytes were kept under its original plan. The
continuation carries the same frozen rank, stock cover {31} and
3,635-bit modulus and binds both previously verified (17,1) and
(17,17) receipts. There is no native execution on (1,17).

The runner pairs the verified #2808 scan-only-six emitter with the
standard-eight engine. Every new clip has actual terminal stream
byte equality, equality of the numerical atom products, independent
standard-eight stage counts and a scalar physical-gate recheck.
Each atom record, its exact original inclusive index/u/e endpoints,
and both stream commitments are atomically sealed. Both native
workers replay the two original anchors and the literal signed
nonsquare. The two quotient paths share the original affine
projection, physical gate masks and stock proof.

Packed direct-coordinate controls are exactly 960, 2399, 2400
and 3839, covering the new block's first and last clips and both
sides of the new seam. The old 959 receipt is carried verbatim,
so seam adjacency is also checked between 959 and 960 without
an overlapping launch. Full-window first and last endpoints
are checked arithmetically without scanning any out-of-scope clip.

Each worker admits its entire range only if its forecast after
32 measured clips is under 840 seconds. The estimate charges the
slowest measured eight-clip batch for every remaining clip. A
failed forecast stops that lane with the 32 receipts intact.
The parent wave guard is 900 seconds, with no new batch starts
after 870 seconds. Each Python worker and its at-most-one
native child has a hard 112 MiB address-space cap. The coordinator
has a 40 MiB cap, giving an aggregate bound of 488 MiB.

## Cumulative read-only fold

The certificate reads both raw receipt plans and never rebinds
a predecessor clip to the continuation plan. It checks archive
manifests, exact clip bounds, disjoint clip identities, physical
adjacency and original packed-control scope. It folds per-clip
products and separately folds by tag, requiring exact equality.
The covered-product gcd refers to the stated sealed ranges.
The (1,1) whole-window gcd stays null, with explicit missing
half-open ranges.

Each continuation archive deliberately keeps the earlier raw archive
separate. To verify the new raw archive, copy or point to the
unchanged predecessor, then run this from a fresh extraction:

```sh
sha256sum -c SHA256SUMS
python3 -IB audit_next.py --rank rank.json --sample sampled_harness.zip \
  --predecessor "$predecessor_raw" --spools evidence | cmp - range_certificate.json
```

## Reproducible native launch

The original public inputs are listed in `PUBLIC_INPUTS.txt`.
The compiled sources and native build interface are the same
as the prior calibrated block. Use x86 Linux with POPCNT,
Python 3.10+, C++17 and GMP development headers.

| Variable | Immutable public source |
|---|---|
| `ranked` | [#2785 rank and standard eight](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 six-wheel and helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native source and inputs](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 exact merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |
| Derivative | [#2808 sample source](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) |

The two prior sign receipts are in the predecessor archive. The
sampled harness zip is included in this continuation. Supply
local immutable public input paths and a new output directory.

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" sampled_harness.zip \
      "$prior_sign1" "$prior_sign17" "$predecessor_raw")
bash replay.sh build "${args[@]}"
bash replay.sh freeze "${args[@]}"
cmp replay/plan.json evidence/plan.json
bash replay.sh run "${args[@]}"
python3 -IB audit_next.py --rank rank.json --sample sampled_harness.zip \
  --predecessor "$predecessor_raw" --spools replay
```

Resume a bounded wave with a fresh `--attempt` value. The run
lock prevents overlapping launches, and the workers validate
and skip all previously sealed receipts in their assigned
ranges. Serial replay can select `--lanes 0` or `--lanes 1`.

## Recorded result

The continuation sealed 2,880 new clips and 503,612,130 terminal records.
The cumulative fold covers 3,840 clips and 671,483,653 terminal records.
Missing whole-window ranges are `[[3840, 16001]]` and the whole gcd stays null.

The new interval products had gcds 1 and
1 against the same block-31 cover. The cumulative
covered-product gcd is 1. The intervals
had 251,807,226 and 251,804,904 terminal records.

The first-32 projections were 815.212 and 814.593 seconds.
The wave finished in 646.730 seconds, with a
conservative combined RSS bound of 356 MiB from summed worker
and child peaks plus the coordinator limit.

The separate omission control makes clip 2400 missing and leaves
only [2400,2401) additionally open. The whole gcd stays null.

Plan SHA-256 `1e03bf54904b0b9cb49fc45e2f3699b67f818b7e0d28f0d7543e607f9acbdeb6`.

Range certificate SHA-256 `0039f71299aaec9af5db3cf39828701f2901ea74b005048f51c26991e1b754df`.

## Repository evidence scope

This small draft contains the exact source, plan, cumulative certificate,
and omission certificate. The native replay needs the listed immutable
inputs and the pinned sampled harness. The short receipt fold also
needs prior and continuation raw spools; those are separate from the
small source tree. The previous interval is [PR #2818](https://github.com/Samsen879/a303656/pull/2818).
The pin for the sampled harness can be verified before extraction.

- Sample harness SHA-256: `08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850`.
- Continuation raw ZIP SHA-256: `2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e`.
- Original compact ZIP SHA-256: `a87ee8fa3aa02766ff9f056a5ee3582eb1b9d53a8a34ff7475bd5010e91f919c`.

A fresh root-side extraction verified both archive manifests and
independently recomputed the cumulative and omission folds from both
spools, byte-for-byte against the certificate JSON. This did not run
the two native engines again. The whole window remains open.
