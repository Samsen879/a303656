# Q4 d=65. Bilateral Fourier estimate for the high stripe

Use the frozen [Samsen879/a303656 commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d) and the exact nearby-alias two-time formula and notation in [HIGH-MASK.md](../q4-high-mask-increment/HIGH-MASK.md) and [WIDER-STRIPE.md](../q4-high-stripe-increment/WIDER-STRIPE.md). Thus the two periods are \(S=sQ\), \(S'=sQ'\), with \(s\) the full fixed shared period and \(Q,Q'\asymp P^2\) disjoint. The native parameters are \(T\asymp X^{4/5}\), \(P\asymp X^{47/80}\), \(A\asymp X^{7/80}\). Write \(D_\times=QQ'\), \(E=Q'\overline{Q'}\bmod D_\times\). The old high family is \(\ell_{r,j}=r+jE\bmod D_\times\) for \(1\le r\le R_*\asymp T,\ 1\le j\le L_*\asymp T/A\). The centered frequencies in this family satisfy \(|\ell_{r,j}|>X^{23/20}\). Both shifted 59-adic layers, the \(p^2/p\) translated block, phases 73 and 181 and both original windows centered with \(53/77\) remain as specified there.

Let \(J\subset[1,L_*]\) be a consecutive interval of \(B\ge1\) integers and \(\mathcal C_i(J)\) the signed contribution on this stripe to the exact high-mask formula in neighborhood \(i\). Suppose both private moduli \(Q,Q'\) are squarefree. The simultaneous squarefree nearby subslice is available by the construction in TRANSPORT.md of the high-mask bundle. Then
\[
 |\mathcal C_i(J)|\ll_{s,\epsilon}
 X^\epsilon \mathcal V_i
 \left(\sum_{z\ {\rm hard}}|G(z)|\right)(T+B P).
 \tag{1}
\]
Here \(\mathcal V_i\) is the original near-pair area and \(G(z)=a(z)b_{h_L}(z)\overline{a'(z)b'_{h_R}(z)}\) retains the signed forward-right contribution and actual physical endpoints. The literal physical window still has endpoints \(Z,Z+H\), \(H=CX^{2/3}\). The bound is uniform in a hard \(q\) prefix within \(X/32<q\le X/16\), including clipping.

For the explicit new disjoint stripe
\[
 J=\{\lfloor X^{9/20}\rfloor+1,\ldots,\lfloor X^{11/20}\rfloor\},
\]
the upper scale \(11/20\) is larger than \(77/160\) and smaller than \(57/80\), so the stripe lies in the genuine high family. The ratios \(T/P^2\) and \(X^{11/20}/P\) are \(X^{-3/8}\) and \(X^{-3/80}\) up to constants. Since \(|G(z)|\ll\omega^4\) on \(O(T)\) native hard times, (1) gives \(O_{s,\epsilon}(\omega^4 T P^2\mathcal V_i X^{-3/80+\epsilon})\). For \(B\le X^\lambda\), the bound saves a power for every fixed \(\lambda<47/80\). Its scope is the stated CRT stripes. The other high modes, all longer stripes and the full signed aggregate remain outside the result.

## Exact Fourier identity for the hard stripe

Fix \(z\) at a true hard time and a genuine near pair \((t,t')\) in the literal rounded mask in neighborhood \(i\), with \(t\equiv\tau\pmod s\) and \(t'\equiv\tau'\pmod s\). Expand its contribution to \(D_\times\widehat\chi\) on the original lattice. Preserve the original private shifts and endpoint harmonic signs by writing
\[
 f_1(w)=1_{(\beta_1+w,Q)=1}\,e_Q(\overline{Q'}c_0\,\overline{\beta_1+w}),
 \qquad
 f_2(w)=1_{(\beta_2+w,Q')=1}\,e_{Q'}(\overline Q c_0\,\overline{\beta_2+w}),
\]
where a private veto gives zero. The \(c_0\) includes \(+h_L,-h_R\) on the two alias lattices. The exact two-time decomposition of the completed expression gives
\[
 F(v)= f_1(z-v)e(-v t/S)e_s(-\overline Q\,\tau(z-v)),
 \qquad
 H(r)= f_2(z-r)e(r t'/S')e_s(\overline{Q'}\,\tau'(z-r)).
\]
The shared characters have the separate arithmetic arguments \(z-v=z-r-j\), \(z-r\). The full shared Fourier coefficient \(\mathcal S_{\tau,\tau'}\) and the original \(G(z)\) stay outside this inner sum, with their original signs. In particular the two physical endpoint factors continue to be evaluated at \(z\).

Write \(J=[a,b]\cap\mathbb Z\) and use exactly \(I_r=[1,R_*]\cap\mathbb Z,\ I_v=[1+a,R_*+b]\cap\mathbb Z\). The hard coupling is \(v-r\in J\). With circle measure of total mass 1, define
\[
 A_F(\theta)=\sum_{v\in I_v}F(v)e(v\theta),\quad
 A_H(-\theta)=\sum_{r\in I_r}H(r)e(-r\theta),\quad
 D_J(-\theta)=\sum_{j\in J}e(-j\theta).
\]
Then the **signed** inner stripe sum is exactly
\[
 \sum_{r\in I_r}\sum_{j\in J}F(r+j)H(r)
 =\int_{\mathbb R/\mathbb Z} A_F(\theta)A_H(-\theta)D_J(-\theta)\,d\theta.
 \tag{2}
\]
This is orthogonality for \(v-r-j=0\) on the original integer lifts. The full sign and translation of \(D_J\) are present in (2). Both masks and both arithmetic times have been retained before any bound.

## Local Fourier energy on both alias traces

Let \(U(n)\) be \(F(n)\) on \(I_v\) or \(H(n)\) on \(I_r\), extended by zero. Let \(q_0=Q\) or \(Q'\) respectively and \(A_U(\theta)=\sum_n U(n)e(n\theta)\). Then for any center \(\theta_0\) and \(0<u\le1/2\),
\[
 \int_{\|\theta-\theta_0\|\le u}|A_U(\theta)|^2\,d\theta
 \ll_\epsilon T u + P X^\epsilon. \tag{3}
\]
To prove this, use the Fejér kernel
\[
 K_m(\phi)=\sum_{|h|<m}(1-|h|/m)e(h\phi)
          =m^{-1}\left|\sum_{k=0}^{m-1}e(k\phi)\right|^2.
\]
Take \(m=\max(1,\lfloor 1/(4u)\rfloor)\). It has \(m\asymp1/u\), and \(K_m(\theta-\theta_0)\gg m\) on the stated arc (for \(m=1\), \(K_1=1\)). The weighted energy is the exact finite correlation sum with coefficients \((1-|h|/m)e(h\theta_0)\) for the convention \(C_U(h)=\sum_n U(n+h)\overline{U(n)}\). The zero lag is at most \(O(T)\).

For \(h\ne0\) the support of \(C_U(h)\) is exactly \(I\cap(I-h)\); it can be empty and otherwise is a single hard interval of length \(O(T)\ll q_0\). The real lift and full shared-character twists in \(U(n+h)\overline{U(n)}\) only give a constant phase. On the original double unit gate, its private phase is a signed difference of two reciprocal terms with arguments differing by \(h\) and unit coefficient. Complete in the hard intersection interval. At \(p_0\mid q_0\) with \(p_0\nmid h\) there are distinct simple poles, so the standard rational additive Weil bound used in TRACE-CORRELATION.md is \(O(\sqrt{p_0})\), also after a linear completion twist. At primes dividing \(h\) use the bound \(p_0\) on the exact surviving gate. CRT and the Fourier \(\ell^1\) bound for the hard interval give
\[
 |C_U(h)|\ll_\epsilon P X^\epsilon\sqrt{(h,q_0)}.
\]
Finally
\[
 \sum_{1\le h<m}\sqrt{(h,q_0)}
 \le \sum_{d\mid q_0}\sqrt d\,\lfloor (m-1)/d\rfloor
 \ll_\epsilon m X^\epsilon .
\]
Divide the weighted energy bound by \(m\), which proves (3).

In (2), decompose the circle into the core \(\|\theta\|\le 1/B\) and dyadic annuli \(\|\theta\|\asymp 2^k/B\), with the last clipped to the circle. For \(B=1,2\) use the full circle as the core. At radius \(u\asymp 2^k/B\), the exact Dirichlet factor satisfies \(|D_J|\ll 1/u\) on the annulus (and \(|D_J|\le B\) on the core). By Cauchy on the arc and (3) applied to **each** alias, the integral of \(|A_F(\theta)A_H(-\theta)|\) there is \(\ll_\epsilon T u+P X^\epsilon\). Summing these costs gives the signed bound \(O_\epsilon(T\log(2B)+BP X^\epsilon)\). This step uses both incomplete traces, including the signed reciprocal difference on each. It differs from keeping only the modulus of one alias and taking the other alias's translate moment on the physical interval.

For every genuine near pair and shared residue pair this estimate has the same constants. Sum over the actual pairs and the full shared residues, using the \(O_s(\mathcal V_i)\) lattice count and the \(O_s(1)\) shared coefficients. The outer sum is over the exact hard \(z\) and yields the factor \(\sum|G(z)|\) in (1). There is no averaging or replacement of the physical endpoints, no new hard time cutoff, and no approximation of the rounded frequency masks.

## Two small squareful private parts

The same argument allows a fixed power budget for the private prime powers. Let \(W_1\) and \(W_2\) be the products of the full \(p_0^a\parallel Q,Q'\) for which \(a\ge2\), with empty product 1. In each off-diagonal completion bound the full factor \(W_i\) trivially and use Weil only on the prime factors with exponent one. This replaces \(P\) in (3) by \(P\sqrt{W_i}\) on the corresponding side. The same annuli give a signed bound with the \(T+BP\) in (1) replaced by
\[
 \sqrt{(T+B P\sqrt{W_1})(T+B P\sqrt{W_2})}.
\]
Indeed every annulus costs at most the displayed expression up to \(X^\epsilon\), because \(1/u\ll B\), and there are \(O(\log(2B))\) annuli. At the explicit stripe \(B\asymp X^{11/20}\), \(BP\gg T\). Thus \(W_1W_2\le X^\rho\) for fixed \(\rho<3/20\) still gives a relative saving \(X^{-3/80+\rho/4+\epsilon}\). All shared powers stay in the original lattices. The bound is conditional on the sizes of the private power parts.

## Exact replay

Run `python3 -IB check_bilateral_stripe.py` with the previous q4-high-mask-increment directory as a sibling. It inserts the new tests into the pinned native replay. It checks large high modes near both ends of the new stripe, both exact split times, separate admissibility gates, the literal hard boundary at native times, an exact signed Fourier filtering identity on a native microrectangle, and the sign and normalization in both Fejér expansions. The native fixture moduli are large composites. The squarefree-private Weil estimate and the asymptotic saving are analytic.
