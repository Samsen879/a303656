The normalized survivor coefficient now has a **growing-panel approximation with explicit period costs**. The error is \(O((\log\log H)^{-1/2})\) in a regime that allows the deterministic panel to grow and the outer panel to be arbitrarily large. The computation uses one small exponent period per divisor term. It preserves a single common choice of deterministic rows across all terms.

There is also an exact compression for square-level terms whose extra exponent digit is private. The replay verifies every compressed column against the full native orbit and gives two real examples where the compression fails when row 43 reads that digit.

## Growing-panel theorem

Let \(H\) be a genuine endpoint \(3^c+5^d\). Let \(S_H\) contain the distinct shifts \(h=3^c+5^d<H\), and let \(C,D\) count the powers of 3 and 5 at most \(H\). Put \(L=\log(2H)\).

Take disjoint finite sets \(I,P\) of inert primes. At \(p\in I\) choose a deterministic row \(a_p\bmod p^{e_p}\) that preserves \(H\). A row rejects a shift when its difference has odd valuation strictly below the row depth. A zero residue survives. Let \(g_{\mathbf a}(h)\) be the joint survivor indicator. At \(p\in P\) choose an endpoint-legal row uniformly modulo \(p^2\), and normalize its survival probability by the value when \(p\nmid H-h\). Let \(K_*(H)\) be the infimum of the resulting normalized survivor mass over all deterministic rows and depths.

The useful expansion is by **actual divisibility modulus**. For \(Z_p=p^2-2p+2\), set
\[
\gamma(p)=\frac{p-2}{Z_p},\qquad
\gamma(p^2)=\frac1{Z_p}.
\]
Extend \(\gamma\) multiplicatively to cube-free integers supported on \(P\), with \(\gamma(1)=1\) and zero weight elsewhere. The outer weight at \(h\) is exactly \(\sum_{u\mid H-h}\gamma(u)\). Thus the term for \(p\) reads modulo \(p\), and only the smaller coefficient \(\gamma(p^2)\) reads modulo \(p^2\).

For cap depths \(\mathbf e\), let \(L_b\) be the lcm of the eventual periods of \(b\in\{3,5\}\) at the capped deterministic moduli. Define
\[
R_b(u)=\operatorname{lcm}\bigl(L_b,\operatorname{ord}^{\rm ev}_u b\bigr)
       \le L_bu .
\]
The eventual period drops the power of 3 from the modulus for base 3. Let \(\mu_u(\mathbf a)\) be the mean of \(g_{\mathbf a}(h)\mathbf1_{u\mid H-h}\) on the actual eventual \(R_3(u)\times R_5(u)\) exponent grid. Compute
\[
B_{\mathbf e,T}(H)=
 \min_{\mathbf a\ {\rm legal}}\sum_{u\le T}\gamma(u)\mu_u(\mathbf a).
\]
The minimum is taken **after** summing the columns.

Write \(A_p=\operatorname{ord}_{p^{e_p}}5\), \(s=|I|\), and \(e_0=\max(2,e_3)\), using \(e_3=0\) when \(3\notin I\). For \(2\le T\le H\),
\[
\begin{aligned}
\left|\frac{K_*(H)}{CD}-B_{\mathbf e,T}(H)\right|
\ll{}&
 \frac1{\sqrt{\log(2T)}}+\sum_{p\in I}A_p^{-1/2}
 +\frac{1+s+\sqrt{\log(2T)}}{\sqrt L}\\
&+\frac{e_0\sqrt{\log(2T)}}{C}\\
&+\sum_{u\le T}\gamma(u)
 \left[\min\!\left(1,\frac{R_3(u)}C\right)
       +\min\!\left(1,\frac{R_5(u)}D\right)\right].
\end{aligned}
\]
The implied constant is absolute. In particular, the bound uses **no lcm over the outer panel**.

**Proof.** The Euler-product majorant gives \(\sum_{u\le x}\gamma(u)\ll\sqrt{\log(2x)}\), since \(\gamma(p)+\gamma(p^2)=1/p+O(p^{-2})\). For each fixed \(c\), the condition \(u\mid H-3^c-5^d\) gives at most one \(d\)-class modulo \(O_u=\operatorname{ord}_u5\), with \(O_1=1\) and \(O_u\ge\log(u+1)/\log5\) for \(u>1\). Thus its relative count in the rectangle is at most \(O_u^{-1}+D^{-1}\). Partial summation bounds the omitted divisor mass, uniformly in the deterministic rows, by \(O((\log(2T))^{-1/2}+L^{-1/2})\). Here \(h<H\) ensures every divisor on the integer side is at most \(H\). The same argument on the periodic side gives \(O((\log(2T))^{-1/2})\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

Truncating a deeper row at \(p^{e_p}\) can lose rejections only for shifts matching its retained prefix. For fixed \(c\), simultaneous matching and divisibility by \(u\) give either an empty system or one class modulo \(\operatorname{lcm}(A_p,O_u)\). Summing its mass over \(u\) costs \(O(A_p^{-1/2}+L^{-1/2})\). For the main term, use \(\operatorname{lcm}(A_p,O_u)\ge\max(A_p,O_u)\), then split at \(u=\exp(A_p)\) and apply the same partial summation. The \(L^{-1/2}\) term comes from the interval count’s \(+1\). Sum over the capped rows. This proves the depth bound uniformly even when \(I\) grows.

For the retained columns, rectangle-versus-period error is bounded by the two clipped period ratios. The initial nonunit segment contributes the displayed \(e_0/C\) term. Distinct shifts cost \(O(CD/\sqrt L)\) deletions before weighting. Indeed, the region where the two summands are comparable within factor \(1/\epsilon\) has \(O((C+D)\log(1/\epsilon))\) labels. Outside it, each of the two dominance regions is injective. A collision between the regions requires \(c\log_5 3\) within \(\log_5(1+\epsilon)\) of an integer. The inequality \(|3^k-5^j|\ge1\) gives spacing \(\gg3^{-m}\) for indices in a block of length \(m\). With \(m\asymp\sqrt L\) and \(\epsilon\) a sufficiently small constant times \(3^{-m}\), there is at most one such \(c\) per block. The upper boundary costs another \(O(C+D)\) labels. The retained weight is \(O(\sqrt{\log(2T)})\), so these deletions have the claimed cost. Every estimate is uniform in the common row tuple, which permits the final minimum.

**An explicit regime.** Take \(T=L^{1/2}\) and allow any \(I\) supported on \(p\le\tfrac12\sqrt{\log L}\). Set
\[
e_p=v_p\!\left(5^{\operatorname{ord}_p5}-1\right)
       +\left\lceil\log_p((\log L)^4)\right\rceil .
\]
Then \(A_p\ge(\log L)^4\) and \(p^{e_p}\le 5^{p-1}p(\log L)^4\). Summing logarithms gives \(\prod_{p\in I}p^{e_p}\le L^{1/4}\) for sufficiently large \(H\), since \(\log5/8<1/4\). Hence \(R_b(u)\le L^{3/4}\) on the retained terms, and the error is \(O((\log L)^{-1/2})\). This holds for **every** finite outer \(P=P(H)\) disjoint from \(I\). In particular, all choices of \(P\) that contain the inert primes up to \(T\) outside \(I\) give the same approximation \(B_{\mathbf e,T}\).

## Exact sparse computation and its boundary

For each term \(u\), bucket one axis by its power modulo \(u\). The other axis reads only the complementary bucket. The join visits at most \(R_3(u)R_5(u)/O_u\) compatible pairs, since each fixed \(c\) has at most one \(d\)-class modulo \(O_u\). The deterministic residues stay attached to both axes.

One can also fold a \(p^2\)-term exactly when \(p\) divides neither deterministic exponent period, \(p\) divides no other active prime’s eventual first-level order on either axis, and one base’s order grows by \(p\) from \(p\) to \(p^2\). In that case
\[
\mu_u(\mathbf a)=\frac{\mu_{u/p}(\mathbf a)}p
\qquad(p^2\mid u).
\]
After fixing every other readout and the low \(p\)-digit, CRT leaves one free exponent digit that runs through all \(p\) lifts. Exactly one lift hits the required square-level residue.

The native panel \(I=\{3\}\) at depth two and \(P=\{7,19\}\) validates both optimizations. Its full orbit is \(2394\times2394\), while the retained mixed term \(u=133\) uses \(18\times18\). There are only **two** compatible pairs at \(H=82\) and **three** at \(H=706\). All nine cube-free columns agree with their folded values, and the sum agrees with the literal full-orbit legal-row count for **every** legal 3-row.

| Genuine endpoint | Full normalized mean at the optimum | Winning 3-row mod 9 | Understatement from minimizing columns separately |
|---|---:|---:|---:|
| \(82=3^4+1\) | \(652576/959595\) | \(5\) | \(1/6175\) |
| \(706=3^4+5^4\) | \(652753/959595\) | \(4\) | \(0\) |

At cutoff \(133\) the runner-up gap is \(17/779220\) in both cases. The omitted-column caps are \(187/19930050\) and \(1913/172727100\), strictly smaller than that gap. Thus the cutoff and the caps certify the winning common row. These periodic phase controls also occur with both exponents growing, by adding \(2394j\) to both endpoint exponents.

The privacy hypothesis has a genuine boundary. With deterministic row 43 at depth two, the orders modulo 43 are both 42, so the row reads the putatively free 7-digit. Literal enumeration gives \(\mu_{49}-\mu_7/7=1/1806\) at \(H=82,\ a_{43}=0\), and \(-1/12642\) at \(H=244,\ a_{43}=1\). Both rows preserve their endpoints. The invalid fold can err in either direction.

These results concern normalized local survivor mass. True normhood and witness existence for a prescribed target remain separate questions.


## Replay

Run `python grow96.py`. The replay uses actual arithmetic controls. This is not a bound on the true conjecture's exceptions.
