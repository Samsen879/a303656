# Native whole-window: tight physical s=61 cap via exact low-degree signed partition

**The tight \(s=61\) target passes.** For every real \(X\ge 2^{2^{61}}\), the exception density is strictly below **224.202601167133 ppm** under the audited physical \(K_{42}<0.277\) bound, with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\).

An exact partition by the set of newly read inert primes bounds the **entire linear low payment through \(2^{26}\)** by **72,300,716 ticks**, below the available **125,062,934**. Both physical scalers give **1,016,160,723** total payment ticks. This beats the 3550 comparator by **52,762,218 ticks**, at the earlier onset. The calculation uses no lower bound on the clipping refund. [Prior 3550 and \(s=61\) certificates](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-309/sources/2458/README.md)

### The prefix-dependent switch and its transfer

Fix \(X\), and let \(P_B\) condition on the unaugmented inert history through \(B=2^{26}\). Keep the existing \(a=1/T\), \(z=T/(\lambda\kappa)\), and marked multiplier \(b=b_5b_{17}\). On the augmented modulus \(Q^\star=8\cdot5\cdot17\,Q_I\), write \(D^\star\) for the actual finite-minus-eventual Gaussian discrepancy. Set
\[
d_B=P_B(bD^\star),\qquad
g_0=1-S_{\mathcal A}/z,\qquad
g_* = g_0+\mathbf1_{d_B\ge0}(S_{\mathcal A}/z-1)_+ .
\]
The inherited marked lower profile gives \(abH\ge S_{\mathcal A}/z\). Thus \(g_*+abH\ge1\), and \(g_*^2\le g_0^2\) pointwise. The certified full-quadratic head bound and \(D_{\rm test}\) apply, and the raw-square weight stays \((ab)^2\). [Full-quadratic head proof](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-259/sources/2193/README.md) · [Marked lower profile](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-286/README.md)

On any later conditioning field, the switch is already fixed. The chosen function of \(S_{\mathcal A}\) has the same Lipschitz constant in either branch, so the inherited conditional two-copy variance bounds hold uniformly in the literal prefix. On the augmented filtration, \(\widetilde P_i(bag_*)=bP_i(ag_*)\). The switch is constant across the marked lifts, and the marked mean and variance comparisons apply to the later bands. Their Gaussian norm envelopes decrease with the prefix-length lower bounds. The endpoint envelopes and their feasible allocation can therefore be frozen on the whole half-line even though the switch itself varies with \(X\).

For the low block, with \(S_B=P_BS_{\mathcal A}\) and \(R_B=P_B(S_{\mathcal A}/z-1)_+\), the exact payment is
\[
-2\langle ag_*,d_B\rangle
=-2\langle a(1-S_B/z),d_B\rangle
  -2\mathbb E[a(d_B)_+R_B].
\]
The second term is nonpositive. The direct estimate below pays the first term. Its Gaussian norm includes both marked preperiods on the low projection. The inherited marked-transient allowance is used on the orthogonal high projection, once.

The score at each fixed \(X\) is periodic on \(Q^\star\) and \(|g_*|<128\). The exact endpoint check
\[
10(1+10^{-18})2^{-220}(t^{-2}+128/t)<10^{-18},
\qquad t=41600/45074619,
\]
fits the original AP/endpoint tick. The enlarged periodic-head supremum fits the existing reserve. The two shifted endpoints are \(X-\sigma,2X-\sigma\) for the same literal label multiset. Their integer count difference is \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\), and their continuous main length is \(X\). The calculation bounds the positive payment envelopes using \(X/N_X<1+10^{-18}\). [Marked and physical endpoint transfer](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-286/README.md)

### Direct bound on the full linear low block

Fix the complete old history \(x\). Let \(\mu_x\) be its normalized surviving Haar label measure of total mass \(s=S_Y\). For a newly revealed inert prime \(q\), its normalized gate is
\[
1+v_q(t,h),\qquad
v_q(t,h)=\frac{1-q\mathbf1_{t=h_q}}{q-1}.
\]
With expectation over the target residue, \(v_q\) has mean zero and squared norm \(1/(q-1)\). Expand \(a(1-S_B/z)\) by the exact subset \(J\) of new coordinates on which the term has mean zero. For nonempty \(J\), its component is
\[
F_J=-\frac az\int\prod_{q\in J}v_q(t_q,h)\,d\mu_x(h).
\]
This uses one shared exponent pair in every factor. The orthogonality is over **target** CRT coordinates.

Let \(p=\max J\), and bin the integral by the actual label residue at \(p\). If \(w_t^0\) is the old-history mass in bin \(t\), Jensen on each bin and exact target averaging give
\[
\|F_J\|_2^2
\le
\lambda^{-2}K_{42}U_0^2
\frac{p\,\rho_p}{(p-1)^2}
\prod_{q\in J\setminus\{p\}}\frac1{q-1}.
\]
Here \(w_t^0\le U_0\nu_{\phi,p}(t)\) uses the actual old mask, \(\rho_p\) bounds the prior collision probability for the selected phase, and \(U_0<2484485959/10^9\). This bound does not replace the surviving law by the prior. It uses \(z\ge s\) to apply the audited old-history moment. For the actual orders \(A_p=\operatorname{ord}_p9\), \(B_p=\operatorname{ord}_p(5^{18})\), Young and complete additive Parseval give
\[
p\rho_p\le
\min\left\{\frac p{\max(A_p,B_p)},
1+\frac{p(p-B_p)}{A_p^2B_p},
1+\frac{p(p-A_p)}{B_p^2A_p}\right\}.
\]
The latter two bounds use the nonzero-frequency subgroup bounds \(\sqrt p/A_p\) and \(\sqrt p/B_p\). Phase coefficients translate the multiplicative cosets and preserve these estimates.

For \(J=\varnothing\), keep \(P_YF_0=a(1-s/z)\) explicitly. On the regular branch its squared norm is paid by \(\lambda^{-2}(\alpha^2K_{22}+2\alpha\beta K_{23}+\beta^2K_{42})\), with \(\alpha=A_0-1\). On the floor branch it is paid by \(\lambda^{-2}K_{11}(4\cdot11^{11}/13^{13})w^9\), by maximizing \(v^{11}(w-v)^2\). Multiplication by \(b\) preserves the subset grouping. Its conditional squared-norm factor is at most
\[
\frac79\left[(81/85)^2+1109/520200\right],
\]
using the actual mod-5 square mean and mod-17 conditional second moment. [Audited old-history moment input](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-295/receipts/physical-moment.raw.json) · [\(K_{11}\) receipt](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-261/receipts/m1-archive.stdout)

Match this partition on the Gaussian side by putting each primitive conductor into the group given by its set of primes in \((Y,B]\). If
\(d=2^v3^e5^i17^j m\), set \(K(m)=\prod_{p\mid m}(p-1)/2\). The whole-axis periods are bounded by \(16K(m)\) and \(16\cdot3^{\max(e-1,0)}K(m)\). The literal preperiods are \(e,i\). The exact prefix identity bounds the cyclic squared errors by \(\min(1/L, k/(4L^2))\), and the preperiod contribution by \((e+e^2)/L^2\) or \((i+i^2)/L^2\). Apply the two-preperiod \(3/2\) convolution inequality with Gaussian weights \(w(d)/d\), then Cauchy separately by degree \(|J|\). [Whole-conductor convolution and preperiod bound](https://github.com/Samsen879/a303656/tree/3e6806bbb1e4439e00f007d05ef9d2c1d31435e4/analysis/research-index/wave-294/sources/UNIVERSAL_THREE_HALVES_CONVOLUTION.md)

The directed payments, in \(10^{-18}\) units and including the physical conversion factor, are:

| Number of new coordinates | Payment ceiling |
|---:|---:|
| 0 | 725,528 |
| 1 | 44,226,059 |
| 2 | 22,962,095 |
| 3 | 4,148,869 |
| 4 to 8 and the tail | 238,169 |
| **Total, rounded once** | **72,300,716** |

The complementary high block retains its **425,645,689**-tick ceiling. The two patched scalers reproduce
```text
head       high raw   marked low  diagonal  full prefix  signed     AP
3690276    352162292  1           5246263   157115488    497946405  1

once-rounded total 1016160723
strict numerator  224202601167133   denominator 10^18
```
The inherited complete omitted-tail input stays \(2620000000/10^{24}\). The numerator uses the frozen head \(224201585006408\) and the same two reserve ticks.


## Replay

The root independently reproduced the actual 1,977,401 inert-prime order scan, exact degree-group low bound (72,300,716), and both high allocation scalers plus the once-rounded complete invoice. The archived baseline retains the complete mixed tail. The cutoff for removing the initial 13 signed bands is the actual 2^26 projection boundary. The low ceiling is added after the high marked transport, not multiplied by it again.

Use Python 3.10+ and set W309 to the theorem-index archive directory `analysis/research-index/wave-309` at commit `3e6806bbb1e4439e00f007d05ef9d2c1d31435e4`.
```sh
python3 -I -B low_degree.py
python3 -I -B invoice.py "$W309"
```
The old-history normalized density majorant bounds each bin by the actual phase prior, but the two test copies read the same literal threshold. Product orthogonality is in the target coordinates, not an assertion that the exponent clocks or the surviving labels are independent. In the low zero-degree term the floor part and the regular part are alternatives bounded by their sum. The high projections keep the switch fixed across each conditional computation and the low projected discrepancy retains the marked lifts. No gain from a favorable clipping magnitude is assumed.

This improves #2458 and #2454 in the stated physical-moment scope. No safe-moment result for this numerical cap, no earlier onset, and no pointwise conjecture proof follows.
