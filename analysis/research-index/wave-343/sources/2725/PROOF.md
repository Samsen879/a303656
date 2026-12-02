The ordered-label second moment lowers the norm coefficient for the **anchored orthogonal clipping term at \(p=81\,944\,351\) by a factor greater than \(3600\)**. With the frozen raw-square allowance on \(2^{290\,000\,000}\le X\le2^{293\,000\,000}\), that term has absolute value below \(10^{-8}\), before the factor of two in the signed ledger. This is a bound on one modular term. A new whole-window cap would require a complete signed-ledger replay.

### Exact second moment with the shared exponent clocks

Fix the frozen low target address. Let \(\lambda_i\) be the posterior mass of exponent label \(i\), with distinct exponent pairs kept as distinct labels even when their integer shifts agree. Write \(\sigma_i\) for the shift, \(p\) for the anchor, and \(R\) for the other fresh inert primes. Define
\[
A_t=\sum_i\lambda_i\mathbf1_{\sigma_i=t\ (p)}
                     \prod_{r\in R}\mathbf1_{n\ne\sigma_i\ (r)},\qquad
c=\prod_{r\in R}(1-1/r),\qquad
m_t=\sum_{\sigma_i=t\ (p)}\lambda_i .
\]
Under Haar measure on the other target coordinates, the joint survival factor of an **ordered** pair is
\[
K_{ij}=\prod_{r\in R}\left(1-\frac{2-\mathbf1_{r\mid\sigma_i-\sigma_j}}r\right).
\]
This multiplies the CRT target probabilities conditional on the two complete labels. It retains their shared clocks. In particular, with \(\|f\|_{2,p}^2=p^{-1}\sum_t|f_t|^2\),
\[
\boxed{\quad
\mathbb E_R\|A-cm\|_{2,p}^2
=\frac1p\sum_{i,j}\lambda_i\lambda_j
   \mathbf1_{p\mid\sigma_i-\sigma_j}(K_{ij}-c^2).
\quad}                                                     \tag{1}
\]
The uncentered second moment uses \(K_{ij}\) in place of \(K_{ij}-c^2\). Repeated shifts contribute \(c-c^2\) to the centered kernel, including when the two labels are distinct. Pairs that disagree at every other gate contribute negatively. The unit-row survivor factors in the frozen signed test give exactly this kernel. [Frozen signed test](<pinned/SIGNED_BONFERRONI_TRANSFER.md>)

For a set \(D\) of fresh primes, put
\[
H(D)=\max\left\{
\operatorname{lcm}_{r\in D}\operatorname{ord}_r9,\,
\operatorname{lcm}_{r\in D}\operatorname{ord}_r5^{18}
\right\},\qquad
\mathcal C_\lambda(D)=
\sum_{i,j}\lambda_i\lambda_j\mathbf1_{\prod_{r\in D}r\mid\sigma_i-\sigma_j}.
\]
In the unmasked law \(\mu\) of the selected phase, fixing the other axis and prescribing a shift residue modulo \(\prod D\) specifies at most one class of the chosen axis modulo its **LCM**. The two axes give an atom bound \(1/H(D)\). This follows directly from the frozen labels \(3^{c_0+2u}+5^{d_0+18v}\). For a uniform finite prefix of length \(L_b\) on axis \(b\), the same proof replaces its \(1/k_b\) by \(\lceil L_b/k_b\rceil/L_b\), where \(k_b\) is that axis’s LCM. [Frozen phase law](<pinned/LOW_HEAD_PROOF.md>)

The normalization can be applied **before** bounding the posterior collision. If \(C_*\) is the product of \(r/(r-1)\) over all inert rows \(r\ge7\) in the signed test, then
\[
\gamma\lambda_i=\frac{C_*}{z}\mu_i\mathbf1_{i\text{ survives the low history}}.
\]
Indeed, \(S_Z\) is the unnormalized low survival mass times the low-row reciprocal product. Thus for every low address,
\[
\gamma^2\mathcal C_\lambda(D)\le \frac{\gamma C_*}{zH(D)}.       \tag{2}
\]
There is no division by a lower bound on the surviving mass. The exact low product through \(35801\) is below \(5/2\). The inherited reciprocal sum for the rest is below \(3/10\), giving \(C_*<25/7\) and \(\gamma<10/7\). The frozen inverse-moment bound \(\mathbb E[\kappa^{-2}S_Y^{-2}]<7/20\), together with \(\kappa\le2\) and \(z\ge S_Y\), gives \(\mathbb E z^{-1}<6/5\). Averaging (2) therefore costs at most \(300/(49H(D))\). The averaging is over the original physical address multiplicities. [Frozen inverse-moment input](<pinned/ADAPTIVE_SOFT_SQUARE_PROOF.md>)

Equation (1) also gives a separate bound for the **fluctuation caused by the other fresh gates**. For each pair, \(K_{ij}-c^2\le c\sum_{r\in R:\,r\mid\sigma_i-\sigma_j}1/r\). To see this, divide \(K_{ij}\) by \(c^2\), discard the factors below one at nonmatching primes, and apply \(1-\prod(1-1/r)\le\sum1/r\) to the matching primes. Consequently,
\[
\mathbb E_{\widehat Q}\|\gamma(A-cm)\|_{2,p}^2
 \le \frac{300c}{49p}\sum_{r\in R}\frac1{rH(\{p,r\})}
 <\frac6{49pH(\{p\})}.                                       \tag{3}
\]
The last inequality uses the frozen fresh-prime reciprocal budget \(1/50\). The LCM-weighted sum in (3) is the sharper quantity to compute for a particular reservoir.

### Payment of the anchored clipping term

Let \(e\) be the previous clipping residual after fitting the constant and the linear term on the occupied anchor residues. The monotone Lipschitz estimate gives \(\|e\|_{2,p}^2\le\gamma^2\|A_c\|_{2,p}^2/4\). Use the uncentered second moment with \(K_{ij}\le1\), then (2) with \(D=\{p\}\). At the protected prime \(p=81\,944\,351\),
\[
H(\{p\})=\operatorname{ord}_p(5^{18})=40\,972\,175=:k.
\]
It follows that
\[
\left|\mathbb E_{\widehat Q}w\langle\tau^\perp,e\rangle_p\right|
\le \sqrt{\frac{75}{49pk}}\,\|w\tau^\perp\|_2 .
\]
The ratio to the previous coefficient \(5/(7\sqrt p)\) is \(\sqrt{3/k}<1/3600\). Averaging the full prime-power kernel over its lifts, centering the anchor coordinate, and projecting on the occupied support are all contractions. Since \(w=ab\) is fixed on the low address, \(\|w\tau^\perp\|_2\le\|ab(J-H)\|_Q\). The frozen ledger bounds the last squared norm by \(0.204\) on the stated interval, and the exact comparison is \((75/(49pk))\,0.204<10^{-16}\). [Previous clipping projection](<pinned/clipping-PROOF.md>) · [Frozen raw-square allowance](<pinned/SIGNED_BONFERRONI_CAP.md>)

A further hinge-specific payment is available if the low-address distribution is evaluated. Put \(B=C_* /(zk)\) and \(d=\operatorname{dist}(\gamma c,[1,1+B])\). The residual vanishes unless the clipped branch is selected and \(1<\gamma\sum_t A_t<1+B\), since \(\gamma A_t\le B\). On that branch its conditional squared norm is bounded by
\[
\frac{\gamma B}{4p}
\min\!\left(1,\frac{\gamma^2\,\operatorname{Var}_R(\sum_t A_t)}{d^2}\right),
\]
with the minimum interpreted as one at \(d=0\). The variance here uses the same exact ordered kernel, with the anchor congruence removed from (1). I did not evaluate this extra hinge discount over the frozen addresses.

### Native controls and replay

Two fresh primes in the actual retained reservoirs are \(p=81\,944\,351\) and \(q=78\,939\,491\). The second has \(\operatorname{ord}_q3=2135\), so it belongs to the protected \(L_3(24400)\). On the ordered-pair subpopulation with equal base-5 clock states, the probability of matching both base-3 reads is \(1/856135\). The product of the separate probabilities is \(1/52224235\), a factor **61** smaller. The distinct labels at base-3 phase indices \(0\) and \(856135\) give a simultaneous hit in the literal exponent rectangle on the stated interval. An increment of \(24461\) hits only the first read. [Retained-reservoir rule](<pinned/EXTRA_BASE3_BAND.md>)

For a direct finite control, \(X=457/4\) gives 12 labels, including two copies of shift \(28\). At anchor 7 and other gates 11 and 19, direct target enumeration gives \(\mathbb E\sum_t A_t^2=225/1672\). The **off-diagonal repeated shift alone** contributes \(145/87362\) to the centered sum. Distinct shifts contribute \(-235/349448\).

