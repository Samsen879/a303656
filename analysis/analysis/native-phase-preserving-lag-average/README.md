# Identify native residual covariance via phase-preserving signed lag averages

A genuine short-interval Perron and conductor-profile transfer keeps original physical phases and both endpoints. True κ and b₂ phase-preserving lag averages equal the local Gram; the zero-lag residual becomes an actual displacement product average. Its sign and global zero-rate remain open. Root exact fixture replay passed; independent analytic proof audit queued.

I proved a signed lag-average theorem for the true native \(\kappa\) and \(b_2\) counts. Averaging translations that preserve a growing set of literal prime-power phases gives the full local Gram on every original short window. After subtracting that Gram, the zero-lag covariance is an average of actual displacement products, up to \(o(1)\). The displacement term remains uncontrolled, so this gives no zero-lag sign or exception bound.

### Phase-preserving lag average

Use the [original native rectangles](https://github.com/Samsen879/a303656/pull/1819) and their full label denominators \(N_i\). Fix either \(71\) or \(179\bmod216\), or its \(n\equiv0\bmod7\) refinement, of modulus \(M\). Let \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), \(L=\log X\), and \(T=|C\cap I|\). For \(f=\kappa,b_2\), or \(b_2-\kappa\), write
\[
 U_i^f(n)=\frac{\sqrt L}{N_i}\sum_s f(n-s).
\]
Take
\[
 Z=\left\lfloor\frac{\log L}{64}\right\rfloor,\qquad
 Q=\prod_{\substack{p^a\le Z\\p\equiv3(4),\,p\nmid M}}p,\qquad
 H=Xe^{-L^{1/3}},\qquad K=\left\lfloor\frac H{MQ}\right\rfloor.
\]
Thus \(Q\) contains every eligible conductor at most \(Z\), including its prime powers. The shift at index \(k\) is exactly \(kMQ\).

For any two of these function–rectangle choices, write \(U_i,U_j\) and let \(\mathcal G_{ij}\) be their full shared-period local Gram. Then
\[
 \frac1K\sum_{k=0}^{K-1}\frac1T
 \sum_{\substack{n\in C\cap I\\n+kMQ\in I}}
 U_i(n)U_j(n+kMQ)=\mathcal G_{ij}+o(1).
 \tag{1}
\]
This uses the true indicators and keeps both endpoints. In particular \(b_2-\kappa\) is the actual Boolean contribution of a nontrivial inert square, and the theorem for it follows by linearity of the short averages.

Let \(R_i=U_i-F_{i,D}\), using the matching conductor proxy in the previously proved range \(L^2\le D\le\sqrt T L^{3/4-\varepsilon}\). Then the left side of (1) with \(R_i,R_j\) in place of \(U_i,U_j\) is \(o(1)\), and
\[
 \boxed{\;
 \langle R_i,R_j\rangle_I
 =\frac{1}{2KT}\sum_{k<K}
   \sum_{\substack{n\in C\cap I\\n+kMQ\in I}}
   [R_i(n+kMQ)-R_i(n)]
   [R_j(n+kMQ)-R_j(n)]
 +o(1).
 \;}
 \tag{2}
\]
For a diagonal this identifies the remaining variance with an actual mean squared displacement. For a cross term the products on the right are signed.

### Proof

**Short averages on the literal phase.** Elementary Chebyshev gives \(Q\le L^{1/8}\) for large \(X\). On a unit class modulo any divisor \(q\) of \(MQ\) divisible by \(4\), the \(\kappa\) progression count on \((a,a+y]\), with \(a\asymp X\) and \(y\asymp H\), has a uniform main term of size \(y/(\phi(q)\sqrt L)\) in the eligible \(1\bmod4\) classes. The same estimate applies when both endpoints are divided by any \(u^2\), \(u\le L^B\) for fixed \(B\), with the scale replaced by \(X/u^2\).

Here is the short-interval justification, since subtracting two fixed-order endpoint expansions would lose the entire main term at this \(H\). Use Perron at height \(\exp(c\sqrt L)\) and shift to \(1-c'/\sqrt L\). Each nonprincipal twist other than the lift of \(\chi_4\) has series
\[
 \big[L(w,\chi)L(w,\chi\chi_4)\big]^{1/2}
 \prod_{p\equiv3(4)}(1-\chi(p)^2p^{-2w})^{1/2}
\]
and is analytic in that rectangle. The classical zero-free region suffices, including the real zero: the class-number bound \(L(1,\chi)\gg q^{-1/2}\) and \(L'(\sigma,\chi)\ll\log^2(2q)\) give distance \(\gg q^{-1/2}\log^{-2}(2q)\), much larger than \(L^{-1/2}\) here. The remaining contour and half-integer endpoint Perron errors are \(O(Xe^{-c''\sqrt L})\) up to fixed logarithmic factors. For the principal terms, write the series near \(1\) as \((w-1)^{-1/2}A(w)\). Take the **difference on the Hankel contour before estimating it**. Its integral is
\[
 \frac1\pi\int_0^{c'/\sqrt L}
         v^{-1/2} A(1-v)\int_a^{a+y} t^{-v}\,dt\,dv .
\]
This equals \(A(1)y/\sqrt{\pi L}\,(1+O(1/L))\), with the same exponentially small contour error. Since \(e^{-c''\sqrt L}=o(e^{-L^{1/3}}L^{-N})\) for every fixed \(N\), the errors are smaller than the short main term even after division by the retained squares. [Granville and Koukoulopoulos, *Beyond the LSD method for the partial sums of multiplicative functions*](https://pmc.ncbi.nlm.nih.gov/articles/PMC6555439/)

For \(b_2\), use its unique inert-square decomposition and apply this progression estimate to the quotient on the reduced modulus \(MQ/(MQ,u^2)\). The omitted actual count for \(u>L^B\) is \(O(H/L^B+\sqrt X)\), before any progression condition. Taking \(B\) large absorbs the normalization by \(MQ\sqrt L/H\). The retained square sum gives the genuine local first-moment density, including the zero classes and both parities of the valuation. This proves, uniformly in the starting target, that
\[
 \frac1K\sum_{k<K}U_i(n+kMQ)=P_{i,Q}(n)+o(1),
 \tag{3}
\]
where \(P_{i,Q}\) is the full local profile on this literal refinement. The possible one-interval indexing difference costs \(O(\sqrt L/K)\).

**Transfer to the hard window.** For each of the three choices of indicator, \(P_{i,Q}\) is the sum of the corresponding primitive-conductor terms with \(d\mid Q\). Every eligible \(d\le Z\) is included. The conductor tail estimate gives
\[
 \|F_{i,D}-P_{i,Q}\|_{2,I}
    \ll \exp(-c\sqrt{\log Z}).
\]
Indeed, below \(\sqrt T\) the actual-window large-sieve multiplier is bounded and the complete-period order-shell tail controls the omitted conductor energy. Above \(\sqrt T\), the thin-band bound \(O(\log L/L^{3/2})\) for that energy, multiplied by \(O(1+D^2/T)\), is \(o(1)\). Both bounds apply to subsets of conductors, as required for \(d\nmid Q\). The norm of each true count is bounded by the actual pair upper sieve.

For \(R_{i,Q}=U_i-P_{i,Q}\), (3) makes its signed shift average uniformly \(o(1)\) on the interior. Both \(U_i\) and \(R_{i,Q}\) are \(O(\sqrt L)\) pointwise. The discarded terminal strip therefore costs \(O(L(H+M)/Y)=o(1)\) in a mixed moment. This proves the centered lag average for \(R_{i,Q}\). The physical \(L^2\) comparison transfers it to \(R_i\), uniformly in each lag: the two shifted summations in the Cauchy–Schwarz bound are both subsets of the original row. Applying (3) to the raw counts and using the true mixed-moment comparison with \(P_{j,Q}\) proves (1).

Finally, expand the two differences in (2) before averaging. The two cross terms are the two orientations of the centered lag average. Each unshifted product is counted over the full row minus one endpoint strip of length \(kMQ\). These strips cost \(o(1)\) for \(R_{i,Q}\), and the same \(L^2\) comparison transfers the conclusion to \(R_i\).

The conclusion can also be stated spectrally. Zero-pad the original progression row to length \(P>T+2KQ\), and use the normalized discrete Fourier transform on that row. The averaging multiplier is \(K^{-1}\sum_{k<K}e(kQm/P)\), with modulus at least \(2/\pi\) when \(\|Qm/P\|\le1/(4K)\). Equation (3) and the endpoint estimate therefore give
\[
 \frac PT\sum_{\|Qm/P\|\le1/(4K)}|\widehat R_i(m)|^2=o(1).
\]
Any surviving diagonal variance must lie outside these narrow bands around the preserved phases. The theorem supplies no bound on that complementary spectral mass.

### Exact finite replay

This checks the endpoint and displacement identity with actual \(\kappa\) and \(b_2\) evaluations. The finite fixture uses two literal labels in the first native exponent phase. It tests the identity, independently of the asymptotic rectangle theorem.

Run `node check.js` in this directory.

Executed output:

```text
71 257 56 625 58 -11
179 257 62 623 45 76
```
