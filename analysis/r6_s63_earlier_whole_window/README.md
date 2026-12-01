# A303656: s=63 whole-window onset by a separate tail and signed ledger

**The \(s=63\) whole-window calculation closes at 224.203038063908 ppm.** For every real \(X\ge 2^{2^{63}}\), the resulting strict bound is
\[
\frac{\#(\mathcal E\cap(X,2X])}{\lfloor2X\rfloor-\lfloor X\rfloor}
<\frac{224203038063908}{10^{18}},
\]
using the frozen #2384 transfer and the per-bucket signed cap. Matching the tighter \(s=64\) cap of **224.202489201373 ppm** at this onset remains open. [Pinned #2384 source package](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock)

### Directed tail and window receipts

I used \(Z=18\cdot2^{57}=2594073385365405696\), \(H_3=35000^2\), and \(H_5=1000^2\), with the full \(Q\) and \(Q_I\). The lattice gate has more than \(98{,}699{,}629{,}864{,}117{,}382\) of log slack. The retained depths at 5 and 17 are 26 and 14, so the two marked raw charges start at **27 and 15**. The fixed phase table and signed projection still read the same mod-5, mod-17 and mod-64 coordinates.

| Ten-mark tail ceiling at scale \(10^{24}\) | Window payment ticks | Strict cap in ppm |
|---:|---:|---:|
| \(4{,}741{,}069{,}701\) | \(1{,}453{,}255{,}891\) | 224.203038262301 |
| \(4{,}739{,}400{,}856\) | \(1{,}453{,}057{,}498\) | **224.203038063908** |

Maximum-slope and adjacent-pooling give the same result on both rows. For the sharper row, the individual ceilings are
\[
(3690276,\ 629554922,\ 1,\ 98518804,\ 55145665,\ 666147833,\ 1).
\]
The ceiling of the unrounded sum, the frozen head, and the two reserve ticks give the numerator above. The transfer evaluates both actual shifted endpoints \(X-\sigma,2X-\sigma\) for the same label multiset at \(X\). The endpoint-valid band bounds extend to every larger real \(X\).


The cap uses the original literal nonrepresentation event and true floor denominator. It applies to all real starts above this onset. It is a looser cap than the certified s=64 [#2394](https://github.com/Samsen879/a303656/pull/2394) and s=65 [#2384](https://github.com/Samsen879/a303656/pull/2384); it is not asserted to match these tighter caps. Separate independent Wave 290 confirmed both exact ledgers and the conservative preperiod charge.

The old actual 5 and 17 local cyclic comparison scales by 9/20 and 27/40 respectively; the new bucket cap scales with the respective local Gaussian mass and b/(b−1). The same factor bounds their minimum. The conservative internal +20/(3a²) under the new cap is explicitly retained in the exact scalar verification in addition to the inherited marked transient terms. The 17-adic correction starts at 15, rather than the depth-16 payment at s=64.

Reproduce from this directory with `python3 tail.py` and `python3 window.py`. Both tail grids, both independently derived rational ledgers and the two physical endpoints were checked. Conditional matching diagnostic only: using this exact ledger, B_Q=243749979/10^24 matches the s=64 cap and incrementing B_Q by 1/10^24 misses it by one tick.
