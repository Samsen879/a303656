# A303656 independent audit, Wave 287

The marked-exponent argument supplies the missing complete \(B_Q\) estimate at \(s=65\) for the fixed P1 modulus. The four-prime and ten-prime upper ceilings are respectively **1,635,120,103** and **1,577,360,025** at scale \(10^{-24}\). The four-prime certificate alone gives a strict **224.202272783652 ppm** bound via plain split 5. The verified ten-prime input, transported through the separate Wave 286 split-17 estimate, gives strict **224.202242748242 ppm**. The bounds are for every real \(X\ge2^{2^{65}}\) and use the actual integer count in \((X,2X]\). [Frozen P1 window](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab) · [Wave 286 weighted split-17 audit](../wave-286/README.md)

## Conditional exponent clock

The exact stationary collision space consists of four independent whole-exponent addresses, one for each base on each side of the collision. A whole address uses the eventual period at the full modulus. Thus even with a nonunit base at part of the modulus the first-power image of the address is uniform in the projected address. For \(p>Z\) with \(p\nmid Q\), reveal the four first-power addresses modulo the two orders at \(p\), and keep only the successful collisions, with their original mass \(\rho(p)\). Reveal the other three full addresses. The unrevealed base-3 address, conditioned on its class modulo \(a=\operatorname{ord}_p(3)\), is uniform on that class in its full period. Its image at the cofactor modulus \(m\) runs uniformly through a coset with \(k/\gcd(a,k)\) elements for \(k=\operatorname{ord}_m(3)\). At most one value solves the collision at \(m\). Dropping the extra conditions at the higher powers of \(p\) gives
\[
\rho(p^\nu m)\le \rho(p)\frac{\gcd(a,k)}{k}
\qquad(\nu\ge1,\ (m,pP_0)=1).
\]
Here \(P_0\) contains 2 and the frozen inert primes through 35801, so base 3 is a unit at \(m\). The fixed base-5 addresses may include a nonunit 5-component and any retained depths. There is no assumption that the values at \(p\) and \(m\) are independent. The checker constructs eventual cycles from their true preperiods. It confirms \(\rho(325)=1/160=\rho(13)/20\) and 36 exact first- or second-power mixed controls.

For the \(3/p\) term in the original \(\rho(p)\) estimate one must retain its old bound, rather than replace the entire cofactor cost indiscriminately. Write \(\rho(p)\le A+B+C\), where \(C=3/p\) and \(A,B\) are the old diagonal and subgroup terms. Put \(D=\gcd(a,k)/k\). The full collision is also bounded by \(1/k\), so
\[
\min(D(A+B+C),1/k)\le D(A+B)+\min(C,1/k).
\]
The first two terms use the new cofactor envelope. The last uses the previous cofactor-minimum bound and costs at most the inherited \(9/Z\). The sum in the \(p\)-tower contributes \(1/(p-1)\). This covers multiple omitted primes by a positive union. If every prime in a conductor is retained but a power is too deep, the complete old retained-power union applies, including primes first added by either order LCM. [P1 stationary and retained-power interfaces](sources/GLOBAL_ENERGY_AND_TAUBERIAN.md) · [Old cofactor and baseline](sources/COFACTOR_SELF_CONTAINED.md)

## Cofactor layers and directed Pack/Abel comparison

In the cofactor layer \(k/\gcd(a,k)\le n\), each \(m\) divides one of \(3^{aj}-1\) with \(1\le j\le n\). A single integer containing the layer is obtained from this LCM by adjoining all of \(P_0\) and all marked split primes. Its logarithm is at most
\[
a\log 3\, S_\varphi(n)+n+400000
\le \tfrac{11}{10}aS_\varphi(n).
\]
The product of the cyclotomic polynomials in \(3^a\) bounds the LCM. For each factor, the difference between its logarithm and \(a\varphi(j)\log3\) is at most \(\sum_{d\ge1}|\log(1-3^{-ad})|\le1\). The sieve gives just 25,855 bits for the adjoined product with all ten marks. Since \(a>H_3=53000^2\) and \(S_\varphi(n)\ge n\), the rational \(11/10\) upper bound has slack. The containing integer includes \(3^a-1\), so its double logarithm exceeds \(\log a>21\). The public totient bound therefore gives reciprocal-divisor mass at most \((891/3700)(\log a+\log S_\varphi(n)+1/10)+3/185\) after dividing by the old low Euler factor \(>37/5\). This uses \(\log(11/10)<1/10\) and \(2.51/21<0.12\). [Explicit totient bound, Theorem 16](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)

For a marked split prime \(s\) with order \(d_s\), absence of \(s\) is guaranteed when \(n<d_s/\gcd(d_s,p-1)\). Indeed its presence requires \(d_s\mid aj\), and \(a\mid p-1\). Divide the reciprocal-divisor bound by \(s/(s-1)\) for each proven absence. The actual coincidence of the exclusions matters. Both replays construct the product of exclusion factors on each reduced marked-prime class and then decompose by its positive superlevel sets, before using the cardinalities of those sets. The lcms of the marked orders are exactly 336 and 5040 and the corresponding \(\varphi\) values are 96 and 1152. The checker independently reads each exact split-prime order. At \(n>N\) with \(N\) at least the largest marked order, all masks equal one. The positive layer weights are \(1/[n(n+1)]\) by telescoping. The analytic tail there uses \(S_\varphi(n)\le n^2\) and
\[
\sum_{n>N}\frac{\log n}{n(n+1)}
\le\int_{N+1}^\infty\frac{\log t}{t^2}\,dt
=\frac{\log(N+1)+1}{N+1}.
\]

For a positive superlevel set of \(s\) reduced classes, the explicit theta theorem applies at these two moduli with error \(x/(840\log x)\) *per class* and threshold at most \(8\cdot10^9<Z\). Thus the lower and upper slopes are \(\ell=s(1/\varphi(M)-1/(840\log Z))\) and \(u=s(1/\varphi(M)+1/(840\log Z))\). Both are positive. The complete set uses the established ordinary prime slopes. For a subset of the marked primes of log-mass at most \(q\), the log-mass below \(x\ge Z\) is bounded by \(\min(q,ux-\ell Z)\). Abel summation includes the lower endpoint \(-\theta_{\mathcal S}(Z)\) before making that comparison. Extending the positive comparison down to \(\ell Z/u\) and integrating against \(dx/x^2\) yields \(u\log(1+q/(\ell Z))\) for the sum with weight \(\log p/p\). For the weight \(1/(p-1)\), multiply by \(Z/((Z-1)\log Z)\). This proves the proposed reciprocal CDF and its derivative in \(q\). [BMOR theorem 1.2 and bounds (1.10), (1.11)](https://arxiv.org/pdf/1802.00085)

Each positive set inherits the full P1 log-mass bounds for the base orders and the joint order. For the \(3\)-order coefficient \(\log a\), the diagonal kernel separates as \((A\log u_3+B)/u_3\) times \(1/u_5\). For the other kernel, first use \(\log a\le\log\max(a,b)\); the resulting kernel separates as \((A\log m+B)/m^{2/3}\) times \(h^{-2/3}\). Every factor is positive and decreasing on the effective order range. Integrating its negative derivative and applying Tonelli bounds the joint CDF by the minimum of the two marginal bounds, with no assumption on order correlation. Inverting those two bounds yields the supplied quantiles and the common \(q\)-measure above.

The directed finite mesh evaluates each decreasing kernel at the left endpoint using downward roots and upward logarithms, with exact positive coefficient rounding. The initial integration interval is bounded by the \(q=0\) kernel, and the far tail drops the positive retained shifts and uses \(\ell Z+q\ge q\). Its diagonal power is \(q^{-1}\) and its subgroup power is \(q^{-7/9}\) before the additional \(dq/q\). Integrating these powers and their log terms gives the exact far corrections \(A/2\) and \(A/(2\cdot 7/9)\) used by the replays.

| Positive cofactor calculation | Supplied upper ceiling at \(10^{-24}\) | Independent upper ceiling at \(10^{-24}\) |
|---|---:|---:|
| Clock only | 1,775,869,296 on the supplied mesh without marks | 1,775,069,970 |
| Clock and four exclusions | 1,635,120,103 | 1,634,410,760 |
| Clock and ten exclusions | 1,577,360,025 | 1,577,614,992 |

The exact supplied four- and ten-prime results reproduce the two quoted meshes. The independent implementation uses fixed-point atanh logarithms, Newton integer cube roots, descending superlevel accumulation, different subdivisions, and simpler left rectangles for the density. The independent four-prime bound is slightly stronger than the supplied bound. The finer supplied ten-prime bound is used below. Both methods include the retained-power payment and \(9/Z\) without a discount. [Supplied receipt](receipts/candidate.txt) · [Independent receipt](receipts/independent_tail.txt)

## Transport to real windows

Freeze \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) with \(Z=35\cdot2^{58}\), \(H_3=53000^2\), \(H_5=1000^2\); the original nonsplit signed core is \(Q_I=216\prod_{p\mid Q,\ p\ge7,\ p\equiv3\ (4)}p\). Retained depths at 5 and 17 are 27 and 15, and the lifted signed moduli \(5Q_I\) and \(8\cdot5\cdot17Q_I\) divide \(Q\). The actual target weight periods are bounded by \(5m_0\) for the split-5 routes and \(680m_0\) for split 17. The enlarged endpoint reserve and full \(\log Q\) inequality are maintained. The old low charge, AP comparator, full finite-prefix collision, complete signed bands, adaptive head and repeated-label diagonal all remain in the ledger.

The finite label multiset is fixed at \(X\), keeping multiplicities through both endpoint calculations. The duplicate \(3+25=27+1=28\) is an explicit control. A pair of different values \(s<t\) is evaluated at \(X-t,2X-t\), a span of exactly \(X\). As \(t\) is an integer, the total shifted interval count equals the original \(\lfloor2X\rfloor-\lfloor X\rfloor\), although its AP residue distribution can translate. Both endpoint errors are charged. The equal-valued pair term uses the inherited diagonal estimate. The clipped signed test is projected at its own lifted modulus and the two-disk bound covers both endpoints. For \(X=m+\tau\), the exact denominator is \(m+\lfloor2\tau\rfloor\), differing from \(X\) by at most \(1/2\). Each engine retains the two physical reserve ticks and rounds the unrounded aggregate only once. The checks at \(2^{2^{65}}\) use the certified \(\log Z\ge40\), \(Z>2^{57}\) and \(Z\ge3^{31}\) domain. As \(X\) grows, freeze the certified signed-band bounds and use the inherited monotone error envelopes for the same parameters. [Weighted raw interface](https://github.com/Samsen879/a303656/tree/538f323a0cb45a67421905ebdae3b4b61383e5e6) · [Signed band interface](sources/THREE_HALVES_BAND_INTERFACE.md)

| Complete-tail input at scale \(10^{-24}\) | Weighting route | Verified added ticks | Strict ppm cap |
|---:|---|---:|---:|
| 1,635,120,103 | Split 5 | 687,777,242 | 224.202272783652 |
| 1,635,120,103 | Split 5, parity branch | 673,353,662 | 224.202258360072 |
| 1,635,120,103 | Split 17 with its original split-5 component | 664,809,860 | 224.202249816270 |
| 1,577,360,025 | Split 5 | 680,135,282 | 224.202265141692 |
| 1,577,360,025 | Split 5, parity branch | 665,711,701 | 224.202250718111 |
| 1,577,360,025 | Split 17 with its original split-5 component | 657,741,832 | **224.202242748242** |

The plain four-prime split-5 result has a 7,681,979-tick margin against #2368. It is slightly weaker numerically than the older #2372 parity cap at \(s=66\). The ten-prime plain split-5 route is below #2372 and begins earlier. The split-17 results use the Wave 286 formula with the original split-5 signed payment within that formula. The parity route is evaluated separately. No combined parity and split-17 saving is used. The published proposal's looser clock-only estimate of 1,837,406,215 at scale 10⁻²⁴ also follows from either replay. The complete clock-only result already makes the old Wave 286 \(1886/10^{18}\) hypothesis valid. [Physical ledger](receipts/window.txt) · [#2368](https://github.com/Samsen879/a303656/tree/a3a3fc37d5f402485d992be8f14a7edbeb44bc04) · [#2372](https://github.com/Samsen879/a303656/tree/a17026663ac32f18791708419014479e58e0cc7e)

#2377 was inspected for provenance as a draft thin rank-7 inert-class exclusion by complementary progression products, and #2381 as a draft obstruction for the stated full Gaussian address mechanism. Their heads are pinned in the scope record. They supply no input to the tail or physical results here. The proof does not settle \(s=64\), the original rank-7 literal \(C/T\), H91 tenth, the critical every-window Boolean lower bound, or a zero rate. The historical priority chains and the later tighter #2219 record retain their established scopes. [#2377 provenance](https://github.com/Samsen879/a303656/tree/65e4db52972d113e712adf074f79ff0a909829a3) · [#2381 provenance](https://github.com/Samsen879/a303656/tree/3c992de2406662dcf2d19ffd60b5bdd313a8939d)
