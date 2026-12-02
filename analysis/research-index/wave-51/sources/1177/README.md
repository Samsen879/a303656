The joint 43/127 marker strictly improves the certified inverse bound on the original selected seed `566731091`, in slice 11 with winning phase \((0,5)\) and 1,341 live exponent addresses. Using the same variance upper bound and the same terminal envelope, the outward-rounded seed score at scale \(10^{20}\) drops from **23274095035629925** to **23274082968842353**. A cheaper gate using only the two marginal histograms also lowers it, to **23274090232114101**. I ran the exact seed checks and skipped the full selector replay. The aggregate baseline is the independently replayed release-side cap in [#1174](https://github.com/Samsen879/a303656/pull/1174). No new aggregate cap is asserted in this note. [Original #367 certificate](https://github.com/Samsen879/a303656/pull/367)

### A two-marker gate that charges the gap once

Let \(R\) be the normalized survival through the original five-row block, conditional on a fixed selected seed and phase. Use the original inputs \(ER=1\), \(R\ge\ell>0\), and \(\operatorname{Var}(R)\le V\). For \(0<\ell<1\), set \(b=1+V/(1-\ell)\). The quadratic upper envelope \(Q\) from the one-marker proof satisfies
\[
Q(x)-1/x=g(x)=\frac{(x-\ell)(x-b)^2}{\ell b^2x},
\qquad EQ(R)\le 1+\frac{V}{\ell b}.
\]
Indeed, \(Q\) has positive quadratic coefficient and its expectation at the two-point law on \(\{\ell,b\}\) of mean 1 is \(1+V/(\ell b)\). That law has variance \(V\).

Define \(\psi(x)=0\) for \(x\le b\) and \(\psi(x)=g(x)\) for \(x>b\). This is the largest convex minorant of \(g\) on \([\ell,\infty)\). Any convex minorant is at most zero between the two roots, and \(g(b)=g'(b)=0\) with \(g''(x)=2/(\ell b^2)-2/x^3>0\) for \(x>b\). Hence, for either one marker or the joint markers, with information \(\mathcal F\),
\[
E(1/R)\le 1+\frac{V}{\ell b}-E\psi(E[R\mid\mathcal F]).
\]
The joint cut **replaces** the one-marker cut. The tower property and Jensen prove that joint revelation always preserves or strengthens it. The same comparison holds for the previous quadratic minorant \(\psi_0(x)=(1-\ell/b)(x-b)_+^2/(\ell b^2)\). If \(\ell=1\), then \(R=1\) almost surely.

For markers \(p=43,q=127\), let \(n=7k\) count the lifted live addresses, \(A_x,B_y\) count hits at the individual markers, and \(H_{xy}\) count simultaneous hits on the **same** address. The conditional mean given both targets is exactly
\[
\mu_{xy}=\gamma(n-A_x-B_y+H_{xy}),\qquad
\gamma=\frac{pq}{n(p-1)(q-1)}.
\]
The other three target readings integrate to 1 for each literal exponent address. This uses independent target residues and preserves the shared exponent coordinates. On the native control, the joint quadratic cut alone is strictly stronger, so the gain from the second marker is separate from the gain from replacing \(\psi_0\) by \(\psi\).

| Cut | \(\lfloor 10^{15}\times\text{cut}\rfloor\) | Seed score rounded up at \(10^{20}\) |
|---|---:|---:|
| No marker | 0 | 23274134290731460 |
| Original quadratic, 43 only | 1689550674 | 23274095035629925 |
| Exact convex minorant, 43 only | 1883402847 | 23274090531659224 |
| Quadratic, joint 43/127 | 1948517982 | 23274089018771053 |
| Exact convex minorant, joint 43/127 | 2208908624 | 23274082968842353 |
| Marginal-histogram gate | 1896295354 | 23274090232114101 |

### Cheaper gate for selector integration

For each first target \(x\), take the larger of the old conditional cut and the joint lower cut obtained by dropping \(H_{xy}\). Both bound the **same** conditional gap from below. With \(T_x=n-A_x-b/\gamma\), the latter cut using \(\psi_0\) is
\[
\frac{(1-\ell/b)\gamma^2}{q\ell b^2}\sum_y (T_x-B_y)_+^2.
\]
Sorting the \(B_y\) and storing prefix sums of \(B_y\) and \(B_y^2\) evaluates all these cuts in \(O(q\log q+p\log(q+1))\) arithmetic operations after the histograms. This gate strictly improves 21 of the 43 conditional branches on the native seed. Both histograms and the exact joint table can be built from 63 counts of the old live addresses by \(u\bmod63\). The marker orders are \((21,7)\) and \((63,7)\) in the two exponent coordinates. Each live \(v\bmod5\) lifts once to every \(v\bmod7\).

### Exact replay

The script reconstructs the selector and the two hit tables on the native seed. It takes the same rational variance upper bound used by the previous full replay as an input. I also checked that input and the original seed score with the pinned #367 arithmetic restricted to this one native row. The frozen original `replay.py` SHA-256 is `ed24fce486e16634b514d7aae09830b81285b24501cab1c828f1a62e987948e1`. [Pinned #367 commit](https://github.com/Samsen879/a303656/commit/71d8af2349acfc9cd77a1e15d98aafa6a711441b)

Run `python3 -I -S -B verify.py`.

The replacement is pointwise safe for the old selector, since it keeps the selector, variance bound, and terminal uncertainty fixed and can only reduce the inverse upper bound. The single-seed replay establishes strict improvement before aggregate rounding. Whether either gate improves the rounded overall cap or the worst fixed slice still requires selector integration.
