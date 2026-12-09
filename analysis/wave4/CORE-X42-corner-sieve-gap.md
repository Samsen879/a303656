# CORE-X42 — The square-root sieve threshold in a legal corner

For a positive physical residual R = n - 3^c - 5^d, write U = R/2^v₂(R).
If U ≡ 1 (mod 4), the number of distinct primes 3 mod 4 having odd
valuation in R is even. If all such primes through Y have been screened,
a nonnorm must have two distinct odd-valuation witnesses p,q > Y, so
U ≥ pq > Y². Thus screening through √U suffices for that row. This also
applies to the X38 even-exponent family, where R ≡ 1 (mod 4) whenever
n ≡ 3 (mod 12). The following construction shows that the need to reach
the square-root scale persists in a growing physical corner on that
same progression, even with the entire menu admitted to the corner.

## Theorem

Fix 0 < β < 1 and ε > 0. There exist arbitrarily large n ≡ 3 (mod 12)
whose entire menu has exactly one row with 0 ≤ R ≤ floor(n^β).
Its exponents are both positive and even. Its residual is R = 5pq,
with distinct primes 7 ≤ p < q, both 3 (mod 4), with p ≡ q (mod 12)
and q/p < 1+ε. Moreover R ≍β n^β. In particular this
row passes every inert screen through n^(β/2-δ) for any fixed δ > 0
once n is large, but it is a nonnorm. The same construction with R = pq
gives n ≡ 11 (mod 12), and p/√R can approach 1. On n ≡ 3 (mod 12),
p/√(R/5) can approach 1.

## Proof

The sum of reciprocals of primes 3 mod 4 diverges. For an elementary
Euler-product proof, let χ be the nonprincipal character modulo 4 and
s > 1. Absolute convergence gives
ζ(s)/L(s,χ) = (1-2^(-s))^(-1) ∏_{p≡3 mod 4} (1+p^(-s))/(1-p^(-s)).
The alternating series for L(s,χ) lies in (0,1], so this ratio is
unbounded as s decreases to 1. If the reciprocals summed finitely,
the logarithms of the product factors would be uniformly summable
(each is O(1/p), uniformly for s > 1), a contradiction. Deleting 3
and partitioning into 7 and 11 modulo 12 leaves at least one class
with divergent reciprocal sum. In that class there must be arbitrarily
large consecutive pairs with q/p < 1+ε, since otherwise the tail would
grow geometrically. Both classes square to 1 modulo 12, hence pq ≡ 1.

Set r = 5pq, or set r = pq for the second progression. Choose an even
c and put T = 3^c with
r^(1/β) ≤ T ≤ K r^(1/β), and T/3 < 5^k < T/2 for some integer k ≥ 0,
where K is independent of r. To see this, log_5 9 is irrational by
unique factorization. The fractional parts of its nonnegative multiples
are dense, by the elementary irrational-rotation theorem. Their
translates of the open interval (log_5 2, log_5 3), taken backwards,
cover the circle. Compactness gives a finite subcover, so after any
starting index an index within a uniformly bounded number of steps
hits that interval. Start at ceil(log_9(r^(1/β))) and take c twice the
resulting index. Taking k = floor(log_5 T) gives the inequalities.

Choose 5^d to be the smallest power of 25 strictly above 2(2T)^β,
so 2(2T)^β < 5^d ≤ 50(2T)^β. Put n = T + 5^d + r and W = floor(n^β).
For large T, T ≤ n < 2T and r ≤ W ≤ (2T)^β. The choice of T also
gives W ≤ (2K)^β r. The target congruence follows from
T ≡ 9 and 5^d ≡ 1 modulo 12.

Check every exponent pair (c',d'), including those outside X38's parity
restrictions. If c' > c then 3^c' ≥ 3T > n. If c' < c and d' ≤ k,
then 3^c' + 5^d' < 5T/6, giving R > T/6 > W for large T.
If c' < c and d' ≥ k+1, then 5^d' > 5T/3 > n for large T.
Finally if c' = c and d' < d, the residual is at least r + (4/5)5^d > W.
If c' = c and d' > d then the residual is at most r - 4·5^d < 0.
Thus R = r at (c,d) is the unique row, with zero also excluded.
The exact valuations at p and q are both one. From q/p < 1+ε and
r comparable to n^β, both witnesses are bounded below by a positive
constant times n^(β/2). This proves the screen assertion. Choosing
pairs with ε tending to zero proves both ratio claims.

## Integer checks

For β = 1/2, take c = 30, d = 12, p = 103, q = 127.
An exact enumeration of 3^c' ≤ n and 5^d' ≤ n gives:

| n | n mod 12 | floor(√n) | only (c',d',R) in the window |
|---:|---:|---:|:---|
| 205891376300679 | 3 | 14348915 | (30,12,65405) |
| 205891376248355 | 11 | 14348915 | (30,12,13081) |

The enumeration checks this window only. The theorem rules out a
pointwise bridge confined to R ≤ n^β with a screen below the
square-root scale there. It leaves rows outside the window available
and gives no full-menu counterexample. The remaining issue is to
force a survivor whose odd part is below the square of its certified
cutoff, or to use arithmetic connecting it with rows outside the window.

X38 reference: https://github.com/Samsen879/a303656/pull/3870
