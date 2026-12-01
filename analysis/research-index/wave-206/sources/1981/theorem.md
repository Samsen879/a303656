**The anchor \(172/181\) is excluded at every frozen height \(0\le t\le10^{100}\).** This includes \(t=0\) and all twenty heights in the previous spacing result. The original component tests at 79 pass for this anchor, but the required integer norm root cannot occur anywhere in this finite window.

The certificate reduces the norm equation to finitely many Pell orbits, encloses the required exponent in each orbit, and counts integer crossings by Euclidean floor sums. It neither expands the frozen Pell coordinates nor visits the heights individually.

### Reduction to finitely many Pell orbits

For \((a,b,H)=(172,181,24244)\), take
\[
 A=576655864,\qquad B=32680,\qquad C=11082992,
 \qquad P=AB,\quad J=C(A+B),\quad Q=(A-B)^2+C^2.
\]
Let \(\lambda=(19+6\sqrt{10})^{10}\), \(n=E+St\), and \(T=\lambda^n+\lambda^{-n}\). A square in the anchored equation requires
\[
 \nu^2=PT^2+JT+Q,\qquad \nu\in\mathbb Z.
\]
Completing the square gives
\[
 X^2-D\nu^2=N,\qquad
 X=\frac{2PT+J}{16}=8DT+\frac J{16},
\]
where
\[
 D=294454900555,\qquad N=61631268920033516934134736384.
\]

Choose a positive integral norm-one unit \(\epsilon=u+v\sqrt D>1\). Divide \(X+|\nu|\sqrt D\) by its integer content \(g\), so \(g^2\mid N\) and the remaining norm is \(m=N/g^2\). Multiplying by a power of \(\epsilon\) and allowing conjugation gives a primitive representative \(x+y\sqrt D\) in \([\sqrt m,\sqrt{m\epsilon}]\). Hence \(0<y\le\lfloor\sqrt{m(2u+1)}\rfloor\). The zero case would make \(N\) a square.

For each primitive representative, \(y\) is a unit modulo \(m\). Write \(z\equiv x/y\bmod m\), so \(z^2\equiv D\bmod m\). Then
\[
 \left|\frac{(x-zy)/m}{y}-\frac{\sqrt D-z}{m}\right|
 =\frac1{y(x+y\sqrt D)}<\frac1{2y^2}.
\]
The fraction is reduced, so it is a continued-fraction convergent. This gives a complete finite enumeration by the denominator bound. The replay covers all 432 modular roots across the possible \(g\), and returns **216 candidate representatives**. It includes both orientations in every subsequent test. As a positive control for coverage, the exact \(n=0\) norm root \(\nu=H^2=587771536\) appears in the enumeration.

### Deciding the frozen window

The positive value required by the norm equation is \(\alpha_n=X+\sqrt{X^2-N}\). For \(n>40\),
\[
 \left|\log\alpha_n-\bigl(n\log\lambda+\log(16D)\bigr)\right|<10^{-400}.
\]
Indeed \(2X=16D(\lambda^n+\lambda^{-n})+J/8\), and \(2X-\alpha_n=N/\alpha_n\). Their difference from \(16D\lambda^n\) has magnitude below \(2^{98}\), while \(\lambda>2^{50}\).

For each representative \(\beta=x+y\sqrt D\), the required unit exponent is
\[
 \frac{\log\alpha_n-\log(g\beta)}{\log\epsilon}
 \quad\text{or}\quad
 \frac{\log\alpha_n-\log(gm/\beta)}{\log\epsilon}.
\]
Either must be an integer. The verifier encloses each expression between two rational affine functions of \(t\) on a common grid. If the resulting interval is \([(a_0t+b_0)/q,(a_1t+b_1)/q]\), its integer count is exactly
\[
 \left\lfloor\frac{a_1t+b_1}{q}\right\rfloor-
 \left\lfloor\frac{a_0t+b_0-1}{q}\right\rfloor.
\]
Summing the two floor sequences by Euclidean descent gives **zero integer crossings** across both orientations of all representatives and all \(0\le t\le10^{100}\).

### Standalone replay

Run `python3 -I -B check.py`. Exact root replay passed; independent proof review pending.
Run `python3 -I -B h91_crossphase.py` for the protected context.
