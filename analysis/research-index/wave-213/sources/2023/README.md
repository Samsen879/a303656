# Identify the empty-direction cancellation in the native lower sieve

On sufficiently short native windows, the combined nonprincipal remainder is **negative at main order on a sector defined before applying either packet prime or the orientation sieve**. The sector consists of directions with no possible determinant hit in the physical window. It carries all but \(o(Y/\log X)\) of the positive lower-sieve principal term.

More precisely, keep both original packet bands, the fixed low phases, the zero-exception orientation sieve at level \(X^{1/100}\), and the good-gap bound \(\sum_{\ell\mid J}1/\ell\le C_0\). For
\[
X/(\log X)^{C_1}\le Y=o\!\left(X/(\log X)^2\right),
\qquad C_1>2,
\]
the empty-direction sector has signed remainder at most \(-cY/\log X\). This identifies the positive compensation needed from its complement. It does not bound the sign of the combined remainder.

### Uniform occupancy bound before the packet gates

Fix \(a\asymp R=\sqrt{X/49}\), and a \(b\)-interval \(B\) from the lower-sieve inner rectangle construction, with length \(\asymp Y/R\). Take an outer interval \(V^*\) containing the full physical \(v\)-pullback on the retained branch for every \(b\in B\). The endpoint derivatives give \(|V^*|\ll Y/R\). Call a \(b\)-value empty if there is no \(v\in V^*\) in the native low class satisfying \(bv\equiv J\bmod a\). Every empty direction has zero actual count for every packet and every sieve address in the inner rectangle.

For a sieve divisor \(d\le X^{1/100}\), restrict \(b\) to any address progression \(B_{b_0}\bmod Md\). Write \(N_b=\#B_{b_0}\) and \(N_v=\#\{v\in V^*:v\equiv v_*\bmod M\}\). The number of determinant hits there is at most
\[
\frac{N_bN_v}{a}+O_\epsilon(a^{1/2}X^\epsilon).
\]
To see the uniformity at shared primes, expand the \(v\)-congruence modulo \(a\). The zero \(v\)-frequency gives the displayed upper main term. For nonzero frequency \(s\), complete the \(b\)-sum and use the Kloosterman bound \(O_\epsilon(X^\epsilon\sqrt{a(s,a)})\). The \(b\)-progression need not have unit step. With \(g=(a,d)\), its Fourier \(\ell^1\) norm is \(O(gN_b+a\log a)\), and \(gN_b\ll a\). The \(v\)-step \(M\) is a unit, so its nonzero Fourier coefficients, weighted by \((s,a)^{1/2}\), sum to \(O_\epsilon(aX^\epsilon)\). This proves the error with no extra shared-prime loss. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

In particular, the fraction of each \(B_{b_0}\) outside the empty sector is at most
\[
\rho\ll_\epsilon Y/X+X^{-.24+\epsilon}.
\]
Here \(N_b\asymp Y/(RMd)\) uniformly over the level. This is an address-wise bound, so it can be used before summing signed sieve coefficients.

### Exact signed consequence

Let \(\mathcal M\) be the lower-sieve principal sum with all \(b\)-values. For every compatible address, its principal factor is
\[
N_bN_v^{\rm in}\,
\frac{\varphi(a)}{a^2}\frac{\varphi(pq)}{(pq)^2}
\frac{(a,d)}{\varphi((a,d))}.
\]
This remains the exact projection formula for a subset of the \(b\)-progression: the projected modes only use its cardinality in that address. Restricting to the empty sector therefore changes each nonnegative address principal factor by at most \(\rho\) times the full factor. This keeps the actual packet root and the full shared-modulus lift for every sieve address. [Shared-modulus orientation count, #1819](https://github.com/Samsen879/a303656/pull/1819/files).

The sum of the absolute principal factors with the lower-sieve coefficients is \(O_{C_0}(Y\log X)\). After summing addresses this follows from the packet reciprocal sum and \(\prod_{\ell\le z}(1+g_a(\ell))\ll_{C_0}\log z\), where \(g_a(\ell)\) is the joint bad density. Hence the principal sum \(\mathcal M_{\rm empty}\) on empty directions satisfies
\[
|\mathcal M-\mathcal M_{\rm empty}|
\ll_{C_0,\epsilon}
Y\log X\left(Y/X+X^{-.24+\epsilon}\right)
=o(Y/\log X).
\]
The full principal sum obeys \(\mathcal M\ge c_0Y/\log X\). On the empty sector the literal count is zero **for each** packet and sieve address. Thus its combined nonprincipal remainder is exactly \(-\mathcal M_{\rm empty}\le-(c_0-o(1))Y/\log X\).

The complementary directions carry only \(o(Y/\log X)\) of the principal sum. A lower bound from this sieve must therefore extract a **positive nonprincipal contribution of order \(Y/\log X\)** from those directions. Estimating the empty-direction remainder more accurately cannot supply that compensation. No Boolean lower bound follows from this decomposition alone.


### Replay

Run `python3 -I -B replay.py`. Compare #2021. Scoped proof candidate: the empty determinant sector cancels a main-order principal mass in short native windows; occupied directions therefore must carry the positive nonprincipal compensation. Exact original packet hit and adjacent empty direction replay. No claim about overall sign or Boolean lower bound.
