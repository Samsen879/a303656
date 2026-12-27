# CORE-X162 — Zero aggregate for the X159 rectangle selector

A303656 remains unresolved. The exact signed aggregate of the four X159 corners is zero on an explicit unbounded family of prescribed targets in the fixed progression n ≡ 163 mod 252. Both inert-square exponents grow, and the four quotients are 1 modulo 4. More generally, on every fixed subprogression of n ≡ 37 mod 63, the relative fraction of targets for which every X159 lift has zero aggregate tends to one on the height intervals below.

## The exact selector and score

Use [X159](../core-x159-common-inert-square/README.md) with B = floor(log_5(n/4)), and put I_B = [4·5^B, 4·5^(B+1)). On this entire interval the prescribed 3^k and 7^l, Q = 3^k 7^l, U = 6·7^(l−1), and T = 2Q/21 are constant. For n ≡ 37 mod 63, X159 chooses d0 modulo 2·3^(k−1) in the canonical nonnegative range and the least c ≥ k+1 solving 3^c ≡ n−5^d0 mod 7^l. It takes d = d0+tT, where 0 ≤ t ≤ 20 and the base residual has exact valuations k,l. The four offsets are s_ij = 3^(c+7iU)+5^(d+21jT) for i,j ∈ {0,1}. All four residuals are in [n/2,n) and have the same exact valuations k,l by X159. Their quotients m_ij = (n−s_ij)/Q obey the exact identities
```
m_ij = m_00 − i·3^c(3^(7U)−1)/Q − j·5^d(5^(21T)−1)/Q.
```
The signed aggregate, including the folded midpoint terms, equals the sum over the four quotients of the full divisor score S(m) = sum_(a|m) chi_4(a). An inert prime at valuation one gives the zero local factor 1−1, and hence S(m)=0.

## An explicit family with exact corner valuations

For each sufficiently large B, impose
```
n ≡ 3^U+1+Q (mod 21Q)
n ≡ 3 (mod 4).
```
The first condition gives n ≡ 1 mod 9 and n ≡ 2 mod 7, so the two conditions give n ≡ 163 mod 252. The selector takes d0=0 and c=U because 3 has order U modulo 7^l and U≥k+1 for all sufficiently large B. The lift t=0 is admissible because (n−3^U−1)/Q ≡ 1 mod 21. In particular this is the rectangle of the deterministic selector that uses the least admissible lift. Its rows are U,8U and its columns are 0,21T. All exponents are even, so all quotient residuals are 1 modulo 4.

Assign primes 11,19,23,31 respectively to corners (0,0),(0,1),(1,0),(1,1). In addition to the two conditions above, impose n ≡ s_ij+p_ij mod p_ij² at each corner. All the moduli 21Q,4,p_ij² are pairwise coprime. Write r_B for their CRT residue, D_B = 84Q·(11·19·23·31)² for the modulus. Every n in I_B congruent to r_B mod D_B has v_3(n−s_ij)=k, v_7(n−s_ij)=l and v_pij(n−s_ij)=1 at all four corners. Because D_B=O(B) and |I_B|=16·5^B, the least such target above or equal to 4·5^B exists for every sufficiently large B. On all these targets Q is of order log n, and the four exact scores vanish.

## Uniform failure on each fixed subprogression

Fix a nonempty progression n ≡ a mod M contained in n ≡ 37 mod 63. For each B put L=lcm(M,21Q). Within any class modulo L in the progression, d0, c and the set of admissible lifts are constant. Indeed c and d0 depend only on n mod Q, and for each fixed lift the test for exact valuations k,l depends only on n mod 21Q. Thus there are at most 84 fixed offsets to test in each class.

Fix a finite palette P of primes congruent to 3 modulo 4 that do not divide 21M. Its squared product K is coprime to L. For one such offset s and one prime p, exactly p−1 classes modulo p² have v_p(n−s)=1. The fraction of residues of the free CRT coordinate modulo K avoiding valuation one at every p in P is exactly
```
alpha(P) = product_(p in P) (1 − (p−1)/p²).
```
As p is coprime to Q the valuation agrees in the quotient. By the union bound over offsets, the relative fraction of progression targets in I_B with any corner avoiding the entire palette is at most 84 alpha(P) + O_M(KL/|I_B|), by counting complete periods of length KL and a remainder. This bound is uniform over the permissible lifts. For a fixed palette the error tends to zero since L=O_M(B).

For completeness, the reciprocal sum of the primes 3 mod 4 diverges. If it converged, then for real s>1 the Euler products would give zeta(s)/L(s,chi_4) = (1−2^(−s))^(−1) product_(p≡3 mod 4) (1+p^(−s))/(1−p^(−s)) bounded as s decreases to 1. The alternating odd-integer series for L(s,chi_4) lies between 1−3^(−s) and 1, while zeta(s) diverges. This contradiction proves divergence. Deleting the finitely many primes dividing 21M leaves divergence intact, so alpha(P) can be arbitrarily small because (p−1)/p²≥1/(2p). Taking the limit in B first and then enlarging the finite palette proves the relative density-one statement. In particular a pointwise strictly positive aggregate for this selector fails on every fixed subprogression of the X159 domain, even if the lift is selected adaptively.

## Checks and scope

Direct integer replay at B=10000,10001,100000 recovered (c,d0,t)=(U,0,0), checked legality, and divided each residual by the three certified prime powers to check the exact valuations. These controls used the least CRT target in each interval. The respective (Q,k,l) values were (441,2,2), (441,2,2), (3969,4,2). The density argument uses fixed finite palettes and exact congruence counts. The valuation witnesses apply only to the selected rectangles. Other legal residuals and other rectangle selectors are outside the theorem.
