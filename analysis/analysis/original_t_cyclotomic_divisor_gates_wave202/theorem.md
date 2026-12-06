**The scaled seventh-cyclotomic family is ruled out as a source of the required Kummer mask at \(29\), for every rational scale.** The companion degree-seven family has genuine divisors over both \(\mathbb Q_{29}\) and \(\mathbb Q_{37}\), but none of its 22 candidates in one integer CRT period with both required characters has a rational ordinate. I found no new rational divisor. **The original \(T\) remains UNKNOWN.**

### Degree six and degree seven on the original curve

Write \(t=5^{10}\), \(A=3^{540}-3^{113}+7986363\), and
\[
H(X)=(t-X)(X^{27}-X^{20}+A)J(X-t).
\]
The sparse polynomial suggests \(X^7=k\). In that algebra,
\[
G(X)=A+k^2(k-1)X^6.
\]

**Degree six.** When \(k=r^7\), the nontrivial orbit has abscissae \(r\zeta_7^j\), \(1\le j\le6\). For \(v_{29}(r)=0\), these reduce to six of the seven elements of a coset of \(\mu_7\) in \(\mathbb F_{29}^{\times}\). The four cosets contain respectively **4, 5, 5, and 3** nonsquare values of \(H\). Removing the one abscissa \(r\) cannot make all six ordinates exist. When \(v_{29}(r)\ne0\), the six abscissae reduce together at \(X=0\) or at infinity. The two possible ordinate signs have the same image modulo \(2\), so the even number of contributions gives character zero. Thus this entire family fails the required top-order character at \(29\).

**Degree seven.** For \(k\in\mathbb Q^\times\) that is not a seventh power, \(X^7-k\) is irreducible over \(\mathbb Q\). The exact finite Kummer calculation gives the following necessary conditions for any such divisor with \(k\) integral at both primes and with both top-order characters equal to one:
\[
\begin{aligned}
k\bmod29 &\in\{0,2,3,4,6,8,10,18,19,20,24\},\\
k\bmod37 &\in\{13,30\}.
\end{aligned}
\]
The full words give a stronger restriction for the rank-one generator test. At \(37\), no integral phase has word \(423\) or \(516\). A negative valuation gives word \(423\), since the seven points specialize to infinity and contribute an odd number of copies of the target word. This forces the matching word \(20\) at \(29\), which likewise requires a negative valuation there. Thus **a divisor in this chart with either of the two allowed rank-one generator words must have \(29\cdot37\) dividing the reduced denominator of \(k\)**. This is a necessary condition on the specified chart. [Background on the odd-degree Kummer map](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/98/3/83397/implementing-2-descent-for-jacobians-of-hyperelliptic-curves)

For the 22 integers \(1\le k\le1073\) passing both character screens, I tested the necessary square norm
\[
(t^7-k)\bigl(A^7+k^{20}(k-1)^7\bigr)
\operatorname{Res}_X\bigl(X^7-k,J(X-t)\bigr).
\]
None is a square. The native control \(k=124\) has nonzero square residues in every local factor at both primes, so Hensel lifting gives actual local divisors with words \((6,281)\). Its rational norm is nonsquare, so there is no rational ordinate in that degree-seven algebra.

### Compact inline replay

This uses the two complete Python files handed off in the previous turn, `rank7_theta_good_reduction.py` and its import `rank7_theta_trace_corestriction.py`. No PARI input is needed for this replay.

Run `python3 -B cyclotomic.py` with the bundled Python files from #1944. Exact finite arithmetic passed at root; independent review pending. The full-word condition refers to a rank-one candidate itself or its torsion translate, not to a general many-generator combination.
