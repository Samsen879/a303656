The standalone replay certifies the **\(s=68\)** and **\(s=69\)** arithmetic and their signed-clipping transfer. M1 weighted AP and raw-square inputs were subsequently established in #2214 and checked independently in Wave 261. The signed clipping, band allocation, and endpoint scope were then independently checked in Wave 262.

| \(s\) | Fixed parameters \((Z,\sqrt{H_3},\sqrt{H_5})\) | Total payment in \(10^{-18}\) ticks | Strict cap in ppm, using the verified M1 inputs |
|---:|---|---:|---:|
| 68 | \((21\cdot2^{62},45000,49000)\) | 755,763,977 | **224.202340770387** |
| 69 | \((19\cdot2^{63},80000,74000)\) | 450,267,178 | **224.202035273588** |
| 67 | \((19\cdot2^{61},38000,35000)\) | 1,334,117,364 | Above the comparison cap |

The \(s=67\) test uses a proved lower log-\(Z\) domain and a first-power-only filter. The modulus-size inequality passes by \(5.8586\cdot10^{18}\) natural-log units. Its weighted high-conductor payment alone is **1,095,916,506 ticks**, so that allocation fails even with the signed charge set to zero.

The workspace is read-only, so the proof and standalone source are inline. The prerequisite sources are already staged. [M1 weighted AP theorem](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_raw/WEIGHTED_AP_BRIDGE_CANDIDATE.md) · [Longer shift range](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/EPSTEIN_HEIGHT_AP_AUDIT.md) · [Weighted raw bridge](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md) · [Low marked powers](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/LOW_PRIME_DEEP_TAIL.md)

### Tail derivation replacing the missing file

Write \(P\) for \(2\) and the inert primes through 35801. The following derivation supplies the inputs from `REFINED_COMPLETE_TAIL.md` needed by these three filtered gates.

1. **Order packing.** For integral \(h\),
   \[
   \sum_{r\le h}\phi(r)\le \frac{3h^2}{\pi^2}+h\log h+\frac32h+\frac12,\qquad
   \log\Phi_r(b)\le \phi(r)\log b+\frac{b}{(b-1)^2}.
   \]
   The first follows by expanding the coprime-pair count with Möbius inversion and bounding the floor errors and reciprocal-square tail. The second follows from the cyclotomic product and \(\sum_{d\ge1}-\log(1-b^{-d})\le b/(b-1)^2\). The LCM of \(b^r-1\) for \(r\le h\) divides the product of those cyclotomic factors. At \(h=10^6\), the resulting quadratic coefficients are below \(167/500\) for base 3 and \(49/100\) for base 5. The error ratios decrease thereafter.

2. **Excluded-low cofactor.** Let \(n\) be six times the odd part of the base-3 LCM through \(\lfloor t\rfloor\). The same calculation gives \(\log n<(9/25)t^2\) for \(t\ge1000\). For \(t\ge35801\), every low prime divides \(n\). All eligible \(m\) of order at most \(t\) divide \(n\), and removing \(P\) from the divisor Euler product divides the bound \(n/\phi(n)\) by \(E_P>37/5\). Rosser–Schoenfeld’s bound, applied at \(\log\log n<2\log t-1\), gives \(n/(3\phi(n))<(297/250)\log t-1/2\). The upper-bound function is increasing on the interval used here, where \(\log\log n>\log4\). Partial summation therefore gives
   \[
   I_P(K)\le\frac{15}{37}\frac{(297/250)\log K+86/125}{K}
   \qquad(K\ge35801).
   \]
   [Rosser–Schoenfeld, Theorem 15](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) · [Excluded-low Euler product certificate](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/verify_high_complement_tail.py)

3. **Complete filtered tail.** One can use either M1’s modulus or the first-power modulus
   \[
   Q'=q_Z\prod_{\substack{p>Z\\ \operatorname{ord}_p3\le H_3\ {\rm or}\ 
                                    \operatorname{ord}_p5\le H_5}}p.
   \]
   Both retain every required \(d\le Z\) and every selected first power. The high-complement prime union follows by reducing the same collision modulo \(p^\nu\) and its whole cofactor. Its \(p\)-term is bounded by \(I_P(1/\rho(p))/((p-1)p^{v_p(Q')})\). Applying the inherited two-axis energy bound and the subadditivity of \(I_P(1/x)\) gives the two order integrals. An unretained \(p>Z\) has both orders above the chosen cutoffs. A retained \(p>Z\) can still contribute higher powers, charged by \(T_{\rm old}(Z)/Z\). The old \(p\le Z\) omitted powers and the \(3/Z\) energy term are paid separately.

   For \(a=297/250,\ b=86/125,\ \alpha=3/2\), use
   \(g(t)=c_jt^{-\alpha}(a\alpha\log t+b-a\log c_j)\) and \(D=A_j/(0.9999Z)\). The full integral against \(\log(1+Dt^2)\) follows by differentiating \(\pi D^{\alpha/2}/\sin(\pi\alpha/2)\). The piece through \(H_j\) is subtracted using the even alternating lower sum in the replay. Its terms decrease because \(DH_j^2<1/10\) and \(A>4B\) for the coefficient \(A/r-B/r^2\), \(r=2m-3/2\). This retains the signed small-\(t\) portion. [Inherited energy and deep-power bounds](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/source2138/agent_tail/ENERGY_COMPLETE_TAIL.md)

For the lower-domain test, impose \(44\le\log Z<52\) and \(Z>2^{64}\). BMOR gives the required ordinary prime estimate \(0.9999y<\theta(y)<1.0001y\) for every \(y\ge Z\), since \(1/(420\cdot44)+2^{-64}<10^{-4}\). The higher prime powers cost at most \((51/50)(2^{-32}+76\cdot2^{-42})Z\), so \(\psi(Z)<1.001Z\) still holds. The derivative bound for the M1 smooth high error also holds on this domain. Thus the \(s=67\) row uses an admissible modulus and a valid tail expression, with the same M1 prerequisites as the passing rows. [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

### Signed clipping and the whole window

On the frozen low history, \(F=a(1-a\lambda\kappa S_A)_+\) is \(a^2\lambda\kappa\)-Lipschitz as a function of \(S_A\). The conditional two-copy variance identity consequently gives, for \(B\ge2^{20}\),
\[
\|F-P_BF\|_2^2
\le \mathbb E[a^4\lambda^2\kappa^2\operatorname{Var}(S_A\mid\mathcal F_B)]
\le \frac{31}{100}\lambda^{-2}\frac{217}{100\sqrt{B\log B}}.
\]
For this last step, the row posterior mass at any residue is at most \(U_{p^-}/\operatorname{ord}_p9\). The local inert Euler bound gives \(U_{p^-}\le(2/3)\sqrt{(27/20)\log p}\). Packing with the inert prime count and the literal base-3 order LCM bound \(0.39h^2\) gives \(217/100\). The replay checks orders \(13\) through \(199\) directly and the totient bound thereafter. The positive prime majorant covers the extra selected primes beyond \(Z\).

Each band through \(2^{50}<Z\) uses the actual prefix projected onto its inert target modulus. Its orders are bounded using \(\prod_{p\mid m}(p-1)/2\), the shared dyadic factor, and the appropriate \(3\)-adic clock. The envelope for the cyclic remainder is
\[
h(v)=\max\{\min(v/4,171573/10^6),\,1-1/v\}.
\]
The \(3\)-axis transient contributes \(40/9\) times the reciprocal odd-core mass divided by the squared length lower bound. The last band pays the entire generic inert norm, including every added target. If \(d_i\) are these band bounds and \(R_i\) the weighted tail caps, pool adjacent bands by maximizing \((R_i-R_{j+1})/\sum_{k=i}^j d_k\) from the current start \(i\). Weighted AM–GM and summation by parts give \(2\sum_{\rm pools}\sqrt{(R_i-R_{j+1})\sum_{k=i}^j d_k}\).

All thresholds and moduli remain fixed as \(X\) grows. The raw and prefix payments decrease with the literal length lower bounds, and the endpoint allowances follow from the strict modulus and AP gates. The clipped head has \(0\le g^2\le1\), and the original two ticks cover periodic-head averaging and conversion to \(\lfloor2X\rfloor-\lfloor X\rfloor\). [Frozen head and inverse-moment interface](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/ORDER_FILTERED_WEIGHTED_INTERFACE.md)

A limit on the alternative raw idea emerged. For an inert prime, the limiting local norm density is \((1+1/p)\mathbf1_{\{v_p(n)\text{ even}\}}\). At 2 it is \(2\) times the indicator that the odd part is \(1\bmod4\). Thus the marginal third moment of the full low kernel reaches its supremum-squared bound in the infinite-depth limit. For abstract shifts coinciding modulo the low modulus, Hölder can saturate with a weight supported on the common active set. A material improvement to the \(s=67\) raw payment needs information about the **actual pair differences or the actual adaptive weight** beyond these marginal moments.

