The missing box has a new unconditional bound using the actual inert Möbius signs:
\[
\boxed{\displaystyle
\sum_{\substack{X<N\le X+Y\\N\equiv a\pmod W}}
|S_s(N)S_t(N)|
\ll_{C,W}\frac{Y}{\log X}(1+\log\log X)^2.}
\]
Here \(S_s(N)=\sum_{u\mid N-s,\ u\in I}\mu_-(u)\), and \(S_t\) uses \(t,J\). The bound holds uniformly for any sharp half-open subintervals \(I\subseteq(X^{.550},X^{.551}]\), \(J\subseteq(X^{.552},X^{.553}]\), and \(X/(\log X)^C\le Y\le X\), with \(C>0\) fixed. It uses \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\). The signed CRT main term in the full box has order \(Y/\log X\), so the bound gets within two iterated logarithms of that scale. The asymptotic is still open. [Native CRT leading term](https://github.com/Samsen879/a303656/pull/2164/files)

### Pairing by the least small inert prime

Set \(z=X^{1/1000}\). For either remainder \(m\), mark its least prime \(p\equiv3\bmod4\) dividing \(m\) with \(p\le z\). Use \(p=1\) when there is no such prime. For a genuine mark \(p\), squarefreeness of the divisor weight gives the exact identity
\[
\sum_{u\mid m}\mu_-(u)1_I(u)
=
\sum_{\substack{u\mid m\\p\nmid u}}
\mu_-(u)\bigl(1_I(u)-1_I(pu)\bigr).
\]
This works at every positive valuation of \(p\) in \(m\). If \(I=(A,B]\), the difference equals \(1_{(B/p,B]}-1_{(A/p,A]}\). After taking absolute values, there are \(O(\log(2p))\) dyadic blocks to count, each with the exact support condition \(|\mu_-(u)|=1\). Every surviving \(u\) has moved the mark to its complementary divisor \(r=m/u\), so \(p\mid r\). Both \(u\) and \(r\) avoid inert primes below \(p\). With no mark, use the original interval, \(O(\log X)\) blocks, and avoidance through \(z\).

Apply this pairing on both sides before estimating. Write \(p,p'\) for the marks, \(y=p\) for a genuine mark and \(y=z\) for no mark, and define \(y'\) likewise. On any resulting dyadic block \(u\asymp U,\ v\asymp V\), the complementary divisors satisfy
\[
r=(N-s)/u\asymp X/U,\qquad q=(N-t)/v\asymp X/V,
\qquad ru-qv=t-s.
\]
The native unit conditions imply \((rq,W)=(r,q)=1\). For fixed \(r,q\) the possible \(N\) form one class modulo \(Wrq\). On this progression \(u,v\) are affine functions of the same integer parameter, with steps \(Wq,Wr\). The full physical window for this parameter has length
\[
K=\frac{Y}{Wrq}\gg_W \frac{X^{.100}}{(\log X)^C}.
\]
The exponent follows from \(u\gg X^{.549}\) and \(v\gg X^{.551}\) after pairing. For an upper bound one can drop the remaining dyadic cuts on this parameter once \(r,q\) have been restricted to their dyadic ranges.

**Primary sieve input and its scope.** Tao–Teräväinen’s Lemma 3.2 bounds an unweighted subset of an integer interval of length \(K\) avoiding \(\omega(\ell)\) classes per prime by \(O(K\prod_\ell(1-\omega(\ell)/\ell))\), uniformly for arbitrary forbidden classes and bounded \(\omega\). Translation preserves the hypotheses. Here \(z<K\) for sufficiently large \(X\) and \(\omega(\ell)\in\{0,1,2\}\). The lemma is used only to count nonnegative candidates after the exact signed pairing. It is also used below on unweighted quotient intervals after a divisor expansion. [Tao–Teräväinen, Lemma 3.2](https://doi.org/10.1112/jlms.12663)

At each split prime \(\ell\le z\) outside \(Wrq\), exclude both roots. At each inert prime outside \(Wrq\), exclude the \(u\)-root if \(\ell<y\) and the \(v\)-root if \(\ell<y'\). When there are two roots they are distinct, since a common root would give \(\ell\mid t-s\), whose primes are all in \(W\). Comparing with the products before the primes dividing \(Wrq\) were removed, the sieve bound is
\[
\ll_W
\frac{Y}{Wrq}\,
\frac{F(r)F(q)}
{\log(2z)\sqrt{\log(2y)\log(2y')}},
\qquad
F(n)=\prod_{\substack{\ell\mid n\\\ell>2}}(1-2/\ell)^{-1}.
\]
Mertens in the two classes modulo four gives these logarithmic factors. For an inert prime with two exclusions, \(1-2/\ell\le(1-1/\ell)^2\), so the unequal cutoffs cause no loss. Dropping some squarefree tests here enlarges the candidate count. The signed identity used the exact squarefree support. [Williams, Mertens’ theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

### Summing the complementary divisors

For \(r\asymp R\) with the stipulated mark and smaller-prime avoidance,
\[
\sum_r \frac{F(r)}r\ll \frac{1}{p\sqrt{\log(2y)}},
\]
where \(p=1\) is allowed. To prove this, write \(r=pb\) and expand \(F(b)=\sum_{d\mid b}g(d)\), with \(g\) squarefree-supported and \(g(\ell)=2/(\ell-2)\) for odd primes. The function satisfies \(g(d)\ll d^{-1/2}\). For \(d\le X^{1/100}\), write \(b=dk\). If \(d\) contains a forbidden smaller prime, there are no terms. Otherwise the sieve with one forbidden class gives \(O(R/(pd\sqrt{\log(2y)}))\) admissible \(k\) below a constant times \(R/(pd)\). That length exceeds \(z\), since \(R\gg X^{.447}\) on either side. For larger \(d\), the trivial bound \(O(R/(pd))\) costs a tail \(\sum_{d>X^{1/100}}g(d)/d\ll X^{-1/200}\). Also \(F(pb)\le 3F(b)\). The same proof applies to \(q\).

After summing \(r,q\), dropping their mutual coprimality only in these nonnegative outer bounds, the cost per dyadic pair is
\[
\ll_{W,C} \frac{Y}{\log(2z)}
\frac{1}{p\log(2y)}\frac{1}{p'\log(2y')}.
\]
The dyadic strip counts cancel the logarithms in the denominators. The no-mark branch costs \(O(\log X/\log(2z))=O(1)\) on each side. Summing \(1/p\) over the genuine marks gives the asserted bound.

This also isolates the remaining loss. If both marks are absent or at least \(X^\theta\), for any fixed \(0<\theta<1/1000\), that restricted contribution is \(O_{C,W,\theta}(Y/\log X)\). On either side, requiring a genuine mark with valuation at least two replaces \(1/p\) by \(1/p^2\), because the whole prime square goes to the complementary divisor, giving a bounded sum on that side too. To reach the full asymptotic, the proof still needs signed cancellation among the boundary contributions, particularly those with small valuation-one marks.

### Literal control in the missing box

This replay checks both exact signed weights, transfers the actual marks to distinct complementary divisors, and checks the linked roots and half-open boundaries. The finite fixture tests the identities and support, independently of the asymptotic length condition.



Run `python3 verify.py` for literal paired divisor weights, the actual switched cofactors, linked sieve roots and both physical endpoints. The estimate uses a standard nonnegative sieve only after an exact signed identity. It is an unconditional upper bound at two log-log factors above the scale of the signed CRT expectation; the full physical signed asymptotic does not follow.
