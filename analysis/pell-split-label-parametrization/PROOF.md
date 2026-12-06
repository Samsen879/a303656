# Complete parametrization of split shifts and finiteness of the original-label intersection

[The split-factor reflection theorem, #3557 fixed head](https://github.com/Samsen879/a303656/commit/54b1bdd24365654e7fa53b13f489f51fc65e0533) applies to the integral s>32 for which 15(s−4)(s−32) is a square. Put x=s−18. Since a square divisible by 15 has square root divisible by 15, this test is equivalent to x²−15z²=196 with integer z≥0.

## Three seeds, no omissions or duplicates

Let λ=4+√15 and α=x+z√15. Its conjugate is 196/α, and α≥14. Multiply by the unique λ^(−j) taking α to [14,14λ). This preserves the norm and integral coefficients. In that interval x=(α+196/α)/2 lies in [14,56), and z=(α−196/α)/(2√15) lies in [0,14). Exact checking of x²−15z²=196 in this small rectangle gives only (14,0), (16,2), (34,8), all of which satisfy the normalizing interval. Every nonnegative-z solution therefore comes from one seed by j≥0 iterations of (x,z)↦(4x+15z,x+4z). Conversely those iterates all solve the norm equation, and unique normalization prohibits duplication. Use s=x+18 and discard the seed value s=32. The corresponding scalar recurrence is s_(j+2)=8s_(j+1)−s_j−108.

## Finite intersection with 3^a+5^b

For one seed let A=x₀+z₀√15 and A'=x₀−z₀√15. The original-label condition is
Aλ^j + A'λ^(−j) − 2·3^a − 2·5^b + 36 = 0.
Choose an inclusion-minimal vanishing subsum containing the first term. Such a choice exists because the full sum vanishes. No proper nonempty subset of this subsum sums to zero: if the subset omitted the first term, deleting it would contradict minimality. Divide the remaining terms by the negative of the first term. For each of the finitely many term sets the resulting equation has right side 1 and all coefficients fixed, with variable ratios in a finite-rank subgroup of the multiplicative torus (each ratio is a fixed constant times a product of powers of λ, 3 and 5). No nonempty proper subsum of its left side vanishes. The [Evertse–Schlickewei–Schmidt theorem](https://annals.math.princeton.edu/2002/155-3/p04) gives only finitely many such ratio tuples.

Any one surviving ratio determines at most one j. For the conjugate or constant term this follows from λ^(−2j) or λ^(−j) and λ>1. For a power of 3 or 5, equality of the ratio for two distinct j would give a rational nonzero power of λ; conjugation sends that power to its inverse, impossible. For each fixed j, only finitely many a,b≥0 can sum to s. Thus the split-label intersection is finite. This proof gives no effective height bound and does not establish its complete membership.

## Exact bounded scan

At least one summand of s=3^a+5^b is ≥s/2. It must be the largest power of its base strictly below s, since the next power is greater than s. Check each of the two possible complements. The included standard-library scan verifies the seed rectangle and checks all 33,474 split shifts with 32<s≤10^10000; exactly 34,52,754 are labels in that range. This is a finite computation, not a proof of completeness beyond the stated bound.

Run `python3 -I -O -B replay.py`.
