# CORE-X154 — Negative discrepancy on a complete fixed block

For P53's corrected comparison, the bound
`integral_I (Dtilde(t)_-)^2 dt/t <= (Ctilde W/2)^2 log(b/a)`
for each short log block I=[a,b) is false. In fact, on a symbolic CRT family in the primary progression, the ratio of the two sides tends to infinity for I=[31,37). This includes the exact balanced k=0 weight, every fixed fitting canonical palette prefix asymptotically, and growing fitting prefixes whose primes are all at most the CRT cutoff. The global P53-CE bound remains open.

## Family and weights

Fix P53's canonical sparse inert palette p_j>2^(j+10). For integer y>=37, set M=120120 times the product of primes 17<=p<=y. Choose the unique n in [M,2M) with n=5775 mod 9240, n=1 mod 13 and the following residues at those primes:

- n=4 at 29, n=2 at 31.
- n=0 at primes 61 mod 120 and at canonical palette primes.
- n=1 at all other primes.

No cases overlap because the palette is inert and p_1>2048. These conditions are compatible by CRT, and log n <= log(240240)+y log y. For any fitting prefix with all its primes <=y, every new partial matching is empty: -1 is nonsquare at each inert palette prime, while both powers are unit squares. The matrix modulo 13 is uniform, since the six phase sums are 8,10,2,4,0,2. Thus the exact weights are a product of the two triangular weights, constant within each coordinate block of a phase period. If C=floor(log_9(n/4)) and D=floor(log_25(n/4)), the actual index lengths I_9 and I_25 are at least C/2 and D/2. The weights in each coordinate are nonincreasing, at most one, with sum exactly half the index length.

For a bounded periodic sequence of mean zero and period P, absolute partial sums are at most P times its supremum norm. Summation by parts against either coordinate weight therefore gives normalized error at most 2P/I_b times the supremum norm. Apply this first in one coordinate and then the other. The normalized actual mass divisible by a fixed p equals the exact product-orbit collision fraction plus O_p(1/log n), uniformly over the stated prefixes. This is an estimate on each n in the family at its true exponent ranges.

## Complete signed prefix on [31,37)

Only 1,17,19,23,29,31 contribute through cutoffs 31<=t<37; every other integer through 36 has a prime factor at most 13. No additional prime in the corrected filter is this small. The table gives the exact pair counts, with orders and the size of the distinct set of unit squares.

| p | n mod p | ord(9) | ord(25) | Orbit hits | Unit-square set size | Hits in square sets |
|---|---|---|---|---|---|---|
| 17 | 1 | 8 | 8 | 3 | 8 | 3 |
| 19 | 1 | 9 | 9 | 4 | 9 | 4 |
| 23 | 1 | 11 | 11 | 5 | 11 | 5 |
| 29 | 4 | 14 | 7 | 2 | 14 | 6 |
| 31 | 2 | 15 | 3 | 3 | 15 | 7 |

Independent finite checks: cycle each base starting at 1 and count set intersections with the translated other orbit. Separately enumerate exponent pairs on a square of side lcm(p-1,6) and enumerate the ordered nonzero units x,y directly. The respective hit counts in the second method are (108,16,180,144,60) in the exponent squares and (12,16,20,24,28) in the unit squares. Every unit square has two roots, giving the same densities.

The signs at 29 and 31 are respectively plus and minus. The complete corrected discrepancy on the block is consequently
`Dtilde(t)/W = -1/98 - 8/225 + O(1/log n) = -1009/22050 + O(1/log n)`.
For example, the 31 contribution is -(3/45-7/225). The error comes solely from the true triangular windows.

## Why the corrected scale tends to zero

Use the P53 product: in the factorization Ctilde=L_Q product(1+h_p), deleting a split prime replaces its harmonic factor by 1-1/p and removes its h_p factor. For p not dividing n, the sum of |h_p| is bounded by sum_{p>=17}4/p^2. The canonical palette's reciprocal sum is finite, so whether or not those inert primes are removed, their contribution is bounded above uniformly. All remaining p|n except the forced 61 mod120 primes lie above y and contribute at most exp(2 sum_{p|n,p>y} 1/(p-1)). This is bounded uniformly, since the sum is at most log(n)/((y-1) log y). The forced primes 61 mod120 contribute product_{p<=y,p=61 mod120}(1-1/p), which tends to zero by the fixed-progression prime theorem used in P53. Thus Ctilde tends to zero uniformly in the prefixes under consideration.

The unscaled block energy divided by W^2 tends to (1009/22050)^2 log(37/31). In contrast, its contribution divided by Ctilde^2 W^2 log n tends to zero by P53's lower bound Ctilde >= (29 C_*/60)(log n)^(-1/60). This falsifies blockwise allocation in proportion to log length, while leaving global budgeting open.

## Complementary divisors at reflected cutoffs

Let P_n(t) be the signed actual prefix and T_n its total. On [n/36,n/32], the complementary cutoff m/t lies strictly in (31,37) for every cell with m>=36n/37. Complementation preserves chi_4 because every retained m is 5 mod 8. Thus the contribution of each such cell to P_n(t) is its total minus its prefix through 31; the strict and weak endpoint conventions agree because there are no supported divisors in (31,37).

The exceptional cells have 9^i>n/74 or 25^j>n/74, hence belong to a bounded number of terminal coordinate levels and have weight O(W/log n). Any of their complementary cutoffs is still at most 36, so the error in the aggregate reflection identity is O(W/log n), even if their total divisor counts are large. Uniformly on [n/36,n/32] this gives
`P_n(t) = T_n - W(1+3/64-4/81-5/121+2/98-3/45) + O(W/log n)`.
The reflected block depends on the actual complete mass T_n. Complementation supplies no upper bound for that mass and does not extend the short-block obstruction to P53-CE.

This is an intermediate for A303656. No target scan or counterexample certificate is involved.
