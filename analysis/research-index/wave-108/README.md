# Wave 108 · Direct seven-marker zero-event bound

Both frozen replays matched their published logs byte for byte. The independent implementation also reproduced the selector histogram, every projected slice total and the native two-row control. An instrumented frozen replay matched all four exact upward-rounded scores for each of the 4,232 types. The common score digest is in scope.json.

| Certificate | Overall limsup cap (ppm) | Cap in every fixed mod-216 class (ppm) | Worst classes |
|---|---:|---:|---|
| #1488, actual phase and live count, single-row capacities | 224.242608288273 | 226.930459504061 | 23, 131 |
| **#1491, actual phase and live count, two-row capacities** | **224.241204457099** | **226.929032918468** | **23, 131** |

These bounds apply to the upper limiting proportion of actual integers in \(X<n\le2X\) without \(n=a^2+b^2+3^c+5^d\), with nonnegative integer variables. The fixed-class denominator counts only the integers in that class. The argument supplies no effective finite threshold. The comparison replaces the complete direct score for each winning type. Earlier overlays #1482 and #1484 used #1464's aggregate ledger, and their deductions are outside this calculation. #1488 supplies the selector and single-row regression to #1491. [Pinned #1488](https://github.com/Samsen879/a303656/commit/52a45c62a70c9ea889cac0c9e3dbee2237d4671d) · [Pinned #1491](https://github.com/Samsen879/a303656/commit/8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c)

## Independent calculation

- **Selector.** The split at \(u\bmod9\) and \(u\bmod105\) glues on \(u\bmod3\), using one lift modulo 315 for each compatible pair. The right packet counts use literal inequality masks on the \(105\times5\) box and the left packet counts use the three candidates per shared residue. The five seed primes \(7,19,31,11,71\) give one address per target tuple by CRT. For each low class the dyadic and ternary gates give a sorted list of eligible phases, and the first maximum gets the address. The 114 eligibility lists cover \(216\cdot3{,}220{,}063=695{,}533{,}608\) slice addresses. The floor \(k=1095\) occurs 18,861 times and the histogram has 4,232 distinct \((\phi,k)\) types. There are 579,832,902 slice addresses with two or more maximizing phases before the tie rule. In class 1, directly enumerating the \(315\times5\) grid at targets \((1,0,13,6,26)\) gives the winner \((1,3)\) and exactly 1095 survivors. Selection and counting precede score assignment, so the coverage includes the addresses that used old fallback scores. Histogram SHA-256 is recorded in scope.json. [Pinned #367 selector](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py)
- **Normalization.** From the pinned #166 ledger, divide the certified upper tail product \(1134736/10^6\) by the first ten factors and the paid factors \(73575/73441\) and \(143829/143641\). The ledger pairs 271 with 2971 and 379 with 4159. This reconstructs \(K_7=5599846886281208898725427468173385767431556053/5417061162504744415522843213079608981933593750\). The #1484 upstream tail inequality and #208/#212/#238 transfer are inherited. Wave 108 checked their interface through the frozen selector, common exponent law, unchanged support and envelope. [Pinned #1484](https://github.com/Samsen879/a303656/commit/07fae0785f49e42c7834d71d8e4ace1ab4853c81)
- **Joint capacity.** Tile both actual labels on the componentwise LCM of their exponent orders. For the survivor event with mass \(\rho=k/1575\), each conditional atom satisfies \(\rho w_{ij}\le h_{ij}\) with \(h_{ij}\) the prior joint atom. For every prefix of sorted atoms its posterior mass is at most the sum of the corresponding largest capacities divided by \(\rho\), capped at one. Filling those capacities in order therefore majorizes the posterior and bounds its squared norm. Use two independent draws of the whole posterior exponent pair. Conditional on these draws, integration in each uniform target gives \(p(p-2+I)/(p-1)^2\) for its collision indicator \(I\). All coefficients of the indicator products are positive. For every subset of rows its joint collision event is contained in each of its single- and two-row collision events. This proves the minimum-of-capacities upper bound while allowing dependent row labels. The independent code sums all 127 nonempty subsets using the 21 literal pair histograms per phase, rounds energies upward at \(10^{18}\), takes the minimum with the old valid single-row upper bound and retains the old support floor \(\ell\).
- **Native control.** At seed 566731091 in class 11, an independent reselection gives phase \((0,5)\) with 1,341 live sites. Literal enumeration gives 9,387 surviving labels counted with multiplicity in the \(315\times35\) box for rows 43 and 127. The true marginal collision energies are \(84295/3263547\) and \(262319/29371923\). The true joint energy \(23641/9790641\) exceeds their product. The joint capacity ceiling \(250769/88115769\) is strictly below each single-row capacity ceiling. The ceiling of \(10^{18}V\) decreases from 392539760464490 to 386413895743302.
- **Projection and rounding.** Use \(a=K_7[1+V(1-\ell)/(\ell(1-\ell+V))]\), increasing in \(V\), with the unchanged two-point envelope. The independent implementation evaluates that envelope by its two atoms with exact fractions. All 4,232 actual type scores strictly decrease from #1488's final column to #1491 after upward rounding at \(10^{20}\). The exact all-slice sum is **15596729399831143504219462**, with maximum **73072578252653946490432**. For an overall fraction with denominator \(10^{18}\), divide by \(100\cdot216\cdot3{,}220{,}063\) and take the ceiling. For the fixed-class fraction use \(100\cdot3{,}220{,}063\). [Pinned #1174 envelope](https://github.com/Samsen879/a303656/commit/4cdf769f052c159a84baeed12cc673a5a8f04725) · [Pinned #238 transfer](https://github.com/Samsen879/a303656/commit/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a)

### Direction of the two moment bounds

For the mean-one seven-row variable \(Z\ge\ell\) with \(\mathrm{Var}(Z)\le V\), put \(b=1+V/(1-\ell)\). The quadratic with \(xQ(x)-1=(x-\ell)(x-b)^2/(\ell b^2)\) majorizes \(1/x\) on this support and has positive quadratic coefficient. Its expectation is therefore no greater than the expectation attained by the two-point law on \(\{\ell,b\}\) at the specified variance. This gives the correction used above.

For the #1174 envelope put \(H=7m/4\), \(J=a/m\), \(L=(H-m)/(HJ-1)\) and \(d=\beta/A\). With \(S>0\), \(S\le H\), mean \(m\) and inverse moment at most \(J\), the affine combination \(q(x)\) of \(1,x,1/x\) specified by
\[
x(Ax+\beta)\left(q(x)-\frac1{Ax+\beta}\right)
=\frac{d(H-x)(x-L)^2}{(H+d)(d+L)^2}
\]
is a majorant. The coefficient of \(1/x\) in \(q\) is positive by evaluation at zero. The mean and inverse bound then give the two-atom law on \(\{L,H\}\) as an upper bound on the expectation of \(1/(AS+\beta)\). The envelope \(1-S/(AS+\beta)=1-1/A+\beta/[A(AS+\beta)]\) uses this in the same direction.

## Replay

Run from this directory with Python 3 and NumPy. The default pin and ledger check needs only the standard library.

~~~bash
python3 -I -B check.py
python3 -I -B check.py --full
~~~

All four commands exited 0. Elapsed seconds were 9.427 for #1488, 10.134 for #1491, 14.292 for the independent implementation, 19.537 for the instrumented type-score comparison. The source map identifies exact commit and blob pins. The four original priority chains #367, #356, #693 and #765–774 retain their indexed evidence and scope.
