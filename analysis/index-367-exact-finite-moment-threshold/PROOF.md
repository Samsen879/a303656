# Finite #367 transition: exact zero-count budget from one physical second moment

This is a new finite criterion for the indexed #367 route, relative to
the compared #374, #380 and #1156 interfaces. It prices zero counts
from finite fibre means and a pooled **actual** second moment.
It does not provide the missing effective upper bound for that moment
or establish any finite onset.

## Exact discrete threshold

Use the literal real window Omega=(X,2X] intersect Z. Let G be the
nonnegative Gaussian count of #208/#374, with all actual labels,
multiplicities, and zero residual retained. At a fixed modulus L let

    N_a = floor((2X-a)/L)-floor((X-a)/L)
    m_a <= average of G on this actual cell, with m_a >= 0
    B >= sum_{n in Omega} G(n)^2
    B_0 = sum_a N_a m_a^2.

Discard empty cells. For an intended slice n=r mod d and any profile
modulus q, take L=lcm(d,q), so the slice is a union of full indexed
cells. Its true integer denominator is
N_r=floor((2X-r)/d)-floor((X-r)/d). For global use take d=1.
Every other cell still contributes its baseline N_a m_a^2.

If a cell with m_a>0 has k zeros, then k<N_a and Cauchy on its
survivors gives a cost at least N_a^2 m_a^2/(N_a-k). Thus the
increments above baseline, for j=1,...,N_a-1, are

    c_{a,j}=N_a^2 m_a^2 / ((N_a-j)(N_a-j+1)).

If m_a=0, permit N_a zero-cost increments. Let T_r(K) be the sum
of the K cheapest increments of cells in the slice, with infinity
when too few increments exist. Then at least K zeros in the slice
force B >= B_0+T_r(K). The increments within each cell are increasing,
and at ties one can prioritize earlier increments in the same cell,
so the cheapest allocation consists of valid cell prefixes.

The threshold is exact for the available moment data over
nonnegative real arrays. To achieve it, set the chosen k entries in
each positive-mean cell to zero and set each survivor to
N_a m_a/(N_a-k). Set each zero-lower-mean cell to zero, and set other
cells to their lower means. This guarantees at least K zeros and
attains the cost. No sharpness for actual representation counts
is inferred from that abstract array.

To certify a strict slice bound c by this route, take K=ceil(c*N_r).
The remaining exact comparison is

    B < B_0 + T_r(ceil(c*N_r)).

In particular, one could insert the original #367 overall or
per-slice numerators and the literal denominators. The same single
ambient B can certify all slices whose individual thresholds it
beats. This subtracts known lower moment contributions in the other
slices before charging the desired one.

The increments need not be enumerated for a large cell. At a
candidate marginal cost lambda>0, the number allowed is found by
the integer inequality s(s+1)>=N_a^2 m_a^2/lambda with s=N_a-j.
Their prefix sum telescopes to N_a^2 m_a^2/(N_a-j)-N_a m_a^2.
At the selected threshold, equal-cost ties are counted exactly.

## Compact scalar fallback

Write z_a for the zero fraction in a cell. For a positive-mean
cell its second moment minus m_a^2 is at least
m_a^2 z_a/(1-z_a). For t>0 the maximal value of
z-(m_a/t)^2 z/(1-z) is (1-m_a/t)_+^2. Consequently

    zero fraction in slice <=
      sum_{a in slice} (N_a/N_r) * (1-m_a/t)_+^2
      + (B-B_0)/(N_r*t^2).

This uses only a pooled moment instead of #1156's per-fibre variances.
For a fixed t its first term is at most the hard low-mean fraction.
It can be used without an explicit positive-threshold terminal Haar
mass input when the finite mean histogram is priced directly.

## Analytic input still missing

The published #374 conditional-mean bound can give
m_a=max(0,pi H_L(a)-eta(X,L)) in its stated range. The LCM
refinement is the genuine conditioned read from #3459. The exact
finite profile, its usable lower bounds and their threshold must
be priced at the chosen L; zeros among the lower means are
literally free in this criterion. The key outstanding comparison
is a numerical, endpoint-valid upper bound for B, including the
actual shifted off-diagonal contribution and repeated labels.
#197/#374 do not give the explicit multiplier needed for that
input. The new inequality does not price that multiplier.
For an effective all-real onset, all these inputs would need
proved uniform budgets over the claimed real half-line.

## New bounded native control

At X=631/4, take q=5, d=6, L=30, and the r=3 slice. The overall
window contains 158 integers and the slice 27. Direct signed
ordered-square counting uses 23 labels, including both copies of
28 and the zero-residual convention. For the unnormalized counts,
actual cell means and the global raw sum give

    B=738900, B_0=21003863/30, B-B_0=1163137/30,
    T_r(4)=453212/15, T_r(5)=595784/15.

Five zeros would require B>=7398477/10. The greatest compatible
abstract zero count is exactly four; the independent checker
constructs the abstract near extremizer. The native slice happens
to have zero exceptions. This control uses actual small-window
means, not an effective application of the #374 analytic envelope.
It does not rerun any previous native certificate.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

Optional --source-dir DIR validates the read-only public anchors
at the replay filenames specified in ANCHORS.json.
