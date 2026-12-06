# An infinite same-target source-switch repair

For a target n, labels are (c,d) with c,d ≥ 0 and r = n−3^c−5^d > 0.
Do not deduplicate labels with equal weights. P1 consists of two-square
norms whose odd-exponent split-prime support outside 5 has size at most
one. A norm-gcd edge requires different c and d, 1 < h = gcd(r,R) <
min(r,R), h a two-square norm, and r/h in P1. An F edge also requires h
in P1. The partner R does **not** have to be a norm. The norm-gcd
predicate here is stricter than versions that only capture the odd
split-prime support and need not certify both factors as norms.

For every t ≥ 0 put c = 3+48t and n = 3^c+32517417. The label (c,1)
has residual 4·73·193·577 and has no norm-gcd edge at any height.
An accepted quotient would require at least two of those primes in h.
For each pair, checking all 48×576 common exponent phases modulo its
product shows that capturing that pair forces (C,D)=(3,1) in the
common periods. Thus all three primes divide the partner residual; its
parities also force divisibility by 4, contradicting h < r.

For t ≥ 1, switch to (c,2), with residue k₀ = 16·61·33317. For t
modulo 5 the pairs (k,D) are (2,29),(1,9),(9,11),(7,4),(3,4).
The competing partner labels are (c−k,D) and (c−k−10,D).
Both residuals exceed k₀, since 2·3^50+25 > 5^29. Their gcd with
16·61 is 244 for t≡0 mod 5 and 122 otherwise, a periodic check
modulo 16·61. Both cannot also capture 33317 because their
difference is 3^(c−k−10)(3^10−1), coprime to 33317. Hence an F edge
exists at that cost. These are sharp for this switched source:
all edges must capture 61 or the larger 33317, every residual is
even, and for t≡0 mod 5 no even C can capture 61 (the required 5^D
would be a quadratic nonresidue modulo 61). They are only upper
bounds for the best edge over all sources. Any non-F norm gcd for
these even targets is at least 2·13·17=442, so the global minimum
edge cost agrees between the two predicates.

At t=0 this particular repair fails on the complete 176-label
menu, but a different source gives direct P1 and an F edge at 2.
For 3191685785, all 280 labels give no direct P1, but the global
minimum is 13 in both predicates even though the designated source
(1,2) has only a non-F edge at 221. At 3379129346, the entire
280-label menu has precisely one edge, an F edge at 7858, and its
partner is not a norm. Requiring it to be a norm would remove the
only successful edge.

Run `python replay.py`. The replay checks all three complete common
cycles, all five repair phases and actual full-label controls.
This is an infinite constructed family, not an argument for a
prescribed arbitrary n. No new finite prefix is claimed here.
