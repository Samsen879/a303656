**A prime-free obstruction applies to a moving family of negative square-class parameters on the original Pell-250 orbit.** If \(X=-a^2\) is the required elliptic-curve coordinate, take \(a/Y=m/n\) with \(0<m<2n\) and require \(4-(m/n)^2\) to be a rational square. Then any chart point forces
\[
\boxed{Y^2\le7422\,n^4.}
\]
The ratio may vary with the protected index. In particular, no fixed denominator menu works at unbounded protected height in this family. This is a chart obstruction. No protected raw \(+2\) norm was certified.

### A pointwise bound from the square equation

Write \(4-(m/n)^2=(l/n)^2\) with positive integers \(m,l,n\). The moving \(+2\) quartic becomes
\[
(n^2j)^2=(mlY^2)^2+176m^2n^2Y^2-7100n^4.
\]
If \(j\) is rational, \(n^2j\) is an integer because its square is integral. Set
\[
B=\frac{88mn^2}{l},\qquad H=mlY^2+B.
\]
Then \(H^2-(n^2j)^2=B^2+7100n^4>0\). Since \(H\) has denominator dividing \(l\), the positive gap \(H-|n^2j|\) is at least \(1/l\). Therefore
\[
Y^2\le\frac{7100n^4}{m}+\frac{7744mn^4}{l^2}.
\]
Both \(m,l\) are even, and the positive integer legs \(m/2,l/2\) have hypotenuse \(n\). Hence \(m\ge2\) and \(l^2\ge4(2n-1)\), giving the stated bound. If both \(m/n\) and \(l/n\) are at least \(\epsilon>0\), the same inequality gives the stronger \(Y^2\le(7100/\epsilon+15488/\epsilon^2)n^3\).

The extra square condition also raises the geometry from genus one to **genus three** at each fixed positive integer \(Y\). Parametrize \(a/Y=4u/(1+u^2)\). This degree-two map branches at \(a=\pm2Y\), where the original quartic has value \(704Y^2-7100\ne0\). Its four simple zeros therefore pull back to eight simple zeros, and the resulting degree-eight double cover has genus three.

### Exact controls

- **Chart point off the protected orbit.** At \(Y=15\), the Pythagorean ratio \(a/Y=8/5\), with complementary ratio \(6/5\), gives \(a=24,\ j=530\). The resulting scaled Gaussian coordinates are \((-19,265)\).
- **Integer raw norm outside the chart, at an off-orbit trace.** At \(Y=20001\),
  \[
  \frac{(Y^2+44)^2-1775}{125}=34931259^2+7750061^2.
  \]
  Yet the scaled norm has valuation two at \(11\), and \(2(Y^2+44)\equiv7\bmod11\) is nonsquare. Thus the moving chart has no local point at \(11\), despite the integer norm. This trace does not come from an integer Pell-250 point.

The protected progression was unchanged. I reran the complete 47-negative verifier, and the replay checks the exact \(e=73\) residue at the named indices. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The bound is specific to the additional rational square condition on a/Y, and the explicit raw norm is off the Pell orbit.
