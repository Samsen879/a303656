# Native j=10 (17,1) and (17,17) sample and replay plan

The original rank gives 2,469 clips per sign. The declared 11 indices
on each sign were 0, 1, 137, 617, 987, 1234, 1679, 1852, 2311, 2467,
2468, including the first, middle and last. The full clip width is
209,640,693,262 native indices. The literal final clip has width
36,573,332,574. The complete sampled result contains 1,948,753
terminal addresses on sign 1 and 1,950,131 on sign 17. Both whole gcds
are open. The harness accepts only these signed controls.

All four code paths emitted the same original 9-byte records and the
same numeric per-mask products on every sampled clip. The three
quotient code paths were also run on an eight-job batch and a mixed
three-job batch per sign, and every frame matched the packed bytes
directly. Each binary record is a little-endian uint64 native index x
followed by its one-byte tag. The equivalence uses the original
affine read u = a + b*x and e = F*17*u. The exact receipt records all
three inclusive bounds and a SHA-256 of the explicit physical-byte
encoding consisting of little-endian uint128 u followed by the tag.
The raw archive contains the original 9-byte stream for each clip.
`audit_streams.py` reconstructs the physical bytes and independently
recomputes each modular product by reducing after each multiplication.

## Algorithms and shared assumptions

- **Packed** uses direct x residues and 256-step bitsets. It does not
  use the four-prime CRT quotient.
- **Known six** normalizes to a unit-step lane, builds a four-prime
  CRT wheel (61, 79, 89, 47), and intersects the two quotient masks
  for 31 and 37. It iterates the resulting six-set and checks 23 and
  41 scalarly on physical residues, then emits and multiplies. It
  also independently counts all eight in a separate rank prepass.
- **Standard eight** uses the same base-prime choice but has a separate
  implementation. It emits from four quotient mask intersections
  and computes the per-mask ranks with its own popcounts. Its scan
  path does not use its rank-only memoized counts.
- **Scan-only six** derives from the known six. It retains the
  unchanged emitter, two scalar gates, per-mask atom updates and
  lane/span bounds. It drops redundant pre-counting only. Its
  emitted six-visit and eight-hit counts must agree with the
  standard eight ranks, and its streams and atoms must agree
  exactly. It is the same enumerator as the known six, so two six
  versions do not supply two independent checks.

For a prefix lane of physical step d and length n, d is a unit
modulo the six-prime product. Thus multiplying u by d inverse
translates the j-th step to unit offset j. The original wheel
exhausts offsets in [0,n) passing its six gates, including partial
CRT bands. The final two scalar predicates implement the original
physical 23 and 41 masks on each such offset. Dropping a count
prepass does not change this enumeration. In the proposed pair,
the full eight counts and exact equality are checked externally.

The packed reference is independent of both quotient enumerators'
CRT/quotient clipping. The two quotient outputs use different emit
rules, with separately implemented source, but share the first six
normalized gate conditions and the same base primes. All paths share
the frozen affine projection, aligned prefix lanes, six-bit tags,
original residue mask tables, stock-cover proof and GMP arithmetic.
Native setup reconstructs the clipped starts by both old and compressed
formulas and checks the cover against the exact signed rank. The
inherited original anchor tags 1694572635 and 337744603 and the
literal signed in-height nonsquare replayed. The external Python
scalar pass rechecks all eight physical gates on every sampled
terminal record.

## Setup, runtime and exact model

One Python worker and at most one native child ran at a time. Each
had a 224 MiB address-space cap, so their combined bound was 448 MiB.
The sum of reported process peak RSS values was 203,928 KiB. The
sample experiment took 50.660 seconds. Native source, anchor and
stock setup took 10.372 seconds, plus 0.042 or 0.050 seconds to
prepare the sign. The empty-request medians include process launch,
parsing and table construction. On sign 1 these measured 3.357,
83.234, 48.160 and 40.361 ms for packed, known six, eight and scan-only
six respectively. On sign 17 they were 2.645, 75.444, 50.579 and
41.509 ms. The full-width single-clip engine medians were:

| Sign | Packed | Known six | Standard eight | Scan-only six |
|---|---:|---:|---:|---:|
| 1 | 890.277 ms | 159.261 ms | 120.287 ms | 110.691 ms |
| 17 | 867.836 ms | 150.530 ms | 119.833 ms | 114.052 ms |

`projection.py` derives a deterministic integer-microsecond
planning model from `evidence/metrics.json`. For batches it includes
the measured request, both subprocess/parser times, median full-width
preparation, scalar and physical-hash cost, plus the literal tail
timings. For each sign the first split has 154 batches of eight full
clips. The second split has 154 batches of eight, two single full
clips and one batch of two full clips plus the original tail. Each
independent split pays the measured native setup. The single-worker
projections are:

| Sign | Packed/eight full sign | Known six/eight full sign | Batched scan-only/eight full sign | Fast [0,1232) | Fast [1232,2469) |
|---|---:|---:|---:|---:|---:|
| 1 | 3297.414 s | 1490.399 s | 1129.106 s | 568.643 s | 570.877 s |
| 17 | 3253.603 s | 1472.488 s | 1118.904 s | 563.599 s | 565.728 s |

These timing estimates are empirical. Disk sealing, clock jitter,
full-job merge and possible worker contention are outside the model.
Exact ranks in the projections independently give 2,788,771,040 and
2,788,778,370 six-prime candidates and 473,179,263 and 473,174,391
terminal addresses for the two signs. These are rank counts.

For a later authorized split replay, start serially with paired
eight-job requests, compare each frame byte for byte and each
numerical atom, run the scalar test, and seal each clip independently.
Use a bounded 900-second job with a 60-second reserve. Reproject
after 32 completed clips using the maximum measured batch time
and the exact remaining batch count. Shorten the span or stop
if the projection breaches the remaining budget. Abort without
sealing any disagreeing clip. A whole gcd requires every original
clip; a representative packed sample alone supplies no coverage
for unsampled positions. The bounded experiment covers neither
complete sign and contains no s=1 jobs.

## Reproduction

Use the immutable trees and path suffixes below, with individual SHA
pins in `PUBLIC_INPUTS.txt`. Use x86 Linux with POPCNT, Python 3.10+,
C++17 and GMP development headers.

| Variable | Immutable GitHub path |
|---|---|
| `ranked` | [#2785 rank, standard eight and helpers](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 known six and j=11 helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native coefficients and packed code](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |

Run from the extracted package root with those variables pointing
to local copies, and set `previous` to the exact [#2804 preceding fold](https://github.com/Samsen879/a303656/blob/dc9a55b956a439f38ebbc5abba07ee4af39cbcaf/analysis/d13-j10-native-window193-adjacent-fold/evidence/fold/result.json). The rank is `$ranked/exact.json`. The raw packet retains both files under the archived names. New runtime metrics will vary while the exact receipt and plan must match.

```sh
bash replay.sh run replay "$ranked" "$budget" "$native" "$sealed" "$initial" "$previous"
cmp replay/exact.json evidence/exact.json
bash replay.sh capture replay "$ranked" "$budget" "$native" "$sealed" "$initial" "$previous"
python3 -IB audit_streams.py --rank "$ranked/exact.json" --evidence replay
python3 -IB projection.py evidence | cmp - evidence/projection.json
```

The raw packet contains the saved streams. A cold read-only audit
needs only the raw archive and installed Python:

```sh
sha256sum -c SHA256SUMS
python3 -IB audit_streams.py --rank rank.json --evidence evidence
python3 -IB projection.py evidence | cmp - evidence/projection.json
```

Two initial launcher attempts stopped before any comparable clip:
isolated Python could not import the local derivative generator,
and a bare executable path failed to launch. The successful run
used an explicit module path and resolved executable paths.

Root cold verification reproduced each deterministic sample receipt and the exact plan from all public source paths. It independently audited the 22 saved raw streams and the directed published runtime model. This is a bounded sample and does not exclude an entire signed window.