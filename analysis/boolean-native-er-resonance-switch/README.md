**The signed switched range \(X^{.093}\le er\le H\) is negligible on the full native boxes**, where \(e=(d,k)\) and \(r\mid q\) is the divisor introduced by primitive Fourier inversion. The bound is \(O_{C,W}(X^{.9995})\). This removes \(X^{.093}\le r\le H\) from the \(d=1\) case and also covers partial and full resonances. A separate bound removes large \(d/e\) even when \(er<X^{.093}\).

The result uses the original \(W=695533608\), address \(644012603\), shifts \(s=3^{10}+5^8,\ t=3^{12}+5^8\), and \(X/( \log X)^C\le Y\le X\). It holds in both orientations after the squarefree support reduction. The weights may be the actual centered coefficients. The proof uses their boundedness and squarefree outer support.

### Exact switch for every resonance

On an original dyadic block \(u\asymp U,\ v\asymp V\), retain \(H=\lceil(UV/X)X^{.001}\rceil\). Write \(u=dq,\ j_{\rm dual}=db,\ (b,q)=1\), with \(q>X^{.481}\), and set
\[
e=(d,k),\qquad A=d/e,\qquad Q=q/r\quad(r\mid q).
\]
With \(D(Q,w)\) denoting the **literal** compatible count on \((X,X+Y]\) for \(Q\mid N-s,\ w\mid N-t\), minus its compatible CRT term \(Y/(WQw)\), the switched contribution at fixed \(d,e,r\) is
\[
\boxed{\displaystyle
\frac{\varphi(e)\mu(r)}{A^2e^2r}
\sum_{j\mid A}\mu(j)j
\sum_{\ell\mid r}\mu(\ell)\,D(Q,j\ell v).
}
\tag{1}
\]
The original weights are still evaluated at \(u=AerQ,v\). The earlier central, projection-grid and rational-center exceptions cost \(O_W(X^{.9995})\) when restoring the full reduced-numerator sum. The restriction on \(er\) is a restriction in the resulting switched expansion.

To derive (1), the squarefree Ramanujan factor is \(c_d(k)=\mu(A)\varphi(e)\) on \((d,k)=e\). Projecting onto \(e\mid k\) replaces the sawtooth at \(\Phi_T\) by \(e^{-1}\psi(e\Phi_T)\), with the exact right-hand value at integer arguments. If \(P=WQv\), \(R\bmod P\) is the physical CRT root and \(B=(t-R)/v\), then
\[
e\Phi_T\equiv\frac{T-R}{ArP}+\frac{c}{Ar}\pmod1,\qquad
c\equiv-B\overline{WQ}\pmod{Ar}.
\]
Here \(B\equiv(t-s)\bar v\bmod Q\). The reduced phase therefore keeps the native determinant and both moving endpoints. The remaining projection gives jumps weighted by \(1_{(z,r)=1}c_A(z)\), where \(z=(N-t)/v\). Use
\[
\mu(A)c_A(z)=\sum_{j\mid(A,z)}\mu(j)j,\qquad
1_{(z,r)=1}=\sum_{\ell\mid(r,z)}\mu(\ell).
\]
The linear terms give exactly the subtractions in (1). In particular the \(A=1\) slope is retained. For \(A>1\) the slopes cancel by \(\sum_{j\mid A}\mu(j)=0\).

The earlier rule discarding complete \(r>H\) discrepancies generalizes to **\(er>H\)**. The \(e\)-point frequency projection and the \(r\)-point shift grid combine into a complete \(er\)-point grid because \((e,r)=1\). For \(er>H\), the full nonnegative Vaaler error on that grid contains only its constant coefficient. Positivity bounds the unit-shift subgrid by it. The finite signed part costs at most \(X^{o(1)}/(Aer)\) per pair, by summing \(|c_r(k)|/|k|\) on \(e\mid k\). For \(er\le H\), \(Q\gg X^{.376}\), and unweighted inner completion controls the positive errors of the shifted sawtooths. Their worst summed nonzero exponent is \(.553+.553-.376/2+.001=.919\), while the constant term costs \(UV/H\). These estimates give \(O_W(X^{.999+o(1)})\) for the switch and its discarded complete discrepancies, separately from the signed bound below. [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2), [composite Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

### Power saving when \(er\ge X^{.093}\)

First dispose of \(\ell>X^{.001}\) in (1). For every fixed \(A,e,r,j,\ell\), unweighted completion gives an upper bound \(O_W(Y/(j\ell)+X^{.974})\) for the actual switched count, uniformly over the associated dyadic block. Indeed, the inner progression has scale \(j\ell V\), and \(Qj\ell V\ll UV\) because \(j\le A,\ \ell\le r\). With Fourier cutoff \(X^{.160}\) the worst nonzero exponent is \(1.160-.376/2=.972\), and the zero term has exponent at most \(.944\). The CRT term obeys the same upper bound. Summing the main part uses
\[
\sum_{r\ll X^{.105}}\frac1r
       \sum_{\substack{\ell\mid r\\ \ell>X^{.001}}}\frac1\ell
 \ll \frac{\log X}{X^{.001}}.
\]
The remaining coefficient sums cost only powers of \(\log X\).

For \(\ell\le X^{.001}\), use the published Bettin–Chandee trilinear bound on each **complete signed discrepancy** in (1). At fixed \(A,e,r,j,\ell\), the outer scale is \(Q_0\asymp U/(Aer)\) and the inner scale is \(V'=j\ell V\). The two coefficient norms are \(O(\sqrt{Q_0})\) and \(O(\sqrt V)\). The inner progression has only \(O(V)\) points. Fixing both classes modulo \(W\) leaves multiplier \(k(t-s)\) with inverse denominator \(WQ\), and a unimodular modulation of the frequency coefficients. The smooth endpoint factor separates jointly in \(\log |k|,\log Q,\log(j\ell v)\), with Fourier \(L^1\)-cost \(O(X^{.0005})\) at cutoff \(\lceil Q_0V'X^{.001}/X\rceil\). If \(Q_0V'\le X^{.999}\), the trivial per-pair discrepancy bound suffices.

For the other blocks, put \(\xi=\log_X Q_0,\ \beta=\log_X V,\ \eta_j=\log_Xj,\ \eta_\ell=\log_X\ell\). The first Bettin–Chandee term has exponent at most
\[
.85(\xi+\beta)+.25\beta+.60(\eta_j+\eta_\ell)+.0005.
\]
The frequency exponent is nonpositive. Since \(j\le A\), the loss \(.60\eta_j\) is absorbed by the drop in \(Q_0\). With \(er\ge X^{.093}\) the bound is therefore
\[
.85(1.011)+.25(.553)+.60(.001)+.0005=.9987.
\]
The second term gives \(.95475\) by the same calculation. The new endpoint approximation errors have constant term \(O(X^{.999})\); their nonzero terms satisfy the same estimates after taking absolute divisor weights. Finally,
\[
\sum_A\frac{\sum_{j\mid A}j}{A^2}\ll\log X,\qquad
\sum_e\frac{\varphi(e)}{e^2}\ll\log X,\qquad
\sum_r\frac{\tau(r)}r\ll(\log X)^2
\]
over the relevant finite ranges. These logarithmic costs fit inside \(O_{C,W}(X^{.9995})\). [Bettin–Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769)

For completeness, the large-\(A\) estimate is
\[
O_{C,W}\!\left(X^{.9995}
   +Y(\log X)^4\frac{\log(2A_0)}{A_0}\right)
\qquad(A\ge A_0\ge2).
\]
On \(A\asymp D\), bound \(|c_A(z)|\) by \(\sum_{j\mid(A,z)}\varphi(j)\). Summing \(1/A^2\) over multiples of \(j\) costs \(O(1/(Dj))\), leaving a positive switched count with \(jv\mid N-t\). The same one-sided completion gives \(O(Y/j+X^{.974})\). Summing \(j\le2D\), then the dyadic \(D\) and the harmonic \(e,r\) factors, gives the displayed bound. Thus \(A_0=(\log X)^6\) suffices for \(o(Y/\log X)\), and \(A_0=X^\eta\) gives a power saving for fixed \(\eta>0\).


Run `python3 -I -B resonance.py` for independently replayed three literal controls. All asymptotic reasoning is supplied for separate review; low er and final signed covariance are open.
