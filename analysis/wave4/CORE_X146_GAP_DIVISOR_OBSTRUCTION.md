# CORE-X146 — divisor extraction from genuine residual gaps

A303656 remains unresolved here. This note proves an obstruction to the P52 quotient-size certificate when the deductible divisor is assembled solely from divisors exposed by genuine residual gaps, with unrestricted removal of powers of 2.

## P52 criterion and the rule tested

Let R be a positive residual with odd part 1 modulo 4. If R has no exact odd inert-prime valuation with certifying power at most an integer T, then neither does the odd quotient obtained by removing a divisor made of powers of 2, split-prime powers, and inert-prime powers from exact even valuation slots. Indeed every odd valuation stays unchanged. The quotient is still 1 modulo 4, so if it is not a norm it contains at least two distinct inert primes with odd valuations. Their exact powers exceed T. Consequently an odd quotient below (T+1)^2 certifies a norm without factoring the quotient.

For a fixed target n put S(n) = {3^c+5^d ≤ n : c,d ≥ 0}, with repeated sums counted once. For x in S(n) and R=n-x>0 allow the rule to remove **any** divisor of

    G(n,x) = gcd(R, 2^v2(R) × ∏_{y∈S(n), y≠x} |x-y|).

In particular the rule can pick each prime power from a different comparison cell, use diagonal comparisons, and accumulate multiplicity across different differences. Every simultaneous horizontal/vertical gap gcd and every divisor assembled from the lcm of all comparison gcds divides this cap after also allowing the full power of 2. No norm or exact-even restrictions on the divisor are needed for the upper bound.

## Selected-target theorem

Let N tend to infinity over integers. Write L=log(2N), Y=L^8 and Z=exp(20(log Y)^2), with natural logarithms. For all but o(N) integers n in [N,2N], simultaneously for all x in S(n),

    n-x ≥ N/L^4     and     G(n,x) ≤ Z.

In particular there are infinitely many targets at which the rule cannot achieve the P52 size cutoff at any legal pair for any integer T ≤ floor(sqrt(N) exp(-11(log Y)^2)), once N is sufficiently large. This covers every fixed power cutoff T=O(N^α) with α<1/2. The count concerns failures of the size certificate, regardless of which residuals pass the odd-part and small-certifying-power requirements.

### Proof

Fix the ambient set S=S(2N), of size O(L^2). For each x in S define

    P_x = 2^ceil(log_2(2N)) × ∏_{y∈S, y≠x} |x-y|.

These nonzero products are independent of n and log P_x = O(L^3) uniformly. For each x, the number of prime powers p^e dividing P_x, with e≥1, is at most log_2 P_x.

First discard every n with 0≤n-x<N/L^4 for some x in S. This costs O(L^2 (N/L^4+1)) targets and includes all zero residuals. Next discard n if any prime power p^e>Y dividing P_x also divides n-x for any x in S. Per x and per power the count is at most N/p^e+1≤N/Y+1. This costs O(L^5(N/Y+1)) targets, counting multiplicities as an upper bound.

For remaining targets, gcd(n-x,P_x) for a legal x divides B_x, obtained by replacing each exponent v_p(P_x) by min(v_p(P_x), floor(log_p Y)). If that gcd exceeds Z, some divisor d of B_x with Z<d≤2N divides n-x (the gcd itself suffices). For fixed x, the number of such targets is bounded by

    3N ∑_{d|B_x, d>Z} 1/d
      ≤ 3N Z^{-s} ∑_{d|B_x} d^{-(1-s)},       s=1/log Y.

Here N/d+1≤3N/d for d≤2N. For large N, s≤1/2 and the divisor sum is at most ∏_{p≤Y}(1-p^{-(1-s)})^{-1}. For each such p, p^s≤e and p^{-(1-s)}≤2^{-1/2}<3/4. Using -log(1-u)≤4u for 0≤u≤3/4, the logarithm of the Euler product is at most 4e∑_{2≤k≤Y}1/k≤4e log Y. The bound per x is therefore 3N Y^{4e-20}. Summing over x contributes o(N), as do both earlier exclusions.

For each legal x, G(n,x) divides gcd(n-x,P_x), since the actual comparison differences are a subset of the ambient ones and 2^v2(n-x) divides the ambient power of 2. The lower bound on every permitted quotient is N/(L^4 Z). For the stated upper limit on T, (T+1)^2 is strictly smaller than this lower bound for all sufficiently large N. This proves the assertion.

## Exact fixed-target replay

At n=10^30+146 the physical menu contains 2708 distinct sums and excludes zero residual. The minimum R/G across this menu is 182120506327, attained at x=72759576147393319599758648. This exceeds (100000+1)^2. The minimum was independently reproduced using the lcm of individual comparison gcds, a divisor of G. The product computation uses modular multiplication and the lcm computation uses Euclidean gcds. Neither factors the residual or quotient.

```python
from math import gcd, lcm

n = 10**30 + 146
offsets = set()
power3 = 1
while power3 < n:
    power5 = 1
    while power3 + power5 <= n:
        offsets.add(power3 + power5)
        power5 *= 5
    power3 *= 3

assert len(offsets) == 2708 and n not in offsets
product_minimum = (n, 0)
lcm_minimum = (n, 0)
for x in offsets:
    residual = n - x
    two_part = residual & -residual
    product_mod = two_part
    comparison_lcm = two_part
    for y in offsets:
        if y == x:
            continue
        gap = abs(x - y)
        product_mod = product_mod * gap % residual
        comparison_lcm = lcm(comparison_lcm, gcd(residual, gap))
    product_minimum = min(
        product_minimum, (residual // gcd(residual, product_mod), x)
    )
    lcm_minimum = min(lcm_minimum, (residual // comparison_lcm, x))

expected = (182120506327, 72759576147393319599758648)
assert product_minimum == lcm_minimum == expected
assert expected[0] > (100000 + 1)**2
```

The obstruction leaves open certificates with norm divisor mass from outside the comparison differences, or certificates that use a finer test than the quotient-size cutoff.
