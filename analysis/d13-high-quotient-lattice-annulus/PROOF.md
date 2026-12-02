# Exact extraction of the remaining D=13 high-t annulus

Use the literal frozen
\(B=3^{92378}, C=3^{22610}, A=(B-C)/2, S=(B+C)/2\),
\(g=3^{22610}\), \(N_0=S/g\), and \(H=3^{34884}\).
This document covers only the positive-\(R\), high-\(t\) branch
at the verified fixed \(U\) of seven-row tag 1694572635.

The lower-band certificate already attached to this branch
excludes \(K\le k\le K+2^{5500}\), where \(K\) is its literal
odd wheel control and \(t=gk\). The present proof tests only
\[
 \ell=K+2^{5500}+1\le k\le u=K+2^{7627}.
\]
It proves the complete divisor candidate list is empty on this
unresolved portion. In conjunction with the previously verified
lower band, no candidate remains up to \(K+2^{7627}\) in this
one original branch.

## Exact low-degree extraction

Put \(c=\lfloor(\ell+u)/2\rfloor\), \(T=u-c\), \(x=k-c\).
The included signed integer quartic \(F\) is checked to satisfy
\[
   F(-c)\equiv0\bmod N_0,\qquad
   \sum_{j=0}^4 |F_j|T^j < \ell .
\]
Any literal solution of this branch has \(k\mid N_0\), because
\(t=gk\) and \(dt=S\) are exact. It follows by congruence that
\(k\mid F(x)\), and by size that \(F(x)=0\) in \(\mathbb Z\).
The quartic was located by lattice reduction. The checker
independently verifies its congruence and inequality by integer
arithmetic, without relying on the reduction computation.

After dividing out coefficient content its reduction is
\(5(x^3+x+1)\bmod7\). The values of \(x^3+x+1\) for
\(x=0,\ldots,6\) are \(1,3,4,3,6,5,6\bmod7\).
Thus there is no integer root. This is a terminal check on the
forced quartic and requires no new sieve on the original factor
addresses.

There is a second independent terminal check. The optional
--sturm performs signed primitive pseudo-remainder arithmetic
to make an exact Sturm sequence. It counts zero real roots
between the half-integer bounds
\(\ell-c-\tfrac12,\ u-c+\tfrac12\) in a single interval test.
A separate small control includes a multiple integer root and
a half-integer boundary root. This tests the one-sided sign
handling used in the exact root counter.

Since the entire divisor list is empty, there is no surviving
integer offset to test against the two native squares.
The supplied terminal routine for any remaining root first
checks \(k\mid N_0\), recovers \(d=N_0/k\), \(t=gk\),
\(R=t-13d\), and tests both
\[
     L^2=\sigma-R^2,\qquad M^2=\sigma-R^2+52A,
     \quad \sigma=26(U-B).
\]
It takes \(L<0,\ M>0\), reconstructs both integer axes and
the original Gaussian coordinates, and checks the ordinary
height and both signed norms.

## Effective extraction cost, independent of the interval size

Here is a reusable existence and extraction criterion for the
same integer interval width. Use the coefficient-scaled vectors
of \(N_0,\ c+x,\ x(c+x),\ x^2(c+x),\ x^3(c+x)\), where a
coefficient of \(x^i\) is scaled by \(T^i\).
The lattice determinant is \(D=N_0T^{10}\).
Every generated polynomial vanishes at \(-c\bmod N_0\).
The standard \(\delta=3/4\) LLL bound in dimension five is
\(\lVert b_1\rVert_2\le2D^{1/5}\).
To see the specific factor, size reduction bounds \(|\mu|\)
by \(1/2\) and the Lovasz inequalities lower-bound each new
squared orthogonal norm by half the preceding one.
Multiplying all five squared norms proves the stated bound.
Cauchy-Schwarz then gives
\(\lVert b_1\rVert_1\le2\sqrt5D^{1/5}\).
On the actual requested interval the checker verifies the
strict integer inequality \(20^5D^2<\ell^{10}\).
This guarantees that exact LLL supplies a valid forced
polynomial without requiring any divisor enumeration.

More explicitly, the exact LLL swap potential is the product
of the first four squared Gram determinants. For this
triangular input its initial value is \(N_0^8T^{20}\).
Each swap reduces it by a factor below \(3/4\); it is always
a positive integer. Since \((3/4)^3<1/2\), three times its
bit length bounds the number of swaps, here at most
3,111,450. The standard algorithm has at most twice this
many rank-index iterations plus the dimension, with at
most four size reductions at each iteration. These are
fixed-dimension multiprecision operations.

Once a polynomial is found, the exact interval root routine
bisects ranges of integer offsets and uses Sturm counts with
one-sided limits at half-integer boundaries. Each level has
at most four occupied intervals. For a width of \(W\) integers,
at most \(1+8\lceil\log_2 W\rceil\) interval tests occur.
This is at most 61,017 here, as opposed to scanning \(W\)
values. In the actual verification the first Sturm count is
already zero. If the root list were nonempty, at most four
exact remainders and two-square checks would follow.

## Literal clock and controls

The new interval uses the same odd transported control \(K\)
and keeps its nonzero \(N_0\bmod K\), frozen wheel provenance,
and \(t,d\) congruences modulo \(256\cdot13\).
In the positive-\(R\) interior, \(R(k)=gk-13N_0/k\) and
\(L(k)=-\sqrt{\sigma-R(k)^2}\) are increasing. Exact integer
square-root rounding certifies an inward \(L\) interval inside
the old bridge, with width of bit length 43,465.
The nearest integer to \(H/k\) is constant across the full tested
\(k\) interval. The smaller absolute endpoint remainder thus
gives an explicit lower bound for the closest squared remainder
divided by \(k\), uniform over every integer quotient.
Its floor still has 37,371 bits.

Both existing seven-row points are independently reconstructed,
including ordinary height, both heads, the two signed Gaussian
norm identities and their difference, all 49 exact valuations,
and all 42 inert checks. No other phase or channel is excluded
by this certificate. No new physical witness is asserted.
