# Count the exact two-digit carry under a regular p-adic pivot

A two-digit shortfall releases two pivot digits. The first new equation is linear. The second contains the carry from that linear equation and, when the old precision is just \(p\), a quadratic term from both original equations.

### Exact two-digit transfer

Let \(F,G\in\mathbb Z_p[x,y,z]\), and fix a residue branch on which \(F_z\) is a unit and \(w=F(x,y,z)\) is a valid coordinate. Count
\[
F\equiv0\pmod{p^\ell},\qquad G\equiv t\pmod{p^{\ell+2}},
\qquad \ell\ge1,
\]
on a branch of depth at most \(\ell\).

Fix an old pair \((x,y)\bmod p^\ell\), choose integer representatives, and evaluate the coefficients below at the unique point above them with \(F=0\) in the specified branch. Write \(g\) for the value of \(G\) there. This pair contributes only if \(t\equiv g\bmod p^\ell\). Put \(e=(t-g)/p^\ell\bmod p^2\).

Let \(d=(a,b,c)\bmod p^2\) record the two new digits of \(x,y,w\), respectively, so \(w=p^\ell c\). Define
\[
V=\left(a,b,\frac{c-F_xa-F_yb}{F_z}\right),\qquad
L(d)=\nabla G\cdot V,
\]
and
\[
Q(d)=H_{2,G}(V)-\frac{G_z}{F_z}H_{2,F}(V),
\]
where \(H_{2,F}\) and \(H_{2,G}\) are the homogeneous quadratic Taylor terms at the chosen point. The exact test is
\[
\boxed{L(d)+p^\ell Q(d)\equiv e\pmod{p^2}.}
\]
Indeed, the first-order change in the original coordinates is \(p^\ell V\). Holding \(w\) at its prescribed value requires the second-order \(z\)-correction \(-p^{2\ell}H_{2,F}(V)/F_z\). Substitution into \(G\) gives the displayed \(Q\). Terms of degree three and higher vanish at the required precision. In particular, the quadratic correction contributes in this unscaled problem precisely at \(\ell=1\).

Write \(d=d_0+pd_1\), using fixed field representatives for \(d_0\), and put \(\eta=\mathbf1_{\ell=1}\). The two digit equations are
\[
\bar L(d_0)=\bar e,\qquad
\bar L(d_1)=\frac{e-L(d_0)}p-\eta\,\bar Q(d_0)\pmod p.
\]
The division in the second equation is performed after the first equation passes.

- **If \(\bar L\ne0\)**, a unit coefficient fixes both digits of one variable once the other two variables are chosen. There are exactly \(p^4\) lifts per old pair. In particular, \(G_z/F_z\) a unit allows both released pivot digits to be recovered uniquely from the free digits.
- **If \(\bar L=0\)**, first require \(p\mid e\). The remaining condition is
  \[
  \overline{L/p}(d_0)+\eta\,\bar Q(d_0)=e/p\bmod p.
  \]
  Each field solution contributes exactly \(p^3\) lifts, since all digits of \(d_1\) are free. A direction in the radical of \(\eta\bar Q\) on which \(\overline{L/p}\) is a unit eliminates one field variable and gives \(p^2\) field solutions. If the linear form vanishes on the radical, complete the square on the nonsingular part and count its quadratic fiber, leaving the radical coordinates free.

These counts are in original coordinates modulo \(p^{\ell+2}\), since the pivot coordinate change is bijective at that precision. Counting modulo \(p^N\) with \(N\ge\ell+2\) multiplies them by \(p^{3(N-\ell-2)}\).

### Literal enumeration at \(p=11\)

Work on \(x,y,z\equiv0\bmod11\), with \(F=z+z^2-x\), \(\ell=1\), and \(p=11\).

First take \(G=z-x+x^2\) and \(t=p\). The first pivot digit is \(1\), so write \(w=p+p^2c_1\). If \(x\equiv pa\bmod p^2\), then \(z\equiv p(a+1)\bmod p^2\). Using \(G=w-z^2+x^2\) gives
\[
c_1=2a+1\bmod11.
\]
There are **\(11^4=14{,}641\)** triples modulo \(11^3\), with exactly \(11^3\) for each value of \(c_1\). At \(a=0\), the literal triple \((0,0,11)\) has \(F=132\), \(G=11\), and \(c_1=1\). This checks the quadratic carry directly.

Now keep \(F\) and take \(G=x^2-z^2\), \(t=p^2\tau\). The entire linear form vanishes. If \(x\equiv pa\) and \(w\equiv pc\bmod p^2\), the first-digit condition is
\[
-c(2a+c)=\tau\bmod11.
\]
For each of the ten nonzero \(c\), exactly one \(a\) works. At \(c=0\), all eleven \(a\) work when \(\tau=0\), and none work otherwise. The first digit of \(y\) and the three second digits are free. The exact counts are therefore **\(21\cdot11^4=307{,}461\)** at \(\tau=0\) and **\(10\cdot11^4=146{,}410\)** at every nonzero \(\tau\bmod11\). Here the quadratic carry changes the fiber size itself.

Replay the exhaustively enumerated residues with `python3 -I -S -B verify.py`.
