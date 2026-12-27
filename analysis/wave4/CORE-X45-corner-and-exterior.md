# CORE-X45 — Simultaneous corner factorization and exterior witnesses

Fix 0 < β < 1 and ε > 0. There are infinitely many n ≡ 3 (mod 12) with the following properties.

* The unique legal row with residual in [0, floor(n^β)] has positive even exponents (c,d) and residual r = 5pq ≍ n^β. Here p < q are primes congruent to 7 modulo 12 and q/p < 1+ε.
* With K = floor(log log n / (2 log log log n)), all 2K rows (c−i,d) and (c,d−i), 1 ≤ i ≤ K, have distinct assigned inert witnesses of valuation exactly one. The assigned primes are O(K log K) and each is different from 7,p,q.
* A further class comprising asymptotically 1/42² of the entire legal menu has valuation one at 7. The class can be taken to be (c' mod 42,d' mod 42) = (c−1 mod 42,d mod 42).

Thus the near-square-root corner factors coexist at one actual target with an exact obstruction on a positive fraction of its moving exterior. Zero is absent. The other exterior rows remain unresolved.

## Physical interval

By irrationality of log_5 9 and density of irrational rotations, take arbitrarily large even c with T = 3^c and T/3 < 5^k < T/2 for some integer k. Choose 5^d as the least power of 25 above 2(2T)^β. For every integer 1 ≤ r ≤ T^β set n = T + 5^d + r. For large T we have T ≤ n < 2T and n/T → 1 uniformly over the interval.

Write W = floor(n^β). If c' > c then 3^c' ≥ 3T > n. If c' < c and d' ≤ k, the sum of the powers is at most T/3 + 5^k < 5T/6, so the residual exceeds W. If d' ≥ k+1 then 5^d' > 5T/3 > n for large T. For c' = c and d' < d, the residual is at least r + (4/5)5^d > W. For c' = c and d' > d it is at most r − 4·5^d < 0. At (c,d) the residual is r ≤ W. In particular the legal menu is exactly the rectangle 0 ≤ c' < c, 0 ≤ d' ≤ k and the row segment c'=c, 0 ≤ d' ≤ d.

## Congruences for the exterior

Let L = floor(log log T / log log log T), so eventually K ≤ L and c,d > L. For the 2L axis displacements, the exterior residuals have the form r + Δ, with Δ respectively equal to 3^(c−i)(3^i−1) or 5^(d−i)(5^i−1). Assign a different inert prime ℓ > 7 to each, avoiding divisibility of Δ. Each number 3^i−1 or 5^i−1 has at most L log 5 / log 7 distinct prime divisors exceeding 7. Therefore a common pool of the first 4L inert primes exceeding 7 permits a greedy assignment, even at the last step. By the prime number theorem in the fixed progression 3 modulo 4, the pool maximum is O(L log L). Impose r ≡ ℓ−Δ (mod ℓ²), a unit class that forces valuation exactly one.

Separately impose r ≡ 7−(T−3^(c−1)) (mod 49). This is a unit class since T−3^(c−1)=2·3^(c−1). Euler's theorem modulo 49 gives the same residual modulo 49 at every pair (c',d') ≡ (c−1,d) (mod 42), hence valuation one. The counts in the rectangular part of the physical menu give the stated 1/42² fraction, since c,k,d all grow on the order of log T and the row segment has only O(log T) entries.

## Selecting the corner primes at the same height

Let M = 12·49·∏ℓ². Then log M = O(L log L) = O(log log T). The exterior congruences specify unit classes for r at all prime powers dividing M/12. Use CRT to specify p ≡ q ≡ 7 (mod 12), p ≡ 1 (mod M/12), and q ≡ 5^(-1) r (mod M/12), interpreting r here as the combined exterior residue class. Both prescribed classes modulo M are reduced.

Put x = T^(β/2)/5 and choose 0 < η < min(ε,1/2). Take p in (x,(1+η/3)x) and q in ((1+2η/3)x,(1+η)x) in their assigned classes. This is unconditional by the Siegel–Walfisz theorem, the prime number theorem uniform for moduli bounded by a fixed power of log x. Here M lies in that range. Indeed the main term in each interval is ≫η x/(φ(M) log x), and the uniform error with any sufficiently large fixed log-power saving is smaller for all large T. This step allows the CRT classes to depend on the actual exponents c,d and gives both primes at the required scale.

Now r=5pq is in the exterior class, has distinct valuation-one corner witnesses, and satisfies T^β/5 < r < (1+η)^2 T^β/5 < T^β. The ratio bound holds by the disjoint intervals. Since T ≡ 9, 5^d ≡ 1, and r ≡ 5 (mod 12), n ≡ 3 (mod 12). The assigned primes are smaller than p,q for large T.

In fact the corner primes cannot witness any of the 2L axis rows. Divisibility of r+Δ by either would require divisibility of 3^i−1 or 5^i−1 by that prime. These factors are at most 5^L = T^o(1), while p,q ≍ T^(β/2). Thus the exterior axis valuations are independent of simple reuse of the corner primes, while all valuations occur at the same n.

Extending the private-prime assignment by this argument to the entire rectangle is beyond its height range. Even one different prime square per rectangle row would make the modulus at least exp(Ω((log T)^2 log log T)); the uniform prime theorem used here supplies the joint lift for polylogarithmic moduli. This comparison does not rule out compressed covers or primes at specially selected larger moduli.

Prior corner result: https://github.com/Samsen879/a303656/pull/3872
