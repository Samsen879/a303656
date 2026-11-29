# Infinite shared-phase alignment and a necessary inverse-moment gate

In every one of the 216 low slices of [#216](https://github.com/Samsen879/a303656/pull/216) choose a pair of its original good phases with common c0 and d0 difference Delta even and of 3-adic valuation one. There is a single profinite translation of the second exponent aligning their labels at every prime in C, where
```
C = {p>=7 : p=3 mod4, v3(ord_p(5)) <= 1},
D = {p>=7 : p=3 mod4, v3(ord_p(5)) >= 2}.
```
At every p in D the matched labels are different. The relative densities among inert primes are 7/8 and 1/8. Nevertheless, separation of the matched labels does not furnish the missing joint inverse-moment upper bound in [#218](https://github.com/Samsen879/a303656/pull/218).

Indeed solve 18h=Delta on each primary component of the profinite integers other than 3 (possible also at 2 since Delta is even), and choose h_3=0. This satisfies 18h=Delta modulo ord_p(5) simultaneously on C. For D the congruence cannot hold, as witnessed by its factor 9. Applying it to the first phase makes the second-axis powers agree on C and disagree on D, with identical first-axis powers.

For the density, fix k=v3(p-1)>=2 and m=3^(k-1). Within this layer ord_p(5) has 3-adic valuation at least two iff 5 is not an m-th power mod p. In Q(zeta_(4*3^(k+1)), 5^(1/m)), the Kummer extension has relative degree m by Eisenstein at a prime over 5 of the cyclotomic base, where 5 is unramified. In each of the two base Frobenius classes for p=3 mod4 and exact k, action on mu_m is trivial. One of its m lifts fixes a root of X^m-5, and the other m-1 do not. The [Chebotarev density theorem](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf?sequence=1) gives the absolute prime density as sum_{k>=2}(1-3^(1-k))/(2*3^k)=1/16. Exchange the finite-layer limit with the sum by bounding the omitted layers within p=1 mod3^K and then taking K to infinity. The inert primes have density 1/2.

## What matched separation gives and does not give

Use a common target per prime and one normalized survivor martingale S_i for each phase, as in #218. Let G_y retain only targets in C through y, and U_y be their shared survivor mass normalized using just those rows. Conditional on the labels first, each omitted normalized row has mean one, so E[S_i | G_y]=U_y for both phases. For the intersection I_y of the aligned label-survivor sets, normalized by the single-phase full product, conditional integration gives
```
E[I_y | G_y] = U_y * prod_{p<=y,p in D}(p-2)/(p-1)
             = U_y * (log y)^(-1/16+o(1)).
```
This is a label intersection estimate, not a statement about overlap of the two terminal zero events.

For any t>0 and alpha>0 and on 0<U_y<t, Markov gives P(S_1<=t | G_y)>=1-U_y/t. Jensen on that event, using the bound U_y on its contribution to E[S_2 | G_y], then yields
```
E[1_(S_1<=t)*(t/S_2)^alpha | G_y]
 >= (1-U_y/t)^(1+alpha)*(t/U_y)^alpha.
```
On U_y=0 both phases vanish almost surely. Hence a uniform mixed inverse-moment bound for the full two-phase system necessarily controls E[(t_y/U_y)^alpha] uniformly on the common subsystem: apply the inequality at U_y<=t_y/2 and otherwise bound by 2^alpha. This is a necessary condition, not its negation. Even a separating prime need not have disjoint label spectra: at the actual p=19 on slice 2 the two nine-value supports intersect in {0,3,12,17}, giving cross-atom sum 4/81 despite every matched pair being distinct.

For t_y=6/floor(sqrt(y)) at large y, the #166 tail bound is dominated by t_y. The conditional success bound implies S_i/t_y->0 on terminal zero, and S_i/t_y->infinity on terminal positive. Consequently the terminal common-zero probability of this selected pair equals the limit of the finite rational CRT averages E[1_(S_1<=t_y) t_y/(t_y+S_2)]. Proving this limit zero on each low slice would suffice for real integer density one via [#212](https://github.com/Samsen879/a303656/pull/212). It is not yet proved, and it would not be a pointwise theorem.

Run `python3 verify.py` to check the 216 phase pair choices and the actual small-prime assignment and separation controls. The density is proved analytically, not estimated by those small cases.
