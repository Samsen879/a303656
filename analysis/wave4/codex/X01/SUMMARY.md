# INC-CENSUS · Trace census v1

The exhaustive run through `p≤10,000` counted 5,782,772,823,752
lower-state/target cases across the four classes and all primary coordinates.
The largest zero trace was 4,943. The largest nonzero traces were 2,472
in the same wide coset and 2,471 in distinct wide cosets. All three
maxima occurred at `p=9,887`, `ell=4,943`. The nonzero maxima equal the SC
and distinct-coset L4 bounds there. The Wronskian bound starts above the
index-two case.

| `(e,f)` | Zero, same | Zero, distinct | Nonzero, same | Nonzero, distinct |
| --- | ---: | ---: | ---: | ---: |
| (0,1) | 0 | 1 | 1 | 1 |
| (0,2) | 0 | 1 | 1 | 1 |
| (0,3) | 0 | 1 | 1 | 1 |
| (1,0) | 0 | 1 | 1 | 1 |
| (1,1) | 0 | 4943 | 2472 | 2471 |
| (1,2) | 0 | 7 | 5 | 5 |
| (1,3) | 0 | 3 | 2 | 3 |
| (2,0) | 0 | 1 | 1 | 1 |
| (2,1) | 0 | 11 | 3 | 3 |
| (2,2) | 0 | 169 | 30 | 24 |
| (2,3) | 0 | 9 | 3 | 3 |
| (3,1) | 0 | 3 | 2 | 3 |
| (3,2) | 0 | 9 | 16 | 3 |
| (3,3) | 0 | 1331 | 666 | 665 |
| (3,4) | 0 | 27 | 5 | 6 |
| (4,2) | 0 | 9 | 3 | 3 |
| (4,3) | 0 | 27 | 17 | 17 |
| (4,4) | 0 | 81 | 14 | 12 |
| (5,3) | 0 | 27 | 17 | 19 |
| (5,5) | 0 | 243 | 16 | 18 |
| (6,5) | 0 | 243 | 131 | 129 |

All tested traces satisfy the pointwise trivial cap `min(ell^e,ell^f)`.
The exact proven bounds were checked at each eligible prime, independently
of which prime attained the table maximum. For `e=f=1` and nonzero
targets, L4 gives `M−1` universally, `(M−1)/2` in distinct cosets,
and `M−2` in the same coset for `M≥5`. For equal odd prime-power orders,
SC gives `(M+1)/2` in the same coset. The Wave 3 local Wronskian bound
gives `5N≤2M+4−4I` for equal prime orders in the same coset when
`4M<p`. The equality table expands to 405,216 L4 universal,
2,719,191,812 L4 distinct, 20 L4 same, 1,041,750 SC and 405,210
Wronskian equalities. Bound labels can overlap.

The largest one-prime equidistribution ratio was `208849/5` at
`(p,class,ell,z)=(13711,2,457,6746)`. The largest two-prime ratio was
`89667` at `(p,class,ell,ell',z)=(19927,0,3,41,18090)`.

The sampled range `10,000<p≤1,000,000` covered 38,703 inert primes
and 785,880,000 draws. Its largest zero trace was 499,781 at
`(p,class,ell)=(999563,1,499781)`, and its largest nonzero trace was
249,990 at `(999959,0,499979)`. The full and sampled checks recorded
zero bound violations. Above 10,000 the lower states were sampled.
