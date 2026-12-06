I proved a shrinking bound for the far-prime contribution and an exact log-weighted balance in each determinant-24 phase. The target \(\mathbb E_U[\omega_{>v}(m(m+24))]\le 2\log R+O(1)\) remains open. It now reduces to one centered first-power insertion sum over \(v<p\le X^{1/3}\). The center uses the actual mass of the same physical window.

### Exact insertion and the remaining bound

Fix either \(\alpha=73\) or \(181\bmod216\), and sum over
\[
\mathcal W_\alpha=\{m\in\mathbb Z:Z<m\le Z+H,\ m\equiv\alpha\bmod216\}.
\]
Use \(X/3\le Z\le X\), \(X^{2/3}\le H\le X\), and \(5\le v\le X^{1/4}\). Write \(U_m=h_v(m)h_v(m+24)\), \(S=\sum_{\mathcal W_\alpha}U_m\), \(L=\log X\), and \(R=L/\log v\). The normalized estimates below assume \(S\gg H/\log v\), with the implied lower constant fixed. The earlier O4 first-moment result supplies this in both phases for \(F=H/X^{2/3}\ge F_0\) and \(v=F^{3/232}\). The support of \(U\) consists of actual pairs of two-square integers. [O4 draft #2276](https://github.com/Samsen879/a303656/pull/2276)

For a split prime \(p>v\), let \(S_p=\sum_{p\mid m(m+24)}U_m\), with the sum over \(\mathcal W_\alpha\). For \(\sigma\in\{0,24\}\) and \(j=1,2\), set
\[
I_{p,\sigma}^{(j)}
=\sum_{\substack{m\in\mathcal W_\alpha\\p^j\mid m+\sigma}}
 h_v((m+\sigma)/p^j)\,h_v(m+24-\sigma).
\]
Then
\[
S_p=2\sum_\sigma I_{p,\sigma}^{(1)}-\sum_\sigma I_{p,\sigma}^{(2)}.
\tag{1}
\]
Indeed \(h_v(p^a)=a+1\) for \(p>v\), and \(a+1=2a-(a-1)\) for \(a\ge2\), with the same identity at \(a=1\) when the second strip is absent. Both norms are prime to \(6\), and a split \(p\) cannot divide both since their difference is \(24\).

The complete local centers per side are \(1/(p+1)\) and \(1/[p(p+1)]\), respectively. To see this, multiplication by a fixed Gaussian prime above \(p\) identifies the first insertion with one of the two isotropic lines modulo \(p\). Multiplication by the rational integer \(p\) identifies the second insertion with the zero vector. These bijections preserve the small-prime part of \(h_v\). In the determinant-\(24\) fiber over \(\mathbf F_p\), there are \(p(p^2-1)\) norm-vector pairs. An oriented line on one side contributes \(p(p-1)\) pairs and the zero vector contributes \(p-1\), since the other norm is then a prescribed nonzero value. The same ratios hold on the complete mod-\(p\) fiber above any fixed coarse residue of a determinant-\(24\) orbit whose modulus is coprime to \(p\). This follows by CRT and invertibility of the orbit representative at \(p\).

In particular, put
\[
G_p=\frac{2(2p-1)}{p(p+1)},\qquad D_p=S_p-G_pS .
\]
The local calculation fixes the center exactly. It leaves a discrepancy on the physical interval. The precise outstanding estimate is the following one-sided bound, separately in each phase:
\[
\boxed{\quad
\sum_{\substack{v<p\le X^{1/3}\\p\equiv1\bmod4}}
\left(I_{p,0}^{(1)}+I_{p,24}^{(1)}-\frac{2S}{p+1}\right)
\ll S .
\quad}
\tag{2}
\]
Here \(\ll S\) means an upper bound by a constant times \(S\). The entire centered second-power sum is \(O(S)\) by the proof below. The part \(p>X^{1/3}\) is also \(O(S)\) after centering, by the pointwise bound on the number of such factors and the bounded local harmonic mass of that range. Finally
\(\sum_{v<p\le2X+24,\,p\equiv1(4)}G_p=2\log R+O(1)\) by split-prime Mertens. Thus (2) is equivalent to the requested estimate up to bounded additive constants. [Williams, Mertens’ theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

### Prime powers and log-weighted balance

For \(d=p^j\le X^{1/3}\), substitute \(m+\sigma=da\). If \(p\) is split, \(h_v(da)\le(j+1)h_v(a)\), including \(p\le v\). If \(p\) is inert and \(j\) is even, the two weights are equal. In these cases Nair–Tenenbaum Theorem 1 gives
\[
\sum_{\substack{m\in\mathcal W_\alpha\\d\mid m+\sigma}}U_m
\ll (j+1)\frac{H}{d\log v}.
\tag{3}
\]
For uniformity, use the two forms \(a\) and \(da+24-2\sigma\), with product discriminant \(576\), degree two, and no fixed prime divisor. The size and length parameters are \(x\asymp X/d\), \(y\asymp H/d\), after dividing the interval into four pieces. The theorem permits \(x>c_0\|Q\|\) and \(x^{1/4}\le y\le x\) with \(\varepsilon=1/64,\delta=1\). The product root count at \(p\) drops from two to one, costing a uniformly bounded Euler factor. Each individual linear root count is at most one at every prime power. The resulting product is bounded by
\[
\frac{1}{(\log x)^2}\prod_{5\le q\le x}
 \left(1+2\sum_{e\ge1}\frac{h_v(q^e)}{q^e}\right)
\ll \frac1{\log v}.
\]
Here \(h_v(q)\le1\) at the small split primes, equals \(2\) at the large split primes, and vanishes at inert primes. The weight satisfies the theorem’s growth hypotheses uniformly because \(h_v\le\tau\). Dropping the phase for (3) uses positivity. [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

Sum (3) against \(\log p\) over \(j\ge2\) for split primes and even \(j\ge2\) for inert primes. For \(X^{1/3}<p^j\le2X+24,\ j\ge2\), use \(U_m\ll X^{1/24}\) and the integer count \(O(H/p^j+1)\). The reciprocal sum over these powers is \(O(X^{-1/12})\), by comparison with the convergent sum of \((p^j)^{-3/4}\), and their number is \(O(X^{1/2}\log X)\). Even after the \(\log p\) charge, this part is \(o(H/\log v)\).

Consequently the \(U\)-mean logarithmic mass of inert factors and repeated split factors is \(O(1)\). The first powers of split primes \(p\le v\) contribute \(O(\log(2v))\) by (3) at \(j=1\). Combining these facts with \(\log(m(m+24))=2L+O(1)\) gives
\[
\frac1S\sum_{\substack{v<p\le2X+24\\p\equiv1\bmod4}}(\log p)S_p
 =2L+O(\log(2v)).
\]
The corresponding sum of \((\log p)G_p\) has the same estimate by partial summation from the fixed-modulus prime number theorem. Thus
\[
\frac1S\sum_{p>v}D_p
=\frac1S\sum_{p>v}\left(1-\frac{\log p}{L}\right)D_p
 +O\!\left(\frac{\log(2v)}{L}\right).
\tag{4}
\]
Here and below centered sums include only split primes up to \(2X+24\).

### The far tail shrinks after the exact switch

For \(X^{2/3}\le P\le 2X+24\), put \(T=\lfloor(2X+24)/P\rfloor\). When \(p>P\), \(p^2>2X+24\) for large \(X\). For each side the exact switched first insertion is
\[
\sum_{\substack{p>P\\p\equiv1\bmod4}}I_{p,\sigma}^{(1)}
=
\sum_{\substack{1\le a\le T\\(a,6)=1}} h_v(a)
\sum_{\substack{p>P,\ p\equiv1\bmod4\\
 (Z+\sigma)/a<p\le(Z+H+\sigma)/a\\
 p\equiv(\alpha+\sigma)a^{-1}\bmod216}}
 h_v(ap+24-2\sigma).
\tag{5}
\]
The inner variable is prime. The switch preserves both physical endpoints, the phase, and the sign of the determinant gap on each side.

For an upper bound, enlarge the inner prime sum to the full switched interval and apply Nair–Tenenbaum Theorem 3 to the single form \(ap+24-2\sigma\). Its constant term is \(\pm24\), its discriminant is \(1\), and \((a,6)=1\). Uniformly for \(a\le T\ll X^{1/3}\) the coefficient threshold and length condition hold at \(x\asymp X/a\), \(y\asymp H/a\). The sieve product is \(O((a/\varphi(a))/\log x)\) and the weight product is \(O(\log x/\sqrt{\log v})\). The prime-input factor therefore bounds the inner sum by
\[
\ll \frac{H}{aL\sqrt{\log v}}\frac{a}{\varphi(a)}.
\]
The nonnegative cofactor Euler product gives
\[
\sum_{a\le T}\frac{h_v(a)}a\frac a{\varphi(a)}
\ll\frac{\log(2T)}{\sqrt{\log(2\min(v,T))}} .
\]
Indeed \(a/\varphi(a)\) changes each Euler factor only by \(O(p^{-2})\), and the remaining first-order terms use the same split-prime sums as (3). [Nair–Tenenbaum, Theorem 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

Writing \(u=\log(2T)/L\), (1) and (5) now give the uniform bounds
\[
\frac1S\sum_{p>P}|D_p|
\ll u\sqrt{\frac{\log(2v)}{\log(2\min(v,T))}},
\qquad
\frac1S\sum_{p>P}\left|1-\frac{\log p}{L}\right|\,|D_p|
\ll u^2\sqrt{\frac{\log(2v)}{\log(2\min(v,T))}}.
\]
The local tail \(\sum_{p>P}G_p\) is \(O(u)\) by split-prime Mertens, and the taper is \(O(u)\) throughout this switched range. In particular, with \(v\le T\) and \(P=X^{1-\eta}\), \(0\le\eta\le1/3\), the two bounds are \(O(\eta+L^{-1})\) and \(O((\eta+L^{-1})^2)\).

The balance (4) leaves (2) unpaid. For example, at fixed \(v\) a scalar discrepancy sequence can have normalized deviations \(1/p\) for \(v<p\le \exp(\sqrt L)\), canceled in its log-weighted sum by deviations \(-\lambda/p\) for \(X^{1/4}<p\le X^{1/3}\), with \(\lambda=O(L^{-1/2})\). It respects nonnegative total local masses and has unweighted excess \(\tfrac14\log L+O(1)\). This is a countermodel to inferring (2) from log-weighted balance and individual \(O(1/p)\) bounds. It makes no claim about the actual physical discrepancies.


### Independent replay and scope

Run `python3 -B verify.py`. The first-moment hypothesis is available from #2276 in its original F≥F0 regime. The exact arithmetic and geometry identities do not need that lower bound; the normalized analytic estimates do. The separate remainder in (2) remains unpaid.
