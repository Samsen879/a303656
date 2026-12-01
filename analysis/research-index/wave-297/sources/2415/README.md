# Original Q4 dyadic signed sum under explicit start averaging
I obtained a **power-saving signed mean over the entire native dyadic interval \(X/32<q\le X/16\)**. It sums every content, Gaussian orientation, and original Brun divisor in that interval, separately in each phase. The estimate averages the start on a scale \(X^{47/50}\), while each counted window still has the literal width \(H=CX^{2/3}\). The signed sum at a prescribed start remains open.

### Signed dyadic estimate

Let \(E_{\alpha,I}(Z,H)\) be the literal Brun discrepancy, including its physical half-open window, on a fixed interval \(I=(a_1X,a_2X]\) with \(0<a_1<a_2\). For fixed \(\psi\in C_c^\infty((0,1))\), set \(D=v^{29}\). If \(H\le Y\le X\) and \([Z_0,Z_0+Y]\subset[X/3,X]\), then
\[
\left|\frac1Y\int \psi((Z-Z_0)/Y)E_{\alpha,I}(Z,H)\,dZ\right|
\ll_{\psi,\epsilon}
H X^{-1/4+\epsilon}D^{3+\epsilon}(X/Y)^2.
\]
For example, \(v=X^{1/1000}\) and \(Y=X^{47/50}\) give \(O(HX^{-1/30})\) for the raw discrepancy. The previously paid low conductors, endpoint atoms, and smooth strip band have uniform \(o(H/\log v)\) cost in \(q\)-block \(\ell^1\). Therefore the corresponding mean of the **post-smooth double-high remainder** is \(o(H/\log v)\) on the entire interval. The same conclusions hold for normalized sums over integer starts.

**Proof.** For a literal integer \(m\), its contribution to the averaged window is exactly
\[
\frac1Y\int\psi((Z-Z_0)/Y)\mathbf1_{Z<m\le Z+H}\,dZ
=\frac HY\int_0^1\psi((m-Z_0-Ht)/Y)\,dt .
\]
The same identity integrates each continuous row measure. This retains the lower endpoint \(Z\) and upper endpoint \(Z+H\) of the original count.

Rotate primitive first rows by the four Gaussian units to \(a>0,\ |b|<a\). Throughout \(I\), \(a\asymp\sqrt X\). Write the second row as \((c,e)\), with \(ae-bc=n=24/g\), and set \(u=c/a\), \(s=b/a\). Then \(e=bu+n/a\) and the actual remainder is
\[
m=\frac{g^2(a^2+b^2)+(a^2+b^2)u^2+2bnu/a+n^2/a^2-48}{4}.
\]
For each original divisor \(d\), put \(L=864d\). Fixing \(b,c,e\bmod L\) fixes the phase, parity, and \(d\)-gate. For each \(a\) there are at most \(L^2\) compatible triples. Indeed, for each \(b_0\bmod L\) that can occur on a primitive row, the map \((c_0,e_0)\mapsto ae_0-b_0c_0\bmod L\) is surjective and has fibers of size \(L\).

A compatible triple gives \(c=c_0+Lt\), with
\[
t\equiv \bar b\,\frac{ae_0-n-bc_0}{L}\pmod a .
\]
Thus \(u\) runs over a progression of step \(L\). Poisson summation in \(u\) gives precisely the continuous row mass at frequency zero. At frequency \(h/L\), the nonconstant arithmetic factor is \(e_a(ht)\). For each \(a\), complete the sum over \(j=(b-b_0)/L\bmod a\). Split \(a=Aa_L\), where all primes in \(a_L\) divide \(L\) and \((A,L)=1\). On the \(A\) factor,
\[
t\equiv-L^{-1}(n\bar b+c_0)\pmod A.
\]
Hence the \(A\)-completion is a Kloosterman sum with inverse coefficient a unit times \(-hn\). The \(a_L\) factor is bounded trivially, preserving all shared prime powers. Weil–Estermann bounds the complete transform by
\[
X^\epsilon\sqrt{a\,a_L}\sqrt{(h,A)}.
\]
Completion of an interval in \(j\) adds \(O(\log X)\). The sharp dyadic \(q\)-cut gives at most two such intervals for each \(a\). [Estermann, *On Kloosterman’s sum*](https://doi.org/10.1112/S0025579300002187).

Put \(\lambda=Y/X\). The Fourier weight in \(u\) has supremum plus total variation in \(s\) bounded by \(O_N((1+\lambda|h|/L)^{-N})\). The variation costs no extra \(\lambda^{-1}\): for fixed \(u\), \(m/X\) is quadratic in \(s\). Each composed derivative of \(\psi\) has bounded variation on its at most two monotonicity intervals. Integrating by parts \(N\) times in \(u\) costs at most \(\lambda^{-N}\) and gives the stated decay. Also,
\[
\frac1L\sum_{h\ne0}(1+\lambda |h|/L)^{-N}\sqrt{(h,A)}
\ll_\epsilon \lambda^{-1}A^\epsilon,
\qquad
\sum_{a\ll\sqrt X}\sqrt{a\,a_L}\ll_\epsilon X^{3/4}L^\epsilon .
\]
For the first bound, majorize \(\sqrt{(h,A)}\) by \(\sum_{r\mid(h,A)}\sqrt r\). For the second, use \(\sqrt{a_L}\le\sum_{r\mid a,\ p\mid r\Rightarrow p\mid L}\sqrt r\). Summing the \(L^2\) residue triples and all \(d\le D\) with their original coefficients gives \(X^{3/4+\epsilon}D^{3+\epsilon}\lambda^{-1}\) before the factor \(H/Y\). This proves the estimate.

For integer starts, moving within one unit interval can change the literal discrete count only at the upper endpoint, by \(O_\epsilon(X^\epsilon)\). When \(H\) is integral the count is constant throughout that half-open unit interval. The continuous term changes by \(O(\log X)\): near a turning point the count of directions at depth at most \(U\) is \(O(U+\sqrt X)\), and the radius increment across a unit endpoint shift is \(O(X^{-1/2}\min(1,U^{-1/2}))\) on the corresponding shells. Their sum is \(O(1)\) before the absolute Brun density bound \(O(\log v)\). The smooth start weights then give a sum–integral error \(O_\epsilon(X^\epsilon+HX^\epsilon/Y)\).

### Nair–Tenenbaum check

For the earlier occupation bound, \(m\) and \(m+24\) are coprime polynomials and their product has no fixed prime divisor. At \(2,3\) it has one root, and at every other prime it has two. The function \(r_2/4\) is nonnegative multiplicative, with prime-power values at most \(\nu+1\) and global bound \(O_\eta(n^\eta)\). Its harmonic sum is \(O(\log X)\) by lattice counting. In Corollary 3 one can take the theorem’s \(\epsilon=1/64\) at degree two, making its lower interval scale \(x^{1/4}\). Thus \(H=CX^{2/3}\) is in range for every original start, and the corollary gives \(O_C(H)\) literal representation pairs. This input bounds occupied \(q\)’s. The signed mean above comes from the separate inverse-residue completion. [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).


Run `python3 -I -B verify.py` for independent native arithmetic of the determinant, coprime and shared modulus branches, both exact start integration endpoints and stated exponents. The analytic proof concerns an average across original half-open critical windows, not any one start. It does not resolve the every-start signed conjecture or the Boolean lower bound.