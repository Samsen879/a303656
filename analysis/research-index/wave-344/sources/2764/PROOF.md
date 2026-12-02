# Quotient-band rank and factor-support certificates at j=11

## Original arithmetic domain

This is the low-s qp3 branch at fixed U tag 1694572635, with positive R,
negative L and high t, and blocks 34 and 36 outside k. Put
\(F=q p_3=44207255603145529268429377537\). The original constraints are
\(e=Fsu\), \(ek=N\), \(EL\le e\le EU\), \(T=gk-13He>0\), and
\(L^2=\sigma-T^2,\ M^2=L^2+52A\) with the same signed square roots.
The genuine residual stock is \(R_1=R/(qp_2p_3)\). The existing prime
floor \(B=296728550909\), \(FB^3>EU\) and \(F(1588372)<EL\) leave
one or two residual prime factors in every true u, counting
multiplicity.

The 74 windows are the two original signed phases for each of 37 actual
small stock multipliers. The literal phase step is \(b=32\cdot3^{23}\),
and the native points are \(u=a+b x\) with \(0\le x<n\). The checker
rebuilds the inclusive endpoints and compares the 27-rule original
projection with the six-rule compressed projection. It then compares
forward and opposite CRT starts for the 7/11/13 gates. These joins
retain the exact six-bit labels and the original 17/19 tests. Prefix
lanes advance by \(W=323323\) in x. The remaining gates are the same
eight prime tests as in the earlier replay, including the proven
41-squared unit equivalence.

## Exact quotient bands

Write \(d=bW\), \(Q=61\cdot79\cdot89\cdot47=20157877\), and let
\(V\subset[0,Q)\) be the sorted set of 50,688 allowed residues in
the normalized coordinate \(d^{-1}u\) modulo Q. For any further prime
\(p\) coprime to \(Qd\), let \(G_p\) be its allowed physical-u residues.
On the block \(x=kQ+r\), membership at p for \(r\in V\) is equivalent to
\(d(r+kQ)\bmod p\in G_p\).

An indexed bit mask for \((p,k\bmod p)\) therefore suffices. Several primes
are joined by intersecting their masks on the same indices in V. Any
closed native prefix lane maps to a half-open interval of normalized
coordinates of the same length. Split it at multiples of Q. In a
piece with unchanged k, two lower bounds on V give the precise clipped
index interval. Intersect it with the mask and popcount its words. The
tables depend on k modulo the primes, so they also handle wrapping the
full product modulus. No factors of the residual stock are inverted.
For a length-n lane at most \(\lfloor n/Q\rfloor+2\) bands are visited,
and at most \(\lceil |V|/64\rceil\) 64-bit words per band.

Applying the two masks for 31 and 37 gives a six-prime wheel of
period 23,121,084,919 with 6,082,560 hits per period. Its two mask
tables contain \((31+37)\cdot792\cdot8=430848\) bytes.
The sorted Q wheel and prefix band totals take additional linear
storage. A flat six-prime residue array would take 48,660,480 bytes
at eight bytes per residue. The eight-prime rank adds the masks for
23 and 41 and intersects all four on the same indexed set. It counts
full terminal populations without producing terminal streams or
multiplying by each address.

For this native domain the 698,976 prefix lanes give a prior cap of
2,268,259 band visits and 1,796,461,128 64-bit words. Actual eight-prime
ranking used 1,569,236 bands and 689,971,382 words.

| Quantity | Count |
|---|---:|
| Signed windows | 74 |
| Predeclared old-size closed clips | 4,472 |
| Original projected 17/19 visits | 60,976,013,765,303 |
| After adding 7/11/13 | 17,543,548,416,024 |
| Old packed 256-bit words with the same clip boundaries | 68,536,676,448 |
| Old four-prime wheel visits | 44,114,137,555 |
| Six-prime wheel visits | 4,615,229,799 |
| All-gate terminal addresses | 783,068,071 |

Both s=1 signs account for 310,876,106 and 310,870,792 terminal addresses,
respectively. The rank was checked against actual emitted counts and
exact per-label counts in all bounded controls. The unchanged bitset,
four-prime wheel and six-prime wheel emitted identical address and label
bytes, and all exact product atoms agreed, on those controls.

## Factor-support certificate and smaller product moduli

The six literal blocks \(R_i\) are pairwise coprime. The replay proves
the exact order \(O_i\) of 3 at every prime dividing \(R_i\) by checking
\(3^{O_i}=1\bmod R_i\) and \(\gcd(3^{O_i/\ell}-1,R_i)=1\) for all prime
divisors \(\ell\mid O_i\). The orders in blocks \(29,30,31,32,33,35\)
are \(2448,2736,5168,7344,8208,46512\).

Before products, a whole window gives a graph on these six blocks.
For every genuine prefix start, include the singleton or pair allocation
if it passes its original least-prime floor and order congruence.
A same-block pair gives a loop. These tests are constant along that
prefix lane because the floor is below its physical lower endpoint and
every order divides \(bW\). Every genuine u, which uses one or two
prime factors, consequently has one of these allocations. If a set
\(C\) meets every edge and loop, then any genuine u has a prime dividing
\(M_C=\prod_{i\in C}R_i\). Therefore a terminal product coprime to
\(M_C\) rules out all true divisors in that window. The checker finds the
minimum integer modulus by comparing the 64 possible covers. To handle
a nonunit product, localize the terminal addresses by their gcd against
that product's gcd with \(M_C\), then check the full divisibility
\(e\mid N\), physical height, and both original signed integer squares
at those addresses.

All orders except 5168 are divisible by 9. When \(u\not\equiv1\bmod9\),
every allocation must meet block 31. The native b is divisible by 9,
so this test holds for an entire signed window. It gives the 3,635-bit
block-31 modulus in 56 nonempty windows, containing 751,779,729 of
783,068,071 terminal addresses. In both s=1 windows the only possible
edges are \((30,31)\) and \((31,33)\). The full 35,505-bit product
and its block-31 reduction agree on the first native clip of both signs
in both replay engines. A separate native control \((40801,1)\) is
\(1\bmod9\) and has an eligible block-30 singleton. Its smallest cover
is \(\{30,33\}\), with a 5,424-bit modulus. Its two reduced products
also agree with reduction of the corresponding full products.

## Calibration, controls and outstanding work

Separate observed probe runs sampled first, middle and last clips on
both dominant s=1 signs. They also check a large clip in \((193,1)\),
both complete nonempty windows \((40801,1)\) and \((1326817,1)\), and a
bounded clip of the inherited empty \((577,17)\). Every compared full
or reduced product in these controls has unit stock gcd. The two full
nonempty windows have 106,757 and 249 terminal addresses. The five
inherited empties have zero whole-window rank. Partial control clips in
other nonempty windows give the gcd only on their tested subintervals.

The two original seven-row anchors are reconstructed by the pinned
native setup. The in-height nonunit control has
\(e=6065816916062199861209125813070686788456503315399162885777\).
Its relevant original gcd is \(p_3=55432752090077377\), and both
original signed radicands are nonsquares.

The old bitset and old four-prime wheel project to roughly 87–117
minutes when the observed high-load per-word and per-visit rate
extremes are applied to the exact full charges. This is an empirical
single-worker planning range. It exceeds the earlier 22-minute budget.
The band split reduces the four-prime visit count by a factor of 9.56.
On the two first s=1 clips, the six-prime path with the block-31 modulus
took about 0.14–0.15 seconds per clip, versus 0.27–0.30 seconds for the
old wheel with the full modulus in the final rank-and-control
measurement. The bitset traversal remains the dominant cost. These
comparisons include process startup. The full divisor products across
the 67 remaining nonempty windows were not evaluated.
