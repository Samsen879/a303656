# CORE-X99 · The physical frontier and all 11-adic depths

A303656 remains unresolved. Use the original depth-one [X93](https://github.com/Samsen879/a303656/pull/3919) targets and [X96](https://github.com/Samsen879/a303656/pull/3923) phase selection. Put B=44207, N=9^x+B, L=28830, H=17298, A=1−9^(−L). For any admissible d0, select d=d0+hH by A−ε<5^d/9^x<A−ε/2, with 0<ε<min(A/4,4·9^(−L)). Then d≡3 mod 6 and the selected residual has v3=v31=2 for all sufficiently large x.

## The entire even-c, odd-d frontier at the same target

The maximal legal cells under coordinatewise comparison are exactly (2(x−L),d), (2(x−1),d−2), and (2x,5). Indeed 25(A−ε)>1 so d+2 is globally illegal for large x. On column d the largest even c is 2(x−L), by the X93 residual bound. For all lower odd columns and c≤2(x−1), the cell (2(x−1),d−2) dominates and is legal because 1/9+1/25<1. No c>2x is legal and the largest odd column on c=2x is 5, since 5^5<B<5^7. All three displayed cells are incomparable and their residuals are 2 mod 8. At the middle cell, d−2≡1 mod 6 and N≡8 mod 9, so the residual is 3 mod 9. The last has residual 41082≡6 mod 9. Both have v3=1 uniformly.

## Exact 11-adic partition

Write Kx=9^x−9^(x−L)+B. Then Kx≡9 mod 11 since ord_11(9)=5 divides L. For k≥1, ord_(11^k)(5)=5·11^(k−1) by LTE since 5^5−1=3124=11·284. In this cyclic subgroup exactly 11^(k−1) elements reduce to 9 mod 11, hence these are all its lifts. Because H is coprime to 5·11^(k−1), for fixed x, divisibility of Kx−5^(d0+hH) by 11^k singles out one h class modulo 5·11^(k−1). The classes are nested with k.

For any exponent progression split x further modulo φ(11^k); then Kx is fixed modulo 11^k. Each resulting x class has irrational rotation x log_5(9) modulo 5·11^(k−1)H, so the selected columns split equally among the h classes modulo 5·11^(k−1). Conditional on selection, the relative density for v11≥k is 1/(5·11^(k−1)) in every original progression. Consequently v11=0 has density 4/5 and each exact r≥1 has density 2/11^r. The relative density at which 11 has odd valuation and the other two corners have their uniform obstructions is 11/60. The infinite sum follows by bounding its tail by the density of v11≥k, which tends to zero.

## Rational Gaussian formulas on the even-valuation phases

Fix an exponent progression and any compatible congruence class for x and h specifying v11=0 or a finite positive even valuation. Write T=3^x and Z=5^d. The points (T,Z) on this phase are Zariski dense: every open subinterval of (A−ε,A−ε/2) contains Z/T² for arbitrarily large points by the same rotation. If a nonzero polynomial F(T,Z) vanished at all such points, divide by T^w for the maximum weight w=i+2j over its nonzero T^i Z^j coefficients. Passing to arbitrarily large points with any prescribed limiting ratio in the interval forces the nonzero polynomial formed by its weight-w coefficients in Z/T² to vanish on that interval, a contradiction.

Thus no finite family of pairs of rational functions in T,Z with rational coefficients gives Gaussian coordinates throughout that phase. For such a family, take the product of the cleared numerators of f²+g²−(AT²+B−Z). Each factor is nonzero because AT²+B−Z is negative on an open real region away from the poles, whereas f²+g² is nonnegative there. The product would vanish on the dense set.

The density concerns selected targets inside every progression of x, with N=9^x+B. The Pareto frontier leaves interior cells and other parities open. The rational-function obstruction leaves arithmetic selectors and norm existence on the even-valuation phases open.
