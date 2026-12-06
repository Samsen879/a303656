# Separate principal and doubly centered native packet prime kernels

The principal packet-prime averages can be removed from the Gaussian lattice area term. For
\[
X^{.24}\le f\le X^{.312-\eta},
\]
all completed terms containing at least one principal packet-prime average, together with the large coprimality remainder, contribute \(o(Y/\log X)\) for fixed \(\eta>0\). The remaining term is the product of **two mean-zero prime kernels** on the simultaneous resonance lattice. I do not have a bound for that product beyond the previous full-error range \(f\le X^{.258-\eta}\).

### Exact removal of the two exclusion terms at high conductor

Keep \(a=fg\asymp R=\sqrt{X/49}\), \(D=pq\), the two original packet bands, and the original fixed low classes. For \(f\ge X^{.24}\), every physical direction row has \(0<g\ll X^{.26}<\min(p,q)\). This also holds on every intermediate coprimality row. Consequently, the \(-1\) in each local completed multiplier \(\ell I_\ell-1\) is the Fourier transform of an empty physical restriction \(g=0\bmod\ell\). Invert the **full** direction Fourier sum first. The two single-exclusion terms and their intersection vanish exactly, after which the smooth dual-tail estimates apply to the surviving simultaneous term. Both shifted inverse-denominator exclusions remain.

### Principal averages from the actual completed phase

On a compatible small-multiplier row write
\[
g=g_*+Mj_0x,\qquad b=b_*+Mey,\qquad j_0=[e,d],
\]
and use the previous dual coordinates \(U=(\Delta e-B)j_0,\ V=eG\). Fix \(U,V\) on the simultaneous lattice \(U\equiv\omega V\bmod D\). For \(\ell\in\{p,q\}\), put
\[
c_\ell=\overline{fM(D/\ell)},\qquad
\beta_0=-c_\ell U\,\overline{ej_0}\pmod\ell .
\]
The active packet frequency is \(i_\ell=c_\ell\Delta\bmod\ell\), and the coefficient of the linear denominator variable in the completed Kloosterman sum is \(c_\ell\Delta+\beta_0\). Thus, including the \(b\)-translation phase, the local factor is, up to a phase independent of \(\Delta\),
\[
K_\ell(\Delta)=\mathbf1_{\Delta\ne0\,(\ell)}
\sum_{z\bmod\ell}^{*}
e_\ell\!\left(c_\ell\Delta(z-J\bar z-b_*)+\beta_0z\right).
\]
The fixed low phase and the \(f\)-factor stay outside this local calculation. They can still depend on \(\Delta\).

For every \(h\bmod\ell\), its normalized additive coefficient is exactly
\[
\widehat K_\ell(h)
=
\sum_{\substack{z\ne0\\c_\ell(z-J\bar z-b_*)=h}}
e_\ell(\beta_0z)
-\frac1\ell\sum_{z\ne0}e_\ell(\beta_0z).
\]
Indeed, the \(\Delta\)-sum over nonzero residues is \(\ell\mathbf1_{\{0\}}-1\). Since \((J,\ell)=1\), the first sum is over at most two roots of a quadratic. In particular the principal coefficient \(\mu_\ell=\widehat K_\ell(0)\) has absolute value at most \(3\). The usual pointwise Kloosterman bound for \(K_\ell\) is \(O(\sqrt\ell)\). [Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

Now expand the original product exactly as
\[
K_p K_q
=(K_p-\mu_p)(K_q-\mu_q)+\mu_p K_q+\mu_q K_p-\mu_p\mu_q.
\]
This identity is applied on the original admissible \(\Delta\), with the original \(f\)-phase, coprimality gates, low classes, and endpoint transform. No average of that remaining weight is substituted.

### Cost of the pieces that contain a mean

The previous simultaneous lattice bound, with \(e,j_0\le E\), is
\[
O_\epsilon\!\left(
X^{.785+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{f^{3/2}}
+
X^{.355+\epsilon}E^3\sum_{f\in\mathcal F}\sqrt f\,\varphi(f)
\right).
\]
The two terms correspond to the constant and area terms in the count of lattice points spaced by at least \(\sqrt D\). The normalization still includes \(1/(fD^3)\) and the same transform of the weight supported inside the literal physical window. Replacing either prime factor by its mean gains at least \(X^{-.135}\) in this budget. The two-mean term gains at least \(X^{-.275}\).

With \(F=X^{.312-\eta}\) and \(E=X^{\eta/4}\), the one-mean bounds are \(O_\epsilon(X^{.806-\eta/2+\epsilon}+X^{1-7\eta/4+\epsilon})\). For \([e,d]>E\), use the full primitive-frequency recombination before splitting into prime means. Its \(a^{-1}c_f((z-v)/M)\) normalization and the integer norm bound give \(O_\epsilon(YX^\epsilon/E)\) after harmonic summation over \(f\), including the large divisors \(d\mid J\). These errors are \(o(Y/\log X)\) for sufficiently small \(\epsilon\).

The unresolved area term is therefore explicitly the centered product \((K_p-\mu_p)(K_q-\mu_q)\) against the same \(f\)-factor and physical endpoint weight. The local coefficient bound alone does not give signed cancellation in that product. This decomposition gives no new Boolean pair lower bound.


### Replay

Run `python3 -I -B replay.py`. Depends on the estimates in #1999. Exact additive coefficients have at most two quadratic preimages, and full inversion removes empty physical g=0 exclusions in the high conductor sector. Proposed principal-sector bound through f <= X^(.312-eta); the doubly centered area remains unsolved past .258. Native Fourier controls exact; independent analytic audit pending. No new Boolean result.
