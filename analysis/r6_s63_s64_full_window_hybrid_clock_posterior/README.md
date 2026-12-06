# Whole-window hybrid: true marked exponent clock and Q1 posterior control

At the fixed native moduli for s63 and s64, both independently rerun directed meshes and two exact window ledgers agree. For every real X above its respective onset 2^(2^s), using the actual floor window count:

| s | Safe K42 < 2/3 | Independently certified literal K42 < .277 |
|---:|:---|:---|
| 63 | 224.202375284334 ppm | **224.202319051060 ppm** |
| 64 | 224.202090733512 ppm | **224.202051958329 ppm** |

All bounds are strict and remain the original nonrepresentation event, with both shifted physical endpoints. The stronger column uses the separately independently certified actual Q1 moment 276048209661/10^12 from [Wave 291](https://github.com/Samsen879/a303656/tree/7e2659b1459f638058e7409b8c88646f6a8d3e66/analysis/research-index/wave-291). In particular the s63 stronger cap improves upon #2401’s s64 cap at the earlier onset; it does not imply #2401’s even tighter s65 cap at s63. The earlier s57 tradeoff remains separate.

### Conditional cofactor transfer for the Q1 prime kernel

Write \(a=\operatorname{ord}_p3,\ b=\operatorname{ord}_p5,\ n=\operatorname{lcm}(a,b)\), and \(k=\operatorname{ord}_m3\) for a \(p\)-free cofactor. Put \(f=\gcd(a,k)/k\). Conditioning on the four actual clocks at \(p\) and then fixing the other three exponent addresses gives
\[
\rho(p^\nu m)\le\min\{\rho(p) f,1/k\}.
\]
This conditions one collision event. It keeps the shared exponent across \(p^\nu m\) and permits powers of 5 in \(m\).

Use Q1’s bound \(\rho(p)\le\sum_{i=0}^4q_i\), where the five terms are
\[
\frac1{ab},\quad \frac6{\sqrt{abn}},\quad
\frac{\sqrt{57}}{\sqrt a\,n^{1/4}\sqrt p},\quad
\frac{\sqrt{57}}{\sqrt b\,n^{1/4}\sqrt p},\quad
\frac{19}{2p}.
\]
Then the useful split is
\[
\rho(p^\nu m)\le f\sum_{i=0}^3 q_i+\min\{q_4,1/k\}.
\]
It changes the cofactor logarithm on the four order-dependent terms to the actual conditional clock logarithm. The last term still uses the old complete cofactor bound and costs \(19/(4Z)\) by the negative Abel endpoint. The retained-prime-power payment stays in full. [Q1 prime kernel and rank proof](https://github.com/Samsen879/a303656/pull/2401) · [Pinned conditional-clock layers](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock)

For each positive residue layer of the ten-mark clock certificate, the cofactor upper bound has form \(A\log a+B\). For \(q_0,q_1,q_2\) use that factor directly. For \(q_3\), use \(A\log n+B\) since \(a\le n\). Each resulting kernel is a product of positive decreasing factors in its active coordinates. In particular, the log factors are paired with \(a^{-r}\), \(r\ge1/2\), or with \(n^{-1/4}\). This makes the common-rank comparison valid inside each residue layer. At log-mass rank \(t\), use the **same layer’s** prime lower bound \(p\ge\max(Z,(t+\ell Z)/u)\) in both the cross kernel and the reciprocal measure. The two order quantiles use the retained-LCM subtraction and the actual joint-order bound \(2.1n^{3/2}\).

Two directed grids give the following complete tail ceilings.

| Fixed literal modulus | Coarser certificate at scale \(10^{24}\) | Finer certificate at scale \(10^{24}\) |
|---|---:|---:|
| \(s=63,\ Z=18\cdot2^{57},\ H_3=35000^2,\ H_5=1000^2\) | 915887981 | 912159437 |
| \(s=64,\ Z=20\cdot2^{58},\ H_3=36000^2,\ H_5=1000^2\) | 505039187 | 502939901 |

The window calculations below use the coarser ceilings. At \(s=63\), the old complete tail was \(4739400856/10^{24}\).

### Signed transport and exact budget

In each existing signed band with literal cutoff \(x\), intersect the original cumulative energy cap with
\[
(c_*/k_0)^2\,C_{\lfloor\log_2 x\rfloor},
\]
where \(C_j\) is Q1’s safe posterior cap at \(B=2^j\), excluding \((c_*/k_0)^2\). Since \(2^j\le x\) and the target filtrations are nested, this is an upper bound for the actual cumulative energy. Both cap sequences are nonincreasing. I regenerated all 31 exact Q1 entries in memory. The safe moment here follows from \(K_{42}^3\le16K_{32}^2K_6<8/27\) with the original chooser and correlated \(\kappa,S_Y\). The split-5/17 signed multipliers apply to these tighter unmarked energy caps with the old band norms, full terminal mass and separate transient charges. [Exact posterior-cap input](https://github.com/Samsen879/a303656/pull/2401)

At \(s=63\), the successive exact comparisons are:

| Inputs kept at the same \(Q\) | Payment ticks | Strict ppm cap |
|---|---:|---:|
| New tail, original signed caps and diagonal | 990942485 | 224.202575948895 |
| New tail and safe posterior caps, original diagonal | 887449790 | 224.202472456200 |
| New tail, safe posterior caps and diagonal \(7\) | **790277924** | **224.202375284334** |

The middle row alone beats the old \(s=64\) payment of \(904194963\) ticks. The last row has outward ceilings \((3690276,167439908,1,1346937,55145665,562655138,1)\). It uses the exact equal-label count and the elementary mean-square bound for \(r_2\). The same proof of diagonal coefficient \(7\) applies here with \(c\ge2^{55}\), since
\[
\frac{20}{9\cdot2^{55}}(55\cdot.7+2)^2<10^{-12},\qquad
\frac{(1+10^{-12})(32+240/2^{55})(50/27)}{(157/50)^2}<7 .
\]
The original adaptive square weight is still at most \(t^{-2}\). [Exact equal-label and diagonal proof](https://github.com/Samsen879/a303656/pull/2401)

At the fixed \(s=64\) modulus, these same three changes give **224.202090733512 ppm** with payment \(505727102\). If the independently supplied \(K_{42}<.277\) input is accepted, the two corresponding caps are **224.202319051060 ppm** at \(s=63\) and **224.202051958329 ppm** at \(s=64\).



## Exact replay
Run `python3 -B hybrid_tail.py`, `python3 -B hybrid_tail.py --fine`, and `python3 -B hybrid_window.py wave290/window.py posterior.json`. The original physical input and posterior JSON hashes are checked by the code. The two rational grids and both scalar methods were rerun independently; the actual invoices are in the receipts. This is not a proof of the pointwise conjecture.