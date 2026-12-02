I certified a strict bound for one **production** predictor term. Keep the full frozen \(Q,Q_I\) and all low histories with \(n_0\equiv50\pmod{216}\). In the fresh-gate filtration, put \(p=81\,944\,351\) penultimate and \(q=78\,939\,491\) last, with all other fresh gates before them. For the increment at \(p\), the signed finite-knot majorant contributes **less than \(59/10^{10}\)** to the full Haar average, before the factor of two in the signed ledger. The same bound applies in the opposite direction. This pays one predictor term on one low-history cylinder.

### Literal stratum and bound

Both gates are inert and above the frozen \(Z=2^{26}\). The first has \(\operatorname{ord}_p3=24461\) and is protected by the \(2^{29}\) cutoff. The second has \(\operatorname{ord}_q3=2135\), so it belongs to the retained \(L_3(24400)\). The cylinder \(E=\{n_0\equiv50\pmod{216}\}\) has **exact Haar mass \(1/216\)**. The predictor integrates all \(p\) target residues and all \(q\) future target residues with their original uniform measures. The low selector, marked weight, clipping switch, and surviving labels still depend on their full histories. [Retained modulus proof](<pinned/EXTRA_BASE3_BAND.md>)

Fix any history just before \(p\). Let \(B\) be its surviving label mass and \(M_x\) the part of that mass whose shift is \(x\bmod q\). With \(M=\max_x M_x\), the actual future scalar is \(S=B-M_x\) for uniform \(x\bmod q\). Its support interval and moments are
\[
L=B-M,\quad U=B,\quad
m=B(1-1/q),\quad v=\frac1q\sum_x M_x^2-\frac{B^2}{q^2}.
\]
In particular, the endpoint moment deficit in the finite-knot majorant is exact:
\[
D=(m-L)(U-m)-v=\frac{BM-\sum_xM_x^2}{q}.
\]
These formulas sum the literal label masses, including repeated shifts.

Write \(D_p(t)=\Delta_jV(t)\), \(a_t=\bar A_{j,t}\), and let the signed knot curve be
\[
F(s)=\mathbb E_{t\bmod p}
       D_p(t)\,\phi(1-\gamma s+\gamma a_t).
\]
The desired conditional pairing is \(\mathbb E_qF(S)\). Because \(D_p\) is centered, \(F\) has Lipschitz constant at most
\[
L_F=\frac{\gamma}{2}\,\mathbb E_p|D_p|.
\]
Indeed, between two scalar arguments the change in the monotone \(1\)-Lipschitz score lies in an interval of width \(\gamma|s-s'|\). Subtract its midpoint before pairing with \(D_p\).

For the endpoint chord \(C\), the signed knot coefficient satisfies \(\Lambda_+\le2L_F/M\) when \(M>0\). This follows from
\[
F(s)-C(s)\le
  \frac{2L_F}{U-L}(s-L)(U-s).
\]
Also \(C(m)\le F(B)+L_FB/q\) and \(D\le BM/q\). The **finite-knot moment majorant itself** is therefore bounded by
\[
C(m)+\Lambda_+D\le F(B)+\frac{3L_FB}{q}.
\]
When \(M=0\), the scalar is deterministic and the knot payment is exact. This bound keeps the actual future scalar inside the hinge.

### Exact payment

Put \(c=(q-1)/q\) and \(k=\operatorname{ord}_p(5^{18})=40\,972\,175\). Fixing the other exponent axis in the unmasked phase law gives a residue atom of mass at most \(1/k\). The frozen posterior normalization gives
\[
\gamma^2\|a\|_{2,p}^2
 \le \frac{c^2}{pk}\frac{\Gamma C_*}{z},
\qquad \Gamma=\frac{10}{7},\qquad C_*<\frac{25}{7}.
\]
Here the past masks only decrease the nonnegative ordered pair sum. The inverse moment gives \(\mathbb E z^{-2}<7/5\). On the frozen interval \(2^{290\,000\,000}\le X\le2^{293\,000\,000}\), the raw receipt gives \(\|V\|_Q^2<R=204/1000\), so the same upper bound applies to \(\|\Delta_jV\|_Q^2\). [Frozen normalization](<pinned/SIGNED_BONFERRONI_TRANSFER.md>) · [Inverse moment](<pinned/ADAPTIVE_SOFT_SQUARE_PROOF.md>) · [Raw-square receipt](<pinned/SIGNED_BONFERRONI_CAP.md>)

Centering against \(\phi(1-\gamma B)\) gives \(|F(B)|\le\|D_p\|_{2,p}\gamma\|a\|_{2,p}\). Cauchy–Schwarz on the cylinder, with \(P=1/216\), now gives
\[
\begin{aligned}
\mathbb E_Q[\mathbf1_E|F(B)|]
 &\le \sqrt{\frac{R\Gamma C_*c^2}{pk}\sqrt{\frac75P}}
   < \frac5{10^9},\\
\mathbb E_Q\!\left[\mathbf1_E\frac{3L_FB}{q}\right]
 &\le \frac{3\Gamma}{2q}\sqrt{RP}
   < \frac9{10^{10}} .
\end{aligned}
\]
The corresponding conditional bound given \(E\) is \(216\cdot59/10^{10}\). The calculation uses neither a sign assumption on \(J-H\) nor a substituted phase.


### Disjoint ledger entry

On this ordering, the exact identity on the cylinder is
\[
\mathbb E_Q[\mathbf1_E(\Delta_jV)(\Delta_jg)]
=\mathbb E_Q[\mathbf1_E(\Delta_jV)U_j]
 +\mathbb E_Q[\mathbf1_E(\Delta_jV)\epsilon_j].
\]
The new charge belongs only to the first summand. The existing residual allowance still covers the second, including this cylinder. Since \(\mathbf1_E\) is low-history measurable, it preserves the martingale separation from the other increments. The knot correction above pays variation of the **scalar inside the predictor**. The residual pays the separate replacement of the future-dependent residue mass by \(a_t\).

The complementary predictor terms and low-history pairing remain open. The inherited physical transfer still uses the two literal shifted endpoints and \(\lfloor2X\rfloor-\lfloor X\rfloor\). No new whole-window cap was evaluated.