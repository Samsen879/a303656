# Exact ninth-layer count on a surviving index-1 parent

**The index-1 parent \((a,b)=(5,0)\) has exactly \(30\cdot11^{24}\) roots modulo \(11^9\).** The regular stratum contributes \(20\cdot11^{24}\), and the singular stratum contributes \(10\cdot11^{24}\). I assembled and checked a full 32-coordinate ninth-layer root in each stratum. A third control is a genuine eighth-layer root whose original 33-row Jacobian lift is inconsistent.

### Scope and reduction

The scope is catalog index 1, twist \(1\), gauge \(x_2=1\), and the single mod-\(1331\) parent with free coordinates \((477,968,1009,1001,1254)\). The free indices are \(27,\ldots,31\), numbered from zero. For the carry computation I used the **unreduced** section
\[
h_*=(3139,6292,1009,1001,2585),\qquad h=h_*+11^3u.
\]

Set \(p=11\). The 27 unit rows give a unique original-coordinate graph at every precision used here. At precision \(p^9\), its six residual rows are quadratic in \(u\) because the input change is divisible by \(p^3\). The 21 quadratic nodes verify that original rows \(28,29,30,31\) vanish modulo \(p^9\) throughout this parent. They also give the complete modulo-\(p^3\) coefficients of the two divided heads \(H=F_{14}/p^6\), \(B=F_{15}/p^6\).

Write \(u=(x,y,r,s,t)\), \(X=x-2r-7s-t\), \(Y=y-7r-4s-t\), and \(\ell=Y-2X-9\). The leading heads are
\[
\bar H=\ell\bigl(7(Y+1)+3\ell\bigr),\qquad \bar B=2\ell^2.
\]
Their common zeros have \(Y=2X+9\). Let \(K=(2,7,1,0,0)\), \(E=(7,4,0,1,0)\), \(W=(1,1,0,0,1)\), and take the literal first-digit section \(u_0=(X,Y,0,0,0)+rK+sE+tW\). All field digits in this section use representatives \(0,\ldots,10\). Write the next two digits as \(u=u_0+pv+p^2w\).

- **Regular points, \(Y\ne10\).** There are ten \((X,Y)\). The eighth-layer \(B\)-carry is a quadratic in \(z=r+7t\) with two simple roots for each point, giving \(20p^2\) compatible \(u_0\). At each such \(u_0\), the eighth-layer \(H\)-equation fixes one normal coordinate of \(v\). The ninth-layer \(B\)-equation then fixes the \(K\)-coordinate of \(v\), with slope equal to the nonzero derivative of the eighth-layer quadratic at \(z\). Indeed, \(D\bar B=0\) and the leading quadratic of \(B\) is constant along \(K\). Finally the ninth-layer \(H\)-equation fixes one normal coordinate of \(w\). The weight is \(p^3p^4p^{15}=p^{22}\) per compatible \(u_0\), including all three unrestricted top digits.
- **Singular point, \((X,Y)=(6,10)\).** The eighth-layer heads give \(t=3r+7\bmod p\), with \(s\) free. At these \(u_0\) both leading gradients vanish. For \(\lambda=X(v)+5Y(v)\), the ninth-layer \(B\)-carry is
  \[
  8\lambda^2+\beta\lambda+\gamma,\qquad
  \beta^2-32\gamma=r^2+7\pmod{11}.
  \]
  This is the transverse quotient. The ninth-layer \(H\)-carry changes by \(r\) under a unit \(K\)-shift of \(v\). At \(r=0\), the discriminant is the nonsquare \(7\). For every compatible \(\lambda\) at \(r\ne0\), there are \(p^3\) choices of \(v\) after imposing \(H\), and \(p^{20}\) choices of \(w\) and the top digits. The numbers of \(\lambda\)-roots for \(r=0,\ldots,10\) are \(0,0,1,2,2,0,0,2,2,1,0\). Summing over the free \(s\) gives \(10p^{24}\).

The arithmetic uses the full original carries at the displayed integer section. The replay tests the singular discriminant and directional slopes at three \(s\)-nodes for each \(r\). This suffices because the divided constant is quadratic in \(s\) and the divided derivative is affine in \(s\). No free top digits are enumerated.

### Exact replay

Run `python3 -B verify.py FROZEN_DIR` with the two files from the pinned catalog directory. The verifier checks their SHA-256 digests and prints all three original-coordinate controls. [Frozen evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
