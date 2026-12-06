# Full-divisor signed turning chamber at the original critical width

**The turning chamber is now bounded for the full original Brun divisor family.** For either physical phase and either endpoint, the combined nonzero modes from rows with turning depth \(0\le R_Y\le X^{7/10}\) are \(O_\epsilon(X^{19/30+\epsilon})\). This is \(o(H/\log v)\) at \(H=CX^{2/3}\). The estimate includes odd modes, shared rows, and every residual split conductor.

More generally, for \(2/3\le\theta<3/4\), the bound for \(R_Y\le X^\theta\) is
\[
O_\epsilon\bigl(X^{2\theta/3+1/6+\epsilon}\bigr).
\]
It holds for fixed \(C>0\), \(0<\beta<1/87\), \(v=X^\beta\), every real \(Z\in[X/3,X]\), and separately for \(\alpha=73,181\bmod216\). It uses the previous cutoff with \(B=H/\log\log X\) and the original signed coefficients.

### Proof

In the canonical determinant-six chart write
\[
N=\begin{pmatrix}gs&gt\\c&b\end{pmatrix},\qquad
A=s^2+t^2,\quad n=6/g,\quad
R_Y=Y+12-g^2A-n^2/A .
\]
The literal integer is \(m=\|N\|_F^2-12\). Fix \(T=X^\theta\) and restrict to \(0\le R_Y\le T\). The top squared norm \(g^2A\) then lies in an interval of length \(T+O(1)\) at height \(\asymp X\). If \(m\le Y+L\), the bottom squared norm is at most \(T+L+O(1)\).

**Switched determinant count.** Let \(\mathcal N(U,L,S)\) count all integer determinant-six matrices with top squared norm in \([U,U+L]\subset[c_1X,c_2X]\) and bottom norm at most \(S\), for fixed \(0<c_1<c_2\). For \(1\le S\ll\sqrt X\) and any positive integer \(K\),
\[
\mathcal N(U,L,S)\ll_\epsilon
\frac{LS}{\sqrt X}
+X^\epsilon\left(\frac{S^2}{K}+S^{3/2}+SX^{1/4}\sqrt K\right).
\tag{1}
\]

To see this, use quarter-turns of the columns and write the bottom row as \(r(Q,u)\), where \(r\mid6\), \(Q>0\), \(|u|\le Q\), and \((u,Q)=1\). The top row \((a,j)\) must satisfy
\[
a\equiv n'\bar u\pmod Q,\qquad j=(au-n')/Q,\qquad n'=6/r.
\]
With \(W=Q^2+u^2\), its two moving endpoints at top squared norm \(V\) are
\[
F_\pm(u;V)=\frac{n'u}{W}\pm\frac{Q}{\sqrt W}\sqrt{V-\frac{(n')^2}{W}}.
\]
The two allowed intervals for \(a\) each have width \(O(L/\sqrt X)\). Their derivatives with respect to \(u\) are \(O(\sqrt X/Q)\).

For each endpoint, apply Erdős–Turán to the fractions \((F_\pm(u;V)-n'\bar u)/Q\) on each block of \(Q\) consecutive \(u\). Integrating the interval discrepancy bounds the sawtooth sum. Taking an interval down to the singleton \(0\) also bounds the exact closed-endpoint atom. The resulting error is \(O(Q/K)\) plus the weighted exponential sums with \(1\le h\le K\). [Erdős–Turán, Theorem III](https://users.renyi.hu/~p_erdos/1948-02.pdf)

The incomplete-to-complete loss matters here. The normalized discrete Fourier transform of the moving endpoint factor \(e(hF_\pm(u;V)/Q)\) has \(\ell^1\) norm
\[
\ll \sqrt{1+h\sqrt X/Q}+\log(2Q).
\]
On a block of length \(Q\), subtract the linear ramp joining the endpoint-value difference. The resulting continuous function has matching endpoint values and derivative \(O((1+h\sqrt X/Q)/Q)\). Parseval for its cyclic first difference, followed by weighted Cauchy–Schwarz, gives the square-root term. The ramp contributes the logarithm.

Completion and the composite-modulus Kloosterman bound therefore bound each \(h\)-sum by
\[
Q^\epsilon\sqrt{(h n',Q)}\bigl(\sqrt Q+X^{1/4}\sqrt h\bigr).
\]
The divisor inequality \(\sqrt{(h,Q)}\le\sum_{\ell\mid(h,Q)}\sqrt\ell\) gives the needed \(h^{-1}\)-weighted estimates. Summing over \(Q\le S/r\) proves (1). The case \(Q=1\) is a direct progression count. [Weil’s prime-modulus bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/), [Composite estimate, Iwaniec, Theorem 4.5](https://books.google.com/books?hl=en&id=BJGDAwAAQBAJ)

**Apply the count to the signed endpoint.** First recombine the full original divisor expansion into \(w_v(m(m+24))\) at each literal matrix. Its absolute value is \(O_\epsilon(m^\epsilon)\) by the divisor bound. The smoothed endpoint disk is bounded in absolute value by \(3\). Above \(Y\) it also has the established decay \(O((1+(m-Y)/B)^{-4})\).

Use (1) first for \(m\le Y+T\), with \(S\ll\sqrt T\). On successive upper shells use \(S\ll2^{j/2}\sqrt T\) and the summable \(O(2^{-4j})\) decay. Up to \(m=4X\), their total is bounded by
\[
X^\epsilon\left(
\frac{T^{3/2}}{\sqrt X}+\frac{T}{K}
+T^{3/4}+\sqrt T X^{1/4}\sqrt K
\right).
\]
For \(m>4X\), the same decay and the ordinary representation divisor bound give \(O_\epsilon(X^{1+\epsilon}(B/X)^4)\). Setting \(K=\lfloor X^{\theta/3-1/6}\rfloor\) gives the stated exponent.

Finally, the zero mode restricted to these same rows is \(O_\epsilon(X^\epsilon T^{3/2}/\sqrt X)\). Each row has disk length \(O(\sqrt{T/X})\), there are \(O_\epsilon(TX^\epsilon)\) rows, and the gate density for each squarefree \(d\) is at most \(4^{\omega(d)}/d\). The latter includes shared split primes. Where \(A\equiv0\bmod p\), the norm along the row is a nonconstant linear polynomial: a zero dot product would make the two rows dependent modulo \(p\), contrary to the determinant. Where \(A\not\equiv0\bmod p\), the product has degree four. Subtracting this zero mode from the recombined endpoint proves the bound for the signed nonzero modes. Both endpoint charges are uniform and can be subtracted with their original signs.

Thus the remaining signed problem is on \(R_Y>X^{7/10}\) at each endpoint, within the previous finite frequency cap and outside the already paid bulk chambers. This estimate leaves the every-window Boolean lower bound open.


Independent Wave 282 verified the switched complete/incomplete bound, including the extra harmless logarithm for incomplete blocks, exact endpoint atoms and the retained gcd factor. Run `python3 -I -B verify.py` for exact literal Gaussian and switched determinant controls. This draft pays only the stated turning chamber, not the original critical every-window count. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; dependencies #2353 and #2355.
