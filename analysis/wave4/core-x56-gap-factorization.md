# CORE-X56: gap factorization for positive pair products

Write R_s = n − s for a distinct shift value s = 3^c + 5^d. All exponents are nonnegative integers. PR #3884 exhibited square products with a common odd inert valuation. The following construction instead fixes the gcd independently, and the counting theorem limits all small-coordinate pair-product constructions.

## Two-base construction with a prescribed norm gcd

Take odd c ≥ 3 and even d ≥ 0. Set s = 3^c + 5^d, t = 3^(c+2) + 5^(d+6), and D = t − s = 8·3^c + (5^6 − 1)·5^d. Since 5^6 − 1 = 15624 is divisible by 72, D is a positive multiple of 72.

For k in {1,3}, put U = D/(4k²) and n = t + k²(U−1)². Then U is even and at least 2. The gap identity gives R_t = k²(U−1)² and R_s = k²(U+1)². Both residuals are strictly positive and both exponents change. The odd integers U±1 are coprime, since their difference is 2. Therefore gcd(R_s,R_t) = k² and R_s R_t = [k²(U²−1)]².

Both shifts are 0 mod 4 and 1 mod 3. With k=3, n is 1 mod 12 and the gcd is exactly 9. With k=1, U is 0 mod 3, n is 5 mod 12 and the gcd is 1. Fixing d and increasing c makes n strictly increase. Both families give exact representations.

## Uniform counting bound on the same route

For X ≥ 2 and integer 0 ≤ W ≤ X, count all 2 ≤ n ≤ X with either a legal zero residual or two distinct shift values s < t having strictly positive residuals and an integer identity R_s R_t = u² + w² with 0 ≤ w ≤ W. This counts both Gaussian coordinate orders by allowing u and w to exchange roles. For each epsilon > 0, the count is O_epsilon((W+1) X^epsilon).

For fixed s,t,w the exact identity is

    (2n−s−t−2|u|)(2n−s−t+2|u|) = (t−s)² + 4w².

The right hand side is positive and at most 5X². Since n>t, the sum of the factors is positive, so both factors are positive. A divisor of the right hand side fixes an ordered factor pair and hence at most one n. Allowing all divisors also covers invalid parity and height without undercounting. The divisor bound tau(m)=O_eta(m^eta) follows by factoring m into prime powers: for primes p with p^eta≥2 use a+1≤2^a≤p^(eta a), and for each remaining prime bound (a+1)p^(−eta a) uniformly over a≥0. There are O((1+log X)^2) shifts at most X, hence O((1+log X)^4) pairs. Sum over w, take eta=epsilon/4 and absorb the logarithms. Legal zero residuals occur only at the O((1+log X)^2) shift values and fit the same bound. Distinct exponent labels producing the same shift value give the identical residual and are excluded from the pair count.

For W=0 this rules out all distinct-value square-product constructions on any full fixed progression, even with varying exponents, arbitrary gcd, and zero residuals admitted separately. For W=floor(X^delta), any fixed delta<1 gives o(X) such targets. In particular on any fixed progression, for all but o(X) targets up to X, every product representation of two distinct positive residuals has both coordinates greater than X^delta in absolute value. This is a bound on the pair-product route with a small coordinate. General Gaussian products with both coordinates large remain open, as does A303656.

Checked 264 constructions at odd c=3,...,23, even d=0,...,22 and k in {1,3} by exact integer arithmetic, including positivity, target congruence, square product, and gcd. The count and constructions above have algebraic proofs.
