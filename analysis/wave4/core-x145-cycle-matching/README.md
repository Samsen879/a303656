# CORE-X145 · Alternating-cycle norm products at fixed target

Public base: wave4/integration at 20115893674994a1b927b439af3ce8364e5bb24c. The example uses the same target 345 as CORE-X136. This is a conditional extraction theorem and a height obstruction for a bounded-defect selector.

## Exact criterion

Fix n and m≥2. Take distinct rows x_j=3^{c_j} and distinct columns y_j=5^{d_j}, with all 2m selected residuals positive. Put y_{m+1}=y_1. Use the alternating matchings with products X=∏(n−x_j−y_j) and Y=∏(n−x_j−y_{j+1}). Put g=gcd(X,Y), S=(X+Y)/g, and D=|X−Y|/g. For any selected residual r set C=XY/r, with the product taken by cell even if two values agree.

Restrict to cycles with an anchor r for which gcd(r,C) has no inert prime divisor (ordinary coprimality suffices). The single arithmetic condition on such a cycle is the existence of an integer h with
\[
 S-2\lfloor\sqrt{XY/g^2}\rfloor\le h\le S,\qquad h\equiv S\pmod2,
 \qquad 2Sh-h^2-D^2\text{ a square}.
\]
The square is automatically divisible by 4, because S and D have the same parity. If it is 4b², then (S−h)/2 is integral and
\[
 XY=g^2\big(((S-h)/2)^2+b^2\big).
\]
Conversely, the two-square theorem makes XY/g² a norm whenever XY is a norm. Given coordinates (a,b) for it with a≥0, h=S−2a passes the test. The anchor then has every inert valuation even, since no inert prime dividing it divides C. More generally the anchor condition can be weakened to the absence of a prime with odd valuation in both r and C, checked only at primes dividing gcd(r,C). The square certificate requires no individual residual norm as input. Imposing a bound on h is an additional restriction.

## Same-sign gap accumulation

Suppose rows and columns are both listed in increasing order and L=n−x_m−y_m>0. Starting from the shifted matching [2,3,…,m,1], move column 1 left one adjacent swap at a time. At rows j,j+1 the crossed pair product minus the aligned pair product equals (x_{j+1}−x_j)(y_{j+1}−y_1). The remaining m−2 factors in the matching are each at least L. Thus
\[
 Y-X\ge L^{m-2}W,\qquad W=\sum_{j=1}^{m-1}(x_{j+1}-x_j)(y_{j+1}-y_1).
\]
All terms have the same sign. In particular any successful square certificate satisfies
\[
 h\ge S-2\sqrt{XY/g^2}
    =D^2/(S+2\sqrt{XY/g^2})
    \ge L^{2m-4}W^2/(4g n^m).
\]
This applies also when the exponents and m are chosen after n. For fixed increasing matchings with no cross-matching equality of offsets, g is bounded by the product of the absolute cross-matching offset differences. Indeed gcd(X,Y) divides the product of the pairwise cross-matching residual gcds, prime by prime. Each such pairwise gcd divides the corresponding nonzero difference. Consequently, for a fixed cycle with m≥5 and distinct offsets across matchings, h grows at least on the order of n^{m−4}. This rules out bounded h along any unbounded progression for that selector. The estimate does not rule out growing h or changing matchings.

## Exact six-cell check

At n=345 use the cells (0,2), (0,0), (1,0), (1,3), (3,3), (3,2) in cyclic order. The residuals are 319, 343, 341, 217, 193, 293. Alternating products are 20994347 and 21808283, with gcd 31. The normalized square test passes at h=48322. The full product is
\[
 457850660776201=20652324^2+5597515^2.
\]
The two residuals 193 and 293 are individually coprime to the product of the other five. This recovers, for example, 345=7²+12²+3³+5³.

There are six rectangles on the same three rows and columns containing three cycle edges. Each has the stated prime at exact valuation 1 in its product.

| Row exponents | Column exponents | Prime |
| --- | --- | --- |
| 0,1 | 0,2 | 31 |
| 0,1 | 0,3 | 3 |
| 0,3 | 0,2 | 11 |
| 0,3 | 2,3 | 3 |
| 1,3 | 2,3 | 31 |
| 1,3 | 0,3 | 11 |

Every chord split into two rectangle cycles therefore has two nonnorm rectangle products. The six-cell product certificate can succeed even when a proof requiring each rectangle of a chord split to have a norm product fails. This is a same-target check at an already represented target. The square equality, anchor gcds and all six exact valuations were independently recomputed from the listed cells by integer arithmetic.

The remaining existence question for this approach is whether one can select an anchored positive cycle at each prescribed target on an unbounded progression so that the displayed quadratic expression is a square for an allowed h. A general proof or counterexample is unresolved.
