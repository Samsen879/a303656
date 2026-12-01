**The omitted rectangle now has a physical signed asymptotic.** On the native \(g=1\) cell, I obtain \(O(X^{0.94})\) for the signed physical-minus-CRT error over
\[
\mathcal R_{\rm out}=(0.370,0.371]\times(0.640,0.641].
\]
Its positive CRT main term has order \(Y/(W\log X)\), so the physical sum has that same leading term. The new estimate uses reciprocity, Cauchy–Schwarz in the **long** divisor variable, and the prime-modulus Weil bound. It needs neither the Bettin–Chandee polygon nor Pascadi’s preprint.

### Unequal-length estimate

Use the same physical cell \(N\equiv a\pmod W\), with \(W\) polylogarithmic, and \(X/\log^C X\le Y\le X\). For the native control \(W=695533608\), \(a=644012603\), \(s=449674\), \(t=922066\), the determinant is \(\Delta=t-s=2^3 3^{10}\). Both its primes are settled by the cell, so every physical point has \(g=1\).

Let \(U=X^\alpha\le V=X^\beta\), with \(\alpha+\beta\ge1\). In a dyadic box let \(u\) be squarefree, keep \((uv,W\Delta)=1\) and \((u,v)=1\), and allow bounded separated real weights on \(u,v\). The estimate gives a power saving throughout the strict range
\[
 \boxed{7\alpha+3\beta<5,\qquad 3\alpha+5\beta<5.}
\]
Squarefreeness of the short variable holds for the actual inert Möbius coefficient.

**Reciprocity puts the short divisor in the denominator.** On a fixed pair of \(u,v\bmod W\) classes, set \(j_0=(a-s)u^{-1}\bmod W\). The two physical floor arguments, up to an integer independent of the endpoint \(T\), are
\[
 x_T=\frac{T-t}{Wuv}+\frac{\Delta\overline v}{Wu}
                         -\frac{j_0\overline v}{W},
 \qquad T=X,\ X+Y.
\]
The final term is constant on the class pair. In particular, the smooth numerator after reciprocity is \(T-t\), and the linear difference is still exactly \(Y/(Wuv)\).

At a nonzero frequency \(\ell\), first omit the smooth endpoint phase and denote the resulting fraction sum by \(S_\ell\). Apply Cauchy–Schwarz in \(v\). For short moduli \(u_1,u_2\), put \(h=(u_1,u_2)\) and \(q_0=[u_1,u_2]\). The resulting inverse phase has modulus \(Wq_0\) and numerator
\[
 A=\ell\Delta(u_2/h-u_1/h).
\]
For \(u_1\ne u_2\), every prime in \(q_0\) outside \(h\) is a unit in the difference \(u_2/h-u_1/h\). Since \((q_0,\Delta)=1\), this gives \((A,q_0)\le h|\ell|\). Completion in \(v\), using CRT and the prime Weil bound at the squarefree primes of \(q_0\), costs
\[
 X^{o(1)}U\sqrt{|\ell|}\left(1+\frac{Vh}{WU^2}\right)
\]
per off-diagonal pair. The \(W\)-part costs at most a polylogarithmic factor. Summing uses \(\sum_{u_1,u_2\asymp U}(u_1,u_2)\ll U^2\log U\). The diagonal costs \(O(UV)\) before the outer Cauchy factor \(V\). Thus
\[
 |S_\ell|\ll X^{o(1)}|\ell|^{1/4}
           \left(U^{3/2}V^{1/2}+U^{1/2}V\right).
\]
This argument keeps common primes of the two short moduli in the completed sums. [André Weil, *On Some Exponential Sums*](https://pubmed.ncbi.nlm.nih.gov/16578290/)

**Both moving endpoints fit.** Fourier separation in \(\log(u/U)+\log(v/V)\) restores the smooth endpoint phase at cost \(O(\sqrt{1+|\ell|X/(UV)})\). Splitting the two signed weights into positive and negative parts allows weighted Erdős–Turán on each part. At \(H=\lceil UVX^{-1+\kappa}\rceil\), the total error is
\[
 \ll X^{1-\kappa+o(1)}
 +X^{o(1)}\left(U^{3/2}V^{1/2}+U^{1/2}V\right)
             H^{1/4}X^{\kappa/2}.
\]
This gives the two strict inequalities above. On \(\mathcal R_{\rm out}\), take \(\kappa=1/16\). The two error exponents are at most \(0.9375\) and \(0.926875\) before \(X^{o(1)}\). The \(O(\log^2X)\) truncated dyadic boxes fit in the stated \(O(X^{0.94})\) bound.

The same argument permits exact determinant-gcd chambers. In the previous expansion \(N=s+gky\), retain \((uv,\Delta/g)=1\), and hence \((u,\Delta/(gk))=1\) for the new numerator. The moving phase only decreases by the factor \(gk\). The compatible \(k\)-term retains its literal CRT density \(Y/(gk\,w_k uv)\). Summing the \(X^{o(1)}\) divisor terms preserves the power saving.

### Signed main term and audit repair

On the native \(g=1\) cell the resulting physical sum with weights \(\mu_-(u)\mu_-(v)\) is asymptotic to
\[
 \frac{Y}{W\log X}\,c_-^2 A_W^2 P_W
 (0.370^{-1/2}-0.371^{-1/2})
 (0.640^{-1/2}-0.641^{-1/2}),
\]
where \(A_W=\prod_{p\mid W,\ p\equiv3(4)}(1-1/p)^{-1}\) and \(P_W=\prod_{p\nmid W,\ p\equiv3(4)}(1-(p-1)^{-2})\). Here \(c_-\) is normalized by \(\sum_{n\le x}\mu_-(n)/n\sim c_-/\sqrt{\log x}\). The formula concerns the signed \(d=e=1\) long-product component. [Granville–Koukoulopoulos, *Beyond the LSD method*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

Two details should be explicit in the earlier rectangle argument:

- **Restore \(Y\le X\)**, or \(Y\ll X\) with a fixed constant. The earlier final statement displayed only the lower bound on \(Y\), although its endpoint estimate used the upper bound.
- **Sum the normalized signed errors before passing to the Euler product.** After coprimality inversion at \(k\le(\log X)^6\), the uniform harmonic error carries the multiplier \(A_{Mk}\). The normalized weights \(k^{-2}(A_{Mk}/A_M)^2\) are absolutely summable over inert squarefree \(k\) coprime to \(M\), uniformly in \(M\). The trivial tail is \(O((\log X)^{-4})\). This justifies the asserted uniformity with growing exclusions. The earlier \(O(X^{0.998})\) physical error also survives tiling when the **raw** exponent \(0.9979\) is used before absorbing logarithms.

For an exact check on the frequency calculation, I used \(u_1=23\cdot107\), \(u_2=23\cdot199\) on the native cell. The completed numerator gcds for \(\ell=1,107,199\) are \(23,23\cdot107,23\cdot199\), respectively. With \(u=u_1\), \(v=59\cdot67\), the reciprocal floor formula gave counts \(1,0,1\) in the windows \((r-1,r]\), \((r,r+P-1]\), and \((r,r+P]\), where \(r=3685384231772939\) and \(P=6766382551315464\) are the literal CRT representative and period.

This resolves the physical signed error on the requested rectangle. The rest of the long-product expansion and the full Boolean correlation remain open.

Run `python3 verify.py` to replay endpoint control and rational exponent margins. The proof uses only bounded separated weights, with the squarefree assumption on the short side, and fixed polylogarithmic congruence losses. The main-term derivation refers to [#2154](https://github.com/Samsen879/a303656/pull/2154).
