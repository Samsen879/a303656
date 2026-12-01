# Limiting true-norm conditional-mean martingale with a shared-order L² tail

**The limiting Euler conditional-mean martingale converges in \(L^2\) on the native full fiber.** Its squared \(L^2\) tail after primes up to \(Z\) is
\[
O_{\mathrm{chart}}\!\left(\sqrt{\frac{\log(2Z)}{Z}}\right).
\]
The proof keeps the shared exponent periods. There is also a finite-box version with explicit error terms. The limit cannot be taken uniformly over arbitrarily many primes at a fixed label box: for every finite box the corresponding Euler martingale eventually vanishes almost surely, while its second moment diverges.

### The martingale and the exact kernel

Use the native chart \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\), and the full label fiber of a fixed visible address. Let \(\lambda\) be Haar measure on the two profinite exponent indices, restricted and normalized on the visible unit tests. This is the limit of uniform counting in the native growing exponent box. At each omitted inert \(p\), write \(s_p(\xi)\) for the shift of a label index \(\xi\) in \(\mathbb Z_p\). The visible tests and all these shift maps use the **same** index \(\xi\).

Let \(n_p\) have physical Haar measure on \(\mathbb Z_p\) at the omitted primes. For fixed finite depths this is the limiting residue mass of the actual integers in the visible cell, by CRT. Define
\[
f_p(z)=(1+1/p)\mathbf1_{\{v_p(z)\ {\rm even}\}},\qquad
H_Z(n)=\int\prod_{\substack{p\le Z\\p\ {\rm omitted\ inert}}}
 f_p(n_p-s_p(\xi))\,d\lambda(\xi).
\]
The value at \(z=0\) is immaterial. Since \(\int f_p=1\), \(H_Z\) is a nonnegative mean-one martingale. At a finite depth \(e\), replace \(f_p\) by its conditional mean modulo \(p^e\). On the zero residue its value is \(1\) if \(e\) is even and \(1/p\) if \(e\) is odd. At nonzero residues the exact valuation decides the read. These are precisely the leading one-point factors for **true** norms, by the fixed-modulus one-point calculation from the preceding step. Thus a fixed finite-depth projection is the limit of the normalized physical conditional means, with no assumption about pair correlations.

For two shifts with difference \(\Delta\), the exact kernel is
\[
\int_{\mathbb Z_p} f_p(z)f_p(z+\Delta)\,dz
=(1-p^{-2})\sum_{j=0}^{v_p(\Delta)}p^{-j}.
\]
Below depth \(v_p(\Delta)\) the two valuations agree. On the remaining common residue class, divide out \(p^{v_p(\Delta)}\). The resulting pair has unit difference. If the removed valuation was odd, both residual valuations would have to be odd, which is impossible. If it was even, the two odd-valuation events are disjoint and have mass \(1/(p+1)\) each. Summing the shells gives the formula, including \(1+1/p\) on the diagonal.

### Uniform \(L^2\) tail

Put \(b=3^L\). Expanding the kernel product gives
\[
\mathbb E H_Z^2
=\prod_{p\le Z}(1-p^{-2})
 \sum_{\substack{d\ge1\\p\mid d\Rightarrow p\le Z}}
 \frac{\Pr_{\xi,\xi'\sim\lambda}(d\mid s(\xi)-s(\xi'))}{d},
\]
where both prime restrictions are to the omitted inert primes. Before the visible selection, fixing three of the four indices in a label pair leaves at most one class modulo \(\operatorname{ord}_d(b)\) for the fourth. Restriction to the fixed positive-density visible fiber therefore gives
\[
\Pr_\lambda(d\mid\Delta)\ll_{\mathrm{chart}}\frac1{\operatorname{ord}_d(b)}.
\]

For \(W\ge Z\), martingale orthogonality expresses \(\|H_W-H_Z\|_2^2\) as the difference of the second moments. The product prefactor decreases, so it suffices to bound the newly admitted divisor terms. For \(\operatorname{ord}_d(b)\le T\), all \(d\) divide \(D_T=\prod_{j\le T}(b^j-1)\), with \(\log D_T=O_L(T^2)\). The reciprocal divisor sum of \(D_T\) is \(O_L(\log(2T))\), by splitting its prime divisors at \(\log(3D_T)\). The sub-sum over divisors with a prime factor exceeding \(Z\) is bounded further by multiplying by
\[
\min\!\left(1,\sum_{\substack{p\mid D_T\\p>Z}}\frac1p\right)
\ll_L \min\!\left(1,\frac{T^2}{Z\log Z}\right).
\]
The latter bound uses the log-size of \(D_T\). Dyadic summation over orders, splitting at \(\sqrt{Z\log Z}\), gives the stated squared \(L^2\) tail, uniformly in \(W\). In particular \(H_\infty\) exists in \(L^2\), has mean one, and
\[
\Pr(H_\infty\le u/2)\le
\Pr(H_Z\le u)+O_{\mathrm{chart}}\!\left(u^{-2}\sqrt{\frac{\log(2Z)}Z}\right).
\]
This transfers a lower-tail estimate for the projected profile if one is available. It does not establish that the limiting profile is positive almost surely.

### Finite-box and physical-address scopes

For the empirical measure on the \(K\asymp_{\mathrm{chart}}(\log X)^2\) literal retained labels, the same argument gives the squared tail between two **finite** cutoffs \(Z\le W\) as
\[
\ll_{\mathrm{chart}}
 \sqrt{\frac{\log(2Z)}Z}
 +\frac{\log\log X}{\log X}
 +\frac{\sqrt{\log(2W)}}K .
\]
Indeed, the finite exponent count adds \(O(1/\log X)\) to the order bound. On off-diagonal pairs its reciprocal divisor cost is \(O(\log\log X)\), since the product of the nonzero differences has log-size \(O((\log X)^5)\). The last term is the diagonal \(\prod_{p\le W}(1+1/p)/K\). At fixed \(K\) it diverges, and all kernels are nonnegative so it cannot be canceled. In the opposite direction, for any one fixed label the independent physical odd-valuation events have divergent total probability. Almost surely each label of a finite box is therefore killed at some finite prime. This gives the failure of interchanging the infinite-prime limit and the growing-label limit.

The limiting profile can also be approximated at finite physical moduli. Taking \(p^{e_p}\ge Z^4\) with each \(e_p\) minimal, the depth-truncation squared error is
\[
\ll \sqrt{\log(2Z)}\sum_{p\le Z}p^{-e_p}.
\]
For a single label, projection changes a local factor only on the residue zero modulo \(p^{e_p}\); independence of the physical coordinates and Jensen over labels give the bound. The resulting modulus \(Q=\prod p^{e_p}\) has \(\log Q=O(Z)\). In particular \(Z\asymp\log\log X\) gives a polylogarithmic modulus. CRT transfers the **profile’s residue averages** to a literal visible-cell window, with residue-distribution error \(O(MQ/Y)\) for visible modulus \(M\). Identifying this growing projection with the actual normalized conditional means still needs a uniform one-point asymptotic. Bounding the remaining true-pair excess is a separate input. The profile tail supplies neither input by itself.

This exact replay checks the kernel at valuations \(0,1,2\) using literal retained shifts from the same native address. It also checks the finite-depth means on the physical residues.

Run `python3 -I -B verify.py`. It checks the normalized physical kernels at the three literal valuations and consistency of exact small-prime depth projections.

The complete Euler projection is a limit of the leading one-point profiles, not the full Boolean variable. Its proved L² bound does not give a lower-tail theorem or a signed second-moment remainder. The finite-box error, exact kernel and noncommuting limits are included to keep the physical scopes distinct.