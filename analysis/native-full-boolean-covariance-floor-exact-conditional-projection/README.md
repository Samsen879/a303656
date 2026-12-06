# An exact physical covariance floor on the full native fiber

**The signed covariance on the full native fiber has a positive leading floor.** On the frozen eight-row address below, its normalized liminf is at least **0.04787791972174049**. The floor persists when all admissible labels are retained. It comes from the first-moment profile on the three omitted primes \(43,59,127\). Their prime-square reads capture all of their leading first-moment variation, even if one conditions at higher fixed depths.

### Exact first-moment projection

Let \(B\) count true two-square hits in a fixed physical cell \(n\equiv a\bmod M\), and put \(\mu=\mathbb E_a B\). Use the full retained label fiber in the below-\(\sqrt X\) box and the same near-linear windows. Every retained shift \(s\) has \(a-s\) coprime to \(M\) and \(1\bmod4\).

For an omitted inert \(q\nmid M\), suppose all retained shifts equal \(s_0\bmod q\). To leading order, the conditional mean divided by \(\mu\) is
\[
\begin{cases}
1/q,&n\equiv s_0\bmod q,\\
1+1/q,&n\not\equiv s_0\bmod q.
\end{cases}
\]
For the divisible class, a true norm divisible by \(q\) must be divisible by \(q^2\), and dividing by \(q^2\) preserves normhood. This reduces the interval count by \(q^2\), whereas the physical class reduces the denominator by \(q\).

Here the analytic input is only a fixed-modulus one-point asymptotic. If \(F_\chi\) is the Dirichlet series of the two-square indicator twisted by \(\chi\bmod M\), its Euler factors give
\[
F_\chi(z)^2
 =L(z,\chi)L(z,\chi\chi_4)
   \prod_{p\equiv3(4)}(1-\chi(p)^2p^{-2z})^{-1}.
\]
Only the principal character and the character induced by \(\chi_4\) have a half-order singularity at \(1\), and they coincide on the supported integers. Fixed-modulus Selberg–Delange therefore gives the same leading coefficient in every reduced class \(1\bmod4\). Using enough terms before subtracting endpoints gives relative \(O(1/\log X)\) in the near-linear windows, also after division by a fixed square. For unit classes at \(q\), the extra Euler factor \(1-q^{-2}\) and the physical-to-reduced-class factor \(q/(q-1)\) give \(1+1/q\). [Delange, asymptotic expansions for multiplicative functions](https://doi.org/10.4064/aa-19-2-105-146)

At depth two, let \(\pi_\ell\) be the limiting fraction of retained labels with shift \(s_0+q\ell\bmod q^2\). On the aligned child \(n\equiv s_0+q\ell\bmod q^2\), the conditional mean ratio is \(\pi_\ell\). The matched labels contribute at their original per-cell leading rate after division by \(q^2\), and every other label has valuation one. Consequently the second moment of the normalized conditional mean at this prime is
\[
P_q
=1+\frac{q-1}{q^2}
 +\frac1{q^2}\sum_{\ell\bmod q}(\pi_\ell-1/q)^2.
\]
The last term is a signed covariance contribution from the actual next-digit imbalance.

### Native full fiber and arithmetic control

Take the physical cell of \(n_0=1339546211\) modulo the original five-row modulus times the eight visible primes. Use \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\), and retain **every** label passing the visible unit reads. The visible pairs \((431,43),(827,59),(2287,127)\) each give a separate \(q\times q\) index factor, by CRT in the exponent indices. The other five visible rows read only the index factors modulo \(9\). Thus the three hidden shift-digit distributions factor in the limiting label box, and the physical residue frequencies factor by a separate CRT on \(n\).

| Visible \(p\) | Omitted \(q\) | \(n_0\bmod p\) | Retained counts across the \(q\) next digits |
|---:|---:|---:|---|
| 431 | 43 | 366 | \(4\) digits of size \(42\), \(39\) of size \(43\) |
| 827 | 59 | 556 | \(5\) digits of size \(58\), \(54\) of size \(59\) |
| 2287 | 127 | 2284 | \(7\) digits of size \(126\), \(120\) of size \(127\) |

All the buckets are nonempty. At each \(q\), \(v_q(3^L-1)=1\). Within a fixed \((x,y)\bmod q\) bucket, varying \(x\) by multiples of \(q\) makes the higher shift digits equidistribute over all lifts of its shift modulo \(q^2\). This is the order \(q^{e-1}\) of \(3^L\bmod q^e\). The visible fiber tests are constant on those lifts. Hence, at any higher **fixed** physical depth, averaging the one-point count over the higher shift digits recovers the same leading mean as at depth two. This establishes saturation of the leading first-moment projection for these three primes.

Run `python3 -I -B verify.py`. This additionally reconstructs the leading mean at every physical q² residue and verifies the second moment directly against the closed formula.

### What remains for a zero-rate bound

Let \(\mathcal F\) read these three prime squares and put \(P=\prod_q P_q\). The total variance identity gives
\[
\frac{\mathbb E_a(B)_2-\mu^2}{\mu^2}
 = P-1 + \frac{\mathbb E_a\operatorname{Var}(B\mid\mathcal F)}{\mu^2}
   -\frac1\mu + O(1/\log X).
\]
Already the three reads modulo \(q\) alone give the floor \(4970311894/103812195601\). The prime-square profile gives the slightly larger exact value in the replay. Thus an unadjusted average pair bound with leading term \(\mu^2\) is false on this full fiber.

The useful target is now **an upper bound with leading term \(P\mu^2\)**. All the conditional mean ratios in this native cell are bounded below by a positive constant. If the excess of \(\mathbb E_a(B)_2/\mu^2\) over \(P\) can be bounded above by \(O((\log X)^{-\delta})\), conditional Cauchy–Schwarz gives zero probability
\[
O\!\left((\log X)^{-\delta}+(\log X)^{-1}+\mu^{-1}\right).
\]
The present calculation identifies the exact component to remove. I have no bound of the required size for the remaining conditional variance, so it establishes a covariance obstruction and a corrected target for the pair estimate, rather than a decay rate.

This is unweighted counting on the full fiber of the literal physical cell, not independent representation counts. The earlier uniform positive-fraction theorem is #2084. The quoted positive leading covariance floor identifies the main term that must be removed; no excess covariance bound or true zero-rate decay is asserted.