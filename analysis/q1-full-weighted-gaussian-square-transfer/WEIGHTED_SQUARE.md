The full weighted Gaussian square now transfers directly on the physical interval, with every prime power in \(Q\) retained. At \(X\ge 2^{79\,000\,000}\), the error for the actual adaptive weight \(W=(ab)^2\) and \((J-H)^2\) is **below \(2^{-48\,514\,124}\)**. The transfer requires neither a low-denominator square cutoff nor a separate high-denominator square estimate.

The strict replay used the new transfer and returned **93.8166541670047639% physical** and **93.8276768130129418% safe**. The improved error fits inside the existing outward-rounded tick. The replay preserves the rank refunds, full \(Q,Q_I\), complete tail, literal label multiplicities, and both physical endpoints. (see pinned source replay)

### Weighted square transfer

Let \(q\mid Q\) be the period of \(W\). On the integer interval \(I=(X,2X]\cap\mathbb Z\), put \(N=\lfloor2X\rfloor-\lfloor X\rfloor\), and let \(K_r\) be the number of its integers congruent to \(r\bmod q\). Write
\[
B_1=\sum_{r\bmod q}|W(r)|,\qquad
B_0=\sum_{r\bmod q}|W(r)|\,|K_r-N/q|.
\]
In particular, \(B_0=0\) when \(q\mid N\).

Suppose the two \(Q\)-periodic profiles \(U,V\) have primitive coefficient bounds \(\kappa_U/d,\kappa_V/e\). For each \(d,e\mid Q\), set
\[
u=\frac d{(d,q)},\qquad v=\frac e{(e,q)},\qquad R=[u,v],\qquad
\eta_d=\frac{u\,\varphi(d)}{d\,\varphi(u)}.
\]
With \(\mathsf H_j=\sum_{i=1}^j1/i\) and \(\mathsf H_0=0\),
\[
\boxed{
\left|\mathcal A_N(WU\overline V)-\mathbb E_Q(WU\overline V)\right|
\le
\frac{\kappa_U\kappa_V}{N}
\sum_{d,e\mid Q}\eta_d\eta_e
\left[B_1\mathsf H_{\lfloor R/2\rfloor}
+B_0\mathbf1_{u=v}\frac{\varphi(u)}{u^2}\right].
}
\]

On the progression \(n=r+qj\), a primitive numerator modulo \(d\) maps onto a unit numerator modulo \(u\), with exactly \(\varphi(d)/\varphi(u)\) lifts. For a reduced frequency difference \(j/R\ne0\), the geometric sum on that progression is bounded by \(R/(2\min(j,R-j))\). The difference map from the full residue groups modulo \(u,v\) is onto modulo \(R\), with \((u,v)\) pairs per image. Summing over the nonzero differences therefore costs at most \(uv\mathsf H_{\lfloor R/2\rfloor}\) before applying the coefficient bounds. A zero difference requires \(u=v\) and equal reduced unit numerators. Those \(\varphi(u)\) pairs contribute to the modular main term, and their finite error uses the exact count \(K_r-N/q\).

The primitive pair counts admit an exact CRT formula. For \(p^a\parallel u,p^b\parallel v\), with exponent zero allowed, the local count at difference \(j\) is
\[
\begin{cases}
\varphi(p^{\min(a,b)})\mathbf1_{p\nmid j},&a\ne b,\\
p^{a-1}(p-1),&a=b>0,\ p\mid j,\\
p^{a-1}(p-2),&a=b>0,\ p\nmid j.
\end{cases}
\]
For unequal exponents, the longer-denominator unit forces a unit difference. For equal exponents, the two unit conditions exclude one or two classes modulo \(p\). This includes the 2-adic case and every higher depth. The zero-difference multiplier summed over the full conductor support also factors exactly:
\[
\sum_{\substack{d,e\mid Q\\u=v}}\eta_d\eta_e\,\frac{\varphi(u)}{u^2}
=\prod_{p^h\parallel Q}
\left[
  \bigl(1+f(1-1/p)\bigr)^2+\frac{1-p^{-(h-f)}}p
\right],\qquad f=v_p(q).
\]

For the actual weight, \(q=M\), \(|W|\le2^{22}\), \(\log_2 M<25820\), and \(\tau(Q)<2^{15230000}\). Also \(1+\log Q<2^{29}\) and \(N>X/2\). Bounding the harmonic and zero-difference factors together by \(1+\log Q\) gives errors below \(2^{-48514126}\) for \(WH^2,WHJ,WJ^2\), and below \(2^{-48514124}\) for \(W(J-H)^2\). The same coarse bounds cover weights with period \(q\mid Q\) up to \(2^{48\,000\,000}\) at this onset. Products involving the actual representation function \(Y_X\) still use the inherited physical transfer. For each integer shift \(\sigma\), the difference of the floors at \(X-\sigma,2X-\sigma\) is exactly \(N\). (see pinned source replay) · (see pinned source replay)

### Exact counterexamples

At \(X=457/4\), the original exponent cutoff gives 12 labels, with shift 28 counted twice and \(N=114\). For \(W(n)=\mathbf1_{q\mid n}\), take \(U,V\) to be the indicated primitive blocks of the literal Gaussian profile \(J\).

| \(q\) | \((d,e)\) | Reduced denominators | Modular weighted product | Physical weighted product |
|---:|---:|---:|---:|---:|
| 3 | \((49,147)\) | \((49,49)\) | \(59/444528\) | \(341/2413152\) |
| 9 | \((49,441)\) | \((49,49)\) | \(-5/1333584\) | \(-1/75411\) |
| 9 | \((49,63)\) | \((49,7)\) | \(0\) | \(5/804384\) |

The first two rows disprove a diagonal-only modular square and show that its omitted cross terms can have either sign. The last row shows why the transverse terms still need a finite-window payment.
