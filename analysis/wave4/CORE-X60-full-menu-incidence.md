# CORE-X60 — Large prime incidence on the full legal menu

This note extends the mixed lifts of [#3883](https://github.com/Samsen879/a303656/pull/3883) and addresses repeated divisibility between arbitrary legal pairs, beyond the rectangle probes of [#3888](https://github.com/Samsen879/a303656/pull/3888).

## Counting all repeated incidences in an interval

Write S(c,d) = 3^c + 5^d and R_n(c,d) = n − S(c,d). For targets n ≤ X, put H = log X. Take any interval of targets up to X and restrict to one congruence class modulo M. Write K for the number of targets in the resulting progression segment. Take Y ≥ 7 and assume every prime divisor of M is at most Y. For each n in the segment let B_Y(n) count triples (p,u,v), with p > Y prime and {u,v} an unordered pair of distinct legal shift values at n, such that p divides both residuals. Then

    sum_n B_Y(n) ≪ (H^5 / log Y) (K/Y + 1).

All legal exponents lie in 0 ≤ c ≤ floor(log_3 X), 0 ≤ d ≤ floor(log_5 X). A collision between distinct shifts u,v requires p | (u−v). Both shifts are at most X, so there are at most H/log Y prime divisors above Y. Each divides both residuals only when n ≡ u mod p, a condition on at most K/p+1 terms because p is coprime to M. There are O(H^4) unordered pairs of distinct shifts. Legality restrictions only remove terms. A zero residual gives an immediate representation, and can be counted as divisible here. It is absent for odd n.

Equal shifts must be treated separately. If 3^a+5^b=3^c+5^d with a>c, then d>b, and

    3^c(3^(a−c)−1) = 5^b(5^(d−b)−1).

Lifting the exponent gives c ≤ 1+log_3(d−b) and b ≤ 1+log_5(a−c). For the second inequality use ord_5(3)=4 and v_5(3^4−1)=1. Each member of a duplicated pair therefore lies in one of two strips of width O(log H) next to the exponent axes. Only O(H log H) rows in the full box can belong to such a pair. In particular an interior row with both exponents bigger than these bounds has a unique shift over the entire physical menu.

## Fixed-target eliminant

For three legal pairs (c_i,d_i) and q = p^k with p≥7, if q divides all three residuals, put c_* = min_i c_i and d_* = min_i d_i. Eliminating n and removing factors that are units modulo q gives

    q | det [ 1, 3^(c_i−c_*), 5^(d_i−d_*) ]_(i=1,2,3).

This applies to distant physical hits as well. The depth k can be the smallest of the three exact valuations. For a pair in the same c or d coordinate, the corresponding multiplicative order modulo q divides the nonzero exponent gap on the other axis.

Here is a uniform incidence bound at one target. If q≥15^4, take B=floor(log(q)/(4 log 15)) and partition the exponent box into squares of B consecutive integer values per axis. Each cell contains at most 3+floor(log_3 B) hits of q. Equal c or equal d among two hits would force q to divide 5^j−1 or 3^j−1 with 0<j<B, which is smaller than q. Every normalized triple determinant has absolute value at most 6·15^B<q. It consequently vanishes as an integer. The points with coordinates (3^c,5^d) in a cell are therefore collinear. If there are m≥3 hits, order them by increasing c. For 2≤j<m, collinearity gives
       
    (3^c_j−3^c_1)/(3^c_(j+1)−3^c_j)
      = (5^d_j−5^d_1)/(5^d_(j+1)−5^d_j).

The 3-adic valuation on the left is c_1−c_j. On the right, each nonzero difference of 5-powers has 3-adic valuation between 0 and 1+floor(log_3 B). Indeed 5^t−1 is a 3-unit for odd t, and v_3(5^(2s)−1)=1+v_3(s) by lifting the exponent. Thus c_j−c_1 ≤ 1+floor(log_3 B), bounding the number of intermediate c values. In particular q≥n^epsilon gives O_epsilon(log log n) hits at a fixed n for fixed epsilon>0. This bound also applies after restricting to exact odd valuations.

For a positive residual the budget sum_p v_p(R) log p = log R holds at each pair, where the sum runs over all primes. For example the number of distinct exact odd-valuation primes p>Y there is at most log R/log Y, even when some of them divide other residuals.

## Consequences for the actual mixed lifts

Use the interval, parity condition and any fixed allowed mixed assignment of #3883, with top endpoint X = T+5^d+T^beta/2 and H = log X. Its progression has M = H^O(1), prime factors at most max(3,C log log T), and K ≫ T^beta/M uniformly in the assignment. Its full physical menu has no zero, since n is odd. The estimates below concern each actual n in the progression and hold uniformly over the allowed choices of assignment.

* With Y=H^5, all but O(K/log H) lifts have B_Y(n)=0 for sufficiently large T. At any such lift, a prime above H^5 can obstruct only one distinct residual in the entire legal menu, regardless of which exact odd valuation it has. If that residual is attached to a unique shift, the prime can obstruct only that exponent pair.
* Fix 0<delta<1 and set Y=H^(3+delta). All but an O_delta(H^(−delta/2)/log H) fraction of lifts satisfy B_Y(n) ≤ H^(2−delta/2), by the first estimate and Markov's inequality. At most 2 B_Y(n) distinct shifts can then share any prime above Y with a different legal shift. The survivor grid of #3883 has H^(2−o(1)) legal rows. Remove the O(H log H) rows possibly having a duplicate shift, and the at most 2 B_Y(n) shifts involved in any observed collision. This leaves H^(2−o(1)) survivors at which any prime above Y is private across the full menu. If a completion covers those rows using exact odd inert witnesses above Y, it needs H^(2−o(1)) distinct primes. This conclusion follows from arithmetic at the actual targets, independently of the modulus one might use to try to prescribe the witnesses.

The estimates exclude completion by high-prime reuse on these growing subfamilies. They leave open private high witnesses and witnesses between the initial screen and Y. Thus they give neither a norm on those survivors nor a full-menu counterexample.
