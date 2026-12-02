# Effective interval for the ordinary A303656 second-moment constant

The ordinary count \(a(n)\) counts \(n=x^2+y^2+3^c+5^d\) with \(0\le x\le y\) and all coordinates nonnegative integers. All exponent labels are retained, including \((1,2)\) and \((3,0)\) at shift \(28\). Define \(\mathcal L_X=\{(c,d):3^c+5^d\le X\}\) and \(N_X=|\mathcal L_X|\). The leading coefficient \(\mathfrak C\) in the normalization \(\sum_{n\le X}a(n)^2\sim \mathfrak C X N_X^2\) satisfies
\[
 0.173417618558<\mathfrak C<0.184361195934 .
\]
The corresponding limiting Cauchy–Schwarz lower bound on the support fraction satisfies
\[
 0.83646977<\frac{\pi^2}{64\mathfrak C}<0.88925549 .
\]
In particular the lower support limit is above \(83.646977\%\), both in \([1,X]\) and in \((X,2X]\). This is a lower limit. [Public witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

## Exact pairing and weighted order certificate

Let \(\kappa_q=\sum_r\nu_q(r)^2\), where \(\nu_q\) is the distribution of \(3^c+5^d\bmod q\) over the Cartesian product of the two eventual exponent cycles. The original signed correlation coefficient for gap \(h\) becomes \(\tfrac18\sum_{q\mid h}b_q\) after dividing by \(64\) for canonical squares, with \(b_q=1/q\) for odd \(q\), \(-1/q\) for \(q\equiv2\bmod4\), and \(3/q\) for \(4\mid q\). This is the divisor expansion of equation (1.2), with the factor of \(64\) removed from the signed main term. [Chamizo, equation (1.2) and Theorem 1.1](https://doi.org/10.1007/s00009-021-01959-3)

The limiting series is the average of those true correlation coefficients over ordered original distinct-shift pairs. Its paired form is
\[
 \mathfrak C=\sum_{q\ge1}\frac{w(q)\kappa_q}{q},\qquad
 w(q)=
 \begin{cases}
 1/16 & q\text{ odd},\\
 0 & q\equiv2\bmod4,\\
 3/8 & 4\mid q .
 \end{cases}
\]
For odd \(d\), the parity coordinate of every shift is \(0\), and the map from residues modulo \(2d\) with parity zero to residues modulo \(d\) is a bijection. Thus \(\kappa_{2d}=\kappa_d\) and the two signed terms indexed by \(d,2d\) combine to \(\kappa_d/(16d)\). This property also holds for finite collision counts of the original labels, with equal numeric shifts removed. No product formula for general moduli is used. For example \(\kappa_{21}=2/27\), whereas \(\kappa_3\kappa_7=31/432\).

For \(q=3^v u\) with \(3\nmid u\), use \(\ell(u)=\operatorname{ord}_u(3)\), with \(\ell(1)=1\). The order bound in #2743 gives \(\kappa_q\le1/\ell(u)\) by fixing the other label and the remaining exponent of \(5\). The \(3^v\) sum in the weighted envelope gives \(3/2\), since \(w(q)=w(u)\). The weighted envelope beyond \(M=4096\) is therefore at most
\[
 \frac32(S_{\rm sm}^{w}+S_{\rm res}^{w}+S_{\rm high}^{w})
       -\sum_{q\le M}\frac{w(q)}{q\ell(q/3^{v_3(q)})}.
\]
The cutoffs \(U=16384,\ P=177147\) and the unweighted order-tail formula are the ones from #2743. The verifier reproduces the public unweighted tail enclosure below \(0.088145149802\) before applying the new weighting. [Order certificate and replay in #2743](https://github.com/Samsen879/a303656/pull/2743/files)

For clarity, let \(A_n\) be the part of \(3^n-1\) made of prime powers for primes at most \(P\), and \(R_n=(3^n-1)/A_n\). Use \(M_n^w=\sum_{d\mid A_n} w(d)/d\). For a power of \(2\) the exact divisor factor is
\[
 f(e)=\sum_{j=0}^e w(2^j)2^{-j}
 = \begin{cases}
 1/16 & e=0,\\
 1/4-(3/8)2^{-e} & e\ge1.
 \end{cases}
\]
Thus \(M_n^w=f(v_2(A_n))\,\sigma_{-1}(A_n/2^{v_2(A_n)})\). If \(J_n^w\) denotes the weighted reciprocal mass of smooth integers of exact order \(n\), then \(M_n^w=\sum_{d\mid n}J_d^w\), by the equivalence \(q\mid 3^n-1\) if and only if \(\ell(q)\mid n\). The finite recurrence computes \(J_n^w\), giving \(S_{\rm sm}^w=\sum_{n\le U}J_n^w/n\).

Define \(k_n=\lfloor\log_{P+1}R_n\rfloor\) by integer comparison. The residual primes are all odd, so multiplying a divisor of \(A_n\) by a divisor of \(R_n\) preserves its weight. The at most \(k_n\) distinct residual primes contribute a factor \(\sigma_{-1}(R_n)\le (1+1/P)^{k_n}\le1/(1-k_n/P)\), where \(k_n<P\) is checked. The nonsmooth contribution of orders at most \(U\) is bounded by
\[
 S_{\rm res}^w=\sum_{n\le U}\frac{M_n^w k_n}{n(P-k_n)}.
\]

For high orders use the same grouping as #2743. For \(V\ge4096\) put \(B_V=\prod_{i\le V}(3^i-1)\). That certificate gives the explicit bound \(\sigma_{-1}(B_V)\le(77/24)(7+6\log(V+1))\). On the block \(2^jU<\ell(u)\le2^{j+1}U\) all eligible \(u\) divide \(B_{2^{j+1}U}\). For every \(e\ge0\), \(f(e)\le(2-2^{-e})/8\). Factoring out \(2^{v_2(B_V)}\) therefore bounds the weighted reciprocal divisor sum of \(B_V\) by \(1/8\) of the unweighted one. This gives \(S_{\rm high}^w=(3773/122880)/8\) after the dyadic sum. The argument bounds the weighted divisor mass of the product in each block, where the factor \(1/8\) applies.

The program obtains \(A_n\) via the order of \(3\) at each odd prime and elementary prime-power lifting. At odd \(p\ne3\), the valuation at a multiple of its prime order \(o\) is \(v_p(3^o-1)+v_p(n/o)\). This follows by expanding powers of an integer congruent to \(1\bmod p\). At \(p=2\) the valuation is \(1\) for odd \(n\), and \(2+v_2(n)\) for even \(n\), by applying the same elementary doubling identity to \(9^{n/2}\). All terms in the finite recurrence are exact rationals. The program rounds the sums of \(J_n^w/n\) and the residual terms upward at scale \(10^{24}\), with an additive error below \(16384\cdot10^{-24}\) for each sum.

For the exact \(\kappa_q\)'s through \(M\), the script multiplies two residue indicator polynomials by packing their coefficients into integer digits in base \(2^{16}\), which prevents carries. Folding the convolution modulo \(q\) and summing the squares gives \(\kappa_q\); direct enumeration checks the method at small moduli. The positive prefix lies in \([0.173417618558,0.173417618559]\). The weighted tail is at most the directed quantity enclosed in \([0.010943577374,0.010943577375]\). Using the underlying rationals rather than adding those rounded displays gives the stated upper bound for \(\mathfrak C\).

## Quantitative decay of the divisor-series transfer

For \(X\to\infty\), write \(L=\log X\) and \(R(X)=\log\log\log X/\log\log X\). The following estimates give
\[
 \frac{\sum_{n\le X}a(n)^2}{XN_X^2}=\mathfrak C+O(R(X)).
\]
The rate controls decay asymptotically and does not specify an all-real onset for a given fraction.

First the envelope obeys
\[
 \sum_{q>T}\frac1{q\ell(q/3^{v_3(q)})}
 \ll T^{-1/2}+\frac{\log\log T}{\log T}.
\]
In \(q=3^v u\), the part with \(3^v>\sqrt T\) costs \(O(T^{-1/2})\) by the full convergent order envelope and a geometric sum. Otherwise \(u>\sqrt T\) forces \(\ell(u)>(\log T)/(2\log3)\), since \(u\mid 3^{\ell(u)}-1\). The high-order bound from #2743 summed on dyadic blocks from order \(V\) is \(O(\log(2V)/V)\), giving the remaining term.

Write \(Q_q\) for the number of ordered congruent label pairs in \(\mathcal L_X\) and \(E\) for the number of ordered pairs with equal numerical shift. The normalized finite average of the coefficients is exactly \(\sum_q (w(q)/q)(Q_q-E)/N_X^2\), with no nonzero gaps divisible by \(q>X\). The omitted top row and top column of the full exponent rectangle have \(O(L)\) labels, and each exponent residue orbit has preperiod plus period at most \(q\). Thus the normalized finite shift distribution modulo \(q\) differs in \(L^1\) from \(\nu_q\) by \(O(q/L)\). The difference of the collision probabilities is bounded by twice this error. Since \(E/N_X^2=O(1/L)\) by fixing the shift and the exponent of \(5\), the errors for \(q\le T\) sum to \(O(T/L)\).

For \(T<q\le Y\) use the finite one-axis estimate \(Q_q/N_X^2\le1/\ell(u)+O(1/L)\). Its contribution to the finite tail is bounded by the order-envelope tail plus \(O(\log Y/L)\). For \(q>Y\), each ordered pair with nonzero difference \(h\) contributes at most \((3/8)\tau(h)/Y\). The elementary uniform bound \(\tau(h)\le\exp(3L/\log L)\) holds for \(1\le h\le X\) and \(L\ge e^{16}\). Indeed primes \(p\le\sqrt L\) cost at most \(\sqrt L\log(1+L/\log2)\) in \(\log\tau(h)\), which is at most \(L/\log L\) there. Larger primes contribute at most \(2(\log2)L/\log L\), using \(e+1\le2^e\) for each exponent \(e\). Taking \(T=\lfloor\sqrt L\rfloor\) and \(Y=\exp(4L/\log L)\) proves that the finite paired divisor-series average differs from \(\mathfrak C\) by \(O(R(X))\).

For the transfer to the actual moment, Chamizo's theorem gives a uniform error \(O_\epsilon(X^{71/96+\epsilon})\) per distinct numerical shift pair for \(0\le x=X-\max(s,t)\le X,\ 1\le |s-t|\le X\). The four exponents after bounding in terms of \(X\) are at most \(2/3,64/89,71/96,71/96\), with the second using the range condition \(h^{89/64}\le x\). At \(x=0\) the endpoint is \(r(0)r(h)\) and is covered by the Gaussian divisor bound \(O_\epsilon(X^\epsilon)\). The same bound on representations controls the axes and diagonals with \(O_\epsilon(X^{1/2+\epsilon})\) error when passing to canonical pairs. The Gaussian bound follows by counting divisors in the Euclidean ring of Gaussian integers. [Chamizo, Theorem 1.1 and Lemma 2.3](https://doi.org/10.1007/s00009-021-01959-3)

Replacing \(X-\max(s,t)\) by \(X\) in the distinct-shift main term costs \(O(XL^3(1+\log L))\). This uses \(\sum_{\lambda\in\mathcal L_X}s_\lambda=O(XL)\) by geometric summation and \(\sup_{h\le X}\sigma_{-1}(h)=O(1+\log L)\). The last estimate follows by splitting primes at \(L\), using the bound \(\prod_{p\le L}(1-p^{-1})^{-1}\ll \log(2L)\) from the order certificate. The primes exceeding \(L\) that divide \(h\) contribute \(O(1)\) to the log product. For distinct labels at the same shift, take \(c<c'\) and \(d>d'\). Then \(c=v_3(5^{d-d'}-1)=O(1+\log L)\), so \(c,d,d'\) determine at most one \(c'\). This gives \(E=O(L^2(1+\log L))\) including identical labels. For each such pair the square correlation is \(O(X\log(2X))\). In fact, for two vectors of equal squared length, express their nonzero difference as a multiple of a primitive vector \(v\); their sum lies on the perpendicular integer line. Both the number of multiples and the number of line points are \(O(1+\sqrt X/\|v\|)\), and summing over shells gives \(O(X\log(2X))\). The zero-difference pairs cost \(O(X)\). These contributions and the uniform error divided by \(XN_X^2\) are \(O((1+\log L)/L+X^{-25/96+\epsilon})\), both smaller than the stated divisor-series error for a fixed sufficiently small \(\epsilon\).

## Support and comparison with explicit windows

The disk count in the canonical wedge gives \(\sum_{n\le X}a(n)/(XN_X)=\pi/8+O(1/\log X)\); the geometric shift sum bounds the lost area. Cauchy–Schwarz then bounds the support fraction below by \(\pi^2/(64\mathfrak C)-O(R(X))\). The same inequality holds asymptotically in \((X,2X]\), with the physical denominator \(\lfloor2X\rfloor-\lfloor X\rfloor=X+O(1)\), by differencing the first two moments and using \(N_{2X}/N_X=1+O(1/\log X)\). The program obtains directed rational bounds for \(\pi\) from the alternating series for \(\pi/4=\arctan(1/2)+\arctan(1/3)\), using 12 and 13 terms respectively.

The public finite-window results give stronger certified fractions at explicit starts. The safe exception ceilings in the cited drafts give support fractions strictly above the following values in every real \((X,2X]\) at or above their respective starts.

| Verified start | Safe support fraction |
| --- | ---: |
| \(2^{394\,000\,000}\) [#2634](https://github.com/Samsen879/a303656/pull/2634) | \(84.7727818382720942\%\) |
| \(2^{584\,240\,000}\) [#2631](https://github.com/Samsen879/a303656/pull/2631/files) | \(89.1250663988996450\%\) |
| \(2^{769\,856\,518}\) [#2623](https://github.com/Samsen879/a303656/pull/2623/files) | \(91.2038072242257870\%\) |

The certified \(83.646977\%\) lower limit is weaker than those explicit guarantees. Even the upper endpoint of the limiting Cauchy–Schwarz factor is below the latter two percentages. The comparison is between proved lower bounds or bounds on this particular factor. It makes no assertion about the exact support fraction at any finite \(X\).

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS` for the finite certificate.
