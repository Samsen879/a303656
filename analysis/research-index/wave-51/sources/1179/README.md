# Real polynomial sign obstruction for the original three labels

Scope: let (Y,X0,X1,X2,z,w) be the original six native monomials in `verify.py`; set H=Y²+X0² and h_i=X_i²+z_i² with z_1=z, z_2=w. The result excludes common H<n≤2H with three representations n−h_i=N(F_i)/(cT)² (h_0=H), each F_i an integral Gaussian polynomial of total degree at most three with each real or imaginary component coefficient at most 2^18981 in absolute value, and T=Y+ell_1 z+ell_2 w with both ell integral and bounded by 64. It makes no claim about arbitrary integer representations.

The same native monomial separation as in [#1173](https://github.com/Samsen879/a303656/pull/1173) converts the vanishing cross product into a formal identity P_i=R Delta_i: the distinct monic quadrics Delta_i=Y²+X0²−X_i²−z_i² are irreducible by rank and their product has no common factor, so the common integral quotient has total degree at most four. Its value is c²T². In F_i=Y²E_i+YL_i+U_i after height exclusion, E_i has X degree zero. In comparing Y⁴,Y³,Y² coefficients, one obtains |S|≤M_* w², deg_X R_1≤2, and deg_X(R_2−D)≤3. The coefficient l1 bound after subtracting ST² and D is at most A_*: the original coefficient layers have total l1 ≤ M_*, the Delta_i constant coefficient has l1=3, and ||T²||_1≤129². Since X0²>Yw and X0<Y, all remaining terms have the displayed bound below.

**The exclusion extends to \(\displaystyle 0<|c|\le \frac{X_0X_2}{16Y}\)** in the same native three-label model. This closes \(D=2\) and every positive \(D\) on the first \(YX_2^2\) support. It also crosses \(YX_1X_2\) and \(YX_1^2\). The new obstruction is a polynomial factorization over \(\mathbb R\), so this extension uses no enlarged split lattice.

### Sign obstruction for the two early variables

In the stated range, height gives \(|F_i|\le YX_0X_2/4\). Separation excludes \(YX_0X_j\), \(Y^2X_j\), and \(Y^3\). Thus the pure-high part of the \(Y\)-linear cubic is \(YQ_i(X_1,X_2)\), with \(Q_i\) homogeneous quadratic. Let \(A_i(X)\) denote the homogeneous pure-\(X\) cubic part.

Use the formal identity \(P_i=R\Delta_i\), where \(P_i=N(F_i)-N(F_0)\), and write \(R=SY^2+R_1Y+R_2\). The \(X\)-quartic part of \(R_2\) is
\[
D(X_1,X_2)=N(Q_i)-N(Q_0),\qquad i=1,2.
\]
The top \(X\)-degree parts in the coefficients of \(Y\) and \(Y^0\) give
\[
\Re(\overline Q_i A_i)=\Re(\overline Q_0 A_0),\qquad
N(A_i)-N(A_0)=D(X_0^2-X_i^2).
\]

Suppose \(D>0\) somewhere. Freeze real \(X_1,X_2\) at a point where \(D>0\) and \(X_1^2\ne X_2^2\), which exists by continuity. Now \(m=N(Q_1)=N(Q_2)=N(Q_0)+D>0\) is constant in \(X_0\). Write \(\overline Q_i A_i=C+iG_i\), with common real part \(C\). The early difference gives
\[
(G_1-G_2)(G_1+G_2)=mD(X_2^2-X_1^2)\ne0.
\]
Both factors, and hence both \(G_i\), are constant as polynomials in \(X_0\). If \(j=N(Q_0)>0\), then
\[
N(A_1)-N(A_0)
\le \frac{G_1^2}{m}+\left(\frac1m-\frac1j\right)C^2
\le \frac{G_1^2}{m}.
\]
If \(j=0\), then \(C=0\) and the same upper bound holds. Either bound contradicts \(D(X_0^2-X_1^2)\) as \(|X_0|\to\infty\). Thus **\(D(X_1,X_2)\le0\) everywhere**. For the first support this says directly that \(N(d_i)-N(d_0)\le0\), including the proposed \(D=2\) case.

### Return to the verified range

The coefficient comparisons give \(\deg_XR_1\le2\) and \(\deg_X(R_2-D)\le3\). With \(M_*=4\cdot84^2\,2^{37962}\) and \(A_*=(4+129^2)M_*\), the literal equation \(R=c^2T^2\) now yields
\[
c^2
\le \frac{D}{T^2}+M_*w^2+
4A_*\!\left(\frac{X_0^2w}{Y}+\frac{X_0^3w}{Y^2}\right)
<2^{38020}\frac{X_0^2w}{Y}
<\frac{X_2^4}{256Y^2}.
\]
This returns to the preceding unconditional range \(|c|<X_2^2/(16Y)\). The exact verifier checks the native inequalities, including \(X_1^2<X_0X_2/16\), so the new range genuinely crosses all three \(X_0\)-free \(YX^2\) terms. The next uncontrolled support is \(YX_0X_2\), where the frozen \(Q_i\) can depend on \(X_0\).

### Matched controls

- **Allowed negative sign, with the full original label polynomials.** Put \(p=X_2^2\) and take
  \[
  F_0=p(Y+iX_0),\qquad F_1=p(z+iX_1),\qquad F_2=p(w+iX_2).
  \]
  Then \(P_i=-p^2\Delta_i\) exactly. This verifies the sign boundary in the formal identity and fails the literal equation \(R=c^2T^2>0\).

- **Positive \(D=2\) passes the early-pair test and fails the anchor.** Take \(Q_0=0,\ Q_1=Q_2=(1+i)p\) and \(A_1=i(1+i)pX_2,\ A_2=i(1+i)pX_1\). These satisfy the early-pair factor identity and have common real part zero. At \((X_0,X_1,X_2)=(2,0,1)\), the anchor equation would require \(N(A_0)=2-2\cdot4=-6\).

Run `python3 -I -S -B verify.py` for directed exact rational comparisons and matched arithmetic controls.
