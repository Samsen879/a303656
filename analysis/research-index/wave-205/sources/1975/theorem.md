**The common norm root gives a height obstruction without prime scans.** For the actual anchor \((a,b,H)=(172,181,24244)\), which passes the original component tests at 79, at most **three** of the twenty frozen heights \(t=10,\ldots,29\) can have an anchored square. The proof rules out four norm squares in the entire window at once. It does not identify which heights, if any, survive.

The same argument gives a uniform result for varying anchors. Among \(0\le t\le T\), the number of frozen heights admitting an anchored square with reduced denominator \(b\le B\) is
\[
O\bigl(B\log(T+2)+\log(B+1)\bigr),
\]
with an explicit bound below. In particular, anchored squares with \(b\le(t+1)^{1-\varepsilon}\) occur on a density-zero set of frozen heights for every fixed \(\varepsilon>0\).

### Four-height obstruction

Let \(\lambda=(19+6\sqrt{10})^{10}\), \(w=\lambda^n\), and keep the anchored coefficients
\[
 A=17600b^2+2ab,\quad B_1=a(2b-a),\quad C=356ab,\qquad
 H^2=A+B_1+C,\qquad 0<a<2b.
\]
Put \(P=AB_1\), \(J=C(A+B_1)\), \(Q=(A-B_1)^2+C^2\), and \(M_b=2^{35}b^4\). The positive square root of the norm radicand is
\[
 f(w)=\sqrt{P(w+w^{-1})^2+J(w+w^{-1})+Q}.
\]
An anchored square requires \(f(w)\in\mathbb Z\).

Suppose four distinct exponents \(n_0<\cdots<n_3\) give integer \(f(\lambda^{n_i})\). Write \(X_j+Y_j\sqrt{10}=\lambda^j\). Form the **integer determinant** with rows
\[
\bigl(1,\ X_{n_i-n_0},\ Y_{n_i-n_0},\ f(\lambda^{n_i})\bigr).
\]
Its first three columns span the values of \(1,w,w^{-1}\). The determinant is nonzero under the first of the following inequalities, and has absolute value less than one under both:
\[
\boxed{
\lambda^{n_0}>2^{16}P^3M_b^4,\qquad
\lambda^{3n_0-n_3}>16\sqrt P\,M_b^3.
}
\]
Thus four such exponents cannot exist.

For the details, expand
\[
w f(w)=\sqrt P\,w^2\sum_{j\ge0}c_jw^{-j},
\quad
\sum_{j\ge0}c_jz^j
=\sqrt{1+(J/P)z+((2P+Q)/P)z^2+(J/P)z^3+z^4}.
\]
Here \(c_0=1\). The binomial series at radius \(1/M_b\) gives \(|c_j|\le2M_b^j\), since the sum of the absolute nonconstant terms under the radical at that radius is below \(1/2\). Also
\[
c_3=-\frac{J}{4P^2}\left(Q-\frac{J^2}{4P}\right),\qquad
Q-\frac{J^2}{4P}=(A-B_1)^2\left(1-\frac{C^2}{4P}\right).
\]
This is nonzero. Indeed \(A>B_1\), and \(C^2-4P=8ab(a^2+24640ab-17600b^2)\) cannot vanish at rational \(a/b\), since \(24640^2+70400\) lies strictly between consecutive squares. The denominator of \(c_3\) divides \(16P^3\).

The third derivative of \(w f(w)\) has leading term \(-6\sqrt P\,c_3w^{-4}\). For \(w\ge2M_b\) the remaining terms have absolute value at most \(2^{12}\sqrt P\,M_b^4w^{-5}\), by summing the differentiated geometric bound. The first boxed inequality makes the derivative strictly one-signed across the four nodes. A zero determinant would interpolate \(w f(w)\) by a quadratic at those nodes, contradicting Rolle’s theorem.

For the upper bound, subtract the first three Laurent terms from the last column. The remaining entries are bounded by \(4\sqrt P\,M_b^3\lambda^{-2n_0}\). Each cofactor has absolute value below \(\lambda^{n_3-n_0}\): in the basis \(1,\lambda^j,\lambda^{-j}\) its six terms are bounded by \(\lambda^{n_3-n_0}\), and conversion back divides by \(2\sqrt{10}>6\). Expansion gives the second boxed inequality.

### Growing denominator coverage

For \(b\le B\), both determinant bounds hold whenever \(n_0\ge5+\lceil\log_2 B\rceil\) and \(n_3\le2n_0\). This follows from \(P<2^{15}b^4\), the definition of \(M_b\), and \(\lambda>2^{50}\). Each dyadic window in \(t\) has \(n_3\le2n_0\), since \(n=E+St\). It therefore contributes at most three heights per anchor after removing the small exponents.

The anchor count is linear in \(B\). In fact, \((a-180b)^2+H^2=50000b^2\). Rotate the rational point \((100,200)\) on that circle by the rational unit-circle parameter \(u/v\), with \(\gcd(u,v)=1\). The resulting numerators and denominator are
\[
 X=100(v^2-u^2)-400uv,\quad
 Y=200(v^2-u^2)+200uv,\quad d=v^2+u^2.
\]
The common divisor of \(X,Y,d\) divides \(100000\), by taking \(100X+200Y=50000(v^2-u^2)\) and \(100Y-200X=100000uv\). Indeed \(\gcd(d,v^2-u^2,2uv)\le2\). The omitted parameter at infinity lies outside \(0<a<2b\). Thus a reduced anchor with \(b\le B\) has \(u^2+v^2\le100000B\). One explicit bound on the height count is
\[
6+\lceil\log_2 B\rceil+
3\bigl(2\lfloor\sqrt{100000B}\rfloor+1\bigr)^2
 \bigl(1+\lceil\log_2(T+1)\rceil\bigr).
\]
This is an upper bound for the anchored family only. It leaves larger denominators and the unanchored H91 problem open.

### Exact frozen control

For \(172/181\) the first threshold \(2^{16}P^3M_b^4\) has 409 bits. The second threshold is less than \(2^{250}\). Thus every integer-exponent window \([L,3L-5]\) with \(L\ge9\) contains at most three norm-square heights for this anchor. The frozen interval from \(n=E+10S\) to \(E+29S\) fits. The verifier also checks the original 79-adic pass and direct integer norm controls at smaller exponents. I reran the nine positive identities, all 47 protected negative checks and the \(e=73\) valuation control. No tenth protected integer witness was obtained.

Run `python3 -I -B check.py` and `python3 -I -B h91_crossphase.py`. Root exact controls passed. Independent proof review pending. Density bound scoped to anchored squares with restricted denominator, not all H91 hits.
