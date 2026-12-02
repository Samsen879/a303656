# Dyadic phase refinement invisible to the inert rows

For the native 3/5 labels, the upper limiting fraction of ordinary integers in X<n<=2X with no representation as a²+b²+3^c+5^d is at most 623635728/10^12, hence less than 624 per million. This is the overall average, not a bound of 624 per million in every residue class. The largest individual ceiling is 624483936/10^12. The method does not prove density one, exact exception density, indicator correlations, or pointwise representation.

We use the finite inverse moment and infinite tail of [#166](https://github.com/Samsen879/a303656/pull/166), real Gaussian profile of [#208](https://github.com/Samsen879/a303656/pull/208), nonsplit zero transfer of [#212](https://github.com/Samsen879/a303656/pull/212), and conditional variance with negative correction of [#216](https://github.com/Samsen879/a303656/pull/216). Those inherited inputs are distinguished from the new finite calculations.

## Invisible refinement

Write c=c0+2x,d=d0+18y with Haar exponent coordinates x,y. At every inert p>=7 and prime-power depth j, the orders of 9 and 5^18 divide p^(j-1)*(p-1)/2, an odd number. Thus any standard finite dyadic cut on x,y preserves the joint law of the inert rows by product decomposition of the exponent primary coordinates. It also preserves their shared digits, which remain correlated. This argument is after split-coordinate projection; it is false in general if a split row with even order is retained.

On a target slice b mod 216 retain the ternary condition of #216 (eventual remainder a unit at 3 or of valuation exactly two). It depends only on d0. At 2 permit residuals 1,5 mod 8 for odd b and 0,2,4 mod 8 for even b. Residuals 1,5,2 mod 8 have Gaussian norm density 2 at every depth j>=3. For residues 1 or 5, each unit of the class 1 mod 8 has four odd square roots; choose the even coordinate in the required mod-4 class, and allow either coordinate to be even. For residue 2 choose the first odd coordinate and count the four roots for the second. A residual divisible by 4 requires both coordinates even, and normalization gives exactly the lower-depth norm density of its quotient by 4. In particular residuals 4 or 8 mod 64 have density 2 for all j>=6. The eight powers 9^x mod 64 exhaust the class 1 mod 8, so with y mod 8 fixed one can ensure the residual is 4 mod 64 in the coarse class 4, or 8 mod 64 in the coarse class 0, by one choice of x mod 8. The retained mass is at least 1/8 in each admitted phase. Both coarse classes alone are insufficient (e.g. residuals 12 and 24 give zero at depth 5).

On any given slice choose a uniform mixture of k admitted phases. The Gaussian nonsplit profile dominates
```
(k/108) * prod_{7<=p<=y,inert}(1-p^(-2)) * S_y,
```
where S_y is the old-style normalized survival mass of the mixture on just the inert rows. The factor is (k/36)*(1/8)*2*(4/3). No reweighting of the martingale by the dyadic cut is needed because the common factor 1/8 suffices. The product is bounded below by a positive constant, so the Gaussian zero event implies mixture terminal zero. Projection and Jensen leave E(1/S_35801)<=10769/9040. Apply #212's fixed-slice real transfer.

## Correlated mixture atom cap and arithmetic

At an inert prime use a=ord(9), d=ord(5^18), e=gcd(ord(3),2), f=gcd(ord(5),18). In a uniform k-phase mixture, group the phase counts into W_ij by c0 mod e, d0 mod f. The two separate axes have disjoint cosets indexed by these rows and columns; any one pair of separate values in that cell has mass W_ij/(kad). For a target sum each first-axis value determines at most one second-axis value across the entire set of cosets. Summing over an a-element row coset and then interchanging axes proves the cap
```
min( sum_i max_j W_ij/(k*d), sum_j max_i W_ij/(k*a) ).
```
This is at most 1/max(a,d), and applies without assuming independent phase choices. It is the unconditional atom, transferred to the survivor posterior as in #216.

On each slice, try the old mixture, all enlarged phases, the two fixed-c0 submixtures, and the two fixed d0 parity submixtures. Choose the largest certified improvement at cutoff 3 million, based only on the low slice. The gains are directed down from the same baseline coefficient, multiplied by the lower inert normalization 621/250. The upper split factor 946808/10^6, full tail C0, and finite inverse M come from #216. The exact negative variance correction is directed down. Conditional Cauchy–Schwarz and Jensen are unchanged. For all 216 slices the ceilings by (target parity, old count, enlarged count), at scale 10^12, are:
```
(0,9,27) 622751700     (1,9,11) 624483936
(0,2,13) 624177508     (1,9,18) 623030749
(0,9,20) 622886537     (1,2,11) 624483936
```
Each group has 36 slices. Average with equal positive weights. On the same prime cutoff using only old mixtures gives 625672412/10^12, which separates extending the finite tail calculation from improving the phase law. This theorem is for 3/5, not a verified transfer to 7/13.

Run `python3 verify.py` with assertions enabled. It rebuilds all 230,400 low checks, literal atom controls at seven actual primes, 174 mixtures, 106,618 inert rows, both #216 short-cutoff reference gains, and the directed rational ceilings. The all-depth proof is needed; finite checks alone cannot justify the limit.
