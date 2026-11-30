**The original model is excluded through \(\displaystyle 0<|c|\le X_2^2/(16Y)\).** This crosses the entire pure-\(X\) cubic range in one step. A real coefficient bound forces all ten pure-\(X\) cubics to vanish simultaneously, so this conclusion uses only the existing 20-dimensional split certificate. The separate 40-dimensional lattice computation was stopped before it produced a certificate.

### Simultaneous elimination of the pure-\(X\) cubics

Keep the original labels, Gaussian numerator bounds, mixed denominator \(cT\), and integer target \(H<n\le2H\). In the stated range,
\[
|F_i|\le4|c|Y^2\le YX_2^2/4.
\]
The smallest pure-high cubic involving \(Y\) is \(YX_2^2\). Monomial separation therefore excludes every such term. All pure-\(X\) cubics are still allowed at this step. In fact, the checked native inequality is \(X_0^3<YX_2^2/64\).

Write \(P_i=N(F_i)-N(F_0)\). Separation of the literal cross-product identity and coprimality of the two rank-four quadratics give \(P_i=R\Delta_i\) formally, with \(R=c^2T^2\) at the native point. Write
\[
F_i=Y^2E_i+YL_i+U_i,\qquad
\deg_X(E_i,L_i,U_i)\le(0,1,3).
\]
Comparison of \(Y^4,Y^3,Y^2\) gives
\[
R=SY^2+R_1Y+R_2,\qquad
S=N(E_i)-N(E_0)\in\mathbb Z[z,w],\qquad
\deg_X R_1\le1,\quad \deg_X R_2\le3.
\]
The last bound follows because \([Y^2]P_i\) contains \(N(L_i)\) and the polar term between \(E_i\) and \(U_i\). Thus it already accounts for all pure-\(X\) cubics.

Put \(M_*=4\cdot84^2\,2^{37962}\) and \(A_*=(4+129^2)M_*\). The same coefficient comparisons give \(\|S\|_1\le M_*\) and \(\|R-ST^2\|_1\le A_*\). Its terms containing \(Y\) are at most \(YX_0w^2\) at the native point. Its other terms are at most \(X_0^3w\). Since \(T>Y/2\),
\[
c^2\le M_*w^2+4A_*\!\left(\frac{X_0w^2}{Y}+
                                      \frac{X_0^3w}{Y^2}\right)
<2^{38020}\frac{X_0^3w}{Y^2}
<\frac{X_2^6}{256Y^4}.
\]
The verifier checks these comparisons at the original exponents.

Hence \(|F_i|<X_2^3/4\), below half the **smallest** pure-\(X\) cubic. Separation now removes them all. Repeating the coefficient comparison gives \(\deg_XR_2\le2\) and
\[
|c^2-S|\le8A_*\frac{X_0w^2}{Y}<1.
\]
This recovers \(c^2=S\) literally and \(R=ST^2\) formally. The shifted-basepoint argument then applies with its original degree-two split input. Its hypotheses now hold regardless of which pure-\(X\) cubics were initially present. [#1167](https://github.com/Samsen879/a303656/pull/1167/files)



Reproduce the exact directed native inequality checks with `python3 -I -S -B verify.py`. This proof uses the exact fixed source bounds and split lemma in #1167; it does not need a degree-three split certificate. The next range admitting `Y*X2^2` is not decided here.
