# All eleven specified native q=4 parents die at precision 11^11

Scope: native index 76, twist 1, constants (1740,1722,1688,1362), gauge x_0=1, and q=beta-3 alpha=4 mod 11 in the pinned mod-121 chart. The original evaluator has 33 rows. Indices are zero based. Each parent has exactly 12*11^35 original-coordinate roots to precision 11^10 by [#322](https://github.com/Samsen879/a303656/pull/322); none reaches 11^11. This also excludes higher lifts in these parents. It is not an integer representation theorem or a claim about another chart.

## Precision contract

Set p=11. Solve the 25 original unit rows, substitute X_free+p^2*t in the remaining rows, and divide by p^4. The p-adic implicit solution has integral power series coefficients in the unscaled free-coordinate increments; substituting p^2*t gives a degree-five packet G modulo p^7, with degree-d coefficients divisible by p^(2d-4) for d>=2. The replay interpolates at the 792 total-degree-five Newton nodes in seven coordinates. For a previously surviving t_0, the source G(t_0+p*z)/p modulo p^6 requires Hasse degrees 0,1,2,3 to precisions p^7,p^6,p^5,p^4, respectively. Degree >=4 vanishes after shifting and dividing. In particular, the quadratic Taylor portion retains translated higher-degree terms.

In the first implicit pivot, assign coefficient weight v_p(c)-d to a term of degree d. Restricted to the first affine tangent section, the leading quadratic vanishes modulo p after removing its common p factor. The affine pivot error then has nonnegative weight and fixed-point iteration on its correction preserves that bound: a correction in a nonlinear term reduces the degree while preserving or increasing valuation. Projection kills its exact linear contribution. After the first division the reduced packet has weight >=-1. The second unit pivot preserves weight >=-1 before dividing, leaving a six-row packet H of weight >=-2 modulo p^4. Both stages need only degree five at their respective precisions. H represents the corresponding original rows after division by p^7. The two unit pivots retain original row identities.

## Closed tenth-layer branches

On the eighth-layer hyperplane write Y(w)=y_*+Dw, with normal e. The earlier two-coordinate gate partitions the tenth survivors into 12 branches over each of the 11 coarse classes per parent. Each branch has two free low digits, a unique normal digit, and a rank-two tenth-layer correction. After substitution in the remaining four rows, H_28,29,30,31(Y(w)+p*e*b) is divisible by p^3 coefficientwise, and its quotient modulo p is (R(w),0,0,0), with R cubic and independent of b. This evaluates the actual low normal digit and every higher correction. Changing tangent lifts by multiples of p cannot change R modulo p.

Each branch is affine and R is a nonzero constant there. The code checks the cubic identity at all ten unisolvent two-variable nodes per branch, for 1,452 branches over the eleven parents. Each branch accounts for p^2 low tangent digits, p^3 tenth correction choices, and p^29 original-coordinate multiplicity, so each parent carries 11*12*p^34=12*p^35 tenth-layer modular roots. All fail in original row 28 modulo p^11. The separate q=8 comparator [#328](https://github.com/Samsen879/a303656/pull/328) already failed one layer earlier.

There is a separate direct 56-node replay of one actual three-coordinate section: solve the original pivots 26 and 27 digit by digit, recomputing the 25 original unit rows at each evaluation, and find the carry 4 in row 28. The complete 32-coordinate control in the replay log passes all original equations modulo p^10 and fails the linear next-lift equation modulo p^11. These controls check actual coordinates, not just roots in a reduced packet.

## Replay

Set BASE to `analysis/r11_seventh_native_rankzero` at [the pinned evaluator and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero). With the supplied prior q4 checker (entry point now guarded), run:

    PYTHONPATH="$BASE" python3 -B q4_eleventh.py "$BASE/frozen"

The canonical ledger digest is `cdbde5dec1bdf825a2668282d05f9e08faf522e1e02ee10b009808c5b298de59`. The independent 56-node digest is `45f92871690bf86bcea24c2ddf06ef4f2509fe11e0ad7d7b4ff20ac9cdda668e`.
