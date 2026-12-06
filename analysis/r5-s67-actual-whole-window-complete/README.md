The assembled \(s=67\) candidate certificate gives **strictly below \(224.202344484609\) ppm** for every real \(X\ge 2^{2^{67}}\). The denominator is
\[
N(X)=\lfloor2X\rfloor-\lfloor X\rfloor,
\]
and the numerator counts integers in \((X,2X]\) that lack a representation \(a^2+b^2+3^c+5^d\) with nonnegative integer exponents and coordinates.

I reproduced the **239,018,328** non-high payment from the frozen scalar source at the actual \(s=67\) parameters. An independent packing replay, using a different logarithm expansion, root algorithm, and integration grid, gives **38,372,620** ticks. I kept the conservative **39,745,037** payment in the final ledger. I found one selector argument that the combined source left implicit and supply it below.

### Payment and normalization

| Payment | Ticks | Pinned source |
|---|---:|---|
| Adaptive head increment, low marked powers, equal-label diagonal, full prefix, signed bands, and AP/lattice remainder | 239,018,328 | [#2219](https://github.com/Samsen879/a303656/tree/829974319f71a3ece53c681ed93c103d74a78942), [#2233 scalar source](https://github.com/Samsen879/a303656/blob/f363fece565bd07130228401b0fe71b05705cacf/analysis/s67-conditional-whole-5adic-tower-invoice/gates_68_69_67_corrected.py) |
| Uniform-phase high base | 354,472,232 | [#2291](https://github.com/Samsen879/a303656/tree/d6a9c12989e23cffc1e636340abc0a30ade41c33), [#2284 finite convolution bound](https://github.com/Samsen879/a303656/tree/2652960b5d2ea8c730a7632e836ae50dcace2c75) |
| Rough high, short \(5\)-exponent rows, and \(5\)-towers over retained roots | 3,553,510 + 250,991 + 1 | [#2233](https://github.com/Samsen879/a303656/tree/f363fece565bd07130228401b0fe71b05705cacf) |
| Centered physical high charge | 162,183,137 | Derived below |
| **Total before head and endpoint reserves** | **759,478,199** | Exact sum |

The centered primitive sum is
\[
\begin{aligned}
P={}&(87{,}161+9{,}074{,}803)+7{,}613{,}270+6{,}407{,}992+1\\
 &+4{,}846{,}834+72{,}311{,}185+39{,}745{,}037
 =140{,}086{,}283.
\end{aligned}
\]
In order these are the regular retained powers and large conditional subgroups, the high shared clocks, the conditional-product slice, the irregular retained powers, the prime-diagonal and large-private-image shifts, and the two complementary joint-order branches. The last three shift payments partition the remaining **positive majorant** for the primitive energy. The alternate signed bound in #2321 does not enter this sum. [#2274](https://github.com/Samsen879/a303656/tree/d0710a3b7da7f46a0867c2cff75b7aed8b99e5a2) · [#2281](https://github.com/Samsen879/a303656/tree/03a82d8e935471e57355e5500dc4224e735f7ed2) · [#2288](https://github.com/Samsen879/a303656/tree/4450041253220db893c37e80a3e39a06a2588760) · [#2291](https://github.com/Samsen879/a303656/tree/d6a9c12989e23cffc1e636340abc0a30ade41c33) · [#2299](https://github.com/Samsen879/a303656/tree/404838be2a55c2f5531d0176cfdeb880093b61d8) · [#2321](https://github.com/Samsen879/a303656/tree/a24a0839592e4287540a1fd2357d0aff81b21358)

The proper multiples of omitted modes use \(J_2=1.011241206\). Retained modes cost 20,543 ticks. The 17 tower and its retained-root remainder cost \(14,334,659+1\). Thus
\[
R_\infty=\lceil J_2P+20{,}543+14{,}334{,}659+1\rceil=156{,}016{,}225.
\]
Charge the squared prefix allowance of 59,765 once. This gives \(\lceil(\sqrt{R_\infty}+\sqrt{59765})^2\rceil=162{,}183{,}137\). [#2267](https://github.com/Samsen879/a303656/tree/914ae995213c9dddea13dead8145af8de0905129) · [#2255](https://github.com/Samsen879/a303656/tree/ce632807a53d84c68d65f1d9d72ebcf3c8b67e4a) · [#2291](https://github.com/Samsen879/a303656/tree/d6a9c12989e23cffc1e636340abc0a30ade41c33)

One tick is \(10^{-18}\) in probability. The high-term replays absorb \(10^{18}fV\), with \(f=1+10^{-18}\) and \(V=(137/20)(c_\star/(k_0A_0))^2\). I obtained \(c_\star=5.237186\) and \(10^{18}fV<148619\cdot10^{18}\) at the fixed selection. The ordinary two-axis receipt uses its sharper actual scale. All amounts in the table are already in probability ticks.

The frozen physical head is **224,201,585,006,408** ticks from #2059. This certificate uses that head; the later #2060 asymptotic refund is outside this transfer. Adding the payment and the two endpoint ticks gives
\[
224201585006408+759478199+2=224202344484609.
\]
Dividing by \(10^{18}\) gives the probability bound. Multiplying by \(10^6\) gives the ppm bound. The payment is **14,208,065 ticks below** the frozen comparison envelope of 773,686,264. [#2059 head](https://github.com/Samsen879/a303656/blob/60f7891f82f381e59958a003c8b7a4dad67c67da/analysis/profiled-mod43-global-224201585006408/README.md) · [#2138 normalization and two-tick reserve](https://github.com/Samsen879/a303656/blob/4bbe1026c11baefb0046abb09367da3cc0f48341/analysis/actual-whole-window-effective-start-76/FINAL_WINDOW_THEOREM.md)

### Fixed selector and real-window bridge

The implicit selector step in #2233 is as follows. For each base, sort primes above \(Z=19\cdot2^{61}\) of order at most \(T=10^{14}\) by increasing order, breaking ties by prime. Retain the prefix through the first cumulative log weight at least \(AH^2\), or the entire list if the quota is unfilled. The cumulative cyclotomic bound through \(H\) ensures every order at most \(H\) is retained. The overshoot is at most \(T\log b<1.7T\). If the quota fills, the unretained cumulative log weight at \(t\ge H\) is at most \(A(t^2-H^2)\). If it remains unfilled, the unretained support begins above \(T\), and the separate far integral in the verifier is smaller than the shifted-kernel charge. This establishes the selector used by the scalar receipt, including the case of an unfilled quota. The two axes use \((H_3,H_5)=(57500^2,52200^2)\) and add first powers only. [#2233 receipt and shifted integral](https://github.com/Samsen879/a303656/blob/f363fece565bd07130228401b0fe71b05705cacf/analysis/s67-conditional-whole-5adic-tower-invoice/tower_phase_67.py)

For the actual window, the literal label rectangle uses
\[
L_b=\left\lfloor\frac{(99/100)\log X-\log4}{\log b}\right\rfloor+1
\quad(b=3,5).
\]
It retains repeated labels, and every label is at most \(X^{99/100}/2\). The original first-max physical selector and complete inert history through 35801 determine the reciprocal threshold, with \(w=53/500\). The raw square uses its actual \(a^2\) weight. The signed product uses \(ag\) projected onto the **enlarged** inert divisor of \(Q\), including the added inert targets. The \(K_6\), \(K_{11}\), and joint inverse-moment inputs stay on that original physical history. [#2214 audited AP and weighted raw square](https://github.com/Samsen879/a303656/tree/538f323a0cb45a67421905ebdae3b4b61383e5e6) · [#2219 bandwise signed transfer](https://github.com/Samsen879/a303656/tree/829974319f71a3ece53c681ed93c103d74a78942)

At \(C_0=(693147/10^6)2^{67}\), the modulus test \(\log Q+230\log2<C_0/2\) has over \(8.735\cdot10^{14}\) natural-log units of slack. The original AP exponent test and the positive finite-error envelopes apply on the whole half-line. The onset replay keeps the actual \(X\) in the AP and lattice endpoints. The independently recovered ceilings for the six non-high rows are \(388487,1,9861293,5864491,222904059,1\). The 239,018,328 subtotal comes from adding the underlying rationals before rounding. [Frozen scalar source](https://github.com/Samsen879/a303656/blob/f363fece565bd07130228401b0fe71b05705cacf/analysis/s67-conditional-whole-5adic-tower-invoice/gates_68_69_67_corrected.py)

For \(X=m+\tau\), \(m=\lfloor X\rfloor\) and \(0\le\tau<1\), the exact identity is \(N(X)=m+\lfloor2\tau\rfloor\). Hence \(|N(X)-X|\le1/2\) and \(X/N(X)<f\) throughout this half-line. The periodic \(g^2\) head has values in \([0,1]\). Its discrepancy under the actual denominator is at most \(Q/N(X)<f\,2^{-230}/\sqrt X\), by full periods and one remainder. The two inherited endpoint ticks therefore suffice, including at integral and half-integral endpoints.


### Immutable small-order pin and independent scope

The [corrected Stepanov lemma and 39,745,037-tick proof](https://github.com/Samsen879/a303656/tree/e37f2624878d06e5f797431a24bd0d4d307bf843) require actual multiplicative subgroups, as used for the native 3 and 5 orders. This does not apply to arbitrary sets of the same size. The root independently repeated both exact arithmetic scripts, checked the corrective domain and the original native budget pins. Run `python3 -B verify.py` to reproduce the alternate integration enclosure, endpoint floor controls and final normalization. The dedicated all-input audit is tracked in #787; do not confuse this candidate effective onset for an exception-density bound with a pointwise result or an improved bound in the overlapping s=68 range.
