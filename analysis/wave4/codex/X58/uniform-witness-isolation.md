# X58 — Uniform isolation of a high odd witness on canonical mixed rectangles

Use the canonical target and positive original corners from [#3882](https://github.com/Samsen879/a303656/pull/3882), and the distinct mixed rectangles from [#3888](https://github.com/Samsen879/a303656/pull/3888). Let I be the primes in (U/2,3U/5], K=|I|≥3, B the number of blocked original corners, and D the fraction of mixed products with an odd valuation at an inert prime greater than U.

Uniformly for sufficiently large admissible U,
$
 D \ge \frac{B}{4K}\left(1-O((\log U)^{-1/2})\right).
$
In particular, if all original corners are blocked, the density of products with a high odd witness tends to 1. Equivalently, a clean fraction greater than the uniform isolation error forces an original norm. Here clean means that every inert prime greater than U occurs to even valuation in the product.

## Finite estimate at one anchor

Fix an original corner (c,d) at index ell and an inert prime p>U of odd valuation in its residual. These primes exist at every blocked anchor by the original-corner exclusion of small inert factors. Let J=I minus {ell}, with k=K−1. Make two multisets over the integers modulo p, retaining exponent-pair labels:
- C contains 3^(ai) for i in J, a in {1,3,5}.
- E contains 5^(bj) for j in J, b in {1,3,5}.

Write M_C and M_E for their maximum residue multiplicities. With x=3^c and y=5^d modulo p we have n=x+y modulo p. Given opposite residues X,Y, the three other corners are units at p unless X=x, Y=y, or X+Y=x+y modulo p. On the unrestricted multiset product these exceptional conditions account for at most 3k M_C, 3k M_E, and 3k min(M_C,M_E) pairs, respectively. For the last bound fix either X or Y and count its unique required complement with multiplicity. Restricting to i≠j only decreases these counts. There are exactly 9k(k−1) allowed choices at the anchor. Thus the exceptional fraction is at most

    (M_C + M_E + min(M_C,M_E)) / (3(K−2)).

Outside this exceptional set the rectangle product has exactly the anchor's valuation at p. The count works for any odd valuation. The exceptional set may itself contain other odd valuations, including at p.

## Uniform multiplicity bound

For q in {3,5} let T=ord_p(q) and a in {1,3,5}. In any one slope a, the set of indices giving any specified residue is either empty or a single congruence class modulo m=T/gcd(T,a). The order relation p | q^T−1 yields

    m ≥ log(p+1)/(5 log 5) > log U/(5 log 5).

A nonreduced class contains at most one prime. If m>sqrt(U), the class contains at most 1+sqrt(U) integers in the index interval. For a reduced class with m≤sqrt(U), the Brun–Titchmarsh inequality up to U gives at most 2U/(phi(m) log(U/m)) primes. The elementary inequality phi(m)≥sqrt(m/2) follows by multiplying the prime-power inequalities phi(l^e)^2/l^e≥1 for odd primes l and ≥1/2 at l=2. Thus every slope contributes O(U/(log U)^(3/2)) indices to any residue, uniformly over p and the residue. Both multiset maxima obey the same bound. By the prime number theorem K is asymptotic to U/(10 log U).

Apply the finite estimate at each blocked anchor using one witness. The mixed rectangles for different anchors are disjoint as labeled exponent rectangles by the unique shared index argument of #3888. Every anchor contributes the same total number of rectangles. Summation gives the claimed inequality.

## Domain and consequence

The #3888 height bound applies to every rectangle used here. Its four residuals are strictly positive, and odd n(U) excludes a zero residual even outside this panel because every shift is even. The prime multiset bounds come from actual powers modulo each chosen witness at the same n(U). They require no distribution hypothesis for witness primes or factor parities.

This improves the necessary density 2(K−3)/(9(K−1)) under the all-blocked hypothesis. A uniform positive clean fraction would now suffice, as would any clean fraction that dominates the proved error. This argument supplies a bound on the clean products contributed by blocked anchors. An unconditional lower bound for the total clean fraction, an all-target proof and a full-menu counterexample remain open here.
