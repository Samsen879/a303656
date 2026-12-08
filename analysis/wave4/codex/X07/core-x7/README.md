# CORE-X7 · An arbitrary-panel lower bound in one gap

Public integration input `3096d48fc4f3605b919defe41b1cce9f14f14dfb`
includes [#3837](https://github.com/Samsen879/a303656/pull/3837) and
[#3838](https://github.com/Samsen879/a303656/pull/3838). This check uses
a different gap and imposes no size or order restriction on its primes.

**Theorem.** For every integer n strictly between 24,114,532 and
43,046,722 the physical menu has 175 distinct shifts. Any set of odd
primes p ≡ 3 (mod 4) whose divisibility classes together cover every
residual n − s must include at least 13 distinct primes greater than 3.
The bound allows all overlaps and weakens odd valuation to divisibility.

**Proof.** The exponent pairs are exactly 0 ≤ c ≤ 15 and 0 ≤ d ≤ 10.
The greatest shift in the rectangle is 3^15 + 5^10 = 24,114,532.
The least outside is 3^16 + 1 = 43,046,722, since 5^11 + 1 is
larger. The replay checks the one collision
3^1 + 5^2 = 3^3 + 5^0 = 28 among the 176 pairs. All residuals
in the open gap are positive.

Restrict to 1 ≤ c ≤ 15 and a parity e of d for which
5^d differs from n modulo 3. Such a parity always exists.
This grid has 89 distinct shifts in six columns for even d and 75
in five columns for odd d. Prime 3 covers none. If ord_p(3) ≥ 15,
the powers of 3 in any one column are distinct modulo p. Thus p
covers at most one shift per column, giving a budget of six or five
for each such prime. All exceptional inert primes p > 3 divide
3^h − 1 for some 1 ≤ h < 15. Trial division gives the complete
list 7, 11, 23, 547, 3851. The last two also stay within the
per-prime budget by the exact residue-bucket maxima below.

| Parity | Shifts | Columns | Individual maxima at 7, 11, 23, 547, 3851 | Maximum excess with exactly 0, 1, 2, 3 of 7, 11, 23 | Upper bound with 12 primes >3 |
|---|---:|---:|---|---|---:|
| Even | 89 | 6 | 16, 12, 6, 2, 3 | 0, 10, 16, 15 | 88 |
| Odd | 75 | 5 | 14, 9, 7, 3, 2 | 0, 9, 12, 14 | 74 |

For a k-element subset of {7, 11, 23}, take the maximum cardinality
of a union of one residue bucket at each selected prime. Subtract k
times the column count, then maximize across the k-element subsets.
The replay literally evaluates those small set unions. For the odd
grid the three-prime union has at most 29 distinct shifts, one fewer
than the sum of the individual maxima. Add the maximal excess to
12 times the column count. Both caps are strictly below their grid
sizes. ∎

The product of the 13 smallest inert primes greater than 3 is
399,602,080,723,446,974,527 (69 bits). The gap width is 18,932,190.
Thus a CRT sufficient-width guarantee paying the distinct-prime
product cannot succeed on this gap, even before any multiplier
for square vetoes. A modulus larger than the gap can still have one
actual lift in it. The theorem leaves such lifts, other certificate
models, and A303656 itself unresolved. It gives a lower bound and
does not assert that 13 primes suffice.

## Height-uniform reduction for any fixed prime count

**Theorem.** For every integer K ≥ 1 there are effective constants
B(K), N(K) with the following property. Fix any integer n ≥ N(K)
and parity e with 5^e ≢ n (mod 3). Suppose at most K distinct
inert primes greater than 3 cover by divisibility every legal
residual with c ≥ 1 and d ≡ e (mod 2). Then the same panel contains
a subset of primes at most B(K) that covers the entire infinite grid
c ≥ 1, d ≥ 0, d ≡ e (mod 2) by divisibility, at the same target n.
The hypothesis can include zero residuals, which the proof never uses.
The converse restriction from an infinite-grid cover to legal shifts
is immediate. The constants are independent of n and of the prime orders.

**Proof.** Put R_0 = 1 and R_{i+1} = lcm(1, ..., 2K R_i).
Start with empty subset S and L = 1. While a panel prime outside S
has ord_p(3) ≤ 2K L, adjoin it and replace L by the lcm of L and
its order. After i inclusions L divides R_i by induction. Each
adjoined prime divides 3^h − 1 for h ≤ 2K R_K. Thus every such
prime is at most B = 3^(2K R_K). At termination all other primes have
order exceeding 2K L.

Put C = 2K R_K and D = 2 B^K. Take N = 3^C + 5^D + 1,
so every point with 1 ≤ c ≤ C and 0 ≤ d ≤ D is a genuine positive
residual at n ≥ N. Fix a d in this box of parity e. If S misses
one c class modulo L, it misses all c in that class. In the box
the class contains J ≥ floor(C/L) ≥ 2K consecutive progression
indices. Each panel prime outside S sees powers of 3 in the progression
with order ord_p(3)/gcd(ord_p(3), L) > 2K. Its divisibility clause
therefore hits at most ceil(J/(ord_p(3)/gcd(ord_p(3), L))) indices,
strictly fewer than J/(2K) + 1. Together at most K such primes
hit strictly fewer than J/2 + K ≤ J indices. If there are no
outside primes they hit zero. This contradicts coverage.
Consequently S covers every c class for each d of parity e in the
box. In d its joint period, including parity, divides
2 times the product of p − 1 over S, at most D. The box sees
every residue of that period. This proves coverage on the
infinite grid. ∎

This yields a dichotomy for each fixed K at all sufficiently large
heights. Either the bounded-prime grid admits a cover of size at most K
at the given target residue data, or every certificate for the full menu
requires more than K primes greater than 3. In the second case the
product of the first K+1 inert primes greater than 3 is a lower bound
on the necessary distinct-prime product. A sufficient-width test fails
where that bound exceeds the available width. The theorem supplies no
exclusion of bounded-prime covers for arbitrary K, and its thresholds
do not imply a product exceeding the height.

## Replay

```sh
python3 -I analysis/wave4/codex/X07/core-x7/verify.py
```

The verifier factors only 3^h − 1 for h = 1 through 14, reconstructs
176 labels, and checks residue bucket unions for the two parity grids.
It enumerates no target integers.
