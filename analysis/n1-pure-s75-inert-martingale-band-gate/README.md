**The full \(s=75\) gate passes.** For every real \(X\ge 2^{2^{75}}\), the A303656 exception proportion in \(X<n\le 2X\), divided by \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below **224.202368911078 ppm**. This improves the sufficient onset at the #2057 comparison cap. The earlier \(141\cdot2^{68}\) gate still gives the tighter cap on its own range.

The exact replay retained the complete raw-square overlap, the frozen physical selector, and both window endpoints.

| Payment | Upward-rounded \(10^{-18}\) ticks |
|---|---:|
| Head increment, complete raw square, and endpoints | 774,412,232 |
| Signed mixed term over all 108 bands | 9,492,437 |
| Total, rounded after addition | **783,904,668** |
| Available beyond the frozen head and two normalization ticks | 784,431,391 |
| Strict margin | **526,723** |

### The weighted band inequality

Fix \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), and the N1 adaptive test with \(w=347/2000\). Write \(s=S_{35801}\), \(\lambda=(8/225)/c_*\), \(t=\lambda w\), and
\[
T=\max\{t,\lambda\kappa(As+\beta)\},\qquad
a=T^{-1},\qquad g=1-a\lambda\kappa S_Z,\qquad F=ag.
\]
The unclipped \(g\) satisfies the same conditional quadratic bound because \(T/(\lambda\kappa)\ge As+\beta\). The pointwise inequality \(H_q\ge\lambda\kappa S_Z\) gives \(\mathbf1_{\{Y_X=0\}}\le[g-a(Y_X-H_q)]^2\). I used the audited \(K_{11}<15/2\), \(K_{22}<7/20\), and \(K_{32}<31/100\), with the original joint \(\kappa\) exponents. [N1 theorem](https://github.com/Samsen879/a303656/pull/2138) (`FINAL_WINDOW_THEOREM.md` in the attached archive) · [Inverse-moment audit](https://github.com/Samsen879/a303656/pull/2138) (`candidates/RECTANGLE_CUBE_INDEPENDENT_AUDIT.md` in the attached archive)

Let \(P_B\) condition on \(n\bmod216\) and the inert prime targets through \(B\). The first band ends at \(2^{20}\). Subsequent cuts are \(\min(Z,\lfloor2^{j/2}\rfloor)\). With \(D=J_q-H_q\), the exact paired increments are
\[
\langle F,D\rangle
=\sum_i\langle \Delta_i F,\Delta_i D\rangle,\qquad
\Delta_i F=-a^2\lambda\kappa(S_{B_i}-S_{B_{i-1}})\quad(i>0).
\]
Here \(\Delta_i D=(P_{B_i}-P_{B_{i-1}})D\) uses the literal prefixes. Reduction of the Gaussian norm kernel commutes with projection, so the inner product on each band is the original one. Its Fourier support consists of precisely those inert conductors whose largest prime above \(3\) is in that band. The initial projection includes the pure \(2,3\) conductors.

Two estimates make the pairing affordable.

1. **Weighted martingale tail.** For \(B\ge2^{20}\),
   \[
   \|F-P_BF\|_2^2
   \le \frac{31}{100}\lambda^{-2}
          \frac{217}{100\sqrt{B\log B}}.
   \]
   Given the full history just before \(p\), let \(w_r\) be the normalized surviving label mass at residue \(r\), so \(\sum_r w_r=S_{p^-}\). The exact conditional increment variance is \(p(\sum_r w_r^2-S_{p^-}^2/p)/(p-1)^2\). The conditional posterior satisfies \(w_r\le U_{p^-}/\operatorname{ord}_p9\), where \(U\) is the inverse Euler product over the inert rows starting at \(7\). This follows by dropping the old survival indicators in the shared exponent law. After conditioning on the low history, \(a^4\lambda^2\kappa^2s\le\lambda^{-2}\kappa^{-2}s^{-3}\).

   For the remaining prime sum, partial summation gives \(U_{p^-}\le(2/3)\sqrt{(27/20)\log p}\). The factor \(2/3\) removes the inert prime \(3\). In the order packing use **the inert prime count itself**. The log mass of primes \(B<p\le x\) of order at most \(u\) is bounded by
   \[
   \min\!\left\{(39/100)u^2,\ (251/500)x-(249/500)B\right\}.
   \]
   The first bound follows from the order LCM, with the finite orders \(13,\ldots,31\) checked below. No order below \(13\) occurs. The second uses BMOR. Integrating this minimum against \(dx/x^2\), extending down to \((249/251)B\), gives \((251/500)\log(1+(39/100)u^2/((249/500)B))\). Integrating against \(du/u^2\) uses \(\int_0^\infty\log(1+v^2)\,dv/v^2=\pi\). Together with \(\operatorname{ord}_p9\ge\operatorname{ord}_p3/2\), this gives the certified \(217/100\) constant. [BMOR, Theorem 1.2 and Corollary 1.7](https://arxiv.org/pdf/1802.00085) · [Inherited order LCM bound](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

2. **Literal prefix energy by band.** For \(d=2^e3^f m\) in the inert projection, \(m\) is squarefree with inert primes at least \(7\). Put \(K(m)=\prod_{p\mid m}(p-1)/2\). The two eventual periods are at most \(2K(m)\) and \(2\cdot3^{\max(f-1,0)}K(m)\). This removes the common factor \(2\) from each odd prime clock before taking their LCM. If \(L'\) is the prefix length after removing the preperiod and \(k\) is the period, the exact cyclic remainder is \(b(k-b)/k\), where \(b=L'\bmod k\). For all \(k\le k_*\) it is bounded by \(L'h(k_*/L')\), with the increasing envelope
   \[
   h(v)=\max\{\min(v/4,171573/10^6),\ 1-1/v\}.
   \]
   For \(k\le L'\), write \(L'/k=j+y\) with \(j\ge1\). The normalized remainder \(y(1-y)/(j+y)\) is bounded by both \(k/(4L')\) and \(3-2\sqrt2\). For \(k>L'\) it is exactly \(1-L'/k\).

   The replay carries reciprocal divisor mass in upward-rounded half-log bins for \(K(m)\). Each new band uses the positive coefficients of \(\prod_{p\text{ in band}}(1+x^{j(p)}/p)-1\), so it includes every mixed cofactor and assigns it to exactly one largest-prime band before majorization. The initial primes are sieved exactly. For a later band ending at \(\lfloor2^{j/2}\rfloor\), put all its local degrees at \(j-2\) and bound its positive coefficients by those of \(\exp(Px^{j-2})-1\), where \(P\) bounds its reciprocal prime sum. The saturated bin pays \(h=1\). Primitive Gaussian Parseval and Minkowski give the two-axis bound \((\sqrt{d_3}+\sqrt{d_5})^2\) on each band. The \(3\)-preperiod coefficient in \(d_3\) is \((5/2)\sum_{f=0}^3(f+f^2)/3^f=40/9\). [Exact finite-prefix identity and Gaussian Parseval](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/FULL_PERIOD_L2_PROOF.md` in the attached archive)

For completeness, the bands share a single variance budget. If \(f_i=\|\Delta_iF\|_2^2\), \(d_i\ge\|\Delta_iD\|_2^2\), and \(\sum_{k\ge i} f_k\le R_i\), pool contiguous bands starting at \(i\) by maximizing \((R_i-R_{j+1})/\sum_{k=i}^j d_k\). The successive maximizing slopes are nonincreasing, since otherwise the union would have improved the preceding maximum. Applying weighted AM–GM with the reciprocal square roots of these slopes and summing by parts gives the signed payment
\[
2|\langle F,D\rangle|
\le 2\sum_{\text{pools }[i,j]}
   \sqrt{(R_i-R_{j+1})\sum_{k=i}^j d_k}.
\]
This uses the full adaptive weight and avoids paying the same late martingale variance in several bands.

### Whole-window transfer and replay

The replay uses the prior complete raw budget \((\sqrt{\mathrm{tail}}+\sqrt{\mathrm{Err}})^2+\mathrm{rough}+\mathrm{diagonal}\). In that overlap, the literal and eventual smooth-conductor vectors use the same weights \(1,0,6\) over all omitted smooth conductors. Every \(d\le Z\) divides \(q\), giving the short-mass subtraction \(2\log Z-9/4\) in `Err`. The rough and diagonal allowances and full-modulus \(\Phi\) are paid separately. Only the signed term uses the inert bands. [Complete conductor tail](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive) · [Full prefix bound](https://github.com/Samsen879/a303656/pull/2138) (`PREFIX_L2_REFINEMENT.md` in the attached archive)

Every prefix band bound decreases when the lower length bounds increase. The raw terms also decrease for \(C=\log X\ge C_0=(693147/10^6)2^{75}\), with the same fixed \(q,Z,t\). The checks \(q/\sqrt X<2^{-230}\) and \(2^{70}>10\cdot2^{33}+320\) retain the inherited endpoint allowances. Here \(|g|<128\), so the signed endpoint charge uses \(128/t\). The multiplier \(1+10^{-18}\) and two reserved ticks cover the conversion to the actual denominator and the periodic head comparison. [Exact half-open window transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)

The following standard-library replay printed `108 96 774412232 9492437 783904668 224202368911078`.



Run `python3 -I -B verify.py` to check the 108 bands, 96 pools and exact gate totals. It inherits the complete literal raw overlap from [#2186](https://github.com/Samsen879/a303656/pull/2186). The older failing s75 tests fixed different signed estimates, not this bandwise certificate. This is a sufficient whole-integer-window bound, not a universal representation theorem.
