# Common-label projections for shared-coordinate reciprocal moments

This tool replaces a product of per-row bounds by an exact projected second moment and certified Taylor remainder. It does not update the actual integer exception rate in [#336](https://github.com/Samsen879/a303656/pull/336).

Fix a seed target, its selected phase and the conditional probability measure on seed-surviving exponent labels. Project each label onto the vector of local values for r new primes. New targets are uniform on their separate residue spaces. Let W be the mass avoiding all targets, delta the product of the r one-row mean survival factors, and R=W/delta. Then E R=1. For a subset D of the rows, let M_D denote the collision probability of the label projection onto D (M_empty=1). Two independent labels both survive a row i with probability 1-2/p_i plus 1/p_i if the labels coincide. Expanding the product gives E W^2 as the sum over D of M_D times product_{i in D}(1/p_i) product_{i not in D}(1-2/p_i). All weights are nonnegative; there are only 2^r projected histograms. This assumes independence of new CRT targets, not of exponent labels or survival across rows.

If h<1 bounds the removed mass simultaneously for all possible targets, put ell=(1-h)/delta and u=1/delta. For s>0 the integral Taylor remainder psi_s(x)=(x^(-s)-1+s(x-1))/(x-1)^2, continued at 1, is decreasing on positive x because the second derivative of x^(-s) is decreasing. Centering the exact expansion gives

    1 + psi_s(u) Var(R) <= E R^(-s) <= 1 + psi_s(ell) Var(R).

An upper bound for Var(R) may be used in the upper inequality only. Independently, exact reciprocal moments can be computed by taking unions of literal deletion masks and merging identical masks with positive target multiplicity. The verifier excludes keys with zero multiplicity. This separate mask method has no guaranteed small width.

## Native five-row block

The frozen seed LCM is (315,5). For 43,127,211,631,883 the two-axis orders are (21,7),(63,7),(105,35),(315,35),(63,7). At a fixed old exponent pair all five new rows read the same fresh v mod 7. Each can delete at most one of those seven. The five seed factors in the frozen inverse proof use fresh alphabet sizes 3,3,5,5,7 (the second 3 and second 5 may be surviving sizes after previous deletions), independently furnishing the pathwise mass lower bound 384/1575 for each phase. At row i, the conditional atom cap is at most 1/7 and at most 1/[m0*max(A_i,B_i)] by the prior uniform order images; use the minimum. The collision probability on a nonempty subset is no larger than the lowest atom cap among its rows. These facts bound variance uniformly from 32 projection terms.

The ratios of the new certified *excess above one* to the old stepwise block excesses for reciprocal powers 1,2,3 are less than 0.743, 0.791 and 0.843, respectively. For power 1 the old block is exactly the corresponding factor in [#238](https://github.com/Samsen879/a303656/pull/238). A replacement of that factor must not also keep the overlapping two-row replacement in #336. No new overall bound is claimed.

In the actual seed n=566731091 mod 695533608, phase (0,5) has 1,341 surviving pairs, or 9,387 after expansion. The two-row exact mask law matches direct target enumeration, has 5,461 positive-weight terminal masks and only 323 distinct masses. The five-row projected calculation avoids enumerating 642,014,289,883 targets. Run `python3 replay.py` with the standard library.
