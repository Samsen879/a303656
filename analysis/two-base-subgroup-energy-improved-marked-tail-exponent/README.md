# Subgroup energy improves the asymptotic marked-prime packing exponent

**Subgroup additive energy gives a power saving on the full marked-prime count.** For the actual \(3/5\) orbit collision probability \(\rho_p\) and \(D_p=\max(k_3(p),1/\rho_p)\), I obtain
\[
\boxed{\displaystyle
\sum_{\substack{p>5\\pD_p\le H}}\log p
\ll H^{13/23}(\log(2H))^{41/115}.}
\]
This replaces the \(H^{3/5}\) bound and covers both branches of the previous split at \(D_p=p/1024\). Under a log-modulus budget \(B\), it gives a marked tail of
\[
O\!\left(B^{-10/13}(\log(2B))^{41/65}\right)
\]
with the **full mixed-cofactor weight**. I did not certify a new finite onset.

### From subgroup energy to the marked count

For a multiplicative subgroup \(G\subset\mathbb F_p^\times\), write \(n=|G|\) and let \(\mathcal E(G)=E^+(G)/n^4\) be its normalized additive energy. Shkredov’s Theorem 8, equation (16), gives two bounds for \(n\le p^{2/3}\):
\[
\mathcal E(G)\ll
\min\left\{
 n^{-20/13}(\log(2n))^{41/65},\
 n^{-1}p^{-1/3}\log(2n)+p^{1/26}n^{-21/13}(\log(2n))^{8/13}
\right\}.
\]
Use the first bound for \(n\le\sqrt p\). For \(\sqrt p<n\le p^{2/3}\), the second gives \(O(p^{-10/13}(\log(2p))^{41/65})\). Its first term is at most \(p^{-5/6}\log(2p)\), which is smaller at that scale. For \(n>p^{2/3}\), the Gauss-sum bound on the nonzero Fourier coefficients of the uniform subgroup measure gives \(\mathcal E(G)\le 1/p+p/n^3\le2/p\). Thus, uniformly over all subgroup sizes,
\[
\mathcal E(G)\ll
\min(n,\sqrt p)^{-20/13}(\log(2p))^{41/65}.
\]
[Shkredov, *On exponential sums over multiplicative subgroups of medium size*, Theorem 8](https://arxiv.org/pdf/1311.5726)

Take \(G_3=\langle3\rangle\) and \(G_5=\langle5\rangle\). Fourier Cauchy–Schwarz on the **same additive frequency** gives
\[
\rho_p=\|\mu_{G_3}*\mu_{G_5}\|_2^2
\le\sqrt{\mathcal E(G_3)\mathcal E(G_5)}.
\]
No independence of additive Fourier magnitudes is needed.

Now put \(P=H^{13/23}(\log(2H))^{41/115}\). Primes \(p\le P\) have log mass \(O(P)\). Primes with either \(k_3(p)\le\sqrt P\) or \(k_5(p)\le\sqrt P\) also have log mass \(O(P)\), by taking the products of \(3^j-1\) and \(5^j-1\) up to \(\sqrt P\). On the complement, both \(\min(k_i(p),\sqrt p)\) exceed \(\sqrt P\). Since \(pD_p\le H\) implies \(p\le H\) and \(p\le H\rho_p\),
\[
p\ll H(\log(2H))^{41/65}P^{-10/13}=P.
\]
The complementary log mass is therefore \(O(P)\) as well. This is where subgroup energy improves the packing exponent.

### Whole-cofactor selection and scope

The exact selection price is \(h_p=(p-1)\log p/I(D_p)\). The frozen whole-cofactor bound on \(I\), together with \(D_p\le p\), gives \(h_p\gg pD_p\) uniformly for \(p>5\). The improved count therefore holds in the **exact price coordinate** too. Selecting primes up to price
\[
h\asymp B^{23/13}(\log(2B))^{-41/65}
\]
with a sufficiently small fixed prefactor costs at most \(B\). Abel summation bounds the residual by \(O(B/h)\), giving the claimed \(B^{-10/13}\) tail. The summand remains \(I(D_p)/(p-1)\), so the argument does not discard mixed odd cofactors. [Whole-cofactor input](https://github.com/Samsen879/a303656/pull/2057/files)

The reference modulus can retain both LCM factors with \(Z\asymp B\) and \(W=\lfloor Z^{4/5}\rfloor\). The missing-valuation charges \(5/W+5/(4Z)\) are smaller than the new marked tail. The extra primes charge \(O(1/\log Z)\) to the log Euler product, and the log modulus can still stay below the existing lattice limit with a fixed margin. This improves the **marked tail**. The separately paid signed mixed error in the physical transfer remains of square-root size in the current bounds. An explicit subgroup-energy constant and a complete rational gate are still needed to lower the certified finite onset. [Physical finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files)

For exact controls, the table gives the two unnormalized self-energies and the unnormalized mixed collision count, obtained by enumerating the literal subgroup sums. The three rows exercise the transition at \(\sqrt p\), the middle range, and the large-subgroup range.

| \(p\) | \(k_3,k_5\) | \(E^+(G_3),E^+(G_5)\) | Mixed count | \(\rho_p\) |
|---:|---:|---:|---:|---:|
| 13 | \(3,4\) | \(15,36\) | 18 | \(1/8\) |
| 271 | \(30,27\) | \(5610,3051\) | 3072 | \(256/54675\) |
| 43 | \(42,42\) | \(72366,72366\) | 72366 | \(1723/74088\) |

`python3 -I -B verify.py` verifies the literal subgroup controls and exact exponent algebra. The inherited Theorem 8 (equation 16) is used as stated with its implied constant, not silently interpreted as an explicit numerical constant. This is a genuine improvement to the marked-prime tail only, not a new finite onset or zero-rate theorem.