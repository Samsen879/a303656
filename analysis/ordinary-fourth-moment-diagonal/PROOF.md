# The ordinary A303656 fourth-moment diagonal

For \(k\ge0\), let \(r(k)\) count the integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), including \(r(0)=1\), and let \(r(k)=0\) for \(k<0\). The original exponent label \(\lambda=(c,d)\), \(c,d\ge0\), has shift \(s_\lambda=3^c+5^d\). Put \(a(n)=\sum_\lambda r(n-s_\lambda)\). On either \([1,X]\) or \((X,2X]\) on the integers, write \(I=(L,U]\cap\mathbb Z\) with integer cuts and \(W=U-L\). Let \(N\) count the original labels of shifts at most \(U\), and \(M_s\) count those having numerical shift \(s\). All ordered label choices, including the two labels of shift \(28\), remain in the count. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

**Theorem.** On both windows,
\[
 \sum_{n\in I}a(n)^4\ \sim\ \kappa_4 WN(\log U)^7,
 \qquad
 \kappa_4=\frac{(\pi/4)^8}{16\cdot7!}\,\mathcal H_4(1)>0 .
\]
The main term comes from the all-equal numerical shift. With \(x=p^{-s}\), the Euler factors of \(\mathcal H_4(s)\) are
\[
 H_{4,p}(x)=
 \begin{cases}
 (1-x)^7,&p=2,\\
 (1+11x+11x^2+x^3)(1-x)^{11},&p\equiv1\bmod4,\\
 (1-x^2)^7,&p\equiv3\bmod4.
 \end{cases}
\]
For the four remaining multiplicity patterns the bounds are

| Numerical multiplicities | Sieve logarithmic power | Labelled window sum |
|---|---:|---:|
| \(3,1\) | \(3\) | \(O(WN^2(\log U)^3)\) |
| \(2,2\) | \(2\) | \(O(WN^2(\log U)^2)\) |
| \(2,1,1\) | \(1\) | \(O(WN^3\log U)\) |
| \(1,1,1,1\) | \(0\) | \(O(WN^4)\) |

The last pattern has order \(WN^4\). The full normalized fourth moment diverges like \(\kappa_4(\log3\log5)^3\log U\).

## Label multiplicity and exact pattern weights

The eligible region differs from the full exponent rectangle by \(O(\log U)\) labels. Indeed, bounding both powers by \(U/2\) removes at most a fixed number of terminal rows and columns from the rectangle of individual powers at most \(U\). Thus \(N\sim(\log U)^2/(\log3\log5)\).

Put \(J=1+\log\log(3U)\). A coincident pair of distinct labels with \(c<c'\) has \(d>d'\) and satisfies
\[
 3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1).
\]
Thus \(c=v_3(5^{d-d'}-1)\ll J\) and \(d'=v_5(3^{c'-c}-1)\ll J\). The first valuation is zero for odd \(d-d'\), and otherwise equals \(1+v_3((d-d')/2)\). The second is zero unless \(4\mid c'-c\), and otherwise equals \(1+v_5((c'-c)/4)\). These are the binomial lifting formulas starting from \(25-1\) and \(81-1\) at \(3\) and \(5\), respectively. The choices \(c,d',d\) determine at most one \(c'\), giving \(O((\log U)J^2)\) ordered distinct-label collisions. In a fiber every \(c\) below the largest is \(O(J)\), with at most one \(d\) for each \(c\). Hence \(\max_s M_s\ll J\). In particular, for any fixed \(j\ge2\),
\[
 \sum_s M_s^j=N+O_j((\log U)J^j)
\]
by \(M_s^j-M_s\ll_j M_s^{j-2}M_s(M_s-1)\).

For fixed \(n\), put \(x_s=M_s r(n-s)\). The all-equal term is \(\sum_s x_s^4\). The other pattern terms, in table order, are
\[
 4\sum_{s\ne t}x_s^3x_t,\quad
 6\sum_{s<t}x_s^2x_t^2,\quad
 12\sum_s\sum_{\substack{t<u\\t,u\ne s}}x_s^2x_tx_u,\quad
 24\sum_{s<t<u<v}x_sx_tx_ux_v .
\]
These are identities for the full ordered original-label expansion. In particular a label collision gives a fourth power of the numerical fiber size in the first term.

## The fourth-power Euler product and the diagonal asymptotic

Put \(f=1*\chi_4\), where \(\chi_4\) is the character modulo \(4\). Gaussian factorization gives signed ordered count \(4f(k)\) for \(k>0\). The canonical vectors off the axes and diagonal have eight signed ordered images, and nonzero boundary vectors have four. Consequently
\[
 2r(k)=f(k)+\mathbf1_{\{k\text{ is a square or twice a square}\}},\qquad k>0 .
\]
Thus replacing \(r(k)^4\) by \(f(k)^4/16\) in a sum through \(Y\) costs \(O_\epsilon(Y^{1/2+\epsilon})\), since \(f(k)\le\tau(k)\ll_\epsilon k^\epsilon\) and the two boundary families have \(O(\sqrt Y)\) members. The atom at zero adds one when the cut includes it.

At split primes \(f(p^e)=e+1\); at inert primes the value is one for even \(e\) and zero for odd \(e\); at \(2\) it is one. Since
\[
 \sum_{e\ge0}(e+1)^4x^e=\frac{1+11x+11x^2+x^3}{(1-x)^5},
\]
the pointwise fourth power has Dirichlet series
\[
 \sum_{k\ge1} f(k)^4k^{-s}=\zeta(s)^8 L(s,\chi_4)^8 \mathcal H_4(s)
\]
with the stated factors. Each odd Euler factor of \(\mathcal H_4\) is \(1+O(p^{-2\Re s})\), including cancellation of the linear terms at split primes. The factor at \(2\) is a polynomial. Thus the product is absolutely convergent for \(\Re s>1/2\), and at \(s=1\) it is positive.

Here is an elementary leading-term extraction. Let \(H(n)\) denote the coefficients of \(\mathcal H_4\), \(d_8\) the eight-fold divisor function, and \(g=(\chi_4 d_8)*H\), with pointwise multiplication in parentheses. Then \(f^4=d_8*g\). For \(\sum_{n\le z}\chi_4(n)d_8(n)\), partition the ordered eight-factor tuples by their largest variable, with ties assigned to the first such index. For a fixed product \(P\) of the other seven variables, the largest variable lies in an interval on which the character sum is bounded. Its lower endpoint is at least \(P^{1/7}\), so \(P\le z^{7/8}\). There are \(O(z^{7/8}(\log(2z))^6)\) such seven-tuples. Convolving with \(H\) gives \(G(z)=\sum_{n\le z}g(n)\ll z^{7/8}(\log(2z))^6\). Also \(\sum_{n\le z}|g(n)|/n\ll(\log(2z))^8\) by absolute convergence of the \(H\) coefficients at one and separate harmonic bounds on the eight factors.

Use \(Z=(\log Y)^{64}\) for large \(Y\). For \(n\le Z\), use the elementary divisor sum
\[
 \sum_{a\le y}d_8(a)=y(\log y)^7/7!+O(y(\log(2y))^6).
\]
This follows by iterating the divisor convolution and comparing the monotone sums of \(m^{-1}(\log(y/m))^j\) to their integrals at each step. Replacement of \(\log(Y/n)\) by \(\log Y\) and the cutoff divisor error cost \(O(Y(\log Y)^6(1+\log\log Y)^9)\) on this part. On \(n>Z\), switch to \(a\le Y/Z\) and use the signed estimate for \(G(Y/a)-G(Z)\). Partial summation with the divisor bound gives a total \(O(Y Z^{-1/8}(\log Y)^{13})\), which is \(O(Y(\log Y)^5)\). Finally \(\sum g(n)/n=L(1,\chi_4)^8\mathcal H_4(1)\), by the power-saving partial sums and passage to \(s=1\) from the right, with tail \(O(Z^{-1/8}(\log(2Z))^6)\). This yields
\[
 \sum_{0\le k\le Y} r(k)^4
 =\kappa_4 Y(\log Y)^7+O\!\left(Y(\log Y)^6(1+\log\log Y)^9\right),
\]
using \(L(1,\chi_4)=\pi/4\) and the canonical factor \(1/16\).

For a shift \(s\), the exact available integer length is \(D_I(s)=(U-s+1)_+-(L-s+1)_+\). Subtracting the two cut sums preserves the origin and gives, uniformly in \(s\le U\),
\[
 \sum_{n\in I}r(n-s)^4=\kappa_4 D_I(s)(\log U)^7+
 O(U(\log U)^6J^9).
\]
Here replacing the log uses \(Y\log(U/Y)=O(U)\) for \(1\le Y\le U\). Bounded or empty cut ranges are covered by their exact finite counts, and the integer length differs from the continuous length by at most two. Geometric summation gives \(\sum_\lambda s_\lambda=O(U\log U)\). Thus
\(\sum_s M_s^4 s=O(U\log U\,J^4)\) by the fiber bound. Since \(W-D_I(s)\le s\) and \(\sum M_s^4=N+O((\log U)J^4)\), we have \(\sum_s M_s^4 D_I(s)=WN(1+o(1))\). The error relative to \(WN(\log U)^7\) is \(O(J^9/\log U)\). This proves the asserted all-equal asymptotic.

## Shifted-sieve exponents for the remaining patterns

We use the following uniform upper bound, also valid for positive multiplicity patterns of total at most four. Fix distinct numerical shifts \(s_1,\ldots,s_k\le U\), \(1\le k\le4\), and positive integers \(m_i\) with \(\sum m_i\le4\). Define \(\Delta=\prod_{i<j}|s_i-s_j|\) with empty product one, and \(e(\mathbf m)=\sum_i(2^{m_i-1}-1)\). For some fixed absolute \(C\),
\[
 \sum_{n\in I}\prod_i r(n-s_i)^{m_i}
 \ll W(\log(2U))^{e(\mathbf m)}\,\mathfrak S_C(\Delta),
 \qquad \mathfrak S_C(h)=\prod_{p\mid h}(1+C/p).
\]

To prove this, put \(t=\max s_i\), and for \(n>t\) enlarge the range of \(n-t\) to \(1,\ldots,U\). Use \(r\le f\) there. The linears \(Q_i(z)=z-U+t-s_i\) for \(U<z\le2U\) are primitive, monic, irreducible and pairwise distinct. Their product has degree \(k\) and coefficient norm \(O(U^k)\). Apply the corrected Theorem 5 of Henriot with \(x=y=U,\alpha=1/2,\delta=1/8\). The size condition holds uniformly since \(C_0\|Q\|^{1/8}=O(U^{1/2})\). The tuple weight \(F(a_1,\ldots,a_k)=\prod_i f(a_i)^{m_i}\) is nonnegative and multiplicative across coprime products. It has exponential growth bound \(16^{\Omega(a_1\cdots a_k)}\), and arbitrary fixed subpower growth by \(f\le\tau\), so \(F\) satisfies the theorem's growth condition with an exponent below \(\alpha/[50k(k+1/\delta)]\). For example choose \(1/10000\). A primitive linear has at most one root at each prime and hence the product has no fixed prime above its degree. The corrected upper theorem starts its sieve factor at \(p>k\) and covers possible smaller fixed primes, including \(3\) when all its residues are covered. [Original definitions](https://arxiv.org/pdf/1102.1643) · [Corrected Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf)

Extend the nonnegative corrected congruence sum to its Euler product at primes \(p\le U\). At a nonzero vector of exponents of maximum \(v\), its density is at most \(p^{-v}\), because at least one linear must vanish mod \(p^v\). There are \((v+1)^k-v^k\) exponent choices and the weight is at most \((v+1)^4\). The local factor is therefore at most \(1+C_0'/p\) uniformly. This bounds the finitely many small primes, where we may drop the sieve factors.

For \(p>4\) with \(p\nmid\Delta\), each root belongs to a single linear. Thus at most one exponent can be positive, and the Euler factor is at most \(1+\sum_i f(p)^{m_i}/p+O(p^{-2})\). The sieve factor is \(1-k/p\). For \(S=\sum_i2^{m_i}\), the coefficient of \(1/p\) in their product is
\[
 \sum_i f(p)^{m_i}-k = (S/2-k)+(S/2)\chi_4(p).
\]
The reciprocal prime sums \(\sum_{p\le U}p^{-1}=\log\log U+O(1)\) and \(\sum_{p\le U}\chi_4(p)/p=O(1)\) give exactly the logarithmic power \(e(\mathbf m)=S/2-k\) in the sieve upper bound. One way to obtain these two estimates is to compare the Euler products of \(\zeta\) and \(L(s,\chi_4)\) at \(s=1+1/\log U\) with the sharp cutoff using Chebyshev's prime bounds. The zeta pole and \(L(1,\chi_4)=\pi/4\) then give the stated sums. At every bad \(p>4\), comparison of its upper local factor with the positive good-prime reference factor costs at most \(1+C/p\) for a fixed \(C\). This proves the claimed bound on positive norms. At the possible zero atom \(n=t\) the unique vanishing numerical norm contributes \(r(0)^{m_i}=1\), and the remaining product is \(O_\epsilon(U^\epsilon)\). It is included only if \(L<t\le U\), and is absorbed in the stated bound since \(W\asymp U\).

## Anchored divisor factors and actual repeated weights

For every fixed \(C>0\), uniformly in an eligible anchor \(s\),
\[
 \sum_{t\ne s} M_t\,\mathfrak S_C(|s-t|)\ll_C N.
\]
Indeed primes above \(\log(3U)\) in a nonzero gap contribute a bounded factor, since their reciprocal sum is at most \(\log U/[\log(3U)\log\log(3U)]\). Expand the smaller primes into squarefree divisors \(d\) with coefficients \(C^{\omega(d)}/d\). For each fixed exponent of \(5\) on the other label, the permitted exponent of \(3\) is in an available initial interval. The congruence with \(s\) restricts it to at most one residue class modulo \(\ell(q)=\operatorname{ord}_q(3)\), where \(q=d/3^{v_3(d)}\), \(\ell(1)=1\). Summing over the first intervals gives at most \(N/\ell(q)+O(\log U)\) original labels. The normalized error is \(O(1/\log U)\) and costs \(O(J^C/\log U)\) in the small-prime product.

The reciprocal-order majorant \(\sum_{d\ {\rm squarefree}}C^{\omega(d)}/(d\ell(q))\) converges for every fixed \(C\). Removing the prime \(3\) costs a fixed factor. For orders at most \(V\), \(q\mid B_V=\prod_{i\le V}(3^i-1)\), so the sum of the reciprocal divisor weights without the order denominator is bounded by \(\prod_{p\mid B_V}(1+C/p)\ll_C(\log(2V))^C\). Split the prime factors at \((V+1)^2\), using \(\log B_V\ll V^2\) for the tail and the prime reciprocal upper bound for the smaller primes. Dyadic order ranges give a convergent series \(\ll\sum_{j\ge0}2^{-j}(1+j)^C\). This proves the anchored estimate using the original label occurrence counts.

The uniform bound \(\mathfrak S_C(h)\ll_C J^C\) follows from the same small and large prime split. Hence for each integer \(1\le m\le4\) the anchored estimate still holds when \(M_t\) is replaced by \(M_t^m\). Indeed the excess is at most \(O_C((\log U)J^{m+C})=o(N)\) by the fiber estimate. This handles the multiplicity of the repeated side without an independence model.

For a pattern with \(k\ge2\), use the ordered tuple weight \(\prod_i M_{s_i}^{m_i}\) on the set of pairwise distinct \(s_i\). Since \(\mathfrak S_C(\Delta)\le\prod_{i<j}\mathfrak S_C(|s_i-s_j|)\), apply Hölder with exponent \(r=\binom k2\) to each edge factor. The \(r\)-th power of an edge factor is at most \(\mathfrak S_{C'}(h)\) for fixed \(C'=2[(1+C/2)^r-1]\), by the binomial formula at \(p\ge2\). For each edge, its sum with the tuple weight is \(O(N^k)\): the weighted anchor and neighbor sum is \(O(N^2)\) by the preceding row bound and \(\sum M_s^m\ll N\). The remaining vertices give \(O(N^{k-2})\). Hölder gives \(O(N^k)\) for the actual product of edge factors. When \(k=1\), the weight sum is simply \(O(N)\).

The shifted upper bound and this graph estimate prove each row of the table, with the fixed placement factors already given. In particular the combined off-diagonal is \(O(WN^4)\) since \(N\asymp(\log U)^2\). Each row is lower order than \(WN(\log U)^7\). This finishes the fourth-moment asymptotic.

## Scale of the distinct term and the effect of truncation

The same upper-bound lemma for lower powers gives \(\sum_{n\in I}(a(n)/N)^2=O(W)\) and \(\sum_{n\in I}(a(n)/N)^3=O(W)\). For the third power the pattern bounds are \(O(WN(\log U)^3)\), \(O(WN^2\log U)\), and \(O(WN^3)\). In particular the use of the third moment below needs only this upper bound.

Write \(A(n)=a(n)/N\) and \(S_2(n)=\sum_s (M_s r(n-s)/N)^2\). The single-shift bound for power two gives \(\sum_{n\in I}S_2(n)=O(W\log U/N)=o(W)\). Lattice area in the canonical wedge gives mean \(\mu+o(1)\) for \(A(n)\), where \(\mu=\pi/8\). For each label the cut has area \(\mu\) times its available length, with \(O(\sqrt U+1)\) error from the boundary. The sum of lengths lost is \(O(U\log U)\) by the shift sum above. Together with the second-moment upper bound, Cauchy–Schwarz shows that \(A(n)\ge\mu/2\) on a positive proportion of each window. This remains a positive proportion with the additional constraint \(S_2(n)\le\mu^2/48\), since its failure set has size \(o(W)\). The normalized distinct-shift fourth term at such \(n\) is at least \(A(n)^4-6A(n)^2S_2(n)\ge A(n)^4/2\), since any repeat among four coordinates belongs to the union of the six pair equalities. This proves the order \(WN^4\) of the unnormalized distinct part, with its leading coefficient still undetermined.

The theorem gives
\[
 W^{-1}\sum_{n\in I} A(n)^4\sim
 \kappa_4(\log3\log5)^3\log U .
\]
For a threshold \(B>0\), the part with \(A(n)\le B\) has mean fourth moment \(O(B)\) from the bounded third moment. If \(B\to\infty\) and \(B=o(\log U)\), the set \(A(n)>B\) has proportion \(O(B^{-3})\) and carries \(1-o(1)\) of the fourth-moment mass. A bounded fourth-moment surrogate is available by fixed-height truncation or by subtracting the exact all-equal numerical-shift term. The raw normalized fourth moment itself diverges.

## Finite replay

The exact standard-library replay checks the Euler coefficients of the three prime types, the canonical boundary correction, and the sieve first-order powers. It checks both valuations of collided original labels and the anchored collision and weighted Hölder identities on finite native sets. The two integer cuts from \(X=107/4\) are \((0,26]\) and \((26,53]\). Direct ordered-label expansion matches every quartic pattern and the diagonal availability sum in both cuts. In the restricted example with shifts \(8,26,28\) and both labels of \(28\), the atom at \(n=28\) contributes \(16\) ordered all-equal terms from that shift alone, and the atom disappears at the open cut. The verifier also checks the native positive norm \(50\) and the zero norm at the \(n=52\) cut.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. Arithmetic helpers from the repeat-shift replay are included as `repeat_input.py`. The analytic upper bound uses the corrected sieve theorem cited above.
