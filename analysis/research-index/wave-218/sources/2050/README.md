For the positive sextic branch, the actual ordinate forces **\(v_2(D)\ge 8\)**. The reciprocal outer support has degree **3 or 5**, cannot split completely over \(\mathbb Q_2\), and its linear coefficient is divisible by 32. At the first remaining depth \(v_2(D)=8\), that coefficient has valuation exactly 5, the quadratic coefficient has valuation exactly 2, and the two deepest reciprocal roots both have valuation 3. The same calculation strengthens the outer scalar congruence from \(-1\bmod4\) to **\(-1\bmod8\)**.

These are necessary conditions on the original septic support. Existence at depth 8, the global class \(T\), and the literal rank-7 norm \(C\) remain **UNKNOWN**.

### Setup and the even leading coefficient

Use the original \(t=5^{10}\), \(G(X)=X^{27}-X^{20}+a\), \(a=3^{540}-3^{113}+7986363\), and \(J_X(X)=J(X-t)\) with the exact coefficients in the replay. Set \(H=(t-X)GJ_X\). Let \(S\) be the monic septic support and \(P=DS\) its primitive integer numerator with least positive denominator \(D\). The hypotheses used are the actual ordinate condition \(H\in(\mathbb Q_2[X]/S)^{\times2}\), the positive evaluation \(P(\beta)\in\mathbb Q_2(\beta)^{\times2}\) in the sextic algebra, the original \(G\)-word \(-P\) square, and \(P(t)\) square. We also use the established denominator condition that the odd part of \(D\) is \(1\bmod4\). Write \(d=v_2(D)\) and start with \(d\ge4\).

The coefficient check in the replay includes **even** leading coefficient. Since \(G\bmod2\) is squarefree, the integral square root of \(-P\) in the \(G\)-algebra has a unique reduction modulo 2. Its square modulo 4 depends only on that reduction. The replay finds exactly seven nonzero reductions compatible with \(\deg P=7\), even leading coefficient and \(P(t)\) square modulo 4. Each gives
\[
P\equiv-U^2\pmod4,\qquad
U\in\{0,1\}[X],\quad 1\le\deg U\le3,\quad U(1)\equiv0\pmod2.
\]

Factor \(S=AB\) over \(\mathbb Q_2\), with \(A\) monic on the negative-valuation roots and \(B\) monic on the integral roots. Put \(m=\deg B\), \(n=\deg A\), and \(\rho=DA(0)\). The constant coefficient of \(A\) has strictly smaller valuation than all its other coefficients. Gauss content and primitivity of \(P\) give \(\rho\in\mathbb Z_2^\times\), with \(DA\) reducing to a nonzero constant modulo 2. Thus \(m=2\deg U\) and \(n\in\{1,3,5\}\). Over \(\mathbb Z/4\), multiplying by the monic \(B\) raises the degree of any nonzero polynomial by exactly \(m\). Since \(P\bmod4\) has degree \(m\), \(DA\bmod4\) is constant and \(\rho\equiv-1\bmod4\). This step works directly with the even leading coefficient.

Define the monic reciprocal outer factor
\[
L(Z)=Z^n A(1/Z)/A(0)=Z^n+\sum_{i<n}c_iZ^i .
\]
Then \(L\equiv Z^n\bmod4\) and \(c_0=D/\rho\) has valuation \(d\) and odd part \(3\bmod4\).

### The ordinate and the depth obstruction

The reciprocal ordinate polynomial is
\[
F(Z)=Z^{34}H(1/Z)
=-(1-tZ)(1-Z^7+aZ^{27})Z^6J_X(1/Z).
\]
It has a simple root \(b\in16\mathbb Z_2^\times\) with \(b/16\equiv-1\bmod8\). Thus \(1/b\) is the rational nonintegral sextic branch. Every root \(z\) of \(L\) has \(F(z)\) square in its root field, since 34 is even. Also, \(P(1/b)\) differs from \(L(b)\) by a square in \(\mathbb Q_2^\times\). Indeed,
\[
P(1/b)=b^{-7}\rho L(b)\,b^mB(1/b),
\]
where the prefactor has even valuation and normalized unit \(1\bmod4\). Its exact square class will be determined below. For the depth exclusions, even valuation and the unit modulo 4 suffice.

Two consequences of the actual ordinate drive the proof.

- **Rational outer roots.** If \(z=2^s u\) with \(u\) odd and \(s<4\), then \(v_2(F(z))=s\). For \(s=2\), squarehood requires \(u\equiv3\bmod4\). At \(s=4\), \(u\equiv1\bmod4\) gives \(v_2(F(z))=5\). At \(s=5\), squarehood again requires \(u\equiv3\bmod4\). For \(s=6\) or \(s\ge7\), \(F(z)/16\) is respectively \(3\) or \(7\bmod8\). Thus every rational outer root with a square ordinate has normalized unit \(3\bmod4\). Since \(n\) is odd and the normalized unit of \(c_0\) is \(3\bmod4\), a completely split \(L\) is impossible. In particular \(n=1\) is excluded.
- **A separated outer root.** Suppose \(w=v_2(c_1)\in\{2,3,4\}\) and \(d\ge w+4\). The first Newton segment has length one and gives a rational root \(r\) of depth \(d-w\). Write \(L=(Z-r)Q\). Then \(Q\equiv Z^{n-1}\bmod4\) and \(v_2(Q(0))=w\). All roots of \(Q\) have depth at most 2. The first slope is bounded by \(\max(w-2,w/(n-1))\), using its coefficient valuations and \(n-1\ge2\). Consequently
  \[
  v_2\!\left(\prod_{Q(z)=0}F(z)\right)=w,\qquad
  \prod_{Q(z)=0}\frac{F(z)}z\equiv1\pmod4.
  \]
  For the second equality, \(F(0)/z\) has valuation at least 2. The remaining polynomial \((F(Z)-F(0))/Z\) has odd constant coefficient, whose \((n-1)\)-st power is \(1\bmod4\) by \(Q\equiv Z^{n-1}\bmod4\). The ordinate norm therefore rules out odd \(w\). For even \(w\), it forces the normalized unit of \(Q(0)\) to be \(1\bmod4\). Then \(c_0=-rQ(0)\) forces the normalized unit of \(r\) to be \(1\bmod4\), contradicting the rational-root condition.

For \(d=4,5\), the nonconstant terms of \(L(b)\) have valuation at least 6. The constant gives an odd valuation at depth 5 and normalized unit \(3\bmod4\) at depth 4. Both fail the positive sextic condition.

At \(d=6\), the separated-root argument excludes \(v_2(c_1)=2\). If \(v_2(c_1)=3\), the first Newton segment has length one and gives a rational root of depth 3, whose ordinate has odd valuation. If \(v_2(c_1)\ge4\), \(L(b)\) retains normalized unit \(3\bmod4\). At \(d=7\), the separated-root argument excludes \(v_2(c_1)=2,3\), and every higher valuation leaves \(v_2(L(b))=7\). This proves \(d\ge8\). At all those depths the separated-root argument excludes \(v_2(c_1)=2,3,4\).

Finally, at \(d=8\), \(v_2(c_1)\ge6\) would leave \(L(b)/256\equiv3\bmod4\). Hence \(v_2(c_1)=5\). If \(v_2(c_2)>2\), there is a unique root of depth 3, again rational and impossible. Thus \(v_2(c_2)=2\), and the initial Newton segment runs from \((0,8)\) to \((2,2)\).

### Exact scalar refinement

Write \(K=F/(Z-b)\). The literal coefficients give
\[
K_0\equiv-1\pmod8,\qquad K_1,K_3,K_5\equiv0\pmod2.
\]
Let \(R=\operatorname{Res}(L,K)\). Factor \(K(Z)/K_0=\prod_j(1-w_jZ)\) using the roots of the monic reciprocal of \(K/K_0\). Modulo 8,
\[
R/K_0^n
\equiv \prod_j\left(1+\sum_{i<n}c_iw_j^{n-i}\right)
\equiv1+\sum_{i<n}c_i\sum_jw_j^{n-i}.
\]
The products of two \(c_i\)'s vanish modulo 8. The first five power sums of the \(w_j\) are even by Newton identities and the three odd-index coefficient congruences for \(K\). Thus \(R\equiv-1\bmod8\).

The outer ordinate norm is \(-L(b)R\), a square. The positive sextic evaluation has square class \(-\rho L(b)\), using \(b/16\equiv-1\bmod8\) and \(b^mB(1/b)\equiv1\bmod16\). Dividing gives \(\rho/R\) square, hence \(\rho\equiv-1\bmod8\). In particular the prefactor relating \(P(1/b)\) and \(L(b)\) is itself square for every candidate passing both conditions.


### Standalone replay
Run `python3 -I -B replay.py`. Root reproduced the coefficient census, both literal controls and a separate rational-root residue check. The positive sextic branch remains conditional on the stated support hypotheses. No claim of a local realization or a global solution.