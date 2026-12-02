# Block-33 round-robin continuation, original D=13 j=9 (1,17)

The authenticated carry-in covers 469762048 addresses with unit gcd
out of the exact 10711829063-address smaller-factor cover. The
driver opens lanes 3 and 14, in that order, then rotates through
the pinned order 2, 13, 12, 5, 4, 15, 3, 14. The first 24 slots
give exactly three new full tiles on each of the eight disjoint
lanes, adding 1610612736 addresses. Each new tile has 67108864
addresses at degree 8192. The scope is the original signed branch
from #2988 and the exact six-tile carry-in detailed in
DEPENDENCIES.md.

All 24 new primary products returned gcd 1. Each matched its four
disjoint degree-4096 residue-class retiles and the direct scalar
endpoint groups of each evaluation. Retiling uses the same exact
interpolation engine with a different partition. The 120
successful arithmetic calls totaled 187.347 engine seconds and
195.844 elapsed tile seconds, with peak engine RSS 141316 KiB.
The hard cap was 384 MiB per engine and the overall guard was 900
seconds. One worker-output adapter error occurred before the first
seal. Correcting it and retrying that unsealed tile used the
original retained lease. The reported successful timing excludes
the initial discarded primary evaluation. No nonunit, pressure or
guard stop occurred during the completed batch.

## Exact per-lane fold

All intervals are half-open indices within the named CRT lane.

| x mod 17 | Covered | Remaining gap |
|---:|---|---|
| 2 | [0,335544320) | [335544320,1338978633) |
| 13 | [0,268435456) | [268435456,1338978633) |
| 12 | [0,268435456) | [268435456,1338978633) |
| 5 | [0,268435456) | [268435456,1338978633) |
| 4 | [0,268435456) | [268435456,1338978633) |
| 15 | [0,268435456) | [268435456,1338978633) |
| 3 | [0,201326592) | [201326592,1338978633) |
| 14 | [0,201326592) | [201326592,1338978632) |

The authenticated cumulative fold covers 2080374784 addresses with
gcd 1, leaving 8631454279 necessary addresses. The next round-robin
cursor is lane 3 at index 201326592 (slot 6 of the eight-lane
order). It is a cursor only. Whole-branch gcd is null and the
signed window remains open.

Omitting actual tile 00 reopens precisely lane 3 [0,67108864),
clearly separated from its existing trailing gap. The other seven
lane ledgers are unchanged. A mutated scalar seam and a duplicate
receipt are rejected. The resume control accepts an actual
11-tile prefix, rejects the same prefix with one missing receipt,
and recovers its exact next cursor. Resuming the completed actual
spool performed zero arithmetic and preserved the lease bytes.

The delta contains only plain-text source and compact receipts.
No raw data, archive, host lease or execution log is staged.

- Schedule SHA-256
  95678ac40d3c3b48241d1878b3f9b9ab3db3e7f5167a3133d1cd75db688b212d
- Full fold SHA-256
  cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571
- Omission fold SHA-256
  3477fd52e230b561653e520e5f1d6890244f10da7371b60484eb50c2dba0ef86
- Controls SHA-256
  5b45ea0623f9680f1ef824dd4e5bc21e150e79eb9f66b94fc50dc5629c22eb4e
- Covered numeric product SHA-256
  3db4ec3970fe638fe056c5be4abb1b8676bedfe57f07119119f45678f5e16781
