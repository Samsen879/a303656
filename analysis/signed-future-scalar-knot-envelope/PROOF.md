The predictor pairing admits a **signed rational bound from the first two moments of the future scalar**, without enumerating the future target grid. An exact native control also shows that the sum of the predictor pairings can have either sign. In that control, substituting the future mean inside the hinge makes the first pairing zero on both addresses, although its true values are nonzero and have opposite signs.

### Signed bound on each past history

Fix the low address and the already revealed gates. Let \(p\) be the next gate, \(S\) the future survivor mass with \(p\) omitted, and \(A_t=\bar A_t\) the future-averaged survivor mass with shift \(t\bmod p\). Let \(T_t\) be the difference of the \(J\) and \(H\) shift masses in that residue, weighted by the low Gaussian kernel and the Gaussian kernels of the already revealed gates. Put \(\bar T=p^{-1}\sum_t T_t\) and \(w=ab\).

Averaging the full Gaussian kernel onto the revealed coordinates gives its exact projected norm kernel. At \(p\) this is \(1+1/p-\mathbf1_{n\equiv\sigma\pmod p}\), so \(\Delta_jV(t)=-w(T_t-\bar T)\). On the clipped branch the predictor pairing on this history is therefore \(\mathbb E F(S)\), where
\[
F(s)=\sum_{t\bmod p}d_t(k_t-s)_+,\qquad
d_t=-\frac{w\gamma}{p}(T_t-\bar T),\qquad
k_t=\gamma^{-1}+A_t.
\]
The affine branch gives the exact constant \(\sum_t d_tA_t\). A zero \(\gamma\) gives zero pairing. Grouping equal \(A_t\) combines their **signed** coefficients before computing any bound. This uses the original \(J,H\) label multiplicities and the frozen switch. [Frozen signed test and physical transfer](<pinned/SIGNED_BONFERRONI_TRANSFER.md>)

Suppose \(L\le S\le U\), with mean \(m\) and variance \(v\). Let \(C\) be the chord through \(F(L),F(U)\). When \(L<U\), define
\[
D=(m-L)(U-m)-v,\qquad
\Lambda_+=\max\!\left(0,\
  \max_{k_t\in(L,U)}
  \frac{F(k_t)-C(k_t)}{(k_t-L)(U-k_t)}\right).
\]
Then
\[
\boxed{\displaystyle
\mathbb E F(S)\le C(m)+\Lambda_+D.}
\]
The quadratic \(C(s)+\Lambda_+(s-L)(U-s)\) dominates \(F\) at the endpoints and every knot. It is concave, so it dominates \(F\) between successive knots as well. Its expected correction is exactly \(\Lambda_+D\). Applying the same calculation to \(-F\) gives a lower bound, or directly pays the opposite sign in the signed ledger. If \(D=0\), the chord is exact because \(S\) is supported on the two endpoints. If \(L=U\), evaluate \(F(L)\) directly.

All these inputs are computable from label sums. If \(b_i\) is the mass of label \(i\) after the actual past gates, put \(B=\sum_i b_i\) and \(c=\prod_{r\ {\rm future}}(1-1/r)\). Then
\[
m=cB,\qquad
v=\sum_{i,k}b_i b_k
\left[
\prod_{r\ {\rm future}}
\left(1-\frac{2-\mathbf1_{r\mid\sigma_i-\sigma_k}}r\right)-c^2
\right].
\]
One valid support interval is
\[
U=B,\qquad
L=\max\left(0,\ B-\sum_{r\ {\rm future}}
               \max_a\sum_{\sigma_i\equiv a\ (r)} b_i\right).
\]
Thus the calculation needs the signed knot weights, ordinary occupancy sums, and the exact ordered-label pair kernel. It avoids the Cartesian product of future targets. As an independent comparison, the upper concave hull of the knots and endpoints gives the sharp upper bound from the mean and support alone. One can take the smaller of that bound and the quadratic bound above.

### Native sign obstruction

Use \(X=457/4\), the literal \(4\times3\) exponent rectangle with two copies of shift \(28\), \(Q=216\cdot19\cdot7^2\), and gate order \(19,7\). Fix phase \((0,0)\), clipped \(\gamma=7/5\), and \(w=1\) for this control. The two low addresses below have the same residue mod \(8\) and mod \(3\), and the same allowed phase.

| Low address mod \(216\) | First predictor pairing | Sum of both predictor pairings |
|---:|---:|---:|
| \(50\) | \(389/1228122\) | \(1358149/386858430\) |
| \(74\) | \(-671/2046870\) | \(-17389/25790562\) |

At the first gate, \(S\) is supported on \([2/3,1]\), with \(m=6/7\) and \(v=4/147=(m-L)(U-m)\). The moment bound therefore recovers the exact signed answer. But \(A_t\in\{0,2/21\}\) and \(m>1/\gamma+2/21\), so replacing \(S\) by \(m\) inside the hinge produces zero on **both** histories. The sign obstruction concerns the whole two-gate predictor sum in this native control. The production selector and its aggregate sign are separate calculations.

