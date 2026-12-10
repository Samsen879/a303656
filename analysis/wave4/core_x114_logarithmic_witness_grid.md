# CORE-X114. A logarithmic distinct-witness bound on a physical grid

For every sufficiently large integer L there is an integer n = 91 mod 108 with log n < 5 L^2 and an L by L grid of legal exponent pairs whose residuals lie in [n/2,n). At least L^2/2 grid cells share no inert divisor other than 3 with any other grid cell. Each of these residuals either is a sum of two squares or has at least two distinct odd-valuation inert prime factors other than 3. Thus if the entire grid is blocked, its certificate uses at least L^2 > (log n)/5 distinct odd-valuation inert primes. The targets are unbounded. This is a conditional certificate lower bound for a selected family.

## Grid and height

Set C = 4 + 2 ceil(log_3 L), and let S(i,j) = 3^(C+2i) + 5^(18j) for 0 <= i,j < L. These sums are distinct. If both indices differ, the 3-adic valuation of the difference of the 3-powers is at least C. The valuation of the difference of the 5-powers is 3 + v_3(j-j'), by lifting the exponent using v_3(5^18-1)=3. This is strictly less than C. If one index is the same, distinctness follows from strict increase of the other power.

Put B = 2 max S(i,j), M = product of primes 7 <= p <= L^2 with p = 3 mod 4, Q = 108 M, and K = L^4. Let n0 be the first integer at least B with n0 = 91 mod 108 and n0 = 0 mod M. Use the K lifts n=n0+tQ for 0 <= t < K. They lie in [B,B+KQ). Here log B <= 40L for L >= 2. The elementary Chebyshev bound theta(x) <= 4x follows by bounding the product of primes in (2^(h-1),2^h] by the central binomial coefficient and summing over h. Consequently B+KQ < exp(5L^2) for all sufficiently large L.

Every residual R=n-S is at least n/2 and is 1 mod 4. Since 5^18 = 1 mod 27 and n = 10 mod 27, R = 9 mod 27, so v_3(R)=2 exactly. For inert p other than 3 with p <= L^2, p divides M and p does not divide R: both exponent terms are squares of units modulo p, and their sum cannot vanish since -1 is a quadratic nonresidue.

## Counting shared divisors

Fix a cell u, and form P_u from the primes p > L^2 dividing at least one difference S_u-S_v for v != u. The product of P_u divides the product of the nonzero absolute differences, so sum_(p in P_u) log p <= 40 L^3. If any inert prime other than 3 divides both R_u and another grid residual, it belongs to P_u. For each p in P_u, Q is invertible modulo p and R_u=0 mod p selects precisely one residue of t modulo p. At most K/p+1 of the K lifts meet that residue.

The fraction of lifts where u shares an inert prime other than 3 is therefore at most
```
sum_(L^2 < p <= L^3) 1/p + 40/(3 log L) + 40/(L log 2)
= log(3/2) + O(1/log L).
```
The second term bounds the reciprocal sum for p>L^3 using the bound on sum log p. The third term bounds |P_u|/K. The reciprocal prime estimate follows elementarily from sum_(m<=x) log m = sum_(d<=x) Lambda(d) floor(x/d). The Chebyshev bound gives sum_(d<=x) Lambda(d)=O(x), so division by x and the factorial estimate give sum_(d<=x) Lambda(d)/d=log x+O(1). Removing higher prime powers costs O(1), then partial summation gives the asserted estimate over (L^2,L^3].

Since log(3/2)<1/2, averaging over the cells and lifts gives a single lift where more than half the grid shares no inert prime other than 3. Each of those cells has an even number of inert primes at odd valuation because its residual is 1 mod 4. By the two-square theorem, each blocked cell needs at least two such primes, neither of which is 3. These prime sets are disjoint across the selected cells. All conclusions concern residuals at that one lift.

## Exact checks

For L=2 through 8, constructing the first eight lifts directly and testing pairwise residual gcds after removing 3 yielded best counts 4, 9, 16, 25, 34, 49, 62. An additional check at L=3 factored the nine residuals at n=29103830456733703613400031, the first lift. For (c,d)=(6,0) the odd inert primes are 43 and 469633783, both at exact valuation 1. For (6,18) they are 1471, 4723, 172243 and 2702311708387, all at exact valuation 1. At (8,0) a direct check gives n=24377865162^2+5394741530085^2+3^8+1. The finite checks illustrate the construction. The averaging argument proves the asymptotic claim.

Source for the predecessor: Samsen879/a303656 PR #3937.
