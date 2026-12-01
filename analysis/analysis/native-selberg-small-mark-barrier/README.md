# Prove the native Selberg small-mark barrier at the original cutoff

Bounds the total original-cutoff Selberg weight supported on all subpolynomial inert marks by o(T/log X), uniformly at literal hard endpoints and after extracting genuine square strata. Sharp polylog order is witnessed by actual odd valuations. A main-order deduction must access polynomial marks or another inequality. Root exact fixtures passed; independent proof queued.

At the original cutoff \(D=\lfloor\sqrt T/(\log X)^5\rfloor\), I proved that **all subpolynomial inert-prime marks together carry \(o(T/\log X)\) of the Selberg square**, in the native pair-kernel normalization. The bound holds on the actual hard window, and it survives summation over the square strata used for true \(b_2\). It rules out a main-order covariance improvement from a deduction supported entirely on such marks, regardless of how their overlaps are combined.

For polylogarithmic marks this obstruction is sharp in order. Actual odd-valuation witnesses already carry weight of order \(T\log\log X/(\log X)^2\). They are genuine two-square obstructions.

### Bound at the original cutoff

Use the [original native label rectangles](https://github.com/Samsen879/a303656/pull/1819) and the \(71/179\bmod216\) cells, including their \(n\equiv0\bmod7\) refinements. For a pair \(s\ne t\), put \(h=t-s\) and \(L=\log X\). Let \(T\) count the literal physical targets in \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\). Write \(\Lambda_D\) for the optimal Selberg polynomial for the two inert-free remainders, and \(\mathcal C_\kappa(h)\) for the native pair kernel.

Let \(E_z\) be the event that an available inert prime \(p\le z\) divides at least one of \(n-s,n-t\). Uniformly for \(2\le z\le X^{1/4}\),
\[
 \sum_{n\in I\cap C}\Lambda_D(n)^2\mathbf1_{E_z(n)}
 \ \ll\ \mathcal C_\kappa(h)\,T\,\frac{\log(2z)}{L^2}.
 \tag{1}
\]
Thus any \(z=X^{o(1)}\) pays \(o(1)\) in the normalized pair moment. For \(z=L^2\), even the smaller event
\[
 E'_z=\{\exists p\equiv3(4),\ L^{3/2}<p\le L^2,\ v_p(n-s)=1\}
\]
has weight \(\asymp\mathcal C_\kappa(h)T\log L/L^2\). In contrast, \(E_z\) includes even valuations that can occur on true \(b_2\) hits.

**Proof of (1).** For each available inert prime, let \(I_p=\mathbf1_{p\mid(n-s)(n-t)}\), \(g_p=(2-\mathbf1_{p\mid h})/p\), \(w_p=g_p/(1-g_p)\), and \(Z_p=(g_p-I_p)/(1-g_p)\). Use the squarefree products \(w_d,Z_d\), and \(G(J)=\sum_{d\le J}w_d\). In complete-period inner products the \(Z_d\) are orthogonal with squared norms \(w_d\), and \(\Lambda_J=G(J)^{-1}\sum_{d\le J}Z_d\). Two exact consequences are
\[
 \mathbb E_{\rm CRT}(\Lambda_D-\Lambda_J)^2
       =G(J)^{-1}-G(D)^{-1}\quad(J\le D),
\]
and
\[
 \mathbb E_{\rm CRT} I_p\Lambda_J^2
       =\frac{g_p}{G(J)^2}\big[G_p(J)-G_p(J/p)\big].
 \tag{2}
\]
Here \(G_p\) omits \(p\). In the second identity, setting \(Z_p=-1\) cancels every term in the conditional polynomial with conductor at most \(J/p\).

Use \(J=\lfloor D/\sqrt z\rfloor\) as an auxiliary polynomial. The denominator expansion at polynomial arguments is \(G(U)=A_h\log U+B_h+o(A_h)\), with \(A_h^{-1}=\pi\mathcal C_\kappa(h)/4\). It holds uniformly for the moving \(h\) and with an additional omitted prime. To check the uniformity, convolve the fixed Selberg–Delange expansion with the local coefficient ratios at primes dividing \(h\) and at the omitted primes. The absolute ratio series tilted by \(d^{1/\log L}\) has mass \((\log L)^{O(1)}\), by splitting the primes at \(L^2\) and using \(\log|h|\le L\) above the split. Truncating this convolution at \(\sqrt U\) makes the tail smaller than any fixed inverse power of \(L\). The expansion with an intercept is useful here because (2) takes a difference on a logarithmic interval. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

The CRT sum of the marked \(\Lambda_J^2\) moments is \(O(TA_h^{-1}\log(2z)/L^2)\), using \(\sum_{p\le z} g_p\log p\ll\log(2z)\). The **physical** error is \(O(zJ^2L^2)\). Indeed, expand the two divisor sums, use \(|\lambda_d|\le1\), and count each compatible root by the difference of the two literal floors. The fixed mark contributes at most two specified roots. The bound \(\sum_{d\le J}2^{\omega(d)}\ll J\log(2J)\) pays the remaining root counts. Since \(zJ^2\le D^2\), this error is only \(O(TL^{-8})\). The nested-square identity has the same \(O(D^2L^2)\) physical error, and its main term is \(O(TA_h^{-1}\log(2z)/L^2)\). Finally apply
\[
 \mathbf1_{E_z}\Lambda_D^2
 \le 2\mathbf1_{E_z}\Lambda_J^2+2(\Lambda_D-\Lambda_J)^2.
\]
This returns the estimate to the **original** \(\Lambda_D\); it does not compare a reduced-cutoff density bound with the old one.

For the matching lower order on \(E'_z\), let \(N\) count the left-axis valuation-one marks in \((L^{3/2},L^2]\), omitting primes dividing \(h\). Equation (2) applies with the literal address density \(p^{-1}-p^{-2}\), since the polynomial sees only \(p\mid n-s\). It gives
\[
 \sum_I \Lambda_D^2 N\asymp T A_h^{-1}\log L/L^2.
\]
The omitted primes cost at most \(\sum_{p\mid h,\ p>L^{3/2}}(\log p)/p\le L^{-1/2}\). On a double-mark address for distinct \(p,q\), the conditional polynomial has at most two nonzero conductor bands, each of logarithmic width \(\log\min(p,q)\), by inserting \(Z_p=Z_q=-1\). Its conditional energy is \(O(A_h\log\min(p,q)/G(D)^2)\). The address density is at most \(1/(pq)\), and the reciprocal prime sum over this band is bounded. Expanding \(v_p=1\) as the difference of the \(p\) and \(p^2\) addresses costs only a fixed number of floor terms. The summed endpoint error for the second mark moment is \(O(D^2L^6)=O(TL^{-4})\). Hence \(\sum_I\Lambda_D^2N^2\ll TA_h^{-1}\log L/L^2\), and weighted Cauchy–Schwarz gives the lower bound on \(\{N>0\}\).

### Consequence for true \(b_2\)

After extracting actual inert squares \(u^2,v^2\), apply (1) to the two quotient forms on every compatible exact-valuation class for \(u,v\le L^B\), for fixed \(B\). Use each class’s original cutoff \(\lfloor\sqrt{T'}/L^5\rfloor\). The available primes exclude those dividing the class modulus. At all remaining primes the root count is still \(2-\mathbf1_{p\mid h}\). The denominator expansion and the floor estimates above are uniform for these polylogarithmic class moduli.

Summing (1) over the retained classes costs only a bounded multiple of its original pair budget. The compatible lattice density is at most \((u,v)^2/(u^2v^2)\), and omitting primes dividing \(uv\) costs at most \(\prod_{p\mid uv}(1-2/p)^{-1}\). Their joint sum converges by Euler factors \(1+O(p^{-2})\). The true \(b_2\) count omitted by the square truncation is \(o(T/L)\) for sufficiently large fixed \(B\), by direct square-multiple counting.

Thus a deduction supported entirely on **subpolynomial marks of either quotient**, even across all retained square strata, cannot change the leading \(\pi/2\) in the current true-\(b_2\) upper bound. The conclusion is about the weight available to this class of deductions. It supplies neither a sign for the full post-projection covariance nor a new exception bound.

### Exact replay

This JavaScript checks the nested norm and single-hit identities with integer arithmetic, then checks the single-hit collapse on both literal native windows. The last column counts actual odd valuations on the left remainder.

Run `node check.js` in this directory.

Executed output:

```text
71 4096 215 203
179 4096 216 205
```
