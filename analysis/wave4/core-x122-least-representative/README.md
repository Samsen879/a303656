# CORE-X122 — Least representatives with exact full rank on growing windows

[X117](https://github.com/Samsen879/a303656/pull/3942) gives a modulus lower bound for progression-preserving exact parity certificates. Its rank bound in terms of target height assumes the target is at least one modulus. Here there are exact identity certificates at least positive representatives of height (H^{1/2+o(1)}), on growing windows of consecutive exponents in both dimensions.

## Construction

Let m tend to infinity, K = m², and c₀ be the least integer with 3^(c₀−1) > m. Use c₀ ≤ c < c₀+m and 0 ≤ d < m, and write s = 3^c + 5^d. All K sums are distinct. In a collision with both exponents different, the 3-adic valuation of the 3-power difference would be min(c,c′) ≥ c₀. For δ = |d−d′| the valuation of the 5-power difference is zero for odd δ and 1+v₃(δ/2) for even δ. The even case follows by odd-prime lifting applied to 25 and gives strictly less than c₀. With either exponent equal, equality forces identical labels.

For each s the product of |s−t| over the other K−1 sums has logarithm O(m³), uniformly in s. Its number of prime divisors in [C m³, 2C m³] is bounded by B m³/log(C m³) with B an absolute constant independent of C. The prime number theorem in the fixed progression 3 mod 4 gives asymptotically C m³/(2 log(C m³)) inert primes in the band for fixed C. Choose C > 4B. For sufficiently large m more than K primes in the band remain available for each cell after removing its difference divisors. Greedily assign distinct p_s in this band with p_s ∤ s−t for every t ≠ s.

Put P = ∏p_s. Choose r in [0,P) by CRT with r ≡ s (mod p_s) for each s. Consider n = r+kP for 1 ≤ k ≤ 2K+2, restricting to odd n. There are K+1 allowed k. At s, the quotient (n−s)/p_s is affine in k with slope P/p_s, a unit modulo p_s. Exactly one residue class of k modulo p_s makes it vanish. As p_s > 2K+2, at most one of the allowed k is forbidden by each prime. Some k therefore avoids all K forbidden classes. At the matched cell the valuation is exactly 1. At every other cell it is exactly 0 by the difference exclusions. Positivity holds because P > max s for sufficiently large m. Oddness excludes a zero residual anywhere in the actual menu.

The least progression modulus preserving the selected-prime valuation matrix is H=P². Sufficiency is immediate. For necessity, if a proposed progression step has p_s-adic valuation less than 2, the matched residual, divisible by p_s, can be made divisible by p_s² at arbitrarily large positive translates. The progression step for simultaneous preservation of odd target parity and the matrix is 2H. The constructed n satisfies

    P ≤ n < (2K+3)P < H
    log P = 3K log m + O(K).

In particular n is the least positive representative both for the exact residue classes modulo H and for their odd refinement modulo 2H. The second digits modulo p_s² are determined by this n. They are not prescribed in advance.

## Scope and checks

The consecutive window has rank K and blocks every one of its labels. It has area Θ(log n/log log n), a vanishing proportion of the Θ((log n)²) actual menu. The construction proves square-root-scale compression of the exact modulus. It neither proves universal representation nor supplies a complete counterexample. Improving the order of rank at physical height, or enforcing a full covering, would require another argument.

Two exact implementations checked m = 2, 3, 4, 6, 9, 12 using the same deterministic prime assignment, with different CRT algorithms (incremental and direct Fermat-inverse reconstruction) and different valuation checks (division and modular tests). The selected k values were 2, 2, 2, 1, 2, 1. The tests verified positivity, oddness, n < H, and every entry of the valuation matrix in each case. Prime supply for the theorem is analytic. The finite checks use greedy primes starting at 100m³+3 and do not establish the asymptotic band estimate.
