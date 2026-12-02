# Read both native small-k dyadic gates from a shared quotient block

The actual quotient modulo the dyadic read is preserved before dividing. The finite comparison checks carry/no carry, not native acceptance. The common block is missing at full scale; low-prefix indistinguishability in the integer relaxation is not a general computational lower bound.

The literal dyadic mark gives two exact low-order gates for the native small-\(k\) slopes:
\[
r=46:\ s\equiv2\pmod4,\qquad
r=104:\ s\equiv4\pmod8.
\]
Both gates reduce to **one common quotient block**, with a short list of possible endpoint carries. I verified the native dyadic projections and an exact smaller comparison. I did not recover the native block or veto either rounded slope.

### The physical gate and the missing datum

The dyadic calculation retains the actual quotient. For \(e=2^{v_2(r)}\), read \(F\) modulo \(128e\), require \(2e\mid F\), and obtain \(q\bmod128\) by dividing by \(e\) before inverting the unit part of \(p\). Then take the two halves and check \(W_0^2+V^2\equiv16\bmod64\). Its exact slope projections are the classes above. The surviving pairs also require \(k\equiv0\bmod4\) for \(46\) and \(k\equiv6\bmod16\) for \(104\). Passing the slope gate still leaves those \(k\)-conditions, the other marks, pole cancellation, and ordinary height.

Set \(N=3^K(3^U-1)\), \(g=5^\nu\), and write \(N=gQ+R\), \(0\le R<g\). For either cofactor put \(D_r=5^{32}+Gr^2\), \(\rho=r/2\). The actual rounded slope is \(s=2\lfloor x_r\rfloor\), where
\[
x_r=\frac12+\frac{r g(N-J)}{2(D_rg^2+E)},\qquad
J=5^{U+W}-5^U,\quad E=3^C-3^{K+U}-5^U.
\]
Let \(x_{0,r}=\tfrac12+rN/(2D_rg)\). The native one-sided bound gives \(0<\epsilon_r=D_r(x_{0,r}-x_r)<1/2\).

Take \(d=2\) for \(46\) and \(d=4\) for \(104\). With
\[
(w,e')=\operatorname{divmod}\!\left(\rho\left(Q\bmod\frac{D_rd}{\gcd(\rho,d)}\right),D_r\right),
\]
the gate tests \((w+c)\bmod d\), where the exact carry is
\[
c=\mathbf1_{\{\,2(e'+\rho R/g-\epsilon_r)\ge D_r\,\}} .
\]
The weak inequality retains the exact floor convention at an integer endpoint. The carry is zero if \(2e'+2\rho\le D_r\), and one if \(2e'\ge D_r+1\). Only the intervening **23 or 52** values of \(e'\), respectively, can need a comparison involving the lower remainder.

Thus one sufficient block for both gates is
\[
Q\bmod L,\qquad L=2D_{46}D_{104},
\]
since \(2D_{46}\) and \(D_{104}\) are coprime. In particular the \(104\) gate needs \(Q\bmod D_{104}\), with no factor \(4\) in that quotient modulus. Equivalently, the unresolved block can be written
\[
Q\bmod L=(N-R)g^{-1}\bmod L .
\]
The terms \(N\bmod L\) and \(g^{-1}\bmod L\) are efficient modular-power computations. The missing term is **\((N\bmod5^\nu)\bmod L\)**.

There is a precise limit to a low-prefix shortcut. Since \(5^{65}<L<5^{66}\), fixing \(N\bmod L\) and even \(N\bmod5^{\nu-66}\) still permits every \(Q\bmod L\) in the integer relaxation. The remaining 66 digits let \(R\) run over \(5^{66}\) consecutive steps of size \(5^{\nu-66}\), a unit modulo \(L\). Choose \(R\bmod L\) to give the desired quotient block. The two gate outcomes can then be set independently in the no-carry region by CRT. For \(46\), use \(e'=0\) and either parity of \(w\). For \(104\), use \(e'=0\) or \(2\); here \(w\equiv-e'\bmod4\). These are statements about the information in those residues. They do not rule out a special identity for the actual power \(N\).

### Standalone bounded comparison

The checker verifies the native dyadic projections without expanding native powers. The smaller actual \(3,5\) example checks one carry and one no-carry against direct exact rounding. Its outputs concern the rounding gates only.

