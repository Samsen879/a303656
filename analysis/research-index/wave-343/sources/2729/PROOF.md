The fresh-gate interactions can be charged once each. For the frozen signed test, I obtained an orthogonal martingale expansion whose residual has squared norm **below \(5.4\cdot10^{-8}\)**. Against the frozen modular Gaussian difference on \(2^{290\,000\,000}\le X\le2^{293\,000\,000}\), its absolute payment is **below \(1/9500\)** before the factor of two in the signed ledger. The other terms in the expansion still require their own signed evaluation.

### Disjoint accounting

Condition on the original low target address. Write \(g=\phi(1-\gamma Y)\) for the frozen signed score, with \(Y\) the mass of surviving labels and \(\phi\) the original clipped or affine branch. Order the fresh primes \(p_1,\ldots,p_m\). Let \(\mathcal F_j\) add their first \(j\) target coordinates to the low history, and let \(\Delta_j\) be the difference of successive conditional expectations. For \(V=ab(J-H)\),
\[
\mathbb E_Q[V(g-\mathbb E[g\mid\mathcal F_0])]
=\sum_j\mathbb E_Q[(\Delta_j V)(\Delta_j g)].
\]
This works with the full \(Q\). Conditional expectation integrates the unused prime-power digits of \(V\), while \(g\) reads the fresh gates modulo \(p_j\). [Frozen signed test and transfer](<pinned/SIGNED_BONFERRONI_TRANSFER.md>)

Summing full single-anchor terms would count a mixed component supported on a gate set \(D\) exactly \(|D|\) times. Indeed, holding all other coordinates fixed and centering at \(p\) retains every orthogonal product component whose support contains \(p\). The martingale increment retains only the components for which \(p_j\) is the **last** gate. An existing single-anchor clipping fit can be inserted by conditionally averaging its centered fit and its residual into \(\mathcal F_j\). Its residual bound remains valid by contraction.

### Joint residual bound

At step \(j\), let \(S_j\) be the label mass surviving all gates except \(p_j\), and \(A_{j,t}\) the part of that mass whose shift is \(t\bmod p_j\). Both use the actual future targets. Write \(\bar A_{j,t}=\mathbb E_{>j} A_{j,t}\) for the conditional mean over those targets, with the past fixed. Let \(P_{p_j}\) center in \(t\), and define
\[
U_j=P_{p_j}\mathbb E_{>j}
       \phi(1-\gamma S_j+\gamma\bar A_{j,t}),\qquad
\epsilon_j=\Delta_j g-U_j.
\]
The predictor preserves the **future scalar \(S_j\) inside the hinge**. Jensen and the Lipschitz bound for \(\phi\) give
\[
\mathbb E[\epsilon_j^2\mid\mathcal F_{j-1}]
 \le \frac{\gamma^2}{p_j}\sum_t
           \operatorname{Var}_{>j}(A_{j,t}).
\]
Thus the error only pays for the variation in anchor-residue mass. In particular, the last gate has zero error.

For an ordered pair of labels \(i,k\), let \(K_{<j}(i,k)\) and \(K_{>j}(i,k)\) be the products of the exact pair-survival factors over the past and future gates. Write \(c_{>j}=\prod_{r>j}(1-1/p_r)\). Averaging the variance on the right over the past gives the exact sum
\[
\sum_{i,k}\lambda_i\lambda_k
 \mathbf1_{p_j\mid\sigma_i-\sigma_k}
 K_{<j}(i,k)\bigl(K_{>j}(i,k)-c_{>j}^{\,2}\bigr).
\]
This retains the signs and includes distinct exponent pairs with equal integer shifts. For an upper bound, use
\[
K_{>j}(i,k)-c_{>j}^{\,2}
 \le c_{>j}\sum_{\substack{r>j\\p_r\mid\sigma_i-\sigma_k}}\frac1{p_r}.
\]
This follows by discarding the factors below one in \(K_{>j}/c_{>j}^2\) and applying the union bound to the remaining reciprocal product.

Set
\[
H(p,r)=\max\!\left(
\operatorname{lcm}(\operatorname{ord}_p9,\operatorname{ord}_r9),\
\operatorname{lcm}(\operatorname{ord}_p5^{18},\operatorname{ord}_r5^{18})
\right).
\]
The ordered-label posterior bound from the preceding result gives \(\mathbb E[\gamma^2\mathcal C_\lambda(\{p,r\})]\le300/(49H(p,r))\). It uses the original survival mask before averaging and the frozen inverse moment. Since the \(\epsilon_j\) are martingale differences, this proves
\[
\boxed{\quad
\left\|\sum_j\epsilon_j\right\|_2^2
\le \frac{300}{49}\sum_{j<r}\frac{1}{p_jp_rH(p_j,p_r)}.
\quad}
\]
Each unordered prime pair appears once in this payment. [Frozen inverse-moment input](<pinned/ADAPTIVE_SOFT_SQUARE_PROOF.md>)

### Summing the LCM bound

Put \(Z=2^{26}\), \(B=1/50\), and \(K=11/(90Z)\). The frozen fresh primes have reciprocal mass below \(B\). For an odd order \(a\), the primes \(p>Z\) with \(\operatorname{ord}_p9=a\) divide \(9^a-1\), so their reciprocal mass is at most \(Ka\). Here \(\log Z>18\) and \(\log9<11/5\).

For a fixed odd common LCM \(n\), the sum of \(ab\) over ordered divisors \(a,b\) with \(\operatorname{lcm}(a,b)=n\) is multiplicative. At a prime power \(\ell^e\) its factor is
\[
\ell^{2e}+2\ell^e\sum_{h<e}\ell^h
 \le \ell^{2e}\bigl(1+2/(\ell-1)\bigr).
\]
Expanding the product and summing over \(n\le t\) costs at most
\[
t^3\prod_{\ell\ge3,\ \ell\ {\rm prime}}
       \left(1+\frac2{\ell(\ell-1)}\right)<3t^3.
\]
The product is at most \(e\) by the telescoping sum over all integers \(\ell\ge3\). Consequently the unordered reciprocal pair mass with \(H(p,r)\le t\) is bounded by \(\min(B^2/2,(3/2)K^2t^3)\). Integrating against \(dt/t^2\) gives
\[
\sum_{p<r}\frac1{prH(p,r)}
\le \frac32\bigl((3/2)K^2\bigr)^{1/3}(B^2/2)^{2/3}.
\]
The pair series even converges over all inert primes. For orders at most \(t\), primes above \(t^3\) have reciprocal mass below one by the product bound for \(\prod_{a\le t}(9^a-1)\). The primes below \(t^3\) cost at most \(1+3\log t\) by the harmonic sum. Squaring this layer bound gives an integrable tail.

Cubing the frozen finite bound verifies \(\|\sum_j\epsilon_j\|_2^2<54/10^9\). Then \(\|V\|_Q^2<0.204\) gives the stated \(1/9500\) payment. Both comparisons are rational. [Frozen modular raw-square allowance](<pinned/SIGNED_BONFERRONI_CAP.md>)

### Exact native control

At \(X=457/4\), the literal \(4\times3\) exponent rectangle contains two copies of shift \(28\). Use gates \(19,7\), phase \((0,0)\), and the specified clipped control \(\gamma=61/50\). With the literal Gaussian \(J\) and complete-period Gaussian \(H\), the two full anchor pairings contain an extra mixed contribution of \(-2074/322382025\). The ordered predictor error is positive and satisfies the joint bound.


The unpaid modular term is \(\sum_j\langle\Delta_j V,U_j\rangle\), together with the original low-history pairing. The expansion leaves the physical transfer of the original \(g\) intact, including both shifted endpoints for every literal label and the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). No new onset or cap was evaluated.