# Native shift bands and the analytic input needed by the indicator

Use the native 3/5 or 7/13 labels s=A^c+B^d≤2X, with exponent-pair multiplicity. Set C=log X, M=C²/(log A log B), and let rho(q) be the full-modulus pair collision probability of the eventual native label cycles, as in [#197](https://github.com/Samsen879/a303656/pull/197).

For fixed modulus q≥1 and fixed 0<theta<1,
```
# ordered labelled pairs with 0<|s−t|≤X^theta, q divides (s−t)
---------------------------------------------------------------- → theta^4 rho(q).
                                M²
```
This concerns label shifts only, not counts of integer two-square indicators. In particular, fixed shifts carry zero asymptotic mass and the X^(1/2) band carries only 1/16; the band X^(3/4) carries 81/256.

## Native geometry and transfer of the divisor tail

Uniformly for 4≤H≤X, let the inner box impose all four constituent powers ≤H/4. The inner box is entirely in the shift band and within the allowed labels, after removing equal-value pairs. The band outside this box consists of O(C³) ordered pairs:
- If the larger label is ≤4H, at least one constituent power lies in (H/4,4H], giving O(1) possibilities for that exponent, and O(C) for each remaining exponent.
- Otherwise the two label values are within a fixed factor, because their difference is ≤H. A dominant constituent power of each label is between one half and all of its label. Choose which term dominates on each side and the first dominant exponent. There are O(1) possible exponents for the other dominant power in the resulting fixed multiplicative range. The two remaining exponents are arbitrary at O(C) each.

This remains true with any extra congruence restriction. The inner box has theta^4 M²+O(C³) tuples at H=X^theta. After normalization, collisions of label residues converge to rho(q), using the product of both **whole modulus** eventual cycles. Discarding exact equal values is harmless: even fixing three exponents leaves at most one fourth exponent in an exact equality. No prime-wise independence is used.

For nonnegative divisor weights w(h)=Σ_{q|h} w_q with w_q=O(1/q), the same limit is theta^4 Σ_q w_q rho(q), by first taking finitely many q, then applying the nonnegative uniform divisor tail of #197 to the removed portion. This includes the candidate indicator coefficient G(h) obtained from [#198](https://github.com/Samsen879/a303656/pull/198) by replacing rho(q) with the indicator q|h, and the Rieger envelope ∏_{p|h,p inert}(1+1/p). In particular, the weighted tail above X^theta has mass (1−theta^4) times its full limit.

## A sufficient growing-shift criterion, not an error theorem

Let a_h(X) be the native ordered multiplicity of |s−t|=h and b the actual two-square indicator. Let B_X(h)=Σ_{X<n≤2X} b(n)b(n+h). If for fixed theta in a sequence tending to one,
```
log X/(X M²) Σ_{1≤h≤X^theta} a_h(X) [B_X(h)−X G(h)/log X] → 0,
```
then the native real indicator correlation tends to I in #198. A corresponding absolute-mean estimate, or a sufficient uniform estimate at growing shifts, implies the criterion; a statement for each fixed shift does not.

Indeed the inner-box label offset changes the residual window in each B_X(h) by at most O(X^theta), negligible after normalization. The O(log³ X) exceptional native pairs contribute o(1) to the normalized real and candidate sides, by the uniform Rieger envelope and its individual reciprocal-divisor bound O(log log X). The shift tail above X^theta has normalized real contribution O(1−theta^4) by Rieger and the weighted transfer above; its candidate remainder tends to zero as theta→1 as well. Taking the limits in this order gives the conclusion. The needed signed mean error has **not** been proved here.

Run `python3 verify.py` with assertions enabled. It checks exact all-label multiplicities and nonzero difference counts against a literal pair count on small windows, and uses a bucketed exact-integer scan through X=2^512 for both native families. At the latter scale the observed half-exponent band is about 0.0640 and 0.0656 respectively, not numerically assumed to equal exactly 1/16.
