# Fixed-U D=13 qp3 j=10 rank and scheduling evidence

The frozen native projection gives 74 signed windows, with 69 nonempty
windows and 39,623 nonempty-window clips. This is a planning and bounded
control package. The full j=10 calculation ranks all accepted addresses
and does not run their divisor products. Native products are evaluated
on six bounded clips and one complete small window. The earlier j=11 sealed receipt is checked only as a pinned antecedent.

| Exact quantity | Count |
|---|---:|
| Original 17/19 projected visits | 548,784,123,887,840 |
| Prefix visits after the 7/11/13 group | 157,891,935,743,938 |
| Four-prime survivors | 397,027,253,020 |
| Six-prime survivors | 41,537,265,854 |
| Packed 256-bit words at the frozen clip boundaries | 616,827,765,888 |
| Terminal addresses after all original gates | 7,047,693,864 |

Both original seven-row anchors, 1694572635 and 337744603, pass the
pinned native setup. The genuine qp3 nonsquare control is the in-height
original e=6065816916062199861209125813070686788456503315399162885777,
with p3=55432752090077377 and the original signed nonsquare tests.
The native plan uses b=32*3^21 at j=10 and the old and compressed
projected starts agree before the terminal-gate calculation.

## Cached rank and direct emission

Let d=bW, with W=323323, and normalize each physical lane coordinate
to d^(-1)u modulo the product of the eight extra gate primes.
The first four primes define allowed sorted residues V modulo Q.
On a quotient band with coordinate kQ+r, the final four restrictions
are bit masks on the common indices in V. Their intersection depends
on k only modulo the product P of those four primes. An exact full
band cardinality can therefore be cached at k mod P and shared
by every native lane and by the two signed windows of the same s.
Partial endpoint bands are clipped by two binary searches in V.
The six-prime count uses the first two bit masks on the same indices.

For the standard base, Q=20157877, |V|=50688, and P=1081621.
Rank-only computation charges every band but intersects words only
on cache misses or partial bands. This cut 6,204,238,853 logical
64-bit word intersections to 1,894,820,333 actual ones, a 69.46%
reduction. The saved whole-rank pass took 14.21 s including direct
uncached comparisons at s=1,193,1326817. For the dominant s=1 pair,
nominal work was 4,925,575,948 words and actual work was 860,294,596.
The corresponding measured old and new rank times were 4.85 s and
2.55 s. At s=193 the cached worker took 0.55 s versus 0.33 s for
the old counter, where reuse is much less frequent.

For a bounded emitting clip, the new worker enumerates only the
set bits of the four-mask intersection. It forms the same ordered
physical records and numeric per-mask atoms. The alternate base swaps
47 and 31 across the four-prime split. The old bitset, old six-prime
engine, and both eight-gate arrangements agreed on every byte and every
numeric atom in all seven bounded native controls. The complete
(1326817,17) window has 2,120 terminal addresses and gcd 1 against
the full 35,505-bit stock. Its independently computed reduced cover
products match the reductions of the full-stock atoms.

## Exact packed-word charge without enumerating clips

Every projected lane starts at x in [0,W). Write the clip width w as
qW+r with 0<=r<W. Across C complete clips each lane contributes q or
q+1 terms per clip. If T terms lie in the union of these clips, then
exactly T-Cq of the clips had q+1 terms. Taking one packed word per
256 terms, the complete-clip charge is

    C ceil(q/256) + (T-Cq) [256 divides q].

The leftover short clip contributes its own endpoint count. This
computes the exact word charge in time proportional to the number
of lanes. The verifier compares the formula to an explicit clip
sum on 87 finite controls and on all short native windows where it
fits directly.

## Disjoint planning jobs

The certified block-31 cover applies in 56 windows and accounts for
6,766,082,950 terminal addresses. Its 3,635-bit modulus carries most
of the work. The two larger-stock bounded probes cover a 27,876-bit
modulus and the 35,505-bit full stock.

Engine timings use four full-size block-31 probes and two full-size
wide-stock probes, with the small complete case checked separately.
For each proposed pair and stock class the job planner takes the
largest observed scaled full-clip charge, adds 0.10 s of outer work,
rounds up to 0.05 s, and reserves 30 s per job. A 700 s planning cap
then gives the following actual disjoint clip partitions.

| Engine pair | Projected jobs | Largest charged job |
|---|---:|---:|
| Old packed and six-prime | 80 | 699.60 s |
| Old packed and eight-gate | 78 | 699.50 s |
| Old six-prime and alternate eight-gate | 27 | 699.60 s |

The last pair is a candidate for future production jobs whose
implementations have matched on the bounded native controls. Its
sampled engine-only total is 2.88 to 3.57 worker-hours, against 10.52
to 12.33 for the old pair. These are empirical planning figures at
the measured rates. The observed conservative combined parent and
one native child peak was 152.93 MiB. The job manifest is a partition
with explicit half-open clip ranges at the original endpoints.

## Replay

Use LP64 Linux, Python 3.10 or newer, C++17, and GMP headers. Use
-mpopcnt on a compatible x86 CPU for timings comparable to those saved. Use the immutable [j12 native source](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window), [j11 rank helpers and wheel](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover), and [sealed j11 receipt](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json).

    sha256sum -c SHA256SUMS
    budget=/absolute/path/to/analysis/d13-j11-quotient-wheel-support-cover
    native=/absolute/path/to/analysis/d13-complete-j12-dual-window
    sealed=/absolute/path/to/analysis/d13-j11-close-both-s1-signs/merged.json
    c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
    c++ -O3 -mpopcnt -std=c++17 "$budget/quotient_wheel.cpp" -lgmpxx -lgmp -o six
    c++ -O3 -mpopcnt -std=c++17 band_worker.cpp -lgmpxx -lgmp -o bands
    timeout -k 4 220 python3 -IB verify_j10.py "$native" ./legacy ./packed \
      ./six ./bands --budget "$budget" \
      --antecedent "$sealed" --expect exact.json --out replay

To reproduce the measured planning partition, use the saved original
timings. The native replay emits fresh timings for the local host.

    python3 -IB make_jobs.py --exact exact.json --metrics metrics.json --out jobs.replay.json
    cmp jobs.json jobs.replay.json

Exact rank SHA-256: 0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52
Disjoint jobs SHA-256: 59439862d95f39e6acee34dd1c8988108fba8bb2756aec22913a934b9bd9e164
