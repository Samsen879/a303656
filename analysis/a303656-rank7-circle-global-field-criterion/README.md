# Exact global circle-chart number-field test for the rank-7 norm

**The circle chart with radius \(101871\) is globally obstructed**, even though it passes the full rational-function norm tests at \(3,7,11\). Its exact resultant lies strictly between consecutive integer squares. I also reduced the global test for every nonzero rational radius to square checks in a single degree-27 field and a separate scalar condition at the anchor. The literal \(C\) remains **UNKNOWN**.

### Exact global criterion

Keep
\[
G(Y)=Y^{27}-Y^{20}+A,\quad F(T)=G(T^2),\quad
A=3^{540}-3^{113}+7986363,\quad T_0=5^5,\quad D=441\cdot39929.
\]
Let \(E=\mathbb Q(\beta)\) for \(G(\beta)=0\) and \(K=E(\alpha)\) for \(\alpha^2=\beta\). Reduction of \(G\) modulo \(2\) gives irreducible factor degrees \(8,19\), and reduction modulo \(5\) gives \(10,17\). The sets of possible proper factor degrees are disjoint, so \(G\) is irreducible. Since \(N_{E/\mathbb Q}(\beta)=-A<0\), \(\beta\) is nonsquare in \(E\). Also \(N_{E/\mathbb Q}(-\beta)=A\) has \(v_3(A)=1\). Thus \(F\) is irreducible and \(i\notin K\). Indeed, \(i\notin E\) by its odd degree, and \(E(\sqrt\beta)=E(i)\) would force \(-\beta\) to be square in \(E\).

For \(\phi_s(S)=T_0+2sS/(1+S^2)\) with \(s\in\mathbb Q^\times\), the exact criterion is
\[
\frac{F(\phi_s)}D\in N_{\mathbb Q(i)(S)/\mathbb Q(S)}
\quad\Longleftrightarrow\quad
C\in N_{\mathbb Q(i)/\mathbb Q}
\quad\text{and}\quad
(\alpha-T_0)^2-s^2\in K^{\times2}.
\]

The fibre over \(\alpha\) has quadratic radicand \(s^2-(\alpha-T_0)^2\). It is unramified at that zero of \(F\), since its only branch values are \(T_0\pm s\), and \(F\) is positive on the real line. The pulled-back zero orders are one. Therefore the fibre must acquire \(i\), and since \(i\notin K\), this happens exactly when the *negative* of the radicand is square in \(K\). The poles have even order. If the square test passes, pairing conjugate polynomial factors leaves a constant norm class, which is the class of \(C\) by evaluation at \(S=0\). In particular, the square test alone decides whether \(F(\phi_s)/F(T_0)\) is a norm.

### Finite test in degree 27 and the literal veto

Put \(B=\beta+T_0^2-s^2\) and \(\Delta=B^2-4\beta T_0^2\). Writing the desired square root as \(x+y\alpha\) gives \(xy=-T_0\). Thus the exact field test is to find \(z\in E\) with \(z^2=\Delta\), then check whether either \((B+z)/2\) or \((B-z)/2\) is square in \(E\). A square \(x^2\) from the second test recovers \(y=-T_0/x\). Each step can be checked by factoring a quadratic over \(E\).

Before either field calculation, the rational norm gives the necessary condition
\[
N_{E/\mathbb Q}(\Delta)=F(T_0+s)F(T_0-s)\in\mathbb Q^{\times2}.
\]
For \(s=101871\), the product is a 1797-bit integer strictly between consecutive squares. This rejects the chart without another prime test. The product as a polynomial in \(s\) is squarefree of degree \(108\): its two translated copies of \(F\) are irreducible and distinct. Its square equation defines a genus-53 curve, so only finitely many rational radii can pass even this necessary condition. That finiteness gives no list or effective bound here. [Faltings, finiteness of rational points](https://geodesic.mathdoc.fr/item/IM_1983__73_143051/)

A worked control separates the conditions. For \(F_*(T)=T^2+2\) and anchor zero, \(s=1\) gives square resultant \(9\), but \(-3\) is nonsquare in \(\mathbb Q(\sqrt{-2})\). For \(s=4\), the field test passes since \(-18=(3\sqrt{-2})^2\), and the actual norm identity is
\[
2+\left(\frac{8S}{1+S^2}\right)^2
=
\left(\frac{S^2-1+6S}{1+S^2}\right)^2+
\left(\frac{S^2-1-6S}{1+S^2}\right)^2.
\]

### Exact PARI/GP replay


`verify.py` is the root's independent SymPy finite-field/resultant replay, and `verify.gp` additionally implements the exact optional field square test. Tested literal radius 101871 fails the necessary norm. No result on the raw C.
