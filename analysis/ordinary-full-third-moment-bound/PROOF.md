# A uniform full third-moment bound for ordinary A303656 witnesses

Let \(r(k)\) count integer \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Each original label \(\lambda=(c,d)\), \(c,d\ge0\), has shift \(s_\lambda=3^c+5^d\). On either \([1,X]\) or \((X,2X]\) on the integers, write \(I=(L,U]\cap\mathbb Z\) with integer endpoints, \(W=U-L\), and \(N=\#\{\lambda:s_\lambda\le U\}\). Let \(a(n)=\sum_\lambda r(n-s_\lambda)\). All label sums are ordered and keep the two different labels of shift \(28\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Then on both windows
\[
 \sum_{n\in I}a(n)^3\ll WN^3.
\]
This order of magnitude is sharp, and the all-distinct-numerical-shift part also has order \(WN^3\). There is additionally a residue-conditioned bound
\[
 \sum_{\substack{n\in I\\n\equiv j\ (9)}}a(n)^3\ll (W/9)\,N_j^3,\qquad
 N_j=\#\{\lambda:s_\lambda\le U,\ \gcd(9,j-s_\lambda)\ne3\}.
\]
The implied constant can be chosen uniformly over the nine residues. Here \(N_j/N\to1\) for \(3\mid j\) and \(N_j/N\to2/3\) for \(3\nmid j\). The resulting \(8/27\) factor in the unit classes is a factor in the label-count upper envelope. The sieve constant is left implicit.

## Three actual primitive linears

Put \(\chi=\chi_4\) and \(f=1*\chi\). By Gaussian factorization \(f(k)\) is one quarter of the signed ordered two-square count for \(k>0\). Every canonical representation has at least four signed images, so \(r(k)\le f(k)\) there. At split primes \(f(p^e)=e+1\), at inert primes \(f(p^e)=\mathbf1_{2\mid e}\), and at \(2\) it is one. These values establish nonnegativity, multiplicativity, and \(f\le\tau\). The zero norm is handled separately.

Fix three labels with pairwise distinct numerical shifts \(s_1,s_2,s_3\). Write \(t=\max_i s_i\) and \(\Delta=\prod_{i<j}|s_i-s_j|>0\). Consider \(n\equiv j\bmod q\) with \(q=1\) or \(q=9\). Take just \(n>t\) for the positive-norm calculation. For \(q=9\), a shift with \(\gcd(9,j-s_i)=3\) gives a norm of \(3\)-valuation exactly one throughout this progression and hence zero weight. For the remaining labels put \(d_i=\gcd(q,j-s_i)\), which is \(1\) or \(9\). Then \(f(d_i k)=f(k)\) for all \(k>0\), since multiplying by \(9\) adds two at the inert prime \(3\).

If the positive-norm cut contains a point, let \(\nu\) be its first integer in the progression. Extend it to \(\nu+qk,\ 0\le k<M\), with \(M=\lceil W/q\rceil+1\). This covers the full cut and all three norms remain positive. On \(M<z\le2M\), take \(k=z-M-1\) and the actual primitive forms
\[
 Q_i(z)=\frac{q(z-M-1)+\nu-s_i}{d_i}.
\]
Primitivity follows by dividing out \(\gcd(q,\nu-s_i)\). Each form is a nonconstant linear, hence irreducible over \(\mathbb Q\) and primitive irreducible over \(\mathbb Z\). Their roots are all distinct, as the \(s_i\) are distinct. Their product \(Q\) is primitive of degree \(3\), with coefficient norm \(O(U^3)\). When \(p\nmid q\Delta\) all three roots mod \(p\) are distinct and the leading coefficients are units, as is also seen from the pair resultants \(q(s_i-s_j)/(d_i d_j)\). More generally a primitive linear has at most one root modulo each \(p\), and at most one class modulo \(p^a\) if \(a\ge1\).

Use Henriot's corrected Theorem 5 with \(x=y=M\), \(\alpha=1/2,\ \delta=1/6\). On both original windows \(W\asymp U\) and \(q\) is fixed, so \(M\asymp U\) and \(M\ge C_0\|Q\|^{1/6}\) for all sufficiently large \(U\), uniformly in the shifts. For \(F(a,b,c)=f(a)f(b)f(c)\) the tuple multiplicativity is exact across coprime products. There is growth at most \(2^{\Omega(abc)}\) since \(f\le\tau\). There is also the bound \(O_\epsilon((abc)^\epsilon)\) for each fixed positive \(\epsilon\) by the divisor bound. These verify the growth condition, for instance at \(\epsilon=1/3000<\alpha/[50\cdot3(3+1/\delta)]\). We use the upper-bound theorem, which permits fixed primes at most the degree and starts its sieve product at \(p>3\). There is no fixed prime above \(3\), by the root bound just proved. A fixed prime at \(3\) really can occur, for example for the native shifts \(2,4,6\), whose three roots cover all classes mod \(3\) in the unconditioned problem. At \(2\), the original shifts are all even, and division by \(9\) preserves parity, so the root is common. The local sums at \(2,3\) are bounded directly below. [Henriot's original definitions](https://arxiv.org/pdf/1102.1643) · [Corrected Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf)

## Cancellation of the good-prime logarithms

The corrected upper bound is \(O(M)\) times the sieve product and its nonnegative divisor sum. Extend that sum to the Euler product at \(p\le M\), using the multiplicativity of the corrected congruence counts. For a nonzero vector of local exponents with maximum \(e\), the local density is at most \(p^{-e}\), since one primitive linear must be divisible by \(p^e\). This uses only necessary divisibilities from the corrected congruence factor. The zero vector contributes one to the Euler sum. For any prime, the local sum is therefore at most
\[
 1+\sum_{e\ge1}\frac{((e+1)^3-e^3)(e+1)^3}{p^e}\le 1+C_0/p
\]
with an absolute \(C_0\). This also bounds the factors at \(2,3\).

For a good prime \(p>3\) with \(p\nmid q\Delta\), at most one exponent is positive. The local sum is at most \(1+3f(p)/p+O(p^{-2})\). The sieve factor is \(1-3/p\), giving the first-order coefficient \(3(f(p)-1)=3\chi(p)\). The positive reference product of \((1-3/p)(1+3f(p)/p)\) for all \(p>3\) through \(M\) is bounded above and below by absolute constants. This follows from \(\sum_{p\le x}\chi(p)/p=O(1)\) and convergence of the squared-prime reciprocal sum. For each bad \(p>3\), comparing the bound \(1+C_0/p\) with its reference factor costs at most \(1+C/p\) for a fixed absolute \(C\), since \(1-3/p\ge2/5\). The factor \(q=9\) introduces only \(p=3\), already bounded.

For completeness the estimates \(\sum_{p\le x}1/p=\log\log x+O(1)\) and \(\sum_{p\le x}\chi(p)/p=O(1)\) can be seen using the Euler products at \(1+1/\log x\). On \(p\le x\) the discrepancy from the sharp reciprocal sum is \(O((\log x)^{-1}\sum_{p\le x}(\log p)/p)=O(1)\), by Chebyshev. The tail beyond \(x\) is \(O(1)\) by the Chebyshev bound on \(\pi(y)\) and partial summation. The zeta pole and \(L(1,\chi)=\pi/4\) give the two assertions.

Writing \(\mathfrak S_C(h)=\prod_{p\mid h}(1+C/p)\), the calculation proves the uniform per-triple upper
\[
 \sum_{\substack{n\in I,\ n>t\\n\equiv j\ (q)}}\prod_{i=1}^3r(n-s_i)
 \ll (W/q)\,\mathfrak S_C(\Delta)
 \ \le\ O(W/q)\prod_{i<j}\mathfrak S_C(|s_i-s_j|).
\]
The inequality uses prime divisors of a product, so overlapping gap prime factors cause no difficulty. All constants are independent of the actual shifts and residues.

If \(n=t\) is present then the factor at the largest shift is \(r(0)=1\). There is at most one such atom for a distinct numerical triple, and the product of the two other factors is \(O_\epsilon(U^\epsilon)\) by the divisor bound, after adjusting \(\epsilon\). Atoms with \(n\equiv j\bmod9\) still require all three labels to pass the mod-\(9\) filter. An open endpoint at \(t\) omits this contribution exactly.

## A gap-row bound and triangle Hölder

Let \(\mathcal L\) be the eligible original labels for \(q=1\), or just those passing the mod-\(9\) filter for a given \(j\). Put \(P=|\mathcal L|\). These are labelled sets, so two labels of one shift stay two elements. For the filtered set, except for \(O(\log U)\) labels with \(c<2\), a shift mod \(9\) is \(5^d\bmod9\). The six phases of \(d\) give all six units equiprobably in the logarithmic rectangle. For \(3\mid j\) all six pass. For \(3\nmid j\), the three phases opposite mod \(3\) and the one equal mod \(9\) pass. Hence \(P\sim N\) or \(P\sim2N/3\) respectively, and always \(P\asymp(\log U)^2\). The actual selected set is used in the following count.

For any fixed \(C_1\), there is a uniform row bound for any anchor label in the original grid at \(U\):
\[
 \sum_{\substack{\nu\in\mathcal L\\s_\nu\ne s_\lambda}}
   \mathfrak S_{C_1}(|s_\nu-s_\lambda|)\ll_{C_1}P.
\]
Here is a direct proof. Primes exceeding \(\log(3U)\) contribute a bounded factor uniformly in \(0<|s_\nu-s_\lambda|\le U\), because at most \(\log U/\log\log(3U)\) such primes divide the gap. Expand the remaining product into squarefree divisors \(d\) with weight \(C_1^{\omega(d)}/d\). Let \(m=d/3^{v_3(d)}\) and \(\ell(m)=\operatorname{ord}_m(3)\), with \(\ell(1)=1\). For each first-label exponent of \(5\), the exponent of \(3\) is in an initial interval and at most one class mod \(\ell(m)\) to meet the divisor constraint. In the mod-\(9\) filtered case, the same holds after restricting to \(c\ge2\): for each allowed exponent of \(5\), the \(c\)'s form the available interval starting at \(2\). The discarded \(c=0,1\) contribute at most \(O(\log U)\) to the divisor count. Thus for every divisor \(d\) the count is at most \(P/\ell(m)+O(\log U)\), uniformly in the anchor. The error divided by \(P\) is \(O(1/\log U)\), and its sum over small-prime divisors is \(O((1+\log\log U)^{C_1}/\log U)\).

The main reciprocal-order envelope converges:
\[
 \sum_{d\ {\rm squarefree}}\frac{C_1^{\omega(d)}}{d\,\ell(d/3^{v_3(d)})}<\infty.
\]
Removing the prime \(3\) changes it by a fixed factor. For \(\ell(m)\le V\), the modulus \(m\) divides \(\prod_{i\le V}(3^i-1)\). The corresponding weighted reciprocal divisor sum is bounded by the product of \(1+C_1/p\) over the prime factors of that integer. Splitting at \((V+1)^2\) bounds the small-prime product by \(O_{C_1}((\log(2V))^{C_1})\). The remaining primes have bounded reciprocal sum because the log of the integer is \(O(V^2)\). Dyadic blocks of the order now give a convergent series \(O_{C_1}(\sum_{k\ge0}2^{-k}(1+k)^{C_1})\). This proves the row bound, including arbitrary fixed increases in \(C_1\). It uses the actual labels and divisibility counts throughout.

On the set of ordered triples from \(\mathcal L\) with pairwise distinct numerical shifts, apply Hölder with exponent \(3\) to the three edge weights \(\mathfrak S_C(h_{ij})\). A cube of one edge weight is bounded by \(\mathfrak S_{C_1}(h_{ij})\) with \(C_1=3C+3C^2/2+C^3/4\), by the binomial identity and \(p\ge2\). For each edge, summing that cubed weight over triples is at most \(P\) times the ordered pair sum, which is \(O(P^2)\) by the row bound. It follows that
\[
 \sum_{\substack{\lambda_1,\lambda_2,\lambda_3\in\mathcal L\\
                 s_1,s_2,s_3\ {\rm pairwise\ distinct}}}
     \prod_{i<j}\mathfrak S_C(h_{ij})\ll P^3.
\]
This controls the product of three gap factors without replacing it by a product of three marginal averages.

Together with the sieve this gives \(O((W/q)P^3)\) for the distinct-shift part. The zero atoms total \(O_\epsilon(U^\epsilon P^3)\), absorbed since \(q\) is fixed and \(W\asymp U\).

## Completion of the full bound

The two repeat pieces are \(O(WN^3/\log U)\) on each original window by the bundled repeat-shift proof. They are nonnegative and hence have the same upper bound on every restricted residue sum. As \(N_j\asymp N\), this proves the full and residue-conditioned assertions after adding those terms.

For the lower order of magnitude, elementary lattice area in the canonical wedge gives \(\sum_{0\le k\le x}r(k)=(\pi/8)x+O(1+\sqrt x)\). The area is the sector of angle \(\pi/4\), and unit squares meeting its boundary give the error. On each physical window, subtract the two exact cuts per label. The total error is \(O(N\sqrt U)\), and the missing available lengths total \(O(U\log U)\) by geometric summation of the shifts. Thus the first moment is \((\pi/8+o(1))WN\). Jensen's inequality gives \(\sum a(n)^3\ge((\pi/8)^3+o(1))WN^3\). Removing the negligible repeats leaves the same lower order for the distinct part. The upper bound and this lower bound establish order of magnitude. The limiting third-moment coefficient and the generic rank-two main term remain unresolved.

## Finite deterministic replay

The replay checks primitive coefficients and resultant nonvanishing on native forms, the fixed prime at \(3\), good-prime cancellation, necessary joint prime-power divisibility bounds, and the exact triangle Hölder inequality on labelled sets. It compares the full and mod-\(9\) cube counts at both cuts from \(X=107/4\). At \(n=28\) the distinct-shift atom from \(8,26,28\) gives \(12=6\cdot2\) ordered witnesses using the two labels of \(28\); the lower open cut at \(28\) removes it. The filtered phase counts are \(36\) at the multiples of \(3\) and \(24\) at the unit residues out of \(36\) phases. These are finite arithmetic checks. The analytic upper bound uses the cited corrected theorem.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The separate repeat-term proof is included as `REPEAT_INPUT.md` and its finite helpers as `repeat_input.py`.
