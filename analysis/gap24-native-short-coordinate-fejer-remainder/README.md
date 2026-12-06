# Gap-24: Fejér endpoint remainders on the original short-coordinate wedge

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a new geometric subset of the original fixed-13 support beyond the all-row limit of [#3632](https://github.com/Samsen879/a303656/blob/f4085148ad13ee0dd095d3e0c645888f2d87c895/analysis/gap24-fixed13-beyond-critical-shells/README.md). It differs from the unrestricted positive-guard comparison of [#3636](https://github.com/Samsen879/a303656/blob/33116c33b6442735a2d4158eaa53510bd114dd27/analysis/gap24-paired-principal-endpoint-guard/README.md) by bounding the actual nonzero harmonic contribution of the fixed Fejér guard on this subset.

Completing \(q\) modulo the shorter coordinate \(c\) pays the actual Fejér remainder on a native slice beyond the \(25/66\) cutoff. Take
\[
 B=X^{2/5},\qquad L=X^{9/25},\qquad K=\lfloor X^{83/600}\rfloor .
\]
For primitive bottom rows \(d(c,q)\) with \(1\le c\le L\), \(B\le q\le2B\), and \(c,q\) units modulo \(M=216\cdot13^2\), the fixed-\(13\) geometric contribution on the original residual selection is
\[
 O_{C,\epsilon,\xi}\!\left(Ha_v X^{-3/400+\xi}\right).
\]
This holds for every admissible real start, either original phase, either radial branch, and any hard \(q\) prefix. The proof allows composite moduli with full prime powers. The slice has \(\asymp BL\) candidate primitive rows even on a single compatible CRT sheet, so counting rows alone would exceed the budget.

### Completion of the remainder harmonics

Fix a phase-compatible residue sheet \(c,q,b\bmod M\), writing \(b\equiv b_s\bmod M\), and put \(k=24/d\), \(Q=c^2+q^2\). The determinant condition gives \(bc\equiv-k\bmod q\). If \(b_0\bmod Mq\) is the resulting progression for \(b\), the exact normalized endpoint phase at a real physical level \(m\) is
\[
 \frac{F_\pm(c,q;m)-b_0}{Mq}
 \equiv G_\pm(q;m)-\frac{(k+cb_s)\bar q}{Mc}\pmod1,
 \qquad
 G_\pm(q;m)=\frac{kq}{McQ}
 \pm\frac1M\sqrt{\frac{4m+48}{Q}-d^2-\frac{k^2}{Q^2}}.
\]
The identity follows by reducing the rational parts modulo \(q\) and \(Mc\). On \(q=q_0+Mj\), the \(M\)-part of the inverse character is constant. Its \(c\)-part is \(e_c(-hk\bar M\bar q)\). Thus completion in \(j\bmod c\) gives ordinary Kloosterman sums of full modulus \(c\), bounded by \(O_\xi(c^{1/2+\xi}(h,c)^{1/2})\). [Composite-modulus Weil bound, Lemma 4.13](https://link.springer.com/article/10.1007/s40687-025-00544-4)

Set \(Y=\sqrt X\) and \(T_h=hY/B\). Since \(c=o(B)\) and \(m\asymp X\), the exact square root gives \(|G_\pm'|\ll Y/B^2\) and \(|G_\pm''|\asymp Y/B^3\) with constant curvature sign. There are \(O(1+cT_h/B)\) completed frequencies within \(O(T_h/B)\) of zero. The second-derivative test costs \(O(B/\sqrt{T_h})\) for each. At the other frequencies the first-derivative test costs \(O(c/|\ell|)\) in centred representatives. Both bounds hold on any partial \(q\) interval. Including the completion normalization, the endpoint sum at fixed \(c,h\) is therefore
\[
 \ll_\xi X^\xi(h,c)^{1/2}
 \left(\frac{B}{\sqrt{cT_h}}+\sqrt{cT_h}+\sqrt c\right).
\]
[Graham–Kolesnik, first- and second-derivative sum tests](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=7)

Use the Vaaler sawtooth approximation with endpoint guard \(F_{K+1}/(K+1)\), where \(F_{K+1}\) is the Fejér kernel of mean one. The guard equals \(1\) at an integer, so the half-jump corrections for literal endpoint atoms are included. Its nonzero coefficients are \(O(1/K)\) and independent of the row. Summing the completed estimate over \(c\le L,\ h\le K\), using the divisor expansion of \((h,c)^{1/2}\), bounds the **signed sum of the nonzero guard harmonics**, at each endpoint separately, by
\[
 \ll_\xi X^\xi\left(B\sqrt{\frac{L}{T_K}}+L^{3/2}\sqrt{T_K}\right).
\]
The larger exponent is \(791/1200=2/3-3/400\). The guard zero mode costs \(BL/K=O(X^{373/600})\). This part of the proof uses no pairing gain. [Vaaler’s sawtooth approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

For the principal term, differentiation in \(m\) and partial summation on the same \(q\) prefix give the separate factor \(hW/B\), where \(W=H/Y\). The paired contribution is bounded by \(KW/B=X^{-19/200+o(1)}\) times the displayed harmonic budget. The physical interval’s zero mode costs \(O(WL)\). All estimates are uniform at the two real levels supplied by each ray in the original four-disk average, so integrating retains the original smoothing and both physical endpoints. The original Brun coefficient envelope is applied **after** the support count has been bounded, with the signed coefficients and exact local means unchanged in the geometric sum.

### Exact controls

I checked eight actual matrices at one common \(X\), covering both phases, both branches, and both literal endpoint atoms. A compact way to reproduce them is to set \(n=M\), \(X=27n^{150}\), \(H=9n^{100}\), \(q=n^{60}+1\), and take \(c=n^{54}+1\) or \(c=(n^{27}+1)^2\). Use \(b_s=199\) for phase \(73\) and \(b_s=37\) for phase \(181\). Solve
\[
 b\equiv b_s\pmod M,\qquad bc\equiv-24\pmod q
\]
and choose the least representative at or above each of \(\pm8n^{75}\). With \(A=(24+bc)/q\) and \(4m=(A-q)^2+(b+c)^2\), the checks are
\[
 m\equiv\alpha\pmod{216},\quad v_{13}(4m)=1,\quad
 X/3\le m-H\le m\le X,\quad
 (bQ+24c)^2=q^2\bigl[Q(4m+48-Q)-24^2\bigr].
\]
The starts \(m-H\) and \(m\) put the matrix at the literal upper and lower endpoints respectively. I also checked both phase fibres of the completion identity through the full modulus \(17^2\), including \(h=17\) and \(h=289\).

The longer-\(c\) part of the shell and the nonunit CRT sheets remain unpaid by this argument. The result is geometric throughout. Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out` for independent exact native and rational-phase checks; these are not the analytic theorem.


The finite endpoint fixtures use q comparable to X^(2/5) (within a fixed factor of four); the analytic estimate works on every fixed comparable dyad. The additional 17-squared replay tests the exact rational phase reduction separately.
