## Exact conditional-Jensen compiler for overlapping exponent periods

**The exact conditional-Jensen compiler works with overlapping exponent periods and catches a real rounding failure.** On the frozen A303656 winner at physical target \(566731091\), five genuine mod‑43/bucket cells lose ticks when their mod‑127 children are floored separately. The largest loss is 5 ticks. Rounding the partition sum once certifies the exact floors **2,404,266 → 2,814,321 → 2,835,265** as the partition is refined. These are local inverse-refund ticks at scale \(10^{-12}\). I used the previously certified rounded support and variance parameters for this winner. I did not reproject the 216 slices or establish a smaller finite-\(X\) onset.

### 1. Compile shared exponent periods before splitting targets

Let the seed have nonnegative integer weight \(w(z)\) on a product of exponent cycles of lengths \(s_i\). Row \(j\) reads a deterministic tag \(a_j\) modulo its target size \(q_j\) and has exponent periods \(p_{ji}\). Set
\[
P_i=\operatorname{lcm}_j p_{ji},\qquad g_i=\gcd(s_i,P_i),\qquad
W(e)=\sum_{z\bmod s\,:\,z\bmod g=e}w(z).
\]
Enumerate **one** exponent vector \(x\bmod P\), form its joint tag \(a(x)=(a_1(x),\ldots,a_r(x))\), and add \(W(x\bmod g)\) to the mass of that tag.

For a fixed seed address \(z\) and read address \(x\), CRT gives one lift modulo \(\operatorname{lcm}(s_i,P_i)\) on each axis precisely when \(z_i=x_i\bmod g_i\). This proves the compression, including when several rows read the same residue or overlapping prime-power bits. It reduces the two enumerations to \(\prod_i s_i\) and \(\prod_i P_i\), instead of enumerating their joint lifted grid. Uniform lifting is a hypothesis of this identity. An application with a physical exponent window must supply its actual lift weights.

Write \(H(a)\) for the resulting joint histogram and \(n=\sum_a H(a)\). For the target box \(B=\prod_j B_j\), let \(s_j'=|B_j|\), \(w_B=\prod_j s_j'\), and \(M=\prod_j q_j\). On the uniform target CRT space, the conditional mean of the normalized survival is
\[
\mu_B=\frac{M}{\prod_j(q_j-1)}
      \frac{\sum_a H(a)\prod_j(s_j'-\mathbf1_{a_j\in B_j})}
           {n\,w_B}.
\]
The factors count allowed **targets** for each fixed joint tag. Unrevealed rows average to one. In particular, the compiler never needs independent tag images.

There is a useful one-pass split when just coordinate \(j\) is refined. Form
\[
D_j(t)=\sum_{a:a_j=t} H(a)\prod_{i\ne j}(s_i'-\mathbf1_{a_i\in B_i}),
\qquad D_\ast=\sum_t D_j(t).
\]
For every proposed child bucket \(S\subset B_j\), its numerator sum is \(|S|D_\ast-\sum_{t\in S}D_j(t)\). After one pass over the occupied tags, testing a whole disjoint bucket partition requires only a pass over \(B_j\). The reference replay below uses the direct formula as an independent, simpler implementation.

### 2. Two certified rounding rules

Fix the same admissible slack function \(\psi\) throughout a refinement tree. For a box \(B\) put \(J(B)=\Pr(B)\psi(\mu_B)\), with masses measured in the original target space. Jensen gives \(J(B)\le\sum_C J(C)\) for children partitioning \(B\). This also holds with the **same** conservative upper slack parameters at all nodes.

- **Incremental rule.** At tick scale \(T\), store \(t(B)=\lfloor TJ(B)\rfloor\). Recurse with \(c(B)=\max\{t(B),\sum_C c(C)\}\) and \(c(B)=t(B)\) at an unexpanded leaf. The certificate is nondecreasing as the tree is expanded. It is exactly the best sum of integer node ticks over all cuts of the explored tree, by induction on the two choices at the root of each subtree. Child ticks are used only as an alternative to the parent tick.
- **Round once.** For any fixed partition of \(m\) boxes, take \(K=2^h\) and \(A=\sum_B\lfloor KTJ(B)\rfloor\). The exact floor lies in
  \[
  \left[\left\lfloor A/K\right\rfloor,\ \left\lfloor(A+m-1)/K\right\rfloor\right].
  \]
  This follows from \(A\le KT\sum_BJ(B)<A+m\). Equal endpoints certify the exact floor, which is monotone under refinement. The lower endpoint is safe even before they coincide. If an exact integer boundary prevents the guard-bit test from settling, exact rational summation decides the floor. A strict gain is already certified whenever the finer lower endpoint exceeds the coarser upper endpoint.

On the native control, the shared periods are \((63,7)\), the seed/read gcds are \((63,1)\), and 429 joint tags carry total lifted live mass 9,387. The mod‑127 bucket sizes are \(28,56,14,14,14,1\). At \(t_{43}=13\), the occupancy‑4 bucket has 10,016 parent ticks, while its 14 separately rounded children sum to 10,011. The incremental rule repairs all five such reversals. Sixteen guard bits certify the exact partition floors above, including the full joint partition of 5,461 cells.


### Independent replay

`python3 -I -B verify.py` is standalone and checks the actual lifted exponent space directly as well as the compressed histogram. It then reconstructs child means using a one-pass removal histogram with exact rational terms. `replay.txt` records every rounding reversal. The slack parameters are inputs selected from the exact physical winner in #2060, not quantities estimated by this compiler. The result is an exact local comparison only, not a new whole-window asymptotic or effective cap. An actual incomplete exponent window must supply its own lift weights.
