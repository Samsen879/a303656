# A303656 theorem index · Wave 82

The #787 anchor is b6714128dcf7dfc1a68ab61c95226543f09ac376. The priority scopes of #367, #356, #693 and #765–774 are retained. The best verified global bounds from #1185 remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) in every fixed mod-216 slice.

## Common setup and address count

Use the true window \(X<n\le2X\) in a fixed original mod-1512 cell. For distinct labels \(s,t\), write \(m=Aqp+h\), \(h=(s-t)/9\). Keep the original norm cofactor and positive-box weight. Freeze \(H\) with \(I(A)\le H^2\). The \(q\mid h\) term is negligible by the Wave 81 direct multiple count. On the remainder, \(g=(d,Aq)\) must divide \(h\) and is at most \(H^2\). Put \(c=Aq/g\), \(d'=d/g\). Then \((c,d')=1\), and the congruence reduces to \(p\equiv-(h/g)c^{-1}\pmod{d'}\). The class is reduced only when \(h/g\) is a unit. Any non-reduced class gives no hit since actual primes exceed \(d\). The modulus \(d'\) is coprime to 168 and the fixed base address can be split into finitely many cases. The main term modulo \(d'\), in the chosen base progression, equals the multiplicity-weighted main term modulo \(d\) by surjectivity of the reduction of unit groups.

For each fixed \(g\), labels and base progression, group \(c,p\) in dyadic ranges of scales \(C,P\), with \(CP\asymp_H X\). For \(f\mid d'\), the primitive character sees only \(-(h/g)c^{-1}\bmod f\). On the admissible unit group this map is a permutation. A single \(c\) has at most \(\tau(gc)\) cofactor/prime decompositions. Absolute weights are bounded and taking the supremum over interval gates removes any dependence of that count on the gate. Each residue class in the \(C\) range has \(O(1+C/f)\) distinct \(c\). Applying Cauchy per address and then the global divisor-square bound gives the address-square estimate
\[
 \sum_{f\asymp T}\sum_{a\bmod f}^{*}W_f(a)^2
 \ll_H (\log X)^3\,TC(1+C/T).
\]
Here \(W_f(a)\) is the count with bounded absolute cofactor weights. The same argument applies with \(d'\asymp D\) and \(T\) replaced by \(D\). The sum is for actual candidate factorizations. The modulus count and residue occupancy do not assume any label equidistribution.

## Primitive lifts and moving intervals

At fixed base residue \(r\bmod168\), use the prime sequence supported on that residue. For nonprincipal characters, induction from \(f\mid d'\) changes no prime weight since \(p>d\). Taking interval suprema after decomposing by conductor allows arbitrary original and moving endpoints. The primitive error at each \(f\) uses the coefficient \(1/\varphi(f)\). Lifting to \(d'\) therefore multiplies it by \(\varphi(f)/\varphi(d')\). The crucial sum of lifting weights is
\[
 \sum_{\substack{d'\le D\\ f\mid d'}}\frac{\varphi(f)}{\varphi(d')}
 \le\sum_{k\le D/f}\frac1{\varphi(k)}\ll 1+\log(2D/f).
\]
This uses \(\varphi(fk)\ge\varphi(f)\varphi(k)\). In particular the weight does not grow like the number \(D/f\) of multiples. For \(f\le F=(\log X)^K\), one can sum the weights first. Siegel–Walfisz applies to modulus \(168f\), and an arbitrarily strong logarithmic saving absorbs the at-most-polylogarithmic number of conductors, characters and weights. The principal character is compared directly with the fixed-base \(\operatorname{li}\) main term.

On \(f\asymp T\), Parseval contributes \(1/\varphi(f)\), and the primitive large sieve controls the sum with weight \(f/\varphi(f)\). Their ratio contributes \(1/T\), yielding \((P+T^2)P/T\) up to logarithms. For interval maxima, use a dyadic tree on the integer \(P\) block. Each interval is a disjoint union of \(O(\log P)\) tree intervals. Apply Cauchy to that union, sum over both all addresses and all tree intervals, and use that total squared sequence mass at each tree depth is at most \(P\). This obtains the same bound with only logarithmic loss, without having to exchange a maximum and a character sum. The actual gates are intervals even if the monotone profile jumps. Discrete endpoint conventions use the precise integer interval. For the continuous main term any open or closed convention at one point has zero measure. [Montgomery–Vaughan, The Large Sieve](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

**#1363.** At the original reduced modulus level, Parseval followed by summing the induced weights \(1/\varphi(d')\) over \(d'\asymp D\) gives a bound \(O(\log^A X)/f\) for each \(f\). Dyadic summation of \((P+T^2)P/T\) over \(F<T\ll D\) gives \(O(\log^A X)(P^2/F+PD)\). Apply Cauchy with \(DC(1+C/D)\). In the stated box \(D\ll X^{.40}\), \(C\gg_H X^{.42}\), \(P\gg X^{.51}\). The resulting relative error is \(O_H(\log^A X)\sqrt{1/F+D/P}\). With \(K\) large, this has arbitrary fixed logarithmic savings. The per-window BV ceiling varies with \(p\). The PR's \(.29\) is the supremum at the upper \(p\) extreme, whereas the classical uniform envelope across the whole sub-box is strictly below \(.255\), with logarithmic slack.

**#1366.** Fix \(f\), take the interval maximum, and use the lifting-weight bound before address Cauchy. The product of the two square sums divided by \((CP)^2\) is, up to logarithms,
\[
 \frac1T+\frac1C+\frac T P+\frac{T^2}{CP}.
\]
For \(F<T\ll\sqrt X/(\log X)^B\), the fixed full box gives \(P\gg X^{.501}\), \(C\gg_H X^{.010}\). Choose \(K,B\) above the fixed logarithmic losses. Both can be chosen independently of fixed \(H\): replacing \(\tau(c)\) by \(\tau(gc)\) and summing over admissible \(g\) changes the multiplicative constant only. This justifies the order \(X\to\infty\) first and then \(H\to\infty\). At \(T\asymp\sqrt{CP}\), the final term stays of constant size. The inequality supplies no guaranteed saving at or beyond that scale. Also the actual cutoff is \(d\le(9m/X)\sqrt X/(\log X)^B\) at constant \(\theta=1/2\); the headline cutoff describes its scale.

## Main terms, comparisons and finite coverage

For #1363 the complementary interval \(X^{3/5}/9\le e<X^{3/4}/9\) is exactly \(9m/X^{3/4}<d\le9m/X^{3/5}\). For #1366 it is \(X/(9U(p))\le e<m/X^{6/25}\), and hence \(X^{6/25}<d\le 9mU(p)/X\). The last upper bound is nondecreasing in \(p\) at positive \(m\) for a nondecreasing \(\theta\). The lower prime endpoint therefore exists, allowing for either convention at a jump. Integrating the \(\operatorname{li}\) main term over the true intersection and switching the finite \(d\)-sum brings the same local factor as #1356. The two moving cutoff logs for #1363 are \((2/5)L+O(1)\) and \(L/4+O(1)\). For #1366 the upper log is \(\theta(v)L-B\log L+O(1)\) and the lower log is \(6L/25\). The uniform fixed-\(H\) signed convolution estimate is valid since all these logs are bounded below by a fixed positive fraction of \(L\). The log padding changes only the error term.

The inherited calibration ratio is \(1/(2\sqrt\eta)\) for hard exponent \(\eta\). In #1363 the mean is therefore \((\sqrt{5/8}-1)\alpha_{\mathcal V}E\). For #1366 it is \(E\int_{\mathcal B}(1/(2\sqrt{\theta(v)})-5/(2\sqrt6))\,d\nu\), with the same original \(d\nu\) from #1345. One can prove the latter first on fixed \(v\) bands using the calibrated model's fixed-CRT first moment on a restricted \(v\) interval. The actual local factors are nonnegative parity densities, so step-function upper and lower approximations against this positive mass justify passage to piecewise-continuous \(\theta\), including jumps. All error bounds are for the actual prime-window mean. Wave 81's fixed-CRT tail handles the calibrated mixture and its marked \(qb^2\) true-pair bound handles recovery of the full true cross. No rate for \(H=H(X)\) follows from the proof.

At constant \(\theta=1/2\), hard-plus-slice accounts for \(\alpha E/\sqrt2\). The true cross still contains the smaller-\(e\) signed remainder, which would need to supply \((1-1/\sqrt2)\alpha E\) if the conjectured cross limit equals \(\alpha E\). There is no independent sign conclusion for that remainder.

Both source verifiers replayed. The independent checker verified 300 weighted-address, reduced-root and lifting controls, and factored all four physical affine norms. The #1366 positive and negative checks use the unpadded \(\theta(v)=v-.1\) gate together with \(e<X^{3/5}/9\). Extending only that finite calculation to the whole unpadded complementary slice adds three positive terms on the first row and one negative term on the second. The exact lists are recorded in the independent receipt. Those narrow controls establish actual support and both signs. The analytic argument supplies the logarithmically padded asymptotic range.

Run python3 -I -S -B check.py to verify pinned blobs, source map, manifest and the three CLI receipts.
