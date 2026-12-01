# Isolate the native determinant double resonance and sparse conductors

Two results extend the reduced-conductor analysis. First, a sparse-conductor bound pays a growing family above \(X^{29/300}\) while keeping both packet bands and the original endpoint window. Second, joint completion in the two direction coordinates gives an exact restriction on the simultaneous packet resonances. That restriction leaves a specific zero-frequency line and two unit-exclusion terms to estimate.

### Sparse conductors with the original weights

Let \(\mathcal F\subset[2,\sqrt X]\) be any set of reduced determinant conductors \(f=a/(a,k)\). In the same mixed packet sum and for \(Y\ge X/(\log X)^C\), the bound is
\[
\boxed{\quad
|\mathcal E(\mathcal F)|\ll_\epsilon
 X^{171/200+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{\sqrt f}.
\quad}
\]
Here the physical window uses the same nonnegative inner smoothing as before, and the packet weights may be bounded and independent of \(b\).

To retain the conductor dependence, fix \(a,f,D=pq\). The short strip contains \(O_M(\varphi(f))\) determinant indices \(k\). For each \(k\), the distinct fractions \(i/p+j/q\) give \(O(1+ND/H)\) pairs, where \(H\asymp aY/X\) and \(N\asymp\log X\). Completion in \(b\bmod fD\), with all three inverse unit domains, costs \(O_\epsilon(\sqrt{fD}\,X^\epsilon)\). The remaining \((b,a)=1\) restriction is imposed by divisors of \(\operatorname{rad}(a)\) coprime to \(f\), whose progression steps are coprime to \(fD\). The endpoint weight has supremum plus total variation \(O_\epsilon(HX^\epsilon)\). Including \(1/(aMD)\), the resulting bound is
\[
\ll_\epsilon X^\epsilon
\frac{\varphi(f)\sqrt f\sqrt D}{\sqrt X}.
\]
There are \(O(\sqrt X/f)\) possible \(a\), and \(\sum_D\sqrt D\ll X^{171/200}\) over the original two packet bands. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

In particular, write \(f=u v^2\) with \(u\) squarefree. For \(f\le F\) and \(u\le U\), the displayed conductor sum is \(O(F\sqrt U)\), by bounding each summand by \(\sqrt F\) and counting \(v\le\sqrt{F/u}\). Thus the entire family \(f\le X^{.13}\), \(u\le X^{.02}\) costs \(O_\epsilon(X^{.995+\epsilon})\). For square conductors alone, any fixed exponent below \(29/200\) is admissible.

### Joint completion restricts both packet resonances

Write \(a=fg\), \(k=gk_0\), so \(k/A=k_0/(fM)\) stays fixed as \(g\) varies. Denote the dual frequencies of \(g\bmod D\) and \(b\bmod fD\) by \(G,B\), respectively, with the positive additive sign. At \(\ell=p\) or \(q\), put
\[
\alpha_\ell=G\overline{D/\ell},\qquad
\beta_\ell=B\overline{fD/\ell},\qquad
i_p=i,\quad i_q=j
\quad(\bmod\ell).
\]
The local completed factor, **including \(g\ne0\bmod\ell\)** and \(b+fg\omega_\ell\ne0\bmod\ell\), is exactly
\[
\left(\ell\,\mathbf1_{\alpha_\ell+f\omega_\ell(i_\ell-\beta_\ell)=0}-1\right)
\sum_{x\bmod\ell}^{*}e_\ell(\beta_\ell x-i_\ell J\bar x).
\]
Indeed, substitute \(x=b+fg\omega_\ell\). The remaining \(g\)-sum is a complete additive sum over the nonzero residues. The \(-1\) terms consequently cannot be discarded even away from both resonance lines.

Put \(L_0=iq+jp\), \(d=fM L_0-k_0D\), and combine the two roots to \(\omega\bmod D\). Simultaneous resonance forces
\[
d\equiv M(B+\omega G)\pmod D,
\qquad
D\mid(d-MB)^2+(MG)^2.
\]
Therefore, whenever
\[
(|d|+M|B|)^2+(M|G|)^2<D,
\]
simultaneous resonance is confined to \(G=0,\ d=MB\). On that line \(M\mid k_0\), since \((D,M)=1\). This exclusion follows from integer divisibility and uses the shared packet phases.

In the retained Poisson strip \(|d|\ll fD(\log X)^{C+1}/\sqrt X\). For dual frequencies of the same size, the strict inequality above holds uniformly for \(f\le X^{43/200-\eta}\) with fixed \(\eta>0\). This is an exact restriction on that frequency region, rather than an estimate of its total contribution. The line \(G=0,\ d=MB\), the single-resonance and off-line unit terms, and the frequencies introduced by the remaining coprimality and direction cutoffs still need to be paid. I have no signed bound for the unrestricted conductor interval or a new Boolean pair lower bound.


### Reproduction

Run `python3 -I -B replay.py`. This is a scoped result. Extends #1986 with a sparse-conductor dependence and exact double-completion identity, including both unit exclusions. The residual G=0,d=MB line and full signed bound remain open. Analytic bound is pending further audit.
