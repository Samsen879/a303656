# Bound the centered true b₂ and square-content difference moments

Exact valuation strata preserve the sharp π/2 raw upper-sieve factor for true b₂ and for b₂−κ directly. Under the native projection theorem the centered upper factor is π/2−1 on the relevant Gram, not a sign or a global zero-rate result. Root exact local controls passed; rigorous independent analytic review queued.

I proved a centered upper bound for the **actual \(b_2\) counts** in the original \(71/179\bmod216\) windows and their \(n\equiv0\bmod7\) refinements. The same bound applies directly to the Boolean difference \(b_2-\kappa\). Applying the sieve to that difference’s own square strata avoids subtracting two upper bounds.

For \(f=b_2\) or \(b_2-\kappa\), let \(U^f_i\) be the true native count in rectangle \(i\), normalized by \(\sqrt{\log X}/N_i\), and let \(F^f_{i,D}\) be its full prime-power proxy. Write \(\mathcal G^f_{ij}\) for its limiting shared-phase Gram. Uniformly over the original short windows and \(L^2\le D\le\sqrt T L^{3/4-\varepsilon}\), where \(L=\log X\) and \(T\) is the literal cell count,
\[
 \limsup_{X\to\infty}
 \left\langle U^f_i-F^f_{i,D},\,U^f_j-F^f_{j,D}\right\rangle_I
 \le \left(\frac{\pi}{2}-1\right)\mathcal G^f_{ij}.
 \tag{1}
\]
The inequality also holds for nonnegative combinations of the two rectangles. It leaves the sign of the full centered covariance open and gives no new exception bound.

### Exact square strata and their sieve constants

Use the [original native labels](https://github.com/Samsen879/a303656/pull/1819) with their multiplicities. Let \(M\) be the fixed cell modulus and \(h=t-s\ne0\). All the labels in the four named cells are open. For an inert prime \(p\nmid M\), set \(j=v_p(h)\) and write \(A_{00},A_{0e},A_{ee}\) for the exact local probabilities of two zero valuations, a zero and an even valuation, and two even valuations, respectively. They are
\[
 \begin{aligned}
 A_{00}(p,h)&=1-\frac{2-\mathbf1_{j\ge1}}p,\\
 A_{0e}(p,h)&=A_{00}(p,h)+\frac{\mathbf1_{j=0}}{p(p+1)},\\
 A_{ee}(p,h)&=\frac{p}{p+1}(1-p^{-j-1}).
 \end{aligned}
 \tag{2}
\]
For example, below depth \(j\), the two valuations agree. Above or at depth \(j\), divide by \(p^j\); the new difference is a unit. If \(j\) is odd, both divided valuations would have to be odd, which is impossible. If \(j\) is even, the conditional probability that both divided valuations are even is \((p-1)/(p+1)\). This gives the last line. The middle line adds the positive even valuations on the second axis, which can coexist with a unit on the first axis only when \(j=0\).

Write \(\mathcal C_\kappa(h)\) for the normalized \(\kappa\)-pair kernel on \(C\). The exact square-stratum kernels are
\[
\begin{aligned}
 \mathcal C_{b_2}(h)
   &=\mathcal C_\kappa(h)\prod_{p\nmid M}\frac{A_{ee}(p,h)}{A_{00}(p,h)},\\
 \mathcal C_{\kappa,b_2}(h)
   &=\mathcal C_\kappa(h)\prod_{p\nmid M}\frac{A_{0e}(p,h)}{A_{00}(p,h)},\\
 \mathcal C_{b_2-\kappa}(h)
   &=\mathcal C_{b_2}(h)-2\mathcal C_{\kappa,b_2}(h)+\mathcal C_\kappa(h).
\end{aligned}
\tag{3}
\]
The products run over inert primes. In the last line the kernel is nonnegative: it is the sum over strata with **both** inert square roots greater than one. The products converge absolutely, since positive even valuation at a given prime costs \(O(p^{-2})\).

To see why the sharp upper sieve preserves these kernels, fix the two inert square roots \(u,v\) in the unique decompositions of the true hits. At each \(p\mid uv\), enforce both literal valuations \(2v_p(u),2v_p(v)\) modulo \(p^{2\max(v_p(u),v_p(v))+1}\). This puts the target in a finite union of CRT classes. On each class the two quotient forms are units at those primes. At every other sieving prime the root count is still \(2-\mathbf1_{p\mid h}\), because both square divisors are units there.

The optimal dimension-one Selberg square on a class containing \(T'\) physical targets, with \(D'=\lfloor\sqrt{T'}/L^5\rfloor\), has main term \(T'/G(D')\). Its logarithmic coefficient satisfies
\[
 G(D')\sim A\log D',
 \qquad
 A^{-1}=\frac{\pi}{4}\,\mathcal C_\kappa(h)
                    \prod_{p\mid uv}A_{00}(p,h)^{-1}.
\]
Indeed, deleting one prime from the sieve denominator multiplies its logarithmic coefficient by \(1-g_p=A_{00}(p,h)\). The endpoint error is \(O(D'^2 L^2)\), by the actual floor differences on the class and \(|\lambda_d|\le1\). Thus summing over the compatible valuation classes puts in their exact densities and costs the common factor \(\pi/2\). This is a sieve on the extracted quotient forms at the near-square-root level. It does not use the reduced-cutoff deduction on the original Selberg square.

The denominator asymptotic is uniform for \(u,v\le L^B\) with fixed \(B\). One way to verify this is to convolve the fixed logarithmic denominator expansion with the Euler-factor ratios at primes dividing \(huv\). At exponent \(1/\log L\), the absolute moment of the ratio series is \((\log L)^{O(1)}\): split at \(L^2\), using \(\log|huv|=O(L)\) above that split. The fixed expansion with arbitrary logarithmic error then gives the uniform leading term at polynomial arguments. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

There is a uniform tail bound for passing from finitely many exact strata to the full Boolean. Above \(u=L^B\) or \(v=L^B\), square-multiple counting costs \(O(Y/L^B+\sqrt X)=o(T/L)\). Below that cutoff, bound the large-square strata using only divisibility by \(u^2,v^2\) before sieving. The compatible lattice has relative density \((u,v)^2/(u^2v^2)\). The remaining factors are bounded by
\[
 \prod_{p\mid uv}(1-2/p)^{-1}.
\]
For any fixed \(0<\delta<1\), the sum of this bound times the lattice density has a finite \(u^\delta\) moment and a finite \(v^\delta\) moment. At a prime the nonconstant terms are \(O(p^{-2+\delta})\). Hence square roots beyond a fixed \(R\) cost \(O_\delta(R^{-\delta}\mathcal C_\kappa(h)T/L)\), uniformly in the actual pair. Taking \(X\to\infty\) first and then \(R\to\infty\) gives the raw pair upper bound with the exact kernels in (3).

### Centering and the \(b_2-\kappa\) budget

The physical mixed-moment transfer identifies the proxy Gram with the native pair average of (3). For the difference, take \(F^{b_2-\kappa}=F^{b_2}-F^\kappa\). The cross terms use the local first-moment densities on the same physical cell. Their complete-period inner product is the middle kernel of (3). On the polylogarithmic head this follows from the actual first-moment progression estimate at both endpoints. Beyond the head, the physical norm bound for each of the two proxies and Cauchy–Schwarz give the same uniform transfer as for the individual proxies.

The native kernel averages preserve both exponent phases. For a fixed conductor one averages the shared complete periods. In passing to the full series, the uniform \(O_M(1/L)\) collision error is summed against the absolute coefficients on the truncated panel. The order-shell bound pays the limiting tail. On finite nonzero differences, primes above \(L^3\) contribute \(O(L^{-2})\) to \(\sum_{p\mid h}p^{-1}\). Equal numerical labels contribute \(O(\sqrt L/N_i)=o(1)\) via the true first moment. Thus the raw normalized mixed moment is at most \((\pi/2)\mathcal G^f+o(1)\). Subtracting the two actual mixed moments and adding the proxy Gram gives (1).

There is also a useful explicit comparison for the difference kernel. For the named cells all available inert primes are at least \(7\), and \(A_{ee}\ge3/4\). Mark the prime on each side that certifies a nontrivial inert square. Distinct primes can be counted with the product of their conditional local masses. The same prime can mark both sides only if \(p^2\mid h\). This gives the pointwise budget
\[
 \mathcal C_{b_2-\kappa}(h)
 \le \mathcal C_{b_2}(h)
 \left[
   \frac{16}{9}\left(\sum_{\substack{p\equiv3(4)\\p\nmid M}}p^{-2}\right)^2
   +\frac43\sum_{\substack{p\equiv3(4)\\p\nmid M,\ p^2\mid h}}p^{-2}
 \right].
\]
It isolates precisely where the two square marks can share a prime; counting each side by its marginal alone would miss that term.

### Exact native replay

This checks (2) at a literal inert prime and verifies, by direct enumeration and independently by endpoint floors, the transition from an impossible shared square to a compatible one. It checks the valuation strata, rather than counting them as \(b_2\) hits.

Run `node check.js` in this directory.

Executed output:

```text
0 12605 12305 12005 0 0
1 14406 14406 14406 0 0
2 14663 14406 14406 119 120
```
