# Block-33 disjoint lane continuation

The scope is the original D-13 j=9 (1,17) block-33 smaller-factor
cover of 10711829063 addresses, distributed across eight pinned
disjoint classes modulo 17. The sealed lane-2 interval [0,67108864)
was authenticated before admitting any work.

## Memory-only degree-16384 trial and fallback

The degree-16384 GMP probe exercised all 28 dense packed
multiplication shapes under the 384 MiB address-space cap. It
performed no factor products. Its peak virtual size was 241540 KiB
and its peak RSS was 219984 KiB. Conservatively adding padded live
coefficient storage, one packed output and 48 MiB of extra reserve
gave 508240384 bytes (484.7 MiB), above the cap and the required
16 MiB margin. No degree-16384 factor tile was attempted.

The calibrated degree-8192 fallback sealed six tiles on the first
six lanes in increasing order of lane start. Every primary result
matched its four complete degree-4096 retiles, and independent direct
scalar multiplication matched both endpoint groups for each of the
five computations. Retiling uses the same exact interpolation engine
with a different partition. All evaluations ran serially under the
shared 900-second guard with the 384 MiB per-engine hard cap.

| x modulo 17 | New half-open lane interval |
|---:|---|
| 2 | [67108864,134217728) |
| 13 | [0,67108864) |
| 12 | [0,67108864) |
| 5 | [0,67108864) |
| 4 | [0,67108864) |
| 15 | [0,67108864) |

The legal next tile is clipped at its exact lane endpoint. None of
these selected tiles needed shortening. The recorded plan gives the
exact terminal shortened geometry for all eight lanes at the chosen
degree, including the residue-14 length of 63910216 and the other
seven lengths of 63910217. Each starts at index 1275068416. The
retile sizes are computed from the actual length and class index.

## Fold and omission

The thirty arithmetic calls took 46.942 seconds of engine time and
49.075 elapsed tile seconds including verification. Peak engine RSS
was 141264 KiB. No nonunit, pressure or failed exact check occurred.

The new tiles add 402653184 addresses. Together with the old unit
tile, the eight-lane fold covers 469762048 addresses with gcd 1.
Lanes 3 and 14 remain untouched. The aggregate of the eight
remaining lane gaps is 10242067015 addresses. The whole-branch gcd
is null and the original signed window remains open.

Omitting actual tile 00 changes lane 2 from coverage [0,134217728)
to [0,67108864), reopening exactly the omitted [67108864,134217728)
against the remaining gap. Every other lane ledger stays
byte-identical. A duplicate of tile 00 was rejected before emitting
a fold.

- Full eight-lane fold SHA-256
  0caa84b23b70de9513fb579f520508d85857a80018b0c473268cd0747bce279b
- Omission fold SHA-256
  420d0a3a73ae766eb92acc5e8f4ec9675cf247f7446ce29e1ceceb0c0204ca8a
- Covered product SHA-256
  a42e9ab26d3274a972d5d18877b8382e21cdd2b43f11fee229853f5d5ed73c8a

No degree-32768, other block or native scan was run. See REPLAY.md
for compact source and arithmetic replay without raw archives.
