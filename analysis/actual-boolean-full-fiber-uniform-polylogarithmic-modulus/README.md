# Uniform actual Boolean occupancy on a correlated label fiber

**The full correlated label fiber gives a uniform positive-fraction occupancy theorem at polylogarithmic physical modulus.** In the native eight-row chart, it works even at the growing \(431\)-depth where each rectangle freezing the full read contains at most one label. The proof keeps every label passing the visible unit tests and uses a one-point lower bound plus an averaged two-point upper bound. It needs no asymptotic for a prescribed label pair.

### Uniform Boolean bound

Fix \(A,C>0\) and \(0<b_0<b_1<1/2\). Consider \(X<n\le X+Y\) with \(X/(\log X)^C\le Y\le X\), in one physical class \(n\equiv a\bmod M\). Allow \(M\) to vary with \(X\), subject to \(4\mid M\), \(M\le(\log X)^A\), and every odd prime dividing \(M\) inert.

Let \(N\asymp(\log X)^2\) be the size of the full exponent box \(3^c,5^d\in[X^{b_0},X^{b_1}]\). Choose **any** subset of \(K\ge1\) labels with shifts \(s=3^c+5^d\) satisfying
\[
\gcd(a-s,M)=1,\qquad a-s\equiv1\bmod4.
\]
The subset may depend on the full physical address. Write \(B(n)\) for its count of true two-square hits, \(\lambda=M/\varphi(M)\), and \(\mu_0=\lambda K/\sqrt{\log X}\). Then, for every fixed \(h>1\),
\[
\boxed{\quad
\Pr_a\{B(n)\ge c_1\mu_0\}
\ \gg_h\ \bigl[\mu_0^{-1}+(N/K)^{2/h}\bigr]^{-1}.
\quad}
\]
The probability is uniform over the actual integers in the cell. The constants and sufficiently-large threshold are uniform in \(M,a\) and in the selected labels. In particular, retaining any fixed positive fraction of the exponent box gives a fixed positive fraction of physical integers with \(\gg(\log X)^{3/2}\) distinct true hits.

**One-point lower bound.** For a retained shift \(s\), count \(m=n-s\) as \(m=R\ell\), with \(\ell\) prime. Fix a large integer \(k\), use \(R=v p_1\cdots p_{k-1}\), and take the \(p_i\) split in the band \([X^{1/k-1/(20k^2)},X^{1/k}]\). Take \(v\le X^{1/(10k)}\) squarefree with only split factors at most \(X^\gamma\), for a sufficiently small fixed \(\gamma\). The \(p_i\) bands each have reciprocal mass bounded below. The \(v\)'s have reciprocal mass \(\gg\sqrt{\log X}\), by the split-prime Euler product: under its normalized weights the mean of \(\log v\) is \(O(\gamma\log X)\), so the size cutoff retains at least half.

The last prime lies in \(((X-s)/R,(X+Y-s)/R]\) and in the reduced class \((a-s)R^{-1}\bmod M\). This class is \(1\bmod4\), so the last prime is split. Its endpoints are of fixed positive power size in \(X\), with relative interval length \(\gg(\log X)^{-C}\). Prime Siegel–Walfisz gives \(\gg Y/(R\varphi(M)\log X)\) last primes, uniformly for \(M\le(\log X)^A\). Unique factorization identifies \(v\) as the part supported on primes at most \(X^\gamma\) and limits multiplicity to \(k!\). Thus each label contributes \(\gg Y/(\varphi(M)\sqrt{\log X})\) distinct true hits. The count can even be restricted to split-smooth remainders by taking \(k\) sufficiently large. [Walfisz, prime distribution in arithmetic progressions](https://doi.org/10.1007/BF01218882)

**Two-point upper bound and selection loss.** For one or two shifts, use the physical progression parameter \((n-a)/M\). At each inert \(p>5\) outside the support of \(M\) and the nonzero shift difference \(\Delta\), exactly \(r(p-1)\) disjoint classes modulo \(p^2\) have valuation one in one of the \(r\) remainders, for \(r=1,2\). The Selberg square on indices \(d\le D=X^{1/40}\) therefore bounds the conditional joint hit probability by
\[
\ll \frac{\lambda^r}{(\log X)^{r/2}}
       \prod_{\substack{p\mid\Delta\\p>5}}\left(1+\frac{c_2}{p}\right)
       + O\!\left(\frac{M X^{1/4}}{Y}\right),
\]
with the empty product for \(r=1\). For the error, the exact CRT class-count error is at most \(d^2\), the Selberg weights are bounded by \(d^2\), and expanding the square costs \(O(D^{10})\). For the main term, the reciprocal sieve product before deletions is of order \((\log X)^{r/2}\). Deleting inert primes dividing \(M\) costs at most \(O(\lambda^r)\), since each deleted inverse factor differs from \((1-1/p)^{-r}\) by \(1+O(p^{-2})\). Deleting primes dividing \(\Delta\) gives the displayed product. The truncated Selberg denominator retains a constant proportion of the product over primes at most \(D^\varepsilon\): the product-weighted mean of \(\log d\) is \(O(\varepsilon\log D)\).

Every fixed power of the difference product has bounded average over the **full** box of distinct shift pairs. Expand it in squarefree divisors with weights \(c_3^{\omega(d)}/d\). After fixing the other three exponents, \(d\mid\Delta\) restricts \(c\) to at most one class modulo \(\operatorname{ord}_d(3)\). Divisors of order at most \(T\) divide \(\prod_{j\le T}(3^j-1)\), so their weighted reciprocal sum is polynomially bounded in \(1+\log T\). Dyadic summation pays the inverse order. The \(O(1/\log X)\) counting error costs \(o(1)\), since the product of all nonzero box differences has log-size \(O((\log X)^5)\). Distinct labels in this box have distinct shifts for large \(X\), by \(v_3(5^j-1)\le1+v_3(j)\) and the lower power bound on \(3^c\). [#2052, native order averaging](https://github.com/Samsen879/a303656/pull/2052/files)

Hölder now restricts the upper bound to the chosen \(K\) labels at a loss of at most \((N/K)^{2/h}\) in the average over pairs. The one-point bounds give \(\mathbb E_a B\asymp\mu_0\), and the diagonal costs \(O(\mu_0)\). Thus
\[
\mathbb E_a B^2\ll_h \mu_0+\mu_0^2(N/K)^{2/h}.
\]
The interval errors are negligible uniformly at the assumed \(M,Y\). Paley–Zygmund gives the claimed occupancy bound. This calculation averages actual joint hit indicators on one physical cell.

### Native application and replay

Use the slice-179 chart \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\), with visible primes \(379,271,1567,163,811,431,827,2287\). Retain **all** labels passing the unit tests at these primes for the address in question. Their tests depend on the common period \(T=9\cdot43\cdot59\cdot127\) in the two indices. The corrected mask-value replay gives at least \(22\) survivors out of \(81\) at the first five primes. Each subsequent \(q\times q\) lift loses at most a matching. The full fiber thus retains at least
\[
\frac{22}{81}\frac{42}{43}\frac{58}{59}\frac{126}{127}>0.258
\]
of the chart’s index torus, uniformly over physical addresses. This is a fixed positive fraction of the chart’s growing exponent box up to an \(o(1)\) endpoint loss. It remains a fixed positive fraction of the full exponent box because \(L\) is fixed.

The replay also checks two chart labels that share **all eight** visible prime reads but have different shifts modulo \(431^2\). One is a literal norm witness. The second is a modular control for the full fiber.

Run `python3 -I -B verify.py` to replay the physical native mask enumeration, exact uniform surviving fraction, and controls at visible prime and prime-square depths.

This proves a uniform positive-fraction result in each visible cell even when \(431^e\asymp\log X\). It also applies to growing prime support within the stated modulus bound **if** a retained-label density is supplied. To obtain a shrinking zero probability, a further input is still needed, such as an upper bound for the address-conditioned average pair count with leading term \((1+o(1))(\mathbb E_a B)^2\). The upper sieve here controls the order of that count and the loss from arbitrary label selection, but gives no such signed covariance estimate.

This refers to the literal two-square indicator, not weighted representation counts. The modulus is allowed to grow at polylogarithmic size, and labels are selected adaptively by the actual residue address. It requires a fixed retained-label fraction to conclude a uniform positive fraction of hits; it does not show that the zero probability shrinks. The earlier bounded-menu obstruction remains valid for that smaller type of selection.