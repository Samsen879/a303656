# Quantify the candidate native pair decrement in four fixed cells

Candidate asymptotic pair-moment decrement 2^-336 additive or 2^-376 relative below π/2 in the two native slices and their mod-7 zero subcells. Root exact order/finite controls replayed; independent proof and constants audit pending. No explicit X0, signed covariance or global zero-rate change. Quantified follow-up to #1838.

A follow-up self-check of #1838 yields the candidate explicit estimate below; independent proof review is tracked separately. For the original two native label rectangles, I obtain the explicit asymptotic bound
\[
\boxed{\displaystyle
\limsup_{X\to\infty}\mathbb E_C[U_1U_2]
\le \frac{\pi}{2}\mathcal G_{12}(C)-2^{-336}.}
\]
This holds in both original \(71/179\bmod216\) slices and in their subcells \(n\equiv0\bmod7\), uniformly over the original logarithmic short windows. The normalization is the actual cell average, with \(U_i=\sqrt{\log X}\) times the fraction of true labels in family \(i\). A conservative bound \(\mathcal G_{12}(C)\le 2^{40}\) also gives the multiplier \(\pi/2-2^{-376}\).

These are explicit **pair** decrements. The proof supplies no explicit \(X_0\), no sign for the true covariance residual, and no change to the global zero-rate bound.

### Audit and constant calculation

Write \(L=\log X\), \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), \(M=216\) or \(1512\), and \(T=|I\cap C|\). In the \(1512\) cells under consideration every native label is open at \(7\). Put \(h=t-s\), and initially restrict to \(\sum_{\ell\mid h}1/\ell\le3\). In the construction \(k=mp\), use the tighter cofactor restriction \(\sum_{\ell\mid m}1/\ell\le1\).

**Lower pool.** For fixed \(k\), the large prime runs in the literal interval \(((x-s)/k,(x+Y-s)/k]\) and one unit class mod \(M\). Set \(z=X^{(1-\varepsilon)/2}\) and use half-dimensional level \(X^{1/2-\varepsilon/8}\), with \(k\le X^{3\varepsilon/32}\). The level lies below the Bombieri–Vinogradov threshold by a fixed power, and the sieve parameter is \(s=(1-\varepsilon/4)/(1-\varepsilon)>1\).

The reference forbidden density is \(1/(\ell-1)\) for inert \(\ell\ge7\) outside \(M\). For \(\ell\mid kh\) the actual forbidden class is absent. If \(\ell\mid k\), the other remainder is a unit because \((k,h)=1\). If \(\ell\mid h\) and \(\ell\nmid k\), the forbidden class would require \(P=\ell\), whereas \(P>z\). Independently adding artificial marks at the absent primes keeps the reference sieve fixed and only decreases the survivor count. For a sieve divisor split as \(de\) into actual and artificial parts, its error is \(g(e)\) times the actual prime-progression error at \(d\). Summing over \(e\) costs only \(\prod_{\ell\mid kh}(1+1/(\ell-1))\), uniformly bounded here. This is the step that permits a uniform lower-sieve constant even when the absent primes move.

For \(0<\varepsilon\le1/20\), the integral formula gives \(f_{1/2}(s)\ge\sqrt\varepsilon/4\). The reference sieve product is eventually at least \(1/(8\sqrt L)\). Indeed, the inert Mertens constant squared is \(2e^{-\gamma}L(1,\chi_4)\prod_{\ell\equiv3(4)}(1-\ell^{-2})>1/4\). Changing \(1-1/\ell\) to \(1-1/(\ell-1)\) on the retained primes costs a factor at least \(1/2\). The main prime mass is at least \(Y/(k\phi(M)L)\). Absorbing the asymptotic errors with half of the main term gives the lower pool
\[
\frac{\sqrt\varepsilon}{64}\frac{Y}{kML^{3/2}} .
\tag{2}
\]
Both prime-count endpoints are covered by the maximal theorem. The loss \(Y/X\ge L^{-A}\) is absorbed by choosing the logarithmic error exponent before taking \(X\to\infty\). [Semi-linear lower sieve, Lemma 3.3](https://arxiv.org/pdf/2108.09212) · [Bombieri–Vinogradov](https://doi.org/10.1112/S0025579300005313)

**Switched upper tail.** A bad survivor has \(n-t=m'q_1q_2\), with \(z<q_1\le q_2\), \(m'\le X^\varepsilon\) split-only, and repetitions allowed. The two prime forms after the switch have slopes \(kM,m'q_1M\) and determinant \(Mh\). The local checks are as follows.

- At every prime dividing \(M\), both constants are units because the original cell is open on both axes.
- At \(\ell\mid k\) outside \(M\), the \(q_2\) constant is a unit because \((h,k)=1\). At \(\ell\mid m'q_1\), the \(P\) constant is a unit because \((m'q_1,h)=1\). A common divisor in the latter gcd would force \(P\) to equal that divisor, which is too small.
- At \(\ell\mid h\) away from both slopes, the roots coincide. All other primes have two distinct roots. The repeated case \(q_1=q_2\) is included in the upper count.

The exact switched interval has length \(H=Y/(kMm'q_1)\ge X^{1/3}\) eventually. For individual Selberg support \(D'=\lfloor H^{1/10}\rfloor\), use the product over primes at most \(w=H^{1/200}\) in the denominator. Under its product weights the mean of \(\log d\) is at most \(4\log w\), so at least half of the product weight lies under \(D'\). The elementary inequalities
\[
\sum_{\ell\le w}\frac{\log\ell}{\ell}\le2\log w,\qquad
\prod_{\ell\le w}(1-1/\ell)^{-1}\ge\log w
\]
follow from the factorial bound and harmonic sum, respectively. Removing \(2,3\) and all exceptional primes therefore gives
\[
G(D')\ge
\frac{(\log w)^2}
{18\prod_{\ell\mid Mkm'q_1h,\ \ell\ge5}(1+4/\ell)} .
\]
Here \((1-2/\ell)^{-1}\le1+4/\ell\) for \(\ell\ge5\). The CRT remainder is at most \((D')^6\), which can be absorbed into a second copy of the upper main term for sufficiently large \(X\). Since \(\log w\ge L/600\) and \(36\cdot600^2<2^{25}\), the count is at most
\[
2^{25+56}\frac{Y}{kMm'q_1L^2}
\prod_{\ell\mid m'}(1+4/\ell).
\]
The \(2^{56}\) covers all remaining exceptional primes: their reciprocal sum is at most \(7\), and \(e^{28}<2^{56}\).

The harmonic sum over \(q_1\) is eventually at most \(2\varepsilon\), even with all primes included. The weighted harmonic sum over split-only \(m'\le X^\varepsilon\) is at most \(8\sqrt{\varepsilon L}\). Its Euler product is bounded by the split Mertens product times \(\prod_{\ell\ge5}(1+4/\ell^2)\le e\). Thus the switched upper tail is at most
\[
2^{85}\varepsilon^{3/2}\frac{Y}{kML^{3/2}} .
\tag{3}
\]
This bounds actual two-prime hits in the original physical window. No distribution assertion on the switched prime forms is used.

**Subtraction and normalization.** Fix \(\varepsilon=2^{-100}\), \(\mu=\beta_-=\varepsilon/32\), and \(\beta_+=\varepsilon/16\). Then (3) uses less than half of (2). The admissible \(m\)'s contribute harmonic mass at least \(2^{-12}\sqrt{\mu L}\): take squarefree split products on primes at most \(X^{\mu/16}\), remove primes dividing \(h\) at cost at most \(e^3<2^6\), and retain at least half the mass by the two Markov bounds for \(\log m\) and \(\sum_{\ell\mid m}1/\ell\). The mark band contributes at least \(1/4\) in prime harmonic mass. Uniqueness of the two inert factors gives a disjoint count, at least \(2^{-25}\varepsilon T/L\).

Each such point has original square \((1+\lambda_p)^2\ge\beta_-^2=2^{-10}\varepsilon^2\) eventually, by the optimal-weight formula on the fixed positive exponent band. This deducts at least \(2^{-35}\varepsilon^3\,T/L\) per budgeted pair. True pairs have square weight exactly \(1\). In \(\mathbb E_C[U_1U_2]\), the scale \(T/L\) cancels against the literal normalization \(L/(T|\mathcal L_1||\mathcal L_2|)\). At least half of all native cross pairs satisfy the budget, yielding \(2^{-36}\varepsilon^3=2^{-336}\).

To verify that last proportion, the finite order sum below is less than \(0.896\). For \(P\ge2^{18}\), the primes in \([P,2P)\) of order at most \(P^{1/3}\) for \(3^8\) divide \(\prod_{j\le P^{1/3}}(3^{8j}-1)\). Splitting at that order gives an annular bound \(3P^{-1/3}\) for \(\sum1/(p\,\operatorname{ord}_p(3^8))\). Summing from \(2^{18}\) gives at most \(15/64\). After fixing the other three indices, a root reads at most one class in the remaining \(3\)-exponent. The endpoint loss for primes \(p\le L\) is \(o(1)\) on average, and \(p>L\) contributes \(O(1/\log L)\) deterministically. Including \(p=3\), the mean reciprocal sum is eventually less than \(3/2\), as certified below.

For the stated relative multiplier, the same order argument and \(\sum_{p\le y}1/p\le3+\log\log y\) give an explicit bound on the limiting exponential moment. For \(u\ge9\), cut at \(y=\exp(e^{u-5})\). The small primes contribute at most \(u-2\); the expected remaining sum up to \(L\) is at most \(20e^{-e^{u-5}/3}+O_\theta(\log\log L/L)\). The tail past \(L\) is \(o(1)\). Integration gives \(\limsup\mathbb E e^{2\sum_{p\mid h}1/p}\le e^{18}+5e^8<2^{37}\); the finite-\(L\) error integrates to \(o(1)\), since the reciprocal sum is at most \(\log\log L+O(1)\). The prior Gram kernel satisfies \(k_p(h)\le e^{2\mathbf1_{p\mid h}/p}\) and \(b_Q^2<8\) in the stated cells. Hence \(\mathcal G_{12}\le2^{40}\). These bounds quantify the upper-budget decrement and leave the sign of the actual centered residual open.

### Exact replay

This verifies the finite order budget, the exponent arithmetic, and all four types of switched local primes on the actual native bad-tail fixture.

Run `python3 -I -B check.py` in this directory.
