# A303656 theorem index · Wave 45

## Result

The native mixed linear denominator exclusion extends to **\(0<|c|\le2Y_2\)**. The proof below independently derives the two-scale quotient. It rules out \(\lambda\ne0\), and then proves the stronger restriction \(S(z,0)\equiv0\) before eliminating the remaining linear term \(M w\). This route closes the full interval without a scalar Pell assumption. The separately pinned #1160 shifted-lattice certificate was also fully replayed.

The scope is the same as [#1151](https://github.com/Samsen879/a303656/tree/c9b0d32330c304718806b7bf1374d3074fbd1578), with the enlarged denominator interval. Keep
\[
\begin{gathered}
C=20186395111860173428050,\quad U=696150,\quad W=156026934144900,\\
R_0=(127\cdot103\cdot131\cdot151+1)/2,\quad K=C-UR_0,\\
(Y,X_0,X_1,X_2,z,w)
=(5^{C/2},3^{C/2},3^{(K+U)/2},3^{K/2},5^{U/2},5^{(U+W)/2}).
\end{gathered}
\]
The original labels are \(H=Y^2+X_0^2,\ h_1=X_1^2+z^2,\ h_2=X_2^2+w^2\). The proposed common integer target satisfies \(H<n\le2H\), with three Gaussian numerators \(F_j\) of total degree at most 3 and integer real and imaginary coefficients of absolute value at most \(2^{18981}\), divided by \(cT\), where \(T=Y+\ell_1z+\ell_2w\), \(\ell_1,\ell_2\in\mathbb Z\), \(|\ell_i|\le64\), and \(0<|c|\le2w\). The proof uses only integrality of the three norm values \(n-H,n-h_1,n-h_2\). In particular it covers the subset with all six original marks. The literal labels come from [#765](https://github.com/Samsen879/a303656/pull/765); the proof is limited to this formula class.

## 1. Literal bounds and exact two-scale identity

Use \(B=18981\), \(M_*=4\cdot84^2\,2^{2B}\), \(\rho=X_0w/Y\) at the native point, and \(P_i=N(F_i)-N(F_0)\), \(\Delta_i=Y^2+X_0^2-X_i^2-z_i^2\), with \(z_1=z,\ z_2=w\). The pinned #1151 arithmetic replay certifies separation \(>2^{38647}\) between consecutive literal monomials through degree 8, \(X_2^3>16wY^2\), and \(2^{2B+24}w^2\rho<1\). It also checks \(8M_*<2^{38647}\) and \((4+129^2)M_*<2^{38647}\).

The native size bound is \(|F_j|<3|c|Y^2\le6wY^2\), using \(H<2Y^2\) and \(|T-Y|<Y/2\). If any pure cubic term in \(Y,X_0,X_1,X_2\) occurred in a real or imaginary part, the largest monomial in that part would have value \(>16wY^2\). Separation and the coefficient bound leave more than half of this value after cancellation. This would violate the native size bound. Hence all pure high cubics are absent, including \(Y^3,Y^2X_i,YX_iX_j\).

The literal norm data give \((P_1\Delta_2-P_2\Delta_1)_{\rm nat}=0\). This cross polynomial has coefficient \(\ell^1\) norm at most \(8M_*\). Separation therefore gives equality as polynomials. The \(\Delta_i\) are nonassociate irreducible rank-four quadrics and are monic in \(Y\). Hence \(P_i=R\Delta_i\) with integral polynomial \(R\), total degree at most 4.

Write \(F_j=Y^2 E_j(z,w)+G_j\), where \(E_j\) is affine and \(\deg_Y G_j\le1\). Each surviving monomial of \(G_j\) is at most \(YX_0w\); cubics include a low variable and at most one \(Y\). Thus
\[
|E_j|\le 2^{B+3} w,\qquad |G_j|/Y^2\le 2^{B+8}\rho.
\]
Since \(\deg_Y P_i\le4\), comparison of \(Y^4\) gives
\(S(z,w)=[Y^2]R=N(E_i)-N(E_0)\), an integral polynomial of total degree at most 2. Write
\[
S(z,w)=Az^2+B_1zw+Dw^2+L_1z+M w+\lambda .
\]
Here \(B_1\) is even by the Gaussian norm expansion. Bounds from \(F_j=Y^2E_j+G_j\) give \(|P_i/Y^4-S|\le 2^{2B+18}w^2\rho\) at the native point. Also \(|T/Y-1|\le128\rho\), \(|\Delta_i/Y^2-1|\le3\rho\), and \(|T^2\Delta_i/Y^4-1|<2^{13}\rho\). With \(c^2\le4w^2\), the literal equality \(P_i=c^2T^2\Delta_i\) now gives
\[
|c^2-S(z,w)|<2^{2B+24}w^2\rho<1.
\]
Both sides are integral, so \(c^2=S(z,w)\) at the native point.

Write \(R=SY^2+R_1Y+R_2\) and \(\Delta_i=Y^2+q_i\). The slices of \(P_i\) in \(Y^4,Y^3,Y^2\) are \(S,R_1,R_2+Sq_i\). Their combined coefficient norm is at most \(M_*\); \(\|q_i\|_1=3\). Thus \(\|R\|_1\le4M_*\) and \(\|T^2S\|_1\le129^2 M_*\). At the native point \(R-T^2S=0\). Separation proves the **formal** identity
\[
R=T^2 S(z,w).
\]
This argument establishes the widened identity directly from the native bounds.

## 2. A sign test at an arbitrary low-coordinate basepoint

The following extension of the negative-sign argument in #1151 is useful. Restrict \(z,w\) to a rational affine line \(z(t),w(t)\) and let \(L(t)=\ell_1z(t)+\ell_2w(t)\). Assume that the \(X\)-quadratic coefficients of \(F_j|_{Y=0}\) vanish at \(t=0\), \(S(t)>0\) at some real \(t\), and \(L(t)\) and \(z(t)^2-w(t)^2\) are nonzero polynomials. Then **\(S(0)=0\)**. Here all \(S(t)\) refer to this line.

At zero the leading degree-two parts in the high variables are \(Y\) times homogeneous linear forms. The two early norm differences after division by \(Y^2\) have Gram differences \(S(0)\operatorname{diag}(I_2,-E_i)\), with left coordinates \((Y,X_0)\) and right \((X_1,X_2)\). If \(S(0)>0\), each early Gram matrix has the same positive-definite left block and cross block; rank at most two forces zero Schur complements, whereas their right blocks differ. This is a contradiction.

If \(S(0)=-k<0\), write the anchor Gram matrix in blocks \((P,E;E^\mathsf{T},V)\). Then \(P\succeq kI_2\) and \(V=E^\mathsf{T}P^{-1}E\). The common early left block \(P-kI_2\) cannot be positive definite, by the same two-Schur argument. At rank zero it forces \(E=0\) by PSD. At rank one with positive eigenvalue \(\sigma\), the cross block is supported on that eigendirection; writing its row as \(v\), the early Schur complements are
\[
kE_i-\bigl(\sigma^{-1}-(\sigma+k)^{-1}\bigr)v^\mathsf{T}v\succeq0.
\]
Thus \(v\) is supported on each of the two distinct \(X_i\)-axes and is zero. In both cases \(E=V=0\). Consequently the anchor's \(X\)-slope has only a nonzero \(X_0\) column; the \(i\)-th early slope has a nonzero \(X_i\) column of squared length \(k\), supported in \(X_0,X_i\), with these two columns orthogonal.

Use \(T=Y+L(t)\) and write \(F_j=A_j+TB_j+T^2D_j\) over \(\mathbb Q(i)(t)\). The \(X\)-degrees are at most \(2,1,0\). The \(X\)-quadratic parts of \(A_j\) are \(t\) times fixed homogeneous quadratics: pure high cubics are absent, so replacing \(Y=0\) by \(Y=-L(t)\) leaves the \(X\)-quadratic coefficients unchanged, and these are affine in \(t\) and zero at the basepoint. They cannot all vanish identically, by applying the positive Schur argument to the leading high terms at a positive \(S(t)\). The common norm \(N(A_j)\) then gives degree exactly two in each \(A_j\). The \(X\)-linear parts of \(B_j\) at the basepoint retain the supports from the negative Schur computation, since \(D_j\) has \(X\)-degree zero. The argument does **not** require the entire affine remainder \(A_j(0,X)\) to vanish at the new basepoint.

Here is the factor check. From the \(T^0\) coefficient the \(A_j\) have equal norms. After unit phases and row conjugation, any aligned pair \(A\) has \(B_i-B_j\) divisible by \(A/\gcd(A,\bar A)\) from the \(T^1\) coefficient. Degree two forces equal \(B_i,B_j\), impossible by their distinct basepoint \(X\)-supports. If all three align and this quotient has degree one, their two slope differences against the anchor are proportional, impossible at zero by the independent private \(X_i\)-columns. Norm-one rational phases have finite nonzero limits at real \(t=0\), so the support comparisons apply. Unique factorization leaves all self-conjugate, or exactly one \(L_0^2\) row with the other two \(L_0\bar L_0\) for one nonreal affine-linear factor \(L_0\). Indeed, a fixed real factor with a nonreal one gives the degree-one case; two distinct nonreal conjugacy pairs have at most two choices after row conjugation; an irreducible nonreal quadratic or two \(L_0^2\) rows give an aligned pair of degree two.

For the mixed \(L_0^2/L_0\bar L_0\) assignment, reduce the \(T^1\) equation modulo \(L_0\) to get \(L_0\mid B_p\) in the \(L_0^2\) row \(p\). The \(X\)-direction of \(L_0\) is fixed by the homogeneous square in \(A_p\), a scalar times a fixed square. It lies in the support of \(B_p\)'s slope at zero. If \(p=0\), all \(A_j\) omit \(X_i^2\) and \(B_0\) omits \(X_i\); the early \(T^2X_i^2\) coefficient would be a norm equal to \(-S(t)\). If \(p\) is early, use the other early private axis: the \(p\)-th coefficient first forces the anchor slope to vanish there, and the other early coefficient again gives a norm \(-S(t)\). Both contradict positivity somewhere.

In the all-self-conjugate case, equal norms make the \(A_j\) proportional and comparing a nonzero quadratic coefficient \(t a_j\) makes the phases constant. Rotate to one real \(A\). The \(T^1\) coefficient gives \(B_j=B+iU_j\) with common real \(B\). Write \(D_j=d_j+iV_j\), \(\eta_i=d_i-d_0\). The \(X\)-linear parts \(u_j\) of the \(U_j\) are independent over \(\mathbb R(t)\): at zero each early private column is purely imaginary, its \(X_0\)-column is real by orthogonality, and the squared-length difference \(k\) forces a nonzero imaginary \(X_0\)-column in the anchor.

The \(T^2,T^3,T^4\) coefficients give
\[
\begin{aligned}
U_i^2-U_0^2+2A\eta_i&=S(X_0^2-X_i^2+L^2-z_i^2),\\
B\eta_i+U_i V_i-U_0 V_0&=-LS,\\
d_i^2+V_i^2-d_0^2-V_0^2&=S .
\end{aligned}
\]
The \(X\)-linear part of the middle equation and independence imply
\(\eta_2V_1=\eta_1V_2=(\eta_1-\eta_2)V_0=0\). Relabel the early rows so \(L^2-z_2^2\not\equiv0\); one such row exists since \(z^2-w^2\not\equiv0\). If \(\eta_2=0\), the first equation compares a difference of two affine squares with homogenized rank three. If \(\eta_1=0\) but \(\eta_2\ne0\), the last equation gives \(S=0\) since \(V_1=V_0=0\). If the two nonzero \(\eta_i\) are equal, subtracting the first equations again gives a homogenized rank-three form, since \(z^2-w^2\not\equiv0\). Otherwise all \(V_j=0\), so \(B\eta_1=B\eta_2=-LS\ne0\), impossible. This proves the sign test at the stated general basepoint.

## 3. Literal split valuations yield the formal annihilations

Use the fixed split kernel from [#1116](https://github.com/Samsen879/a303656/pull/1116). A nonzero Gaussian polynomial in the three \(X\)'s of degree at most two and the original coefficient size has valuation \(<d=170000\) at each split embedding of 5. In \(F_j|_{Y=0}\) the coefficient attached to \(z^u w^v\) satisfies this hypothesis, including \(u=v=0\) by absence of pure high cubics. The weights \(ua+vb\), with \(a=348075,\ b=78013467420525\), are separated by more than \(d\), and terms containing \(Y\) have weight at least \(C/2>3b+d\). Thus the first nonzero block of weight \(e\) has split valuation \(<e+d\); later blocks cannot cancel it. Norm integrality supplies at least \(v_5(cT)\) in some embedding for each row. These are literal comparisons that force **polynomial block vanishing**. No valuation statement is transferred to a nonnative specialization.

If both \(\ell_i=0\), \(v_5(T)=C/2\) forces \(Y\mid F_j\) formally. At the native low parameters, which have \(S>0\), the quotients are affine in the high variables. The positive two-Schur contradiction excludes this case.

Otherwise \(v_5(T)\ge a>d\), so the \(z=w=Y=0\) block vanishes in every row. Take the line from \((0,0)\) to the native low point. Its \(S\) is positive at the native endpoint, its \(L\) is nonzero (the native ratio \(w/z>64\)), and \(z^2-w^2\) is nonzero. The sign test gives \(\lambda=0\).

Now \(z\mid S_{\rm nat}=c^2\), so \(v_5(c)\ge\lceil a/2\rceil\). If \(\ell_1\ne0\), \(v_5(T)=a+v_5(\ell_1)\), so at \(Y=w=0\) both the weight-zero and the weight-\(a\) blocks vanish, and \(F_j|_{Y=w=0}\) is divisible by \(z^2\). If \(\ell_1=0\), \(v_5(T)=b+v_5(\ell_2)\) forces all \(w\)-free blocks at \(Y=0\) to vanish. In either case the \(X\)-quadratic terms at \(Y=w=0\) vanish **for every \(z\)**: with a factor \(z^2\), the remaining total degree is at most one.

Suppose \(S(z,0)\) is not identically zero. Choose a nonzero rational \(z_*\) near the native \(z\) with \(S(z_*,0)\ne0\) and \(S(z_*,w_{\rm nat})>0\). This is possible since the latter is strictly positive at the native \(z\) and a nonzero polynomial has finitely many roots. The vertical line \(z=z_*,w=t\) satisfies all sign-test hypotheses, including \(z_*^2-t^2\not\equiv0\) and \(\ell_1z_*+\ell_2t\not\equiv0\). The basepoint must have \(S(z_*,0)=0\), contradiction. This eliminates \(A,L_1,\lambda\); in particular the \(A<0\) branch in the scalar Pell pathway never arises here.

Consequently \(S=w(B_1 z+Dw+M)\) and \(v_5(c)\ge\lceil b/2\rceil\).

- **\(\ell_1\ne0\).** All \(w\)-free blocks of \(F_j|_{Y=0}\) vanish since their weights are at most \(3a\) and \(v_5(cT)\ge\lceil b/2\rceil+a>3a+d\). Comparing the formal identity at \(Y=0\) shows \(w^2\mid(\ell_1z+\ell_2w)^2S\Delta_i|_{Y=0}\), thus \(w^2\mid S\).
- **\(\ell_1=0\).** The required depth is at least \(b+\lceil b/2\rceil\), so blocks with \(w\)-degree zero or one, of weights at most \(b+2a\), vanish. Thus \(w^2\mid F_j|_{Y=0}\), and the identity with \(T=\ell_2w\) implies \(w^2\mid S\).

Therefore \(M=B_1=0\) and \(S=Dw^2\), where \(D>0\) by the literal square identity. If \(\ell_1\ne0\), the new depth \(v_5(cT)\ge b+a\) kills the block \(w^1z^0\) at \(Y=0\). Thus \((F_j|_{Y=0}/w)|_{w=0}=z J_j\) with \(J_j\) affine. After dividing the norm identity at \(Y=0\) by \(w^2\), setting \(w=0\), and canceling \(z^2\), the affine norm differences are \(D\ell_1^2(X_0^2-X_i^2-\mathbf 1_{i=1}z^2)\). If \(\ell_1=0\), divide \(F_j|_{Y=0}\) by \(w^2\) and set \(w=0\); the same affine differences have coefficient \(D\ell_2^2>0\). In both cases the early quadratic Gram matrices share the positive \(X_0\) block and cross block. Their Schur complements have ranks at most one and difference of rank three on \((X_1,X_2,z)\). This contradiction finishes the widened proof.

## 4. Scalar Pell replay, dependencies and density result

The independent local run of [#1160 at a5888df454f6](https://github.com/Samsen879/a303656/tree/a5888df454f66f432a08c8698da69d8627219cad) matched the announced outputs for both \(D=2,3\) and both matched positive controls. Its exact claim is at \(r=5^{78013467072450}\) with \(A<0\) and \(|A|,|h|\le M_*\), for \(u^2=Dr^2+2hr+A\). It is a scalar impossibility certificate. The new proof does not need to reduce to those two Pell cases because it excludes \(A\ne0\) formally. The independent local #1151 arithmetic replay provides the native size and spacing bounds. The #1116 inverse checker reaccepted the exact frozen matrix regenerated in Wave 43, whose earlier full generation checked congruences and the lattice determinant. [Run receipts](receipts/runs.json) · [Source pins](source-map.json)

The earlier [#367](https://github.com/Samsen879/a303656/tree/71d8af2349acfc9cd77a1e15d98aafa6a711441b) normalized asymptotic upper limits remain **\(224885250841757/10^{18}\)** globally and **\(227577731963248/10^{18}\)** in each fixed mod-216 slice. This bounded formula exclusion supplies no new density estimate. The previously indexed #356, #693 and #765–774 retain their separate scopes.

Run the local bundle verifier with:

    python3 -I -S -B check.py

The standalone theorem is [draft #1167](https://github.com/Samsen879/a303656/pull/1167).
