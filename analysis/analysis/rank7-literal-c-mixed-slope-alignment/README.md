**Mixed slopes do overlap after integral reparametrization on the literal \(T=39929C\).** For anchors \((644,20267)\) and \((695,564)\), slopes \(2w\) and \(3w\) first align at \(w=41428058655\), using a reversal of the second parameter. The resulting quadratic norms share exactly one irreducible factor. They cannot give a formal negative-square relation. For actual integer specializations, a unit-character test certifies the same obstruction on **98 residue classes modulo \(331\)**.

### Exact integral alignment criterion

Let \(f_i(t)=(t-c_i)^2-Tb_i^2\), with \(|b_0|:|b_1|=p:q\) in lowest terms. The native parameters must lie in \(t_i\equiv\tau_i\pmod{L_i}\). An integral affine change into each progression has the form \(t_i=u_i z+v_i\). Since \(T\) is nonsquare, the two transformed irreducible quadratics share a factor exactly when their normalized centers and absolute slopes agree.

Up to reversing the common parameter, the steps must be \(u_0=hp,\ u_1=\epsilon hq\), with \(\epsilon\in\{1,-1\}\). All positive multiples of
\[
h_{\min}=\operatorname{lcm}\!\left(\frac{L_0}{\gcd(L_0,p)},\frac{L_1}{\gcd(L_1,q)}\right)
\]
give allowable steps. The offsets exist exactly when
\[
q(c_0-\tau_0)-\epsilon p(c_1-\tau_1)
   \in \gcd(qL_0,pL_1)\,\mathbb Z .
\]
This is the solvability condition for \(qv_0-\epsilon p v_1=qc_0-\epsilon pc_1\). Increasing \(h\) cannot repair a failure of the offset condition.

For the literal anchors, take \(L_i=|m_i|\), \(\tau_i=0\), and \(c_i=b_i\rho_i\), where \(m_i\) is the anchor norm and \(\rho_i\) its root modulo \(L_i\). The two minimal scales are
\[
w_+=6886756270175452687851860784374059145386979515861019,
\qquad w_-=41428058655 .
\]
The other centers \(c_i+L_i\) remain distinct after alignment. Thus the common factor is a genuine partial overlap. The constant-determinant lifts are integral because the first linear factor vanishes in the corresponding oriented ideal quotient.

### Formal and integer sign tests

For a companion \((X(z)+Y(z)\sqrt T)/\bar\alpha_i\) with \(\deg X>\deg Y\), the leading coefficient of its norm has square class \(m_i\). Taking leading coefficients in any formal negative-square identity would therefore produce a negative-square relation among the signed anchor norms. Their absolute classes are independent. This rules out a formal negative square for these anchors even with higher-degree polynomial numerators under the stated degree condition.

At integer specializations the argument needs a separate check. Modulo \(331\), the two anchor norms are unit squares. Let \(S,G_0,G_1\) be the shared factor and the two other factors. There are exactly 98 classes of \(z\bmod331\) where their quadratic characters are all equal and nonzero. On those classes both companion norms are also unit squares. Since \(-1\) is nonsquare modulo \(331\), no rationally rescaled product or quotient can have norm \(-1\), even with both anchors adjoined. At \(z=0\) the exact gcd tests with \(C\) are all \(1\). **Literal \(C\) remains UNKNOWN.**

The specialization qualification is necessary. For \(T=8\), with no negative anchor, use slopes \(2,3\), substitutions \(t_0=2z,t_1=3z\), and center pairs \((0,2)\), \((0,18)\). The norms are
\[
16(z^2-8)((z-1)^2-8),\qquad
81(z^2-8)((z-6)^2-8).
\]
Their product is not a formal negative square. At \(z=0\) it equals \(-4032^2\), and multiplying the corresponding elements gives \(4032-2016\sqrt8\). Division by \(4032\) gives a genuine norm-\(-1\) element.


`python3 -I -B check.py` independently reproduces the exact scales, local classes and outside control.
