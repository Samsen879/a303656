# Almost all native differences are distinct: an equivalent moving-cutoff criterion

Use native 3/5 and 7/13 labels s=A^c+B^d≤2X, with exponent-pair multiplicity, C=log X and M=C²/(log A log B). For H≥4 let H_X(H) be the set of **distinct positive** differences s−t in [1,H]. The native instances are for distinct odd prime bases; no claim is made here for multiplicatively dependent bases.

## Distinctness up to O(log³ X) pairs

Among the O(C⁴) ordered native representations with positive difference, all but O(C³) have a unique representation of that difference by two exponent pairs. First mark the O(C³) representations with either axis equal. If one such represents a difference alongside an off-axis nonexceptional representation, this is included by the bucket argument below.

For collisions of two off-axis representations, put the eight signed powers into minimal vanishing blocks. A pure-base minimal block is just a cancelling pair: odd cardinality is impossible for odd base, and the remaining case, two positive versus two negative powers, has equal multisets by base digits (even repeated terms have coefficient ≤2, below either base). If all blocks are pure, the two representations agree because there are no within-representation equal axes.

For a mixed minimal block, divide the relation by any one of its terms. The ratios lie in the finite-rank S-unit group on A,B, and the resulting equation is nondegenerate by minimality. Apply [Evertse–Schlickewei–Schmidt](https://annals.math.princeton.edu/2002/155-3/p04) to obtain finitely many allowed ratio vectors for each sign/base pattern. A ratio of powers of the two distinct primes uniquely fixes both exponents. Thus each mixed block uses exponents in a finite set depending only on A,B. At least one representation in every colliding off-axis pair uses one of those exponents, and the total number of such exceptional representations is O(C³) by choosing the other three exponents. In a collision bucket at most one representation is neither exceptional nor axis-equal, so the total of all non-singleton buckets is O(C³).

Combining with [the native shift-band theorem #206](https://github.com/Samsen879/a303656/pull/206) gives
```
|H_X(H)| = (M²/2)(log H/log X)^4 + O(C³),  4≤H≤X.
```
In particular, using H=X/C² leaves all but a vanishing fraction despite this set having only polylogarithmically many shifts.

## A necessary and sufficient signed error

For actual two-square indicator b, let D_b be its true ordered native correlation over X<n≤2X, excluding all equal-value label pairs. Let G(h) be the explicit candidate local coefficient and I its native average from [#198](https://github.com/Samsen879/a303656/pull/198). Set
```
H_* = X/C²,
Delta_X(h) = (C/X) Σ_{X<n≤2X} b(n)b(n+h) − G(h).
```
Then
```
C D_b/(X M²) = I + (2/M²) Σ_{h∈H_X(H_*)} Delta_X(h) + o(1).
```

To check the real endpoints, use the inner box of four powers ≤H_*/4. Translating by the larger label changes at most O(H_*) summands per pair, costing O(1/C) after normalization. There are O(C³ log C) pairs outside the box: at least one exponent lies in a power band of multiplicative ratio O(C²), allowing O(log C) values. Their contribution, including all shifts above H_*, is o(1) by the [Rieger bound](https://arxiv.org/pdf/1311.1396), since its individual divisor envelope at h≤2X is O(log C). The same bound discards the O(C³) duplicate representations. The averaged candidate on the moving cutoff tends to I by the uniform order-tail bound in #197 and fixed-q cycle limits. This proves the equivalence, not the signed cancellation.

An absolute mean o(1) on these actual shifts is sufficient. So is convergence in measure on this set: its error magnitudes are uniformly integrable by the Rieger envelope and the nonnegative divisor tail of #197, first truncate the divisors and then discard a vanishing fraction. A theorem about a dense set of generic shifts does not imply this. A synthetic bounded error supported on native shifts above sqrt(H_*) vanishes on every fixed shift and has dense mean O(C⁴/H_*) yet a positive native mean, since the native count above sqrt(H_*) asymptotically occupies 15/16 of this cutoff. This is a control on transferring estimates, **not an example of the actual arithmetic error**.

Run `python3 verify.py` with assertions enabled. It demonstrates finite box exceptions, an explicit repeated off-axis 7/13 difference, and real small-window b counts. The arithmetic cancellation and the original conjecture remain open.
