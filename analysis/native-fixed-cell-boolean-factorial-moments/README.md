# Literal Boolean factorial moments within a fixed native address

**A positive fraction of the actual integers in a frozen winner address have \(\gg(\log X)^{3/2}\) true labels.** This holds in every window \(X<n\le X+Y\) with \(X/(\log X)^C\le Y\le X\), for fixed \(C>0\) and sufficiently large \(X\). The labels come from one fixed live exponent class in the winning phase, in a power band below \(\sqrt X\). The result also gives matching-order Boolean factorial moments of every fixed order, including the third.

### Fixed-address statement

Fix a physical progression \(n\equiv a\bmod M\), where \(4\mid M\) and every odd prime dividing \(M\) is inert. Suppose a live exponent class has shifts \(s=3^c+5^d\equiv s_*\bmod M\) and that for a fixed odd square \(g\mid M\),
\[
J=M/g,\qquad g\mid a-s_*,\qquad
A=(a-s_*)/g\equiv1\bmod4,\qquad \gcd(A,J)=1.
\]
Choose positive fixed exponent periods within that class. Such periods exist once \(c\ge v_3(M)\), since the remaining reads of \(3^c\), and all the reads of \(5^d\), are periodic. The frozen winner addresses of #2052 satisfy these hypotheses on a live class, with \(g=1\) or \(9\). The earlier \(7^2\)-normalized pair address also satisfies them with \(g=49\). Fixed additional inert reads can be included whenever the stated class condition still holds. [#2052, fixed-cell and refinement hypotheses](https://github.com/Samsen879/a303656/pull/2052/files)

Fix \(0<b_0<b_1<1/2\). Use only exponents in the chosen class with \(3^c,5^d\in[X^{b_0},X^{b_1}]\). Write \(\mathcal L\) for these labels and \(B(n)\) for the number whose **positive normalized remainder** \((n-s)/g\) has exclusively split prime factors. Every hit counted by \(B\) is a true two-square representation of \(n-s\). With \(\mathbb E_a\) uniform on the actual integers in the address and window, for each fixed integer \(r\ge1\),
\[
\mathbb E_a(B)_r\asymp_r(\log X)^{3r/2},
\qquad
\Pr_a\{B\ge c(\log X)^{3/2}\}\ge c'
\]
for positive constants depending on the fixed data. Here \((B)_r=B(B-1)\cdots(B-r+1)\).

### Proof

**The pair lower bound applies uniformly to the entire label class.** There are \(N\asymp(\log X)^2\) labels, with distinct numerical shifts. If \(c<c'\) gave equal shifts, then \(3^c\mid5^{|d-d'|}-1\). For even nonzero \(j\), \(v_3(5^j-1)=1+v_3(j)\), and for odd \(j\) it is zero. Since \(j=O(\log X)\) and \(3^c\ge X^{b_0}\), equality is impossible.

For any two shifts \(s<t\), use \(m=(n-s)/g\) and \(h=(t-s)/g\). Then \(m\equiv A\bmod J\), \(J\mid h\), and the two literal normalized remainders are \(m,m-h\). Choose \(b_1<\rho<1/2\), so the source-checked smooth split pair theorem applies uniformly in these \(h\). The normalized interval has length \(Y/g\), and increasing its logarithmic length parameter from \(C\) to \(C+1\) absorbs the fixed endpoint factors. Each pair contributes \(\gg Y/\log X\) distinct targets. Summing over pairs gives
\[
\mathbb E_a(B)_2\gg N^2/\log X\asymp(\log X)^3.
\]

**An upper sieve supplies the higher-moment control.** For \(r\) distinct shifts \(s_1,\ldots,s_r\), put \(\Delta=\prod_{i<j}|s_i-s_j|\). For an inert \(p>2r\) with \(p\nmid M\Delta\), there are exactly \(r(p-1)\) disjoint forbidden classes modulo \(p^2\) in the integer progression parameter \((n-a)/M\). Each is a valuation-one class for one of the literal remainders. Excluding those classes is necessary even for unrestricted two-square representability. The joint density of the forbidden events for a squarefree sieve index \(d\) is the product of \(g_r(p)=r(p-1)/p^2\), by CRT. The interval counting error is at most \(d^2\).

Take the support of the Selberg square to be \(d\le D=X^{1/40}\). Its main coefficient is \(1/G\), where \(G=\sum_{d\le D}\prod_{p\mid d}g_r(p)/(1-g_r(p))\) over the allowed squarefree indices. For clarity, the diagonalization uses \(f(d)=\prod_{p\mid d}(1-g_r(p))/g_r(p)\) and sets the inner sums \(\sum_{d:\,e\mid d}\lambda_d g_r(d)\) to \(\mu(e)/(f(e)G)\). Möbius inversion yields \(\lambda_1=1\) and \(|\lambda_d|\le1/g_r(d)\le d^2\). The crude total error is \(O(D^{10})=O(X^{1/4})\).

To bound \(G\) below, expand the product over the allowed primes \(p\le D^\varepsilon\) for a sufficiently small fixed \(\varepsilon>0\). Under its normalized weights the mean of \(\log d\) is \(\sum g_r(p)\log p=O_r(\varepsilon\log D)\), so at least half the weight has \(d\le D\). Mertens in \(3\bmod4\) gives a product of order \((\log X)^{r/2}\) before deleting primes in \(\Delta\), with fixed factors depending on \(M,r\). The joint hit count is therefore at most
\[
\ll_{M,r} \frac{Y}{(\log X)^{r/2}}
    \prod_{\substack{p\mid\Delta\\p>2r}}\left(1+\frac{A_r}{p}\right)
   + O_r(X^{1/4})
\]
for a constant \(A_r\). This argument uses one common physical integer progression for all \(r\) reads.

**The collision product has bounded average.** Extend the exponent box to all integer exponents in the same bands, which costs only a fixed factor in an upper average. For any fixed \(A_0>0\), expand \(\prod_{p\mid |s-t|,\,p>2r}(1+A_0/p)\) as a sum of \(A_0^{\omega(d)}/d\) over squarefree divisors. Only odd inert primes need be used in this product, and \(3\) can be omitted at fixed cost if necessary. Freezing \(c',d_{\rm exp},d'_{\rm exp}\), the divisibility condition for a divisor \(d\) coprime to \(3\) puts \(c\) in at most one class modulo \(\operatorname{ord}_d(3)\). Its proportion is at most \(1/\operatorname{ord}_d(3)+O(1/\log X)\).

All such \(d\) of order at most \(T\) divide \(\prod_{j\le T}(3^j-1)\). Their weighted reciprocal sum is \(\ll_{A_0}(1+\log T)^{O_{A_0}(1)}\). Here one uses \(\prod_{p\mid U}(1+A_0/p)\ll_{A_0}(1+\log\log(3U))^{O_{A_0}(1)}\), obtained by splitting the primes at \(\log(3U)\). Dyadic summation pays the inverse-order term. For the \(O(1/\log X)\) term, take \(U\) to be the product of all nonzero differences in the box, with \(\log U=O((\log X)^5)\). Its weighted reciprocal sum is only polylogarithmic in \(\log X\). This proves bounded average for any fixed \(A_0\), extending the pair divisor averaging argument in #2052. Hölder over the \(\binom r2\) pairs then gives bounded average for the displayed joint collision product, since any fixed power of \(1+A_r/p\) is bounded by \(1+A_0/p\) for a larger fixed \(A_0\). [#2052, native order averaging](https://github.com/Samsen879/a303656/pull/2052/files)

Summing the upper bound gives \(\mathbb E_a(B)_r\ll_r N^r/(\log X)^{r/2}\). In particular \(\mathbb E_a B^4\ll(\log X)^6\), while the pair lower bound gives \(\mathbb E_a B^2\gg(\log X)^3\). Paley–Zygmund on \(B^2\) proves the positive-fraction assertion, which in turn gives the lower factorial moments. The third moment counts actual ordered triples of distinct hit labels. Averaging it also gives at least one triple in each window with \(\gg Y/(\log X)^{3/2}\) shared targets. The triple may depend on the window.

### Native replay and scope

The published slice-179 control admits the refinement fixing its exact residues \(20,122,257\) at \(43,127,271\). One infinite live class is \(c\equiv10\bmod630,\ d\equiv8\bmod1890\), with \(c\ge3\). The coordinates below give a literal three-hit control on the refined address. They check ordinary normhood. The asymptotic split-only counts follow from the proof above.

Run `python3 -I -B verify.py`. The extended control also makes all three hits split-only in the same live class for the reduced modulus 216. The larger refined-cell three-hit control illustrates literal normhood in its physical address, not three shifts within the single narrow exponent class c≡10 mod630.

For a **prespecified** triple, the direct P1 lower sieve still stops at dimension one. The two shifted remainders give two forbidden classes at each inert prime outside the finite collision support. At \(D=x^{0.505}\) and \(z\asymp\sqrt x\), the lower linear sieve has \(s\approx1.01\), below its positive range \(s>2\). The higher-moment result uses averaging within the address to bypass that fixed-triple gate. Its label band lies below \(\sqrt X\), distinct from the height band in #2052. It gives a positive fraction in each fixed compatible cell and supplies no mass estimate on the terminal residual or global zero-rate bound. [Friedlander–Iwaniec, *Opera de Cribro*, linear sieve](https://books.google.com/books?id=GJSKAwAAQBAJ)

The input pair theorem is [#2063](https://github.com/Samsen879/a303656/pull/2063). The polynomial band, cell modulus, live exponents, and moment order are fixed before X grows. No estimates uniform in a growing collection of physical moduli or bounds for the terminal residual are asserted.
