# CORE-X143 — An exact valuation cutoff for power coordinates

**Scope.** This is an obstruction to a pointwise lattice bound for the 3-power coordinate and a prescribed class of 5-power shifts. It does not settle A303656. It uses unrestricted three-square points, without a bound on plane normals (cf. X139, #3955).

## Theorem

Let S be any finite set of primes, K any nonnegative integer, and d0 any nonnegative integer. There exist a modulus M and a progression of positive targets n such that, for every d >= 0 with 5^d congruent to 5^d0 modulo M and N = n - 5^d > 0:

1. N is a sum of three squares.
2. For every c >= 0 with 3^c <= N, the residual N - 3^c is positive and has an explicitly assigned odd valuation at an inert prime.
3. If N > 3^(2K), each of the K+1 distinct genuine coordinates z = 3^k, 0 <= k <= K, is admissible at every depth at all primes of S, and at 2 and 3, in x² + y² + z² = N. None occurs at an integral lattice point.

The admissible d include a whole arithmetic progression. On the same target progression one can have arbitrarily many unrestricted lattice points for d = d0, while the number having a third coordinate 3^k stays zero.

## Proof

Enlarge S to contain 2, 3 and 5. Put L = 2K+1. For each c = 0,...,L-1 take a distinct prime q_c = 3 mod 4 outside S. Infinitude follows by taking a prime of residue 3 mod 4 dividing 4 times a product of the already excluded primes minus 1.

Impose the following on N:
- N = 3 modulo 8.
- N = 2*3^L modulo 3^(L+1).
- N = 0 modulo each p in S other than 2 and 3.
- N = 3^c + q_c modulo q_c² for each c < L.

The moduli are pairwise coprime. Let M be their product and A the CRT residue. Set n = A + 5^d0 modulo M. For each allowed shift, N = A modulo M. Since M contains 5 only to the first power, all d = d0 + j*ord_(M/5)(5), j >= 0, are allowed when d0 >= 1. If d0 = 0, the strip as stated would not grow because 5 divides M. In this case omit the condition modulo 5 and use M coprime to 5. The prime 5 remains locally admissible because -1 has a square root in Z_5 and x²+y² represents every element there.

Legendre's theorem gives the unrestricted three-square point from N = 3 modulo 8. For c < L, v_(q_c)(N - 3^c) = 1. Write N = 3^L u with u = 2 modulo 3. For c = L the remaining factor is u-1, a unit; for c > L it is u - 3^(c-L), also a unit. In both cases v_3(N - 3^c) = L. These congruences also exclude zero in every case.

For even c = 2k < L the residual R is 2 modulo 8. Thus R-1 is a square in Z_2 and R is a sum of two squares there. At 3, R = -1 modulo 3 and R-1 is a square by lifting its nonzero root modulo 3. At each other palette prime with an imposed residue, R is a unit. Every unit is a sum of two squares over Z_p for odd p: the two sets of residues x² and R-y² each have (p+1)/2 elements, so intersect. One variable at an intersection is nonzero modulo p and can be lifted with the other fixed. At 5 one may always use the split factorization (x+i y)(x-i y), with i²=-1, and factors R and 1. This proves local admissibility at arbitrarily high precision, with the coordinate fixed to the exact integer 3^k throughout.

For the unrestricted lattice count take any positive N0 = A modulo M and an integral point on its sphere, permuting coordinates so the first two are not both zero. Let D = 1+M² and rotate the first two coordinates by the complex multiplier (1+iM)²/D. The denominator of its j-th power divides D^j. Scaling the points obtained for j=0,...,h by D^h gives integral points on the sphere of N0 D^(2h), still A modulo M. The rotation has infinite order: twice its real part is the rational noninteger 2(1-M²)/(1+M²) for M>=3, whereas for a root of unity this would be a rational algebraic integer. Thus the points are distinct. This produces unbounded unrestricted counts within the progression, including with all selected power coordinates physically inside the sphere.

## Checkable instance

Use S={2,3,5}, K=1, d0=1 and q_0,q_1,q_2=7,11,19. The residue A=384395355 modulo M=6934795560 has residues 3,54,0,8,14,28 modulo 8,81,5,49,121,361 respectively. These six residues separately verify the hypotheses. Direct integer enumeration also checked all physical c on the first three N in the progression (18, 21 and 22 exponents), with valuations 1 for c<3 and 3 for c>=3, and verified that R for c=0,2 lies in the sumset of two squares modulo 256, 243 and 125. This is a check of the strip theorem, not a full target-menu check.

The arithmetic obstruction is the exact common valuation after the cutoff L, including equality, combined with chosen odd valuations outside the lifting palette below L. The proof does not constrain shifts in the other classes or adaptive extraction using 5 as the distinguished coordinate.
