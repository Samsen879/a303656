**The two-remainder correction is provably of the same order as the raw pair average at a fixed power cutoff.** It becomes small when the cutoff approaches \(\sqrt X\). Both statements hold after summing over the native full fiber and the polylogarithmic square roots. The lower bound concerns pairs on the **same physical integer**, with four distinct large inert primes.

### Exact parity scope and bounds

Keep the fixed visible cell \(n\equiv a\bmod M\), the full retained label fiber, and \(X/(\log X)^C\le Y\le X\). Write \(K\asymp(\log X)^2\) for its label count and \(\mu\asymp K/\sqrt{\log X}\) for the true one-point mean. For every retained shift \(s\), \(n-s\) is positive, odd, and \(1\bmod4\). An inert-supported square divisor \(d^2\) is odd, so \(m=(n-s)/d^2\) is also \(1\bmod4\).

Take \(T\le(\log X)^A\), \(z=X^{1/2-\delta}\), and
\[
0<\delta\le\delta_0<\min(1/10,\,1/2-b_1),\qquad \delta\log X\longrightarrow\infty ,
\]
where the label shifts are \(O(X^{b_1})\). Count a label in \(G_z(n)\) if some inert-supported \(d\le T\) divides \(n-s\) to square depth and \(m\) has no inert prime below \(z\). Such a \(d\) is unique, since \(T<z\) and each small inert valuation must be removed completely. The \(1\bmod4\) condition forces an even number of inert factors, counted with multiplicity. Since \(z^3>2X\), that number is zero or two.

Thus \(G_z=B_T+C\), where \(B_T\) is the truncated true-hit count and \(C\) is the false-positive count. Let \(C_{\rm dist}\) be the part of \(C\) with two **distinct** large inert factors. For every fixed integer \(r\ge3\),
\[
\boxed{\quad
\mathbb E_a(C_{\rm dist})_2\gg\delta^3\mu^2,\qquad
0\le \mathbb E_a(G_z)_2-\mathbb E_a(B_T)_2
 \ll_r \delta^{\,3(r-2)/(2(r-1))}\mu^2 .
\quad}
\]
The large primes cannot be shared across two labels in the first bound. A shared \(p\ge z\) would divide their nonzero shift difference, whose absolute value is smaller than \(z\).

### Divisor switch and determinant average

For the upper one-point bound on \(C_{\rm dist}\), switch at the larger inert prime. Write \(n-s=d^2vpq\), where \(v\) has only split factors and \(z\le p<q\). Then \(v\le2X^{2\delta}\) and \(p\le\sqrt{2X}\). Fix \(d,v,p\). The larger prime \(q\) belongs to a reduced class modulo \(M\) in an interval of length \(Y/(d^2vp)\). Whenever the interval can contain an eligible \(q\), its length is at least a fixed multiple of \(z/(\log X)^C\). Brun–Titchmarsh therefore gives \(O(Y/(d^2vp\varphi(M)\log X))\). The reciprocal sum of the \(p\)'s is \(O(\delta)\), that of the split \(v\)'s is \(O(\sqrt{\delta\log X})\), and \(\sum_d d^{-2}\) is bounded. Hence \(\mathbb E_a C_{\rm dist}\ll\delta^{3/2}\mu\). Repeated factors \(p^2\), \(p\ge z\), cost only \(O(Y/(Mz)+\sqrt X\log(2T))\) per label before dividing by the cell size, by summing the progressions modulo \(Md^2p^2\). [Montgomery–Vaughan, Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708)

The matching **lower** one-point bound already holds with \(d=1\). Choose the smaller inert prime in
\[
[X^{1/2-\delta/2},X^{1/2-\delta/3}]
\]
and split squarefree \(v\le X^{\delta/10}\). The larger prime lies above this band, in the required reduced class \(3\bmod4\) modulo \(M\). Siegel–Walfisz, with the two reciprocal sums, gives \(\mathbb E_a C_{\rm dist}\gg\delta^{3/2}\mu\). Each factorization is counted once because the prime bands are separated and \(v\) has no inert factor. Since \(\delta^{3/2}\mu\asymp(\delta\log X)^{3/2}\to\infty\), the deterministic inequality
\[
\mathbb E_a(C_{\rm dist})_2\ge
(\mathbb E_a C_{\rm dist})^2-\mathbb E_a C_{\rm dist}
\]
gives the asserted two-remainder lower bound. It requires no independence between labels. [Walfisz, prime distribution in progressions](https://doi.org/10.1007/BF01218882)

For the upper bound, the \(r\)-label short-sifted moment satisfies \(\mathbb E_a G_z^r\ll_r\mu^r\). Here the determinant dependence enters before averaging. For distinct shifts \(s_i\) and chosen roots \(d_i\le T\), the physical progression exists only if \(\gcd(d_i,d_j)^2\mid s_i-s_j\). Its spacing is \(M\operatorname{lcm}(d_1,\ldots,d_r)^2\). Away from the roots and the shift-difference product, each inert prime in the sieve deletes \(r\) distinct classes. A fixed-dimension Selberg upper sieve with support \(X^{\eta_r}\) for a sufficiently small fixed \(\eta_r>0\) supplies the factor \((\log X)^{-r/2}\). The sum over roots is bounded: the reciprocal squared lcm, even weighted by \(\prod_{p\mid\prod d_i}(1+O_r(1/p))\), has Euler factors \(1+O_r(p^{-2})\). The average of the analogous shift-difference product is bounded by the native order estimate, using Hölder across pairs. For any fixed reciprocal-factor constant, expand the product over squarefree divisors with weights \(c^{\omega(m)}/m\). The order-at-most-U and finite-box divisor products in #2052 then have total weight bounded by fixed powers of \(1+\log U\) and \(1+\log\log X\), respectively, by the same Euler-product comparison. Dyadic summation and the O(1/log X) endpoint contribution still work; the fixed visible exponent chart changes only its density constant. The residue-count errors are polynomially smaller than the main scale because \(r\) is fixed and \(T\) is polylogarithmic. Repeated label indices use the same bound at lower order. [#2052, native order averaging](https://github.com/Samsen879/a303656/pull/2052/files)

Since \(C\le G_z\), Hölder gives
\[
\mathbb E_a(G_z C)
 \le (\mathbb E_a C)^{(r-2)/(r-1)}
      (\mathbb E_a G_z^r)^{1/(r-1)}.
\]
The signed identity is exact:
\[
\mathbb E_a(B_T)_2
=\mathbb E_a(G_z)_2-2\mathbb E_a[(G_z-1)C]+\mathbb E_a(C)_2.
\]
Consequently the two negative contributions and the positive overlap term are controlled together. For fixed \(\delta\), the positive term alone has main-order mass. For shrinking \(\delta\), the displayed bound gives a saving, for example \(O(\mu^2/\sqrt{\log X})\) with \(r=4\) and \(\delta=(\log X)^{-1/2}\).

### Literal two-form replay

This is one target on the published five-row address. Both literal \(3/5\) remainders pass all eight additional unit reads and the short sieve, but each has two distinct inert factors. The labels share the winning phase. This small control uses the broader winning phase, outside the much sparser \(L\)-step chart of the asymptotic proof.

Run `python3 verify.py` for the exact physical pair control. This finite control is not a test of the asymptotic bounds.

The remaining analytic gap is a constant-sharp evaluation or upper bound for the **simultaneously sifted pair count near \(\sqrt X\)** on the native determinant average. Moving the cutoff up controls the signed correction, but the resulting upper sieve still gives an order bound for that count. At a fixed lower cutoff, the positive two-remainder term cannot be discarded as an error.
