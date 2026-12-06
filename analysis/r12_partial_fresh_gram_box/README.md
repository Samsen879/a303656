# Exact shared-state Gram bounds for partially fresh rows

This is a reusable single-row conditional variance estimate, with an exact native positive control. It does not improve or recompute an overall exception bound.

Fix a phase. Write A,B for the current two exponent orders, and U,V for the two *complete* prior order LCMs. The new label distribution conditional on the old exponent coordinates is the convolution of two uniform cosets. It depends only on the shared state s = (u mod gcd(A,U), v mod gcd(B,V)). Denote this probability vector by nu_s. This description follows directly by counting compatible CRT pairs, including when a prime power is only partially shared.

Now fix a complete old target history, not merely a seed. Let x_s be the unnormalized mass surviving that history in state s, and m=sum x_s. For m>0 the conditional label distribution is sum_s x_s nu_s / m. For G_st = <nu_s,nu_t>, put

    Phi(x) = x^T (G - 11^T/p) x / m,

where 1 is the vector with every entry 1. Set Phi(0)=0. The centered matrix is the Gram matrix of the vectors nu_s minus the uniform probability vector. Consequently Phi is convex (the perspective of a positive semidefinite quadratic form), including at zero by continuity and degree-one homogeneity. If delta is the product of (1-1/q) over the original prior inert rows and S=m/delta, the exact conditional variance of the normalized increment is p*S*Phi(x)/(delta*(p-1)^2), by expanding the square over the new uniform independent target.

For any valid componentwise capacity 0<=x_s<=b_s, the exact optimum over the box occurs at a vertex: write any point as a convex combination of vertices and apply convexity. One can use the universal capacities 1/(number of shared states), or the unnormalized state masses at a seed for bounds across all of its later histories. A fixed total m permits the corresponding sliced box with at most one free coordinate at a vertex. No claim that the vertices are realizable target histories is needed.

For strict comparison to the diagonal bound, the identity is

    Phi(x) = sum_s x_s (G_ss - 1/p)
             - (1/m) sum_{s<t} x_s x_t ||nu_s-nu_t||^2.

If each positive-capacity state has positive diagonal excess and any two such state distributions differ, all vertices lose strictly compared with the diagonal sum at capacity: a missing state loses in the first term, and the full-capacity vertex loses in the second. This explains the gain over an average-fibre estimate without replacing a full-history posterior by a seed posterior.

## Native controls

- p=42787 has orders (7131,2377), complete-prefix shared divisors (3,1). The maximum across all 36 phases of the new box bound is 58650718/574644669256171, versus 107321806/574644669256171 for the average-fibre upper bound. On the established normalized linear variance scale the two row numerators (denominator 10^24) are 5978375509572 and 10939508986631. The new uniform bound is about 54.65% of that previous upper bound.
- The seed 566731091 mod 695533608 selects phase (0,5) and has valid three-state capacity (474,393,474)/1575. Its complete-history extensions satisfy Phi <= 5535102452/100562817119829925, using capacities without asserting equality with their eventual posterior weights.
- The fully shared row 45127 has an actual seed whose collision energy exceeds the prior by 517/1678357584. Convexity, combined with the equal average survival factor from all intermediate old target residues, shows that some complete history also exceeds the prior. This agrees with the negative control in #327.

Run `python3 replay.py` using only the standard library. It checks the complete order prefixes, exact finite-field Gram entries compressed by multiplicative symmetry, convex box vertices, upward-rounded row bounds, and both seeds. For the seed selector see the [frozen verifier in #238](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/verify_228.py).
