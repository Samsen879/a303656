# Height obstruction for bounded-coefficient quartic half-trace certificates

Uses #944's actual determinant-31 identity but is independent of its squareclass-2 restriction. The one-coordinate statement assumes a nonzero square complementary leading coefficient. The two-coordinate statement does not. Neither resolves the unrestricted protected +10 norm.

**A bounded-coefficient obstruction holds for a different determinant-31 family.** On the frozen Pell-250 orbit, a first column whose scaled imbalance is a rational quartic in the integral half-trace cannot have small coefficients if its complementary leading coefficient is a nonzero rational square. The quartic may be chosen separately at each index. This excludes the specified certificate family at literal \(k=6721\) without expanding the Pell coordinates. The unrestricted \(+10\) norm there remains unresolved.

### Half-trace criterion

Write
\[
X+\sqrt{250}\,z=\beta^m,\qquad
Y+\sqrt{250}\,Z=\beta^{2m},\qquad m=R+Mk.
\]
Then \(Y=2X^2-1\). For a determinant-31 completion, let \(a\) be the first-column norm, \(U=2a-H\), and \(V\) the polar entry, where \(H=9+50Z^2\). The determinant equation becomes
\[
(5U)^2+(5V)^2=G(X),\qquad
G(X)=16X^8-32X^6+376X^4-360X^2+1250.
\]

Suppose \(5U=A(X)/q\), where \(q\ge1\), \(A\in\mathbb Z[X]\) has degree at most four, and \(B=\max(q,\max_i|A_i|)\). If \(16q^2-A_4^2=s^2>0\) for an integer \(s\), then every completion satisfies
\[
\boxed{X\le 10^{44}B^{32}.}
\]
A substantially smaller threshold is computable for each input \(A,q\), as shown below. At \(k=6721\), \(X>\beta^m/2>2^{26m-1}\). Thus a completion in this family requires \(32\,\mathrm{bitlength}(B)>26m-148\). The estimate does not use the first-column squareclass and permits arbitrary rational coefficient denominators.

**Why there is always a nonzero remainder.** Over \(K=\mathbb Q(i)\), the quartic \(g(Y)=Y^4+88Y^2+1161\) is irreducible. A factorization into monic quadratics either has no linear terms, requiring \(3100=88^2-4\cdot1161\) to be a square, or has equal constant terms, requiring \(1161\) to be a square. A linear factor would also give a quadratic factor by pairing opposite roots. Both square tests fail over \(K\). For a root \(\alpha\) of \(g\),
\[
N_{K(\alpha)/K}\bigl((\alpha+1)/2\bigr)=g(-1)/16=625/8
\]
is also nonsquare. Hence adjoining a square root of \((\alpha+1)/2\) doubles the degree, proving \(G(X)=g(2X^2-1)\) irreducible over \(K\). In particular \(q^2G-A^2\) cannot be a polynomial square, since that would factor \(q^2G\) over \(K\).

**Why this excludes individual large specializations.** Put \(F=q^2G-A^2\). Match degrees \(8\) through \(4\) of \(F\) with a square \(P^2\) whose leading term is \(sX^4\). This determines \(P\in\mathbb Q[X]\) uniquely. Put \(D=(2s)^7\), \(E=F-P^2\), \(P_1=\sum_{i<4}|P_i|\), and \(E_1=\sum_i|E_i|\). The coefficient recursion gives \(DP\in\mathbb Z[X]\), since the denominator of \(P_{4-j}\) divides \((2s)^{2j-1}\). Also \(E\ne0\) and \(\deg E\le3\).

If \(W^2=F(X)\) with \(W\in\mathbb Z\) and \(X>\max(1,2P_1/s,2DE_1/s)\), then \(P(X)\ge sX^4/2\) and
\[
\bigl||W|-P(X)\bigr|\le \frac{2E_1}{sX}<\frac1D.
\]
Because both quantities lie in \(D^{-1}\mathbb Z\), they coincide. That would give \(E(X)=0\), which the integer polynomial \(D^2E\) rules out for \(X>1+D^2E_1\) by the Cauchy root bound. These four terms give the exact per-input threshold. For the uniform bound, the coefficients of \(F\) have absolute value at most \(L=1300B^2\). The truncated square-root series bounds the \(j\)-th lower coefficient of \(P\) by \(s(2L)^j\), so \(E_1<10^{30}B^{18}\) and \(D\le(8B)^7\). Substitution gives the displayed threshold.

There is a sharper two-coordinate restriction with **no** leading-square assumption. If \(5U=A(X)/q\) and \(5V=C(X)/q\) are both quartics with a common denominator and all numerators and the denominator bounded by \(B\), then \(X\le1+1260B^2\). Apply the same integer root bound directly to the nonzero polynomial \(q^2G-A^2-C^2\).

### Standalone replay

The positive control is the Pell origin, outside protection, with a genuine determinant-31 completion and \(t+10=1^2+3^2\). The negative control is the actual doubled Pell unit at \(m=1\), where \(109891\) has valuation one in \(t+10\). That prime does not divide the literal \(k=6721\) residual. The replay also checks all 47 frozen negative rows. In particular the \(-27\) row uses \(2t\equiv0\pmod{81}\), so \(v_3(2t-27)=3\).

