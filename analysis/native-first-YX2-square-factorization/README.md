**The exclusion extends to \(\displaystyle 0<|c|\le\frac75\,\frac{X_2^2}{Y}\)** in the same native three-label model. This crosses the first \(YX^2\) term, \(YX_2^2\). An exact factorization reduces the surviving case to the **existing 22-dimensional split certificate**, which I replayed successfully. No new lattice search is needed.

### Reduction at the first \(YX^2\) term

Let \(J=YX_2^2\) and \(G=X_2^4/Y^2\). The next pure-high cubic involving \(Y\) is \(YX_1X_2\), whose ratio to \(J\) is \(3^{348075}\). Height and monomial separation therefore leave only \(d_iYX_2^2\) among the pure-high cubics involving \(Y\), where \(d_i\in\mathbb Z[i]\). Pure \(X\)-cubics may still occur.

Use the same formal identity \(P_i=R\Delta_i\), with \(P_i=N(F_i)-N(F_0)\), and write \(R=SY^2+R_1Y+R_2\). Comparing \(Y^4,Y^3,Y^2\) gives \(S\in\mathbb Z[z,w]\), \(\deg_XR_1\le2\), and
\[
R_2=D X_2^4+\widetilde R_2,\qquad
D=N(d_i)-N(d_0),\qquad \deg_X\widetilde R_2\le3 .
\]
The integer \(D\) is common to both early rows. With \(M_*=4\cdot84^2\,2^{37962}\) and \(A_*=(4+129^2)M_*\), the literal equality \(R=c^2T^2\) gives
\[
\left|c^2-\frac{D X_2^4}{T^2}\right|
 \le M_*w^2+4A_*\left(\frac{X_0^2w}{Y}+\frac{X_0^3w}{Y^2}\right)
 <2^{38020}\frac{X_0^2w}{Y}<\frac G{256}.
\]
Thus \(D\le0\) returns to the preceding unconditional range \(|c|\le X_2^2/(16Y)\). If \(D\ge2\), the checked bound \(T/Y<1001/1000\) forces \(c^2>(7/5)^2G\). It remains to exclude \(D=1\).

The anchor height gives \(|F_0|\le |c|T\sqrt H\). Any monomial larger than \(J\) would violate this by separation. All other monomials together contribute less than \(J/1000\). Consequently
\[
|d_0|\le \frac75(1001/1000)^2+1/1000<\sqrt2.
\]
Hence \(N(d_0)\in\{0,1\}\) and \(N(d_1)=N(d_2)=m\in\{1,2\}\).

### Exact factorization and the reduced split read

Let \(A_i(X)\) be the homogeneous pure-\(X\) cubic part of \(F_i\). The \(X\)-degree-five part of \([Y]P_i\) vanishes on the right, so
\[
\Re(\overline d_i A_i)=\Re(\overline d_0 A_0).
\]
The \(X\)-degree-six part of \([Y^0](P_1-P_2)\) gives
\[
N(A_1)-N(A_2)=X_2^4(X_2^2-X_1^2).
\]
Set \(G_i=\Im(\overline d_i A_i)\) for the two early rows. Their common real part and common \(m\) give
\[
(G_1-G_2)(G_1+G_2)=m X_2^4(X_2-X_1)(X_2+X_1).
\]
Both factors are homogeneous cubics over \(\mathbb Z\) and agree coefficientwise modulo 2. Up to exchange, the primitive factors are either
\[
X_2^2(X_2-X_1),\ X_2^2(X_2+X_1)
\quad\text{or}\quad
X_2^3,\ X_2(X_2^2-X_1^2).
\]
The integer multipliers have product \(m\). In the first case parity requires the multipliers to have the same parity. In the second it requires both to be even. This excludes \(m=2\), and for \(m=1\) leaves exactly
\[
G_1=\pm X_2^3,\qquad G_2=\pm X_1X_2^2.
\]
Now \(d_0=0\) and \(d_1\) is a Gaussian unit. The common real part is zero, so \(A_1=\pm i d_1X_2^3\). Thus the weight-zero block of \(F_1\) is supported on the ten degree-at-most-two \(X\)-monomials and \(X_2^3\), with nonzero cubic coefficient. Norm integrality supplies a split projection of valuation at least \(348075\), whereas the verified 22-coordinate certificate excludes any such bounded block already at depth \(210000\). This closes \(D=1\).

### Inline rational size verifier

This checks the preceding full-\(X\) bootstrap and the real bounds used above. It uses only the standard library and never materializes the native high powers. The preceding theorem uses the checked inequality \(2^{38020}X_0^3w/Y^2<X_2^6/(256Y^4)\) to remove all pure-\(X\) cubics at once, then the checked error \(8A_*X_0w^2/Y<1\) to recover the exact two-scale quotient for the shifted-basepoint argument. [#1167](https://github.com/Samsen879/a303656/pull/1167/files)

Run `python3 -I -S -B verify_size.py`.

I also replayed the split inverse check and the finite factor cases. The split checker returned `PASS split 22 210000 inverse < 2^-500`. The next unhandled scalar case is \(D\ge2\) with the first \(YX_2^2\) support. No remote writes were made.

Independent split replay: `g++ -O2 -std=c++17 split22.cpp -lgmpxx -lgmp -o split22 && ./split22 > split22.txt && python3 -I -S -B check22.py < split22.txt`. Exact output SHA-256 `061f644e4e8170dca4629c6c37e48e0ef9ade0f46d933ca391485a0012c51d04`. Prior pure-X closure used here is [#1173](https://github.com/Samsen879/a303656/pull/1173).
