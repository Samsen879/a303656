# Prove eventual H91 spacing beyond any fixed factor via nonrational affine lines

**Repeated kernels are eventually farther apart than any fixed multiplicative factor.** For every finite rational \(R\ge1\), there is an effectively computable \(N(R)\) such that
\[
n\ge N(R),\qquad n\le\ell\le Rn
\quad\Longrightarrow\quad
\operatorname{sf}(W_n)\ne\operatorname{sf}(W_{n+\ell}).
\]
The earlier spacing proof covers \(0<\ell<n\). Thus, on the frozen orbit, repeated kernels with sufficiently large first exponent satisfy \(t'>(R+1)t+RE/S\) for every fixed \(R\). I did not compute \(N(R)\) beyond the existing numerical coverage, so this does not extend the factor-130 certificate to **every** frozen starting height.

The structural step is that **on any fixed rational slope with an integer displacement, the original determinant cannot be a Laurent polynomial**. This rules out cancellation of every term after an exact-integer limit.

### Away from finitely many affine lines

Use \(q=\gamma^2\), \(u=q^{-n}\), \(h=q^{-\ell}\), and the original determinant \(G\), which is integral when the kernels agree. Its exact expression \(h^2G/550^2=F(u,h)\) is analytic on the bidisk of radius \(10^{-3}\), satisfies \(|F|<4\) there, has rational Taylor coefficients, and has \(F(0,h)=0\). Write
\[
 Q(z)=1+178z+z^2,\qquad P(z)=Q(z)^2+17600z^2.
\]
The restriction \(F(u,0)=1-4/(Q(u)+\sqrt{P(u)})^2\) is nonrational: \(P\) is squarefree, and changing the sign of \(\sqrt P\) changes this expression. Thus there is a nonzero coefficient of \(u^{i_*}\) for some \(i_*>2R\). [Original determinant, #1895](https://github.com/Samsen879/a303656/pull/1895)

Retain total degree \(L\) with \(L+1-2R>i_*+1\). Cauchy's estimate gives a uniform remainder \(O_R(q^{-(L+1-2R)n})\) after division by \(h^2\), since \(h\le u\). Clear all denominators of the retained coefficients with a fixed integer multiplier \(D_R\). Their exponents, written as powers of \(q^{-1}\), are
\[
 L_{ij}(n,\ell)=in+(j-2)\ell,\qquad i\ge1.
\]
Subtract the integer trace of every growing power and subtract every exponent-zero term. The residual lines have exponents \(|L_{ij}|\). Distinct original lines cannot be identically opposite, because their \(n\)-coefficients are positive.

Choose an integer \(K\) so that the sum of the absolute retained coefficients times \(q^{-K}\) is below \(1/4\). If all residual exponents are at least \(K\) and every pair of them differs by at least \(K\), the first term dominates and the residual has magnitude below one for sufficiently large \(n\). The selected \(u^{i_*}\) term ensures that the first exponent is at most \(i_*n\), so the Taylor remainder is smaller still. Every missed point lies on one of finitely many exact lines
\[
 L_i=d,\qquad L_i-L_j=d,\qquad L_i+L_j=d,\qquad |d|<K.
\]
This converts the entire slope range into a finite list of exceptional lines, without subdividing it into numerical bands.

### Why each exceptional line terminates

A line with infinitely many eligible integer points has a parametrization
\[
 n=n_0+rk,\qquad \ell=\ell_0+pk,\qquad r,p>0.
\]
Set \(x=q^{-k}\), so \(u=\xi x^r\) and \(uh=\zeta x^{r+p}\) for fixed nonzero \(\xi,\zeta\). In the original determinant the radical is, up to a nonzero Laurent monomial,
\[
 \sqrt{P(\xi x^r)\,P(\zeta x^{r+p})}.
\]
The two factors of \(P(z)\) over \(\mathbb C\) are \(z^2+(178\pm40i\sqrt{11})z+1\). They have simple roots and share none. Both substituted polynomials are therefore squarefree, and their degrees are \(4r\) and \(4(r+p)\). The second has at least \(4p\) roots unshared by the first. Their product cannot be a square in \(\mathbb C(x)\). The radical's coefficient in the determinant is nonzero, so \(G(x)\) is nonrational.

For large \(k\), the selected integer trace subtraction is a fixed Laurent polynomial \(I(x)\), and \(D_RG(x)-I(x)\) is analytic at zero. Its limit can be tested exactly in \(\mathbb Q(q)\). A noninteger limit excludes integrality for large \(k\). An integer limit is subtracted, leaving a nonzero decaying series by the nonrationality just proved.

There is an explicit bound on how far that last coefficient search can go. Put \(s=r+p\) and \(M=2(r+s)\). After multiplication by \(x^M\), the residual minus any integer constant has the form
\[
 A(x)+B(x)\sqrt{P(\xi x^r)P(\zeta x^s)},
 \qquad \deg A\le2M,\quad \deg B\le M.
\]
Its product with the radical conjugate is a nonzero polynomial of degree at most \(4M\). Both factors are analytic at zero. Hence, after an integer limit is subtracted, the first nonzero coefficient of the unscaled residual occurs by **degree \(3M=6(r+s)\)**. Exact coefficient arithmetic and a Cauchy remainder bound therefore produce a finite cutoff on each line. Taking their maximum with the off-line cutoff gives an algorithm for \(N(R)\). The dependence on \(R\) remains essential here: the exceptional lines, pole orders, and coefficient bounds grow with the band.

### Consequence for a tenth-positive construction

An ansatz \(W(Z_t)=h\,y_t^2\) with a **fixed** split-prime squarefree kernel \(h\) can hit only \(o(\log H)\) frozen indices \(0\le t<H\). For each fixed \(R\), after the finite cutoff the hits grow by a factor greater than \(R+1\), and then \(R\) can be taken arbitrarily large. In particular, such an ansatz cannot produce positives along an entire infinite arithmetic progression of frozen indices. The actual \(+25\) target is \(5W(Z_t)\), so this applies to a construction that holds its squarefree kernel fixed. It gives no obstruction to a single new kernel giving a tenth positive. No such witness was obtained.


### Replay

Run `python3 -I -B replay.py protected.py`. Candidate effective structural theorem for each fixed R: repeated kernels cannot satisfy 0<ell<=Rn once the starting exponent is sufficiently large. Unequal radical degrees forbid rationality on all exceptional affine lines, with finite order bound for exact-integer limits. Root control and protected 9/47/e73 replay pass; independent proof audit pending. Does not give a tenth witness or numeric threshold beyond earlier n'>130n coverage.
