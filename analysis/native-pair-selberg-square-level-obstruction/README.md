**There is a sharp \(\pi/2\) obstruction at level \(X\) for pairwise Selberg-square certificates that replace intersection counts by local densities and charge the errors in absolute value.** This holds after averaging over the native full fiber. It holds even if the certificate is given exact parity at every projected prime and the exact joint odd-valuation density at every remaining prime.

### Certificate class and result

Keep the fixed native visible cell, its full retained label set, and the near-linear window. Write \(B\) for the raw true-hit count and \(\mu=\mathbb E_a B\). For each ordered pair of distinct shifts \(s,t\), first grant the certificate the exact joint norm condition at all omitted inert primes \(p\le Z\), where \(Z\to\infty\) and \(Z=O(\log\log X)\).

At the remaining primes, permit any Selberg square with squarefree indices \(d\le R=X^\theta\), \(0<\theta\le1/2\), supported on the omitted inert primes \(p>Z\). The coefficients can depend on the shift pair and the projected address. Also permit nonnegative sums of these squares, normalized to majorize one when all the remaining odd-valuation tests pass. The intersection indices \([d,e]\) are at most \(R^2\). This defines the level here. It is optimistic for the physical sieve, since the actual valuation tests can require higher prime-power moduli.

Let \(\mathcal P_Z\) be the empirical off-diagonal average of the product of the normalized local pair kernels at the projected primes. Then the **optimal density main term** of this certificate class, summed over native ordered pairs, is
\[
\left(\frac{\pi}{4\theta}+o(1)\right)\mathcal P_Z\mu^2 .
\]
Thus even at \(R=X^{1/2}\) it is asymptotically \(\pi/2\) times the projected pair benchmark. This is a statement about the certificate’s main term. Signed cancellation in the actual intersection-count errors lies outside the class.

### Exact quadratic optimum

Put \(\Delta=t-s\). At an omitted inert prime, let \(g_\Delta(p)\) be the exact physical probability that at least one of the two valuations is odd. By the two-label kernel,
\[
1-g_\Delta(p)
 =\left(\frac p{p+1}\right)^2 K_\Delta(p),\qquad
K_\Delta(p)=(1-p^{-2})\sum_{j=0}^{v_p(\Delta)}p^{-j}.
\]
Hence \(g_\Delta(p)\le g_0(p)=2/(p+1)\), with equality when \(p\nmid\Delta\). Write \(h_\Delta(p)=g_\Delta(p)/(1-g_\Delta(p))\) and extend multiplicatively to squarefree indices.

The density quadratic form of a square is
\[
Q_g(\lambda)=\sum_{d,e\le R}\lambda_d\lambda_e g([d,e]).
\]
Expanding \(1/g((d,e))=\sum_{j\mid(d,e)}1/h(j)\) diagonalizes it as \(\sum_j y_j^2/h(j)\), where \(y_j=\sum_{j\mid d}\lambda_d g(d)\). Möbius inversion gives \(\lambda_1=\sum_j\mu(j)y_j\). Cauchy–Schwarz therefore gives
\[
Q_g(\lambda)\ge
\frac{\lambda_1^2}{G_{\Delta,>Z}(R)},\qquad
G_{\Delta,>Z}(R)=\sum_{d\le R}h_\Delta(d),
\]
over the allowed squarefree support. Equality is attainable by taking \(y_j\) proportional to \(\mu(j)h(j)\). For a nonnegative sum of squares, apply the same inequality to each square and sum its contribution at the all-passing point. This proves the exact optimum even with address-dependent weights.

### Sharp evaluation on the native determinant average

Let \(G_0\) use \(h_0(p)=2/(p-1)\) at **all** omitted inert primes outside the visible modulus \(M\). Its Dirichlet series, divided by \(\zeta(1+w)/L(1+w,\chi_4)\), has an absolutely convergent correction near \(w=0\). At \(w=0\) the correction at each included inert prime is exactly one, since
\[
\left(1+\frac2{p-1}\right)\frac{1-1/p}{1+1/p}=1.
\]
The prime \(2\) contributes \(1/2\), and deleting the inert primes dividing \(M\) contributes \(\prod_{p\mid M,\ p\equiv3(4)}(p-1)/(p+1)\). The positive-coefficient Laplace–Stieltjes Tauberian theorem, applied with variable \(\log d\), gives
\[
G_0(R)\sim c_M\log R,\qquad
c_M=\frac2\pi\prod_{\substack{p\mid M\\p\equiv3(4)}}\frac{p-1}{p+1}.
\]

Put \(P_Z=\prod_{p\le Z}p\) and \(A_Z=\prod_{p\le Z}(1+h_0(p))\), over omitted inert primes. Splitting off the squarefree part supported on \(P_Z\) gives the elementary bounds
\[
\frac{G_0(R)}
 {A_Z\prod_{p>Z,\ p\mid\Delta}(1+h_0(p))}
\ \le\ G_{\Delta,>Z}(R)\
\le \frac{G_0(RP_Z)}{A_Z}.
\]
For the upper bound, multiply every allowed \(d\le R\) by each divisor of \(P_Z\) in the base sum. For the lower bound, delete all primes dividing \(\Delta\) as well as the measured primes, then split those factors off \(G_0(R)\). Since \(\log P_Z=o(\log R)\), the two base logarithms are asymptotically equal.

The extra product at \(p>Z\) disappears **after the native determinant average**. In fact the error after weighting by the measured kernel is bounded by an average of
\[
\sum_{\substack{d\mid\Delta,\ d\ {\rm squarefree}\\P^+(d)>Z}}
   \frac{C^{\omega(d)}}d
\]
for an absolute \(C\). Fixing three of the four exponent indices gives the native bound \(\Pr(d\mid\Delta)\ll 1/\operatorname{ord}_d(3^L)+1/\log X\). The small-order divisors divide \(\prod_{j\le U}(3^{Lj}-1)\). Its log-size is \(O_L(U^2)\), so a large prime factor costs \(O_L(U^2/(Z\log Z))\) in the weighted reciprocal sum, capped at the unrestricted Euler-product estimate of size a fixed power of \(1+\log U\). Dyadic summation over the order gives \(o(1)\) as \(Z\to\infty\). The \(1/\log X\) term costs only \((\log\log X)^{O(1)}/\log X\), by using the product of all nonzero native differences. This retains the shared exponent orders throughout.

The oracle’s exact projected pair acceptance is \(\prod_{p\le Z}(1-g_\Delta(p))\). Multiplying it by the optimal square main term leaves, after averaging,
\[
\frac{1+o(1)}{c_M\log R}\,
\mathbb E_{s\ne t}\prod_{p\le Z}\frac{K_\Delta(p)}{1-p^{-2}}.
\]
For the actual cell, the one-point density is \(\kappa_M/\sqrt{\log X}\), where \(\kappa_M=2\mathcal K\prod_{p\mid M,\ p\equiv3(4)}(1+1/p)\). The Landau–Ramanujan product gives
\[
c_M^{-1}
 =\frac{\pi}{4}\kappa_M^2
   \prod_{p\ {\rm omitted\ inert}}(1-p^{-2}).
\]
Substitution gives the claimed \(\pi/(4\theta)\) factor. The unmeasured product of \(1-p^{-2}\) tends to one. The benchmark is also the leading second moment of the **physical** normalized conditional means: one can use finite depths \(p^{e_p}\ge Z^4\), so the combined modulus is polylogarithmic and the depth-truncation error and the label diagonal are \(o(1)\). [Freiberg–Kurlberg–Rosenzweig, local factors and the distinction between order bounds and pair asymptotics](https://people.kth.se/~kurlberg/eprints/sots.pdf)

### Small exact replay

For two literal retained labels of the same native cell, the odd-valuation densities at \(43\) and \(947\) are \(1/43\) and \(1/474\). On the support \(\{1,43,947\}\), the replay attains the exact quadratic minimum.

Run `python3 verify.py` for the exact finite quadratic optimum control.

Within this certificate design, reaching the projected constant would require \(\theta\ge\pi/4\), beyond squared-index level \(X\). A proof at the existing level therefore needs a different majorant or a signed estimate for the averaged physical remainders. I did not obtain that Type I/II estimate.
