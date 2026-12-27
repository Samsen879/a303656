# X55 — Odd witnesses isolated by overlapping canonical rectangles

Use the actual canonical target n(U) and index set I = {prime ell : U/2 < ell <= 3U/5} of [#3882](https://github.com/Samsen879/a303656/pull/3882). Write K=|I|. An original corner is (c,d) in {ell,7ell} x {ell,3ell} at an index ell in I. As shown in #3882, every original corner is positive and has no inert prime factor <=U. The original quartets are disjoint as sets of exponent pairs. The example in [#3885](https://github.com/Samsen879/a303656/pull/3885) shows why a test confined to shared witnesses within one quartet can miss all four obstructions.

## A necessary density of obstructed products

Let B be the number of nonnorm original corners at this same n. For K>=4, form the following family of rectangle products of four residuals:

* Start at an original corner (c,d) of index ell.
* Choose i,j in I with ell,i,j pairwise distinct.
* Use opposite exponents c' in {i,3i,5i} and d' in {j,3j,5j}.

The family has 36 K(K-1)(K-2) distinct rectangles, counting by physical exponent pairs. At least **2 B(K-2)(K-3)** products have a prime p>U, p=3 mod 4, to odd valuation. In particular if all original corners are blocked, the obstructed proportion is at least 2(K-3)/(9(K-1)), tending to 2/9. If every original quartet has even one blocked corner, the proportion is at least (K-3)/(18(K-1)). A proportion strictly below 2(K-3)/(9(K-1)) certifies existence of an original norm.

All exponents satisfy c,c' <= 21U/5 and d,d' <= 3U. Thus every shift is at most 3^(21U/5)+125^U < 101^U+125^U < 133^U <= n(U). The last strict inequality follows at U=19 by integer arithmetic, and the two normalized ratios decrease. Every residual in the family is positive, including at the window endpoints. Globally n(U) is odd whereas every shift is even, including on the axes, so no legal exponent can give zero at this target. Auxiliary corners may have low inert factors, hence the test counts high odd valuations only.

Fix an obstructed original corner and one prime p>U of odd valuation there. Put t=ord_p(9) and u=ord_p(25). Both exceed 1 because p>U>=19, p is inert and cannot divide 8 or 24. Both are odd since they divide (p-1)/2. In the c triple, collisions modulo p between 3^i, 3^(3i), and 3^(5i) can occur only if t divides i or 2i, equivalently t=i. Likewise a d triple can collide only if u=j. There is at most one excluded i and at most one excluded j in the whole index set. There are therefore at least (K-2)(K-3) ordered choices of distinct good i,j away from ell.

For a good choice, write x=3^c and y=5^d modulo p, so n=x+y modulo p. The alternate c triple has at least two choices x' different from x. For each such x', the alternate d triple has at least one y' outside {y,n-x'}. Consequently the other three residuals are p-units, so the product has exactly the same p-valuation as the original corner. This gives at least two distinct products for each good i,j, with no restriction on how large the odd valuation is. The count of two is sharp from distinctness of the triples alone: both can contain the respective original residues and the other two admissible values on each side can pair to sum to n.

There is no double counting across original corners. Each exponent in these rectangles has a unique prime index in I by unique factorization and ell>7. The c-axis index set {ell,i} and d-axis index set {ell,j} intersect just in ell, identifying the anchor uniquely. The inequality follows by summing over blocked anchors. By the prime number theorem K is asymptotic to U/(10 log U).

## A linear-size exact test with reusable probes

When K>=3, fix any three distinct indices in I. For each original corner use two of those indices different from its own index, taking their union of triples on both axes. There are at most 36 probe rectangles at the corner. They are all physically legal by the same height bound.

For any high inert odd witness of the anchor, at least one probe index supplies a distinct c triple and at least one supplies a distinct d triple. These can be the same index. The preceding isolation proof yields a probe product in which the prime appears with its exact valuation at the anchor.

Thus the list of odd inert primes >U in the probe products, filtered by checking their exact valuations in the anchor itself, equals the full odd inert witness set of the anchor. This also gives a sufficient norm test when all the probe products have even high inert valuations. The reciprocal implication for unfiltered products can fail because auxiliary corners may contribute their own witnesses.

For each rectangle the determinant is R(c,d)R(c',d')-R(c',d)R(c,d') = -(3^c'-3^c)(5^d'-5^d), where the axis differences are signed. The isolation argument uses both sides and the opposite corner simultaneously. In contrast to a common-factor determinant budget, a witness can be isolated even if it is private in the original block or recurs elsewhere on the grid. The result gives a quantitative obstruction any all-blocked canonical family must satisfy. No bound in the other direction on the number of obstructed products, and no full-menu counterexample, is established.
