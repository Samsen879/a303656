# A303656: exact conditional second moments for fully fresh rows

This note uses the same bounded phase selector and genuine-integer transfer as [#238](https://github.com/Samsen879/a303656/pull/238), [#208](https://github.com/Samsen879/a303656/pull/208) and [#212](https://github.com/Samsen879/a303656/pull/212). It replaces a linear conditional variance estimate at 38,137 rows of the [#326 tail certificate](https://github.com/Samsen879/a303656/tree/d500629173b741501781f839e681b50d8471c9e7) by an exact multiplicative second-moment recurrence. This is not a pointwise result, a zero-density claim, or a finite-X threshold.

## A transferable step

In a fixed phase, let the exponent pair be Haar on the product of the two inverse limits of the exponent order coordinates. At an inert prime p, the target is uniform on F_p, independent of past target residues by CRT. Given the complete target history before p, let S be the normalized surviving mass, and w_t be its normalized mass lying on current label value t (so sum w_t = S). The next mass is (p/(p-1))(S-w_T), where T is the uniform target residue. It has conditional expectation S. Its increment has conditional variance

    p/(p-1)^2 * (sum_t w_t^2 - S^2/p).

If the current orders of 9 and 5^18 are separately coprime to the corresponding complete previous order LCMs, the normalized surviving mass factors across both new exponent coordinates, irrespective of the values of the past targets. In particular, w_t = S nu(t), with nu the prior convolution of the two uniform current phase-labelled cyclic images. This is an exact conditional statement, not an independence assumption for survival events. It applies after seed phase selection because that selection reads only old target residues. The multiplier for the second moment is 1+d, where d = p/(p-1)^2 * (sum nu(t)^2 - 1/p).

## Tail recombination

Fix the entire history at Y = 35801. Write W = E(S^2 | F_Y) and m = S_Y. At a fully fresh row, replace W by (1+d)W. At all other rows retain the linear bound c*S from #326, which gives an additive increment at most c*m by the martingale property. The original normalized linear budget is C = 271772074279126736580 / 10^24. Deleting the exact certified ledger entries for the selected fully fresh rows subtracts D = 759407019371064967 / 10^24. On those rows the sum of all-phase upper bounds for d is E = 291803558458345998 / 10^24. Here D is part of the additive certificate, not a subtraction of a lower or conjectural value of the variance. Both classes retain upward rounding and all rows beyond 10^7 remain in the original residual budget.

For every finite terminal time the additive increments can each be multiplied by at most the full product of (1+d), bounded by 1/(1-E): use 1+d <= 1/(1-d) and product (1-d) >= 1-sum d. The original finite linear bound gives L2 convergence. Thus, at every history with m > 0, the terminal conditional variance divided by m^2 is bounded by alpha+beta/m, where alpha = E/(1-E) and beta=(C-D)/(1-E). The bound is applied on the positive seed histories used by #238.

With f(x)=x/(1+x), conditional Cantelli followed by the #238 inverse-moment bound and concavity of f yields the new per-cell bound g(q)=f(alpha+(beta/C0)*q/(1-q)), C0=273/10^6, where q denotes the original per-cell Cantelli expression after the inverse-moment step. Here alpha is nonnegative and 0 < beta/C0 < 1. Indeed, with s=beta/C0 the denominator in the fractional-linear expression for g is (1+alpha)+(s-1-alpha)q; g' is positive and g'' is nonnegative on the certified range. Use the secant from zero to the original certified worst cell to propagate the original averaged upper bound. The real-integer transfer from #208/#212 on each fixed mod-216 slice then gives:

- Overall limit superior of the actual integer exception fraction in X < n <= 2X: at most 226436847965759 / 10^18 (less than 226.437 ppm).
- Limit superior within each fixed mod-216 slice, normalized by its number of integers: at most 229147939726336 / 10^18 (less than 229.148 ppm).

## Reproduction and a negative control

Run `python3 verify_fresh.py` with the standard library (sieve bound 10^7). It verifies both exact budgets, results, and the native shared-row control. For a separate ledger audit run `python3 audit_d.py`, which uses the full #326 replay and totals exactly those ledger entries removed by the new step. These scripts inherit the analytic budget beyond 10^7 and frozen seed bounds from the pinned prior proof; they do not reprove the integer transfer.

At p=45127 the actual seed with n=169283315 modulo 695533608 selects phase (0,4). The prior collision energy is 3395/104897349, while the seed posterior energy is 677/20720464, larger by 517/1678357584. Averaging the additional past target residues independently weights every previously surviving label by the same scalar. The seed posterior is therefore a mixture of the complete-history posteriors with weights proportional to their surviving mass (zero-mass histories contribute nothing). Convexity of collision energy guarantees that some positive complete-history posterior has energy above the prior; the exact multiplier cannot be applied with the prior at general shared rows.

