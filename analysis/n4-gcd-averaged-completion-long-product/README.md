**The signed physical estimate reaches a new rectangle with \(uv>X^{1.18}\).** Averaging the frequency gcd over the two short moduli removes the earlier \(|\ell|^{1/4}\) loss. On the same native cell, the signed \(d=e=1\) contribution on
\[
\mathcal R=(0.390,0.391]\times(0.790,0.791],
\qquad (\log_X u,\log_X v)\in\mathcal R,
\]
has a positive main term of order \(Y/(W\log X)\) and physical-minus-CRT error \(O(X^{0.992})\). An independent complementary-divisor switch shows that dropping the inert squarefree support while retaining its exact sign loses this entire leading term. Neither result uses a preprint.

### Enlarged reciprocal range

Keep \(X/\log^C X\le Y\le X\), the physical cell modulo polylogarithmic \(W\), and the determinant restrictions of the preceding estimate. In a dyadic box write \(U=X^\alpha\le V=X^\beta\), with \(\alpha+\beta\ge1\). The short variable \(u\) is squarefree and coprime to the determinant, as it is in the primitive inert Möbius expansion. For bounded separated weights, the new sufficient range for power-saving signed discrepancy is
\[
 \boxed{3\alpha+\beta<2,\qquad \alpha+2\beta<2.}
\]
Its product exponent reaches arbitrarily close to \(6/5\) from below. The preceding reciprocal estimate reached \(15/13\). This comparison concerns the coverage of the two bounds.

To remove the frequency loss, apply reciprocity and Cauchy–Schwarz in the long variable \(v\) as before. In the square, write \(u_i=hb_i\), with \(h=(u_1,u_2)\). Squarefreeness makes \(h,b_1,b_2\) pairwise coprime. Off the diagonal the completed numerator on the squarefree part of the modulus is \(A=\ell\Delta(b_2-b_1)\), and
\[
 (A,hb_1b_2)\le h(\ell,b_1)(\ell,b_2).
\]
Every prime of \(b_1b_2\) is a unit in \(b_2-b_1\) and in \(\Delta\). The Weil bound and completion therefore cost at most
\[
 X^{o(1)}U\sqrt{(\ell,b_1)(\ell,b_2)}
 \left(1+\frac{Vh}{WU^2}\right)
\]
per off-diagonal pair. For each fixed \(h\),
\[
 \sum_{b\asymp U/h}\sqrt{(\ell,b)}
 \ll \frac Uh \sum_{d\mid\ell}d^{-1/2}
 \ll \frac Uh X^{o(1)}
\]
uniformly for \(1\le|\ell|\le X^{O(1)}\). Summing by \(h\) costs \(\sum h^{-2}\) and \(\sum h^{-1}\) in the two completion terms. Including the diagonal gives
\[
 |S_\ell|\ll X^{o(1)}
 \left(U^{3/2}V^{1/2}+U^{1/2}V\right).
\]
This is a uniform frequency bound. It uses the standard prime-modulus estimate before completing the physical intervals. [Weil, *On Some Exponential Sums*](https://doi.org/10.1073/pnas.34.5.204)

At \(H=\lceil UVX^{-1+\kappa}\rceil\), Fourier separation of both moving endpoint phases costs \(X^{\kappa/2+o(1)}\). Weighted Erdős–Turán gives the error
\[
 X^{1-\kappa+o(1)}
 +\left(U^{3/2}V^{1/2}+U^{1/2}V\right)X^{\kappa/2+o(1)}.
\]
The exact \(g,k\) chamber reduction still applies. It retains \((uv,\Delta/g)=1\), replaces the reciprocal determinant by \(\Delta/(gk)\), and keeps the CRT density \(Y/(gk\,w_k uv)\) in every compatible term. Rescaling only decreases the smooth endpoint parameter, and there are \(X^{o(1)}\) determinant terms.

On \(\mathcal R\) the maximum unpenalized exponent is \(0.9865\). With \(\kappa=0.009\), both error terms are at most \(X^{0.991+o(1)}\), including dyadic tiling. On the native cell \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), the determinant is \(2^3 3^{10}\), and every physical point has \(g=1\). The audited signed harmonic calculation therefore gives the physical leading term
\[
 \frac{Y}{W\log X}\,c_-^2 A_W^2 P_W
 (0.390^{-1/2}-0.391^{-1/2})
 (0.790^{-1/2}-0.791^{-1/2}).
\]
Here \(A_W=\prod_{p\mid W,\ p\equiv3(4)}(1-1/p)^{-1}\), \(P_W=\prod_{p\nmid W,\ p\equiv3(4)}(1-(p-1)^{-2})\), and \(c_-\) is normalized by \(\sum_{n\le x}\mu_-(n)/n\sim c_-/\sqrt{\log x}\). [Granville–Koukoulopoulos, *Beyond the LSD method*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

### Independent switching control

On this native cell \(N-t\equiv1\bmod4\). Switching a long divisor \(v\) to \(r=(N-t)/v\) therefore transfers the sign exactly:
\[
 \mu_-(v)=\chi_4(r)\,|\mu_-(v)|.
\]
Consider the relaxation that keeps \(\chi_4(r)\) and drops \(|\mu_-(v)|\). Its physical signed sum on a dyadic \(U,V\) box is
\[
 O\bigl((UX/V+V)X^{o(1)}\bigr).
\]
Indeed, \(r\asymp X/V\), and \(V<v\le2V\) clips the physical interval to its intersection with \((t+rV,t+2rV]\). For each \(u,r\), the exact count is its length \(L_r\) divided by \(Wur\), plus \(O(1)\), with \((r,Wu)=1\). The determinant and cell ensure that the corresponding \(v\) is a unit modulo \(Wu\). The endpoint errors sum to \(O(UX/V)\). For the main term, partial sums of \(\chi_4(r)\mathbf1_{(r,Wu)=1}\) are \(O(\tau(Wu))\) by inclusion–exclusion, and \(L_r/r\) has total variation \(O(V)\). Partial summation gives the second term.

On \(\mathcal R\) this relaxed sum is \(O(X^{0.8})\), while the actual inert-support sum has the positive leading term above. Thus the error made by dropping the support is asymptotic in magnitude to the **entire** leading term on this rectangle. This is a physical counter-control to the sign-only switch. It leaves open a switch that estimates the support condition itself.



Run `python3 verify.py` for the exact CRT endpoint, gcd, and exponent checks. The proof builds on [#2154](https://github.com/Samsen879/a303656/pull/2154) and [#2157](https://github.com/Samsen879/a303656/pull/2157). No statement is made for the full Boolean pair correlation.
