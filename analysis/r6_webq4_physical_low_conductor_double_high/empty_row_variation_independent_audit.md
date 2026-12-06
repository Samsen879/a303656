# Independent audit: negative variation on actual empty rows

This is an independent verification of the new geometric obstruction
developed by the root and Boolean agents. It preserves the actual
determinant24 rows, native phases73 and181 modulo216, real difference24,
and every starting point. It is not a counterexample to the Boolean
lower bound or to the total signed remainder.

Fix C>0 and beta in(0,1/4]. Let H=C X^(2/3), v=X^beta. Every quantity
below is formed from the original Brun polynomial rho_v(d)y0(d).
For a primitive first row g(a,b), with g|24, q=a^2+b^2, k=24/g, put

    A=4Z+48-g^2q-k^2/q.

The set of real t giving Z<m(t)<=Z+H has total length

    L_row = 2/sqrt(q) [sqrt((A+4H)_+) - sqrt(A_+)].

Its actual unweighted native continuum Gamma1(row) is that length times
the proportion of admissible native residues modulo216. In particular
0<=Gamma1(row)<=L_row. The row is called occupied only if it contains
an actual selected integer matrix in (Z,Z+H]; thus all endpoint
conventions are preserved in this definition.

## 1. The continuum carried by occupied rows is o(H), uniformly

For X sufficiently large depending on C, set Q0=sqrt(HX). Then
Q0<=X/(2g^2) for all g|24. For q<=Q0, using Z>=X/3 and k<=24,
A>=X/2 once X is sufficiently large. Therefore

    L_row <= 4 sqrt(2) H/(sqrt(X) sqrt(q)).

The elementary lattice estimate
sum_(0<|a,b|<=R)1/|(a,b)|<=8R, or any fixed absolute constant in its
place, gives

    sum_(q<=Q0) Gamma1(row) << H sqrt(Q0/X)
                                  =H(H/X)^(1/4).

No phase or root sparsity is used in this upper bound.

For q>Q0, including rows whose lower endpoint lies before the tangency,
sqrt((A+4H)_+)-sqrt(A_+)<=2sqrt(H), hence

    Gamma1(row)<=4sqrt(H/q)<=4(H/X)^(1/4).

The number of occupied primitive first rows is at most the actual
weighted matrix count W1. Since r(n)<=4tau(n) and m is in a length-H
interval with m about X, the elementary divisor bound gives, for every
epsilon>0,

    #occupied <= W1 <<_epsilon H X^epsilon.

This uses only an upper bound and does not confuse W1 with the Boolean
target. Combining the two ranges gives

    sum_(occupied rows) Gamma1(row)
       <<_epsilon H X^epsilon(H/X)^(1/4)=o(H),

provided epsilon<1/12. The o(H) is uniform over every X/3<=Z<=X and
both phases, for each fixed C. Constants may depend on C and epsilon.

## 2. The original signed Brun remainder has a large actual negative part

The independently proved d=1 continuum asymptotic is

    sum_rows Gamma1(row)=(8/27)H+O(sqrt(X)(log X)^2).

Thus the empty rows carry (8/27+o(1))H of native continuum. The exact
conditional Brun row polynomial, proved positive in the Boolean agent's
section5.1, satisfies for all sufficiently large v

    Gamma_rho(row)>=Gamma1(row)/(4log v).

On an empty actual row, every d-weighted integer count is zero. The
actual signed Brun row remainder is therefore exactly

    E_rho(row)=-Gamma_rho(row)<=0.

Consequently, with x_+=max(x,0),

    sum_rows (-E_rho(row))_+
      >=sum_(empty rows)Gamma_rho(row)
      >=(2/27-o(1)) H/log v.                         (1)

In full quantifiers: for every fixed C>0, beta in(0,1/4], and delta>0,
there is X0(C,beta,delta) such that for every real X>=X0, every real
Z in[X/3,X], both native phases separately, and H=C X^(2/3), the left
side of(1) is at least(2/27-delta)H/log v.

It follows that a proposed proof paying the sum of all actual negative
row remainders by H/(27log v) is false for every sufficiently large
original window. Positive contributions on occupied rows can still
cancel this negative variation. No inequality for the total signed
sum follows by reversing that possibility.

The argument is distinct from an artificial phase model, a CRT choice
of new starting points, an average-start obstruction, or a spectral
wavepacket chosen after the fact. Its empty rows are those in each
original physical window itself.

## 3. Stronger grouping by q, after the low-conductor block is paid

First combine, for each actual first-row norm q, all contents g, all
four Gaussian units, all roots, every Brun divisor d, and the full
Fourier limit. Denote this exact signed remainder by E_rho,q. A norm q
is occupied if at least one native matrix in the physical window has
that first-row norm. The number of occupied q is at most W1.

There are4r_(-1)(q) primitive vectors of norm q and at most8 contents.
The preceding length bound therefore gives

    Gamma1,q <=128 r_(-1)(q) sqrt(H/q).

The square root covers H/q; the stronger expression sqrt(H)/q would be
incorrect. Since r_(-1)(q)<=tau(q), the occupied-q argument has one
additional elementary divisor factor. Choose eta<1/24 and use both
#occupied q<<H X^eta and r_(-1)(q)<<X^eta. Then

    sum_(occupied q>Q0)Gamma1,q
       <<H X^(2eta)(H/X)^(1/4)=o(H),

with Q0=sqrt(HX), uniformly in every original window. The complete
small-q continuum is still o(H). Consequently empty q>Q0 carry
(8/27+o(1))H, and their exact E_rho,q are negative with magnitude
Gamma_rho,q>=Gamma1,q/(4log v).

Let L_q(T) be the actual Fourier contribution with effective conductor
c<=B, truncated at h<=T, after all the above combinations inside q.
The low-conductor proof first bounds each original branch in absolute
value, then sums those positive bounds over q. It therefore proves the
stronger statement

    sum_q |L_q(T)| << B(log X)^19,                (2)

uniformly in T, not merely a bound for the absolute value of the total
sum. For fixed X the number of q,d,root branches is finite, and each
conductor-restricted sine harmonic series converges by its finite
Möbius decomposition. Hence(2) also holds for L_q=lim_T L_q(T).

Write A_q for the two literal endpoint atoms. The bound

    sum_q|A_q| <<_epsilon X^epsilon              (3)

holds because each actual matrix belongs to exactly one q, and at a
fixed physical endpoint its Brun weight w_v(m(m+24)) does not depend
on the row. Summing absolute values at the upper and lower physical
endpoints separately gives the already proved divisor bound.

Define the actual remaining high-effective-conductor component

    F_q=E_rho,q-L_q-A_q,
    B=H/(log X)^21.

The negative-part function is1-Lipschitz. On every empty q, therefore,

    (-F_q)_+ >= Gamma_rho,q-|L_q|-|A_q|.

Summing over the actual empty q>Q0 and using(2)–(3) proves

    sum_(q>Q0)(-F_q)_+
       >=(2/27-o(1))H/log v.                    (4)

The full quantifiers of(1) hold verbatim for(4). Since Q0 exceeds
X^(2/3-delta) for every fixed delta>0 once X is sufficiently large,
this is a genuine negative-variation obstruction inside the remaining
high-q/high-effective-conductor block. It survives completing all
arithmetic and Fourier cancellation within each q. A successful
one-sided bound must still retain cancellation between different q.
Equation(4) says nothing adverse about the total sum of the F_q; its
positive part may cancel the displayed negative variation.

## 4. Optional strengthening: arbitrary small blocks of q

Fix0<delta<=1/6 and allow1<=L<=X^(1/6-delta). Partition the actual
q support into disjoint blocks, each containing at most L different q.
The partition may depend on the physical window; no independence
assumption is needed. A block is occupied if one of its q is occupied,
so there are at most W1 occupied blocks.

Set Q=L sqrt(HX). Then Q<=sqrt(C)X^(1-delta), which is eventually
<=X/(2g^2) for every g|24. The total continuum from q<=Q is

    <<H sqrt(Q/X)=H sqrt(L)(H/X)^(1/4).

For q>Q, one block has at most L terms, each bounded by
O_eta(X^eta sqrt(H/Q)). Using #occupied blocks<<H X^eta gives

    sum_(occupied blocks, q>Q)Gamma1,q
       <<H L X^(2eta)sqrt(H/Q)
        =H sqrt(L)X^(2eta)(H/X)^(1/4).

Choose eta<delta/4. Both contributions are o(H), uniformly over every
such partition and every original window. Empty blocks therefore carry
(8/27+o(1))H of native continuum. On those blocks the exact Brun
integer count is zero. The low-conductor and endpoint l1 bounds do not
increase when q are grouped into blocks. Repeating the1-Lipschitz
argument proves the same lower bound(2/27-o(1))H/log v for the negative
variation of the remaining high-conductor block sums.

The same conclusion holds for partitions of only q>X^(2/3-delta0),
with any fixed delta0>0, since the excluded continuum is o(H). The
proved block-cardinality range is X^(1/6-delta); no extension to an
X^(1/3-delta) range has been proved or used.
