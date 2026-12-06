# Signed complementary-prime cancellation in a native common stationary band

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Work in the fixed angular interval 1/2 ≤ c/q ≤ 3/5, on compatible unit sheets only. This is an estimate for the displayed simultaneous (p,g,h)-class and interior completion band; it is not the unrestricted pointwise signed count.

I obtained a signed saving of \(X^{-7/3000+\xi}\) over the triangle bound for a common interior completion band on a family of \(\gg B/(\log X)^3\) native squarefree moduli. The cancellation comes from the **distinct complementary prime factors**. The bound holds at every original real start, separately for phases \(73\) and \(181\), with the literal \(H=CX^{2/3}\) and original smoothing.

### Complementary-factor estimate

Take \(q=pgr\) with distinct primes at scales
\[
p\asymp X^{7/125},\qquad g\asymp X^{21/100},\qquad
r\asymp R=X^{67/500},
\]
and require \(5B/4\le q\le63B/50\) and \(q\equiv1\bmod 216\cdot13^2\). For each \(p,g\), the fixed-progression prime theorem gives \(\gg R/\log X\) choices of \(r\). The three disjoint prime scales make the products distinct.

Fix \(p,g\) and a compatible CRT sheet of modulus \(216\cdot13^2\mid W\le X^{1/30}\), coprime to each \(q\) under consideration, with \(c=c_0+Wj\), \(b=b_0+Wt\). In a block of \(g\) consecutive critical harmonics \(h\asymp WB\sqrt X/H\), group the actual harmonics by \(A=h\bar r^2\bmod g\). For each \(A\ne0\) there is one \(h_r\) per \(r\). Retain \(p,r\nmid h_r\). Let \(E_r(\ell)\) be the exact completed coefficient at \(h_r,\ell\), including the paired endpoint weight.

Put \(L=X^{1/3}\). For either radial branch, let \(J\) be the common interior stationary band given by
\[
0.58\le \frac{|\ell|B}{h_*\sqrt Z}\le0.59 ,
\]
where \(h_*\) is the block start and \(\ell\) has the branch’s stationary sign. For arbitrary complex coefficients \(z_r\) independent of \(\ell\),
\[
\boxed{\displaystyle
\left|\sum_{\ell\in J}\sum_r z_r E_r(\ell)\right|
\ll_{C,\epsilon,\xi}\sqrt{BL}\,
\bigl(\|z\|_2+X^{-7/3000+\xi}\|z\|_1\bigr).}
\]
The \(z_r\) can carry the actual signed sheet coefficients and harmonic multipliers.

**Arithmetic.** At \(s\mid q\), the exact completion is a linear phase in \(\ell\) times \(K_s(\lambda_s\ell)\), where
\[
K_s(u)=\sum_{x\ne0}e_s(x+u/x),\qquad
\lambda_s=-24h_r\bar W^2\overline{(q/s)}^{\,2}.
\]
At \(g\), the parameter is the common nonzero value \(-24A\bar W^2\bar p^2\). Factor \(K_g/\sqrt g\) out of the signed \(r\)-sum before taking its squared norm. Weil bounds this common multiplier by \(2\).

For two distinct cofactors \(r,r'\), the normalized product of the \(r\)- and \(r'\)-factors has Fourier coefficients of modulus \(1/\sqrt{rr'}\) at the unit frequencies modulo \(rr'\), and zero elsewhere. Each unit frequency has exactly one inverse address by CRT. Completion on an interval of length at most \(rr'\), with any real linear twist, therefore costs \(O(R\log X)\). The product of the two normalized \(p\)-factors has Fourier \(\ell^1\) norm \(O(\sqrt p)\) by Parseval and Weil. Expanding it adds real linear twists and costs only that factor. The \(p\)-parameters may differ. [Pinned arithmetic local factors and CRT normalization #3698](https://github.com/Samsen879/a303656/blob/1da88e5889a54840fc080a2c2658b49d53179c68/analysis/gap24-shared-prime-kloosterman-balance/README.md)

**Physical weight.** Pair the two literal endpoints on each smoothing ray before completing in \(j\). On \(1/2\le c/q\le3/5\), the leading endpoint is \(\pm2\sqrt m(1+(c/q)^2)^{-1/2}\). Its slope brackets the stated band with a fixed margin, since \(h_r/h_*=1+o(1)\). Stationary phase gives the normalized endpoint coefficient on \(J\) as
\[
\frac{e(\Phi_r(\ell))a_r(\ell)}{W\sqrt L}
+O((WL)^{-1}),\qquad
|a_r|+WL|a'_r|\ll1,\qquad
|\Phi''_r|\ll (W^2L)^{-1}.
\]
These bounds hold after the four-disk average. Factoring the phase at \(Z\) leaves a bounded smooth amplitude because the ray displacements are \(O(H)\). Euler–Maclaurin of order 12 bounds the progression-to-integral error by \(O(q^{-1}+W^{-1}(WL/q)^{12})\). [Pinned literal endpoints and smoothing](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

Split \(J\) into \(O(\sqrt L)\) intervals of length \(O(W\sqrt L)<rr'\). Removing the tangent to \(\Phi_r-\Phi_{r'}\) leaves bounded variation on each interval. The arithmetic bound then gives a normalized off-diagonal correlation of size
\[
O\!\left(\frac{R\sqrt p\log X}{W\sqrt L}+L^{-1/2}\right)
=O_\xi(X^{-7/1500+\xi}).
\]
The diagonal is \(O(1)\). Cauchy–Schwarz over the finite completion band gives the boxed **pointwise** estimate. No average over starts is used.

The exact floor and ceiling formulas retain their half-atom corrections at integer endpoints. At either literal level, the number of matrices is bounded by \(r_2(4m)r_2(4m+96)\ll_\xi X^\xi\). With the original coefficient envelope, the equality terms cost \(O_\xi(a_vX^\xi)\), uniformly on every smoothing ray. The estimate covers the stated interior band and unit harmonic groups. Summing its bound over all \(p,g\) and harmonic groups by the triangle inequality still leaves an exponent above \(2/3\). [Pinned atom and coefficient envelope](https://github.com/Samsen879/a303656/blob/6524857b9a69ac336f031cb02d6ed7af19c6b774/analysis/gap24-positive-cumulative-shell-envelope/README.md)



### Normalization and exact controls

In the general unit sheet write `c=c0+Wj,b=b0+Wt`. Modulo each s|q the Kloosterman factor is multiplied by the literal scalar e_s(−bar(W)bar(q/s)(h b0+ell c0)). Thus even at shared g, the scalar may vary with r; its contribution is a real linear twist in ell and can remain in the r-weight. The common K_g itself factors out exactly. Unit-sheet status is essential for the displayed inverses and is assumed throughout this package. The main-term diagonal of the normalized vector is O(1) by Weil, since the band has length comparable to WL and the stationary weight has size 1/(W sqrt(L)). Cauchy–Schwarz at this length recovers the stated sqrt(BL) prefactor. For the Euler–Maclaurin bound, at W≤X^(1/30) the power WL/q is O(X^(-1/30)), so the order-12 term is smaller than 1/(WL) and the normalized boundary term q^(-1) is no larger. The stationary phase tangent removal has O(1) variation on length W sqrt(L); the explicit linear CRT constants can be absorbed into the same twist. The large native unit family may already be obtained at W=M; the estimate for larger W only applies on those q/sheets satisfying the unit hypothesis. The common small harmonic multiplier is fixed positive, not a function shrinking with X.

Run `python3 -I -B replay.py | cmp - replay.out`. The exact verifier controls the flat complementary-pair spectrum, the actual CRT factors and band slopes, and literal equality atoms in both original phases and radial branches. It does not simulate the asymptotic estimate or sum over unproved nonunit sheets.
