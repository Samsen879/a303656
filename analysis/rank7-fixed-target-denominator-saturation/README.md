I verified both literal quaternion anchors in draft #2275 and obtained two extensions. The first gives the exact two-sided denominator cost for a **fixed rational Gaussian target**. The second connects that cost to a **factorization-free congruence test** built from the width-two parameter. The actual O3 coordinates and their cross-products give no modulus reduction on literal \(C\). **\(C\) remains UNKNOWN.**

### O3 audit and fixed-target denominator law

The two identities reproduce exactly:
\[
a^2+b^2-32\cdot4881=C,\qquad
x^2+y^2+746^2\cdot4881=C .
\]
The Gaussian pairs have norms \(C+156192\) and \(C-2716354596\), respectively. The one-sided slice proof applies to the positive-sign anchor \(\beta=a+bi+(4+4i)j\) in the indefinite order \(R\). Indeed, for \(z\in\mathbb Q(i)\), the \(j\)-coefficient of \(\bar\beta z/C\) is \(-(4+4i)\bar z/C\). Its double must be integral for membership in \(R\), and \(2(4+4i)\) is invertible modulo \(C\). This gives the slice \(C\mathbb Z[i]\) and the one-sided cost \(Cq/h\) for the target below. The two-sided lifting argument uses the indefinite order. [Draft #2275](https://github.com/Samsen879/a303656/pull/2275)

**Fixed-target extension.** Let \(g=(r+si)/q\) have norm \(C\), with \(q>0\), \(\gcd(r,s,q)=1\), and \(h=\gcd(r,s)>0\). Then
\[
\boxed{\min_{u\beta v=g}\operatorname{den}_R(u)\operatorname{den}_R(v)=hq}
\]
over rational norm-one pairs. The minimum is attained with \(u\in R^1\).

For the lower bound, put \(t_p=\min(v_p(r/q),v_p(s/q))\). If \(t_p<0\), the product of denominators must clear the target. If \(t_p>0\), use \(\beta=u^{-1}gv^{-1}\) and the local primitivity of \(\beta\). In either case the denominator product has valuation at least \(|t_p|\).

For attainment at \(p\mid C\), work in \(R_p\simeq M_2(\mathbb Z_p)\). Determinant-preserving row and column operations put \(\beta\) and \(g\) into the forms \(\operatorname{diag}(1,C)\) and \(\operatorname{diag}(p^{t_p},C/p^{t_p})\). Aligning their left bases gives an integral \(u_p\) and a right multiplier of denominator \(p^{|t_p|}\). Lift the \(u_p\) simultaneously modulo \(p^{v_p(C)+\max(0,-t_p)}\), then set \(v=\beta^{-1}u^{-1}g\). The indicated precision preserves the local denominator. Away from \(C\), both \(\beta\) and \(u\) are units. Multiplying the local costs gives \(hq\). [Voight, Theorem 28.2.11(c)](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_28)

### Width-two congruence and denominator support

Put \(P=39929\), \(T=PC\), \(a_0=\lfloor\sqrt T\rfloor\), \(M=T-a_0^2\). For a nonzero primitive parameter \(X/Z\), define
\[
G=\gcd(X^2,T),\quad U=X^2/G,\quad V=TZ^2/G,\quad L=\gcd(C,UV).
\]
Let \(S_{\rm deep}\) and \(S_{\rm shallow}\) be the full prime-power blocks of \(C\) supported on \(\gcd(C,U)\) and \(\gcd(C,V)\). These are computable by gcd saturation. Set \(S=S_{\rm deep}S_{\rm shallow}\).

At \(p^e\Vert C\), the two blocks correspond to \(2v_p(X)>e\) and \(2v_p(X)<e\). The remaining primes have exact equality, so
\[
C=S H^2,\qquad H=\gcd(X,C/S),\qquad \gcd(S,H)=1.
\]
The single congruence
\[
Y_0^2\equiv M(U-V)(U-4V)\pmod L
\]
is sufficient to produce **actual integer Gaussian coordinates of \(C\)** with content exactly \(H\). Indeed, \(U+2V\) is a unit modulo \(L\), and the quadratic product on the right is congruent to \((U+2V)^2\) there. Since \(M\equiv-a_0^2\bmod C\), the quotient \(Y_0/[a_0(U+2V)]\) is a root of \(-1\bmod L\). Newton lifting gives a root modulo the saturated block \(S\). A Gaussian gcd then represents \(S\) primitively, and scaling by \(H\) represents \(C\). The fixed-target law gives exact two-sided denominator cost \(H\) for this output.

For an **actual width-two rational point**, the congruence follows by taking \(Y_0=yZ^2/G\). In the normalization omitting \(P\), the shared class is exactly \(\operatorname{sf}(S_{\rm deep})\). Thus the earlier coupled test can be checked directly on the integer block:
\[
(\psi_{1327}(K S_{\rm deep}),\psi_{2287}(K S_{\rm deep}))=(-1,-1).
\]
The congruence certificate by itself supplies Gaussian coordinates. The coupled test applies to the stronger claim of a rational point on the twist.

The exact modulus boundary is
\[
v_p(L)=\min(e,|e-2v_p(X)|),\qquad p^e\Vert C .
\]
Consequently \(L<C\) exactly when \(\gcd(C,X)\) is nonunitary. A strict saving requires a repeated prime of \(C\) whose depth in \(X\) is strictly between zero and its depth in \(C\).

For literal \(C\), all four O3 Gaussian coordinates and both cross-products checked below are units modulo \(C\). Each yields \(L=S=C\), \(H=1\), and \(S_{\rm deep}=1\). For those parameters the congruence still requires a full root of \(-1\bmod C\). An actual width-two point would additionally require a proper \(K\) of the 401-bit anchor block with character word \((-1,-1)\). Neither input was obtained.


Run `python3 -I -B check.py` for independent exact arithmetic. This result is scoped to the specified support and does not decide the full conjecture.
