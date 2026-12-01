The determinant coprimality filter can be retained exactly in a genuinely unbalanced physical estimate. **Published Bettin–Chandee gives a power saving at \(U=X^{0.430}\), \(V=X^{0.573}\)**, where \(UV=X^{1.003}\). The bound sums over every determinant gcd chamber, including growing gcds, and keeps both physical endpoints.

### Unbalanced range

Let \(I=(X,X+Y]\), with \(X/\log^C X\le Y\le X\), and keep the native cell \(N\equiv a\pmod W\), with \(W\) polylogarithmic. Take distinct native shifts \(s<t\) whose powers are at most \(X^{b_1}\), for fixed \(b_1<1/2\), and let \(\Delta=t-s\).

For each \(g\mid\Delta\), write \(N=s+gz\) and \(\delta=\Delta/g\). The exact chamber \(\gcd(N-s,N-t)=g\) is the condition \((z,\delta)=1\). In that chamber count \(u\mid z\), \(v\mid z-\delta\), for \(U<u\le2U\), \(V<v\le2V\). For the general bounded separated coefficients, require \((uv,w)=1\) on the effective chamber cell \(w=W/(W,g)\). Squarefree guards with shared cell primes are covered separately below by exact absorption.

Write \(U=X^\alpha\), \(V=X^\beta\), and assume \(\alpha+\beta\ge1\). The published-input sufficient condition is
\[
 \boxed{\frac{17}{20}(\alpha+\beta)
        +\frac14\max(\alpha,\beta)<1.}
\]
In this range the sum of the absolute values of the **within-chamber signed physical-minus-CRT errors** is \(O(X^{1-\eta})\) for some \(\eta>0\). At \((\alpha,\beta)=(0.430,0.573)\), one can take \(\eta=1/500\). Taking absolute values across chambers leaves the signed arithmetic weights intact within each chamber.

### Exact determinant filter and CRT term

The physical cell in \(z\) is empty unless \((W,g)\mid a-s\). Otherwise it fixes \(z\equiv\rho\pmod w\), where \(w=W/(W,g)\). The condition \((z,\delta)=1\) forces \((uv,\delta)=1\) and \((u,v)=1\): a prime violating either condition would divide both \(z\) and \(\delta\). These restrictions can therefore be imposed before estimating any errors.

For \((uv,w)=1\), expand the determinant filter by \(\sum_{k\mid(z,\delta)}\mu(k)\), then put \(z=ky\). For each \(k\mid\delta\), solve \(ky\equiv\rho\pmod w\) exactly. It is empty unless \((k,w)\mid\rho\). In the compatible case let \(w_k=w/(k,w)\). The physical interval in \(y\) is
\[
 \frac{X-s}{gk}<y\le\frac{X+Y-s}{gk},
\]
and the two divisor tests are \(u\mid y\), \(v\mid y-\delta/k\). The exact CRT main term before summing in \(k\) is \(Y/(gk\,w_k uv)\). Thus the chamber main term uses the literal signed sum of these terms over compatible \(k\).

This also applies to the inert squarefree divisor blocks after imposing polylogarithmic square-root guards. Split off each divisor’s primes in the guard modulus and absorb those factors into the exact physical CRT cell, as in the previous all-gcd result. The remaining dyadic lengths change by polylogarithmic factors. The same strict exponent inequalities absorb those factors and the number of guard choices.

### Why the published estimate survives the unequal lengths

With \(M_*=\max(U,V)\), Bettin–Chandee’s singleton-numerator bound for bounded coefficients, including their \(\ell^2\) norms, is
\[
 (UV)^\varepsilon
 \left((UV)^{17/20}M_*^{1/4}
       +(UV)^{7/8}M_*^{1/8}\right)
\]
up to polylogarithmic factors. The first term dominates at these lengths. The reciprocal numerator in the \(k\)-term is \(\pm\ell\Delta/(gk)\). At frequency cutoff \(H=\lceil UV X^{-1+\kappa}\rceil\), it is \(o(UV)\) for small fixed \(\kappa>0\), uniformly over all \(g,k\). Splitting the polylogarithmic residue classes leaves the fraction coefficients separated. [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1](https://arxiv.org/pdf/1502.00769)

The real phase at each endpoint has parameter \(O(\ell X/(gkUV))\), hence at most \(O(X^\kappa)\). The previous Fourier separation in \(\log(u/U)+\log(v/V)\) costs \(O(X^{\kappa/2})\), up to logarithms. Weighted Erdős–Turán then gives the truncation error \(O(UV/H)\) and the fraction error above times \(X^{\kappa/2}\). Both estimates are uniform in \(g,k\). There are \(\sum_{g\mid\Delta}\tau(\Delta/g)=X^{o(1)}\) terms, so summing all of them gives
\[
 X^{1-\kappa+o(1)}
 +X^{(17/20)(\alpha+\beta)+(1/4)\max(\alpha,\beta)+\kappa/2+o(1)}.
\]
At the published example the unpenalized fraction exponent is \(0.9958\). Taking \(\kappa=1/400\) gives the stated power saving. The strict inequality is the boundary of this direct bound with this truncation argument. It is not a lower bound on the true error.

**Separate preprint input.** Padding the unequal ranges into length \(M_*\) in Pascadi’s Theorem 1.1 gives the alternative sufficient condition
\[
 \frac12(\alpha+\beta)+\frac{11}{12}\max(\alpha,\beta)<1.
\]
The numerator stays within \(O(M_*^{4/3})\) under this condition and the native shift bound, with a sufficiently small \(\kappa\). For example, \((0.505,0.527)\) is admitted by this preprint-based argument and lies outside the published inequality above. The more unbalanced published example \((0.430,0.573)\) needs no preprint. [Pascadi, *Sums of Kloosterman fractions and applications*, Theorem 1.1, preprint](https://arxiv.org/pdf/2611.34917)

### Exact physical control

I replayed the determinant filter on \(W=695533608,\ a=644012603,\ s=3^6+5^2,\ t=3^{10}+5^{12}\), with \(g=67\cdot4339\) and \((u,v)=(23,47)\). Here \(\delta=840\). Before the coprimality filter the reduced CRT representative and period are \(331204932097\) and \(751871830248\). The three consecutive representatives in the physical window
\[
 (96285579424425202,\ 533443410198489563]
\]
have reduced gcds \(1,5,1\) with \(840\). Direct counting and exact Möbius inclusion–exclusion both give **two** points in the \(g\)-chamber, against **three** before the filter.

This extends the verified varying-modulus estimate into an unbalanced region and includes the determinant-dependent coprimality restriction that was previously outside its scope. The signed aggregate beyond the stated regions, and hence the full Boolean pair estimate, remain open.

Run `python3 verify.py` to replay the physical determinant filter and check the published example's exponent.
