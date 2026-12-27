# CORE-X147 · Pair-capacity lower bound for a pointwise norm count

A303656 remains unresolved here. The result is a deterministic sufficient inequality for a selected subset of legal residuals at a prescribed target. This route uses the P52 minorant property supplied in the task.

## Pair-capacity inequality

Take a finite set H of legal cells i with positive residual R_i = n − 3^c − 5^d. Divide each R_i by any certified square divisor, then remove all powers of 2. Call the resulting odd part m_i. Its odd inert-prime support equals that of R_i. Keep cells with m_i ≡ 1 mod 4. Let B_i ≥ m_i be an integer bound. Empty support is equivalent to being a sum of two squares. The product of the inert-prime contributions to m_i modulo 4 implies that nonempty support has at least two distinct primes.

For each inert prime p, give it a nonnegative rational price w(p), zero off a finite palette W. Give each priced prime an upper capacity C_p for the number of cells with v_p(R_i) odd. For each cell compute d_i as a nonnegative lower bound on the minimum price w(p)+w(q) of a pair of distinct inert primes with pq ≤ B_i. One may discard a candidate pair if exact congruence information rules out at least one of its two odd incidences. If there are no candidate pairs, the cell is already certified and may be counted separately.

Each nonnorm cell admits a pair from its actual odd support. Choosing one pair for every nonnorm cell costs at least the sum of its d_i values. Each priced prime occurs in at most C_p chosen pairs. Thus the total cost is at most C = sum_p w(p) C_p. With d_(j) sorted increasingly, define T = max{t ≤ |H| : sum_{j≤t} d_(j) ≤ C}. There are at most T nonnorms in H, and hence at least |H|−T norms. This accounts for overlapping support without treating odd-prime incidences as independent. All quantities can be checked with integers after clearing denominators.

A simple unit-price computation for a palette with smallest two outside primes L_1,L_2 assigns demand at least one if B_i < L_1 L_2. It assigns demand two if B_i < L_1 times the smallest inert prime, since any pair with an outside prime then exceeds B_i. The thresholds are strict. Taking the minimum over admissible pairs also handles per-cell exclusions and mixed prices.

## Capacities using physical offsets

Write u_i = 3^c+5^d. A target-free capacity for p is the maximum group size among the classes of u_i modulo p. All actual odd incidences lie in one such class. At fixed n one can use the actual class, and refine it with the exact tests u_i ≡ n mod p^e and u_i ≠ n mod p^(e+1) for odd e. If only a partial congruence for n is known, one can bound the exact odd-incidence count by the maximum over its possible residue classes modulo p^(E+1), where E bounds v_p(R_i) for all cells. This can be computed by splitting the occupied offset classes one digit at a time. A row leaving the target class at the step from e to e+1 contributes exactly when e is odd. The search includes an empty child if fewer than p child classes are occupied. At depth E+1, discard classes in which any valuation would exceed the assumed bound E. Impose the known congruence throughout the search.

For a private/shared split that uses no factorization, work on the original set of cells. Set F_i = product_{j≠i}|u_i−u_j| and let D_i be the largest divisor of R_i supported on the primes of F_i. Obtain D_i by repeatedly dividing R_i by its gcd with F_i until the remaining cofactor U_i is coprime to F_i, accumulating the divisors removed. Equal offsets can first be deduplicated when testing existence. The U_i are pairwise coprime. Indeed, a common prime would divide the corresponding offset difference. If D_i is a square, its entire removal preserves odd support, and one may apply the bound to the odd part of U_i. Discard cells where the square test fails for this variant. After removal each remaining prime incidence is private. Using capacity one is valid even if a priced prime was stripped from a different cell. This split is optional and may shrink the subset. It may require large difference products, and this note makes no asymptotic runtime claim.

## Weighted Chebyshev sum and coefficient errors

Let M = |H|, s_i be the size of the actual odd support, and q be the exact P52 polynomial with q(0)=1 and −1/A ≤ q(s) ≤ 0 on the admissible nonzero even support sizes. Then

    sum_i q(s_i) ≥ M − T − T/A.

For nonnegative cell weights h_i, any upper bound U on

    max {sum_{i in J} h_i : J subset H, sum_{i in J} d_i ≤ C}

gives sum_i h_i q(s_i) ≥ sum_i h_i − (1+1/A) U. This uses the actual sign of the lower envelope and avoids recovering signed moments at high precision. In particular M−T≥1 and A>M imply strict positivity.

If also evaluating q via moments, write q(s)=sum_j a_j f_j(s) in the actual moment basis. Given midpoint coefficients b_j and midpoint weighted moments t_j with rigorous error radii δ_j and ε_j, a lower endpoint is

    sum_j b_j t_j − sum_j (|b_j| ε_j + δ_j |t_j| + δ_j ε_j).

The error bound follows by expanding the product of the two interval deviations and applying the triangle inequality. It applies even when the coefficients alternate. The incidence bound above needs neither approximate coefficients nor moments.

## Physical checks

At n=87 the cells (0,0), (0,1), (2,0) yield offsets 2,6,10 and residuals 85,81,77. These are positive and congruent to 1 modulo 4. Use W={3,7}. The two smallest outside primes are 11 and 19, so all cells demand at least one unit. The offsets are distinct modulo each priced prime, giving C≤2 and hence at least one norm without residue factorization. Checking odd parity at 3 gives capacity zero, since the only multiple of 3 is 81=3^4. Capacity at 7 is at most one, giving at least two norms and a minorant sum at least 2−1/A. A direct two-square enumeration checks that exactly two of these residuals are norms.

The height bound and residue capacities alone also apply for every k≥0 to the prescribed targets n=1+102·3^(2k) and cells (2k,0), (2k+2,0), (2k+4,0). Strip the square 3^(2k) to leave 101,93,21. The normalized offsets 1,9,81 have residue multiplicities at most two modulo 3 and at most one modulo 7. Those bounds apply to the normalized odd support because the removed valuations are even. The demands are at least 1,1,2, the last because 21<3·11. Total demand four exceeds the combined capacity three. This family is geometrically spaced. The certificate for its three normalized residuals is a single fixed-size check transported by square scaling.

## Remaining inequality

The criterion proves something at a prescribed n only when the selected subset and prices produce total demand greater than capacity. In particular, a fixed palette gives zero height-only demand at any cell with B_i≥L_1 L_2 when no further pair exclusions apply. A uniform application needs certified cofactor reductions, growing palettes with controlled capacities, or additional per-cell exclusions. No such estimate is established here for all targets or for an infinite arithmetic progression.
