# Gap-24: native signed rows can align in a growing masked packet at one start

For each original phase, I obtain a common real start and a fixed mask of \(\gg X^{7/300}/(\log X)^6\) **distinct positive-angle native rows sharing one \(g\)**. Their actual joint-unit sums align across the nonzero \(g\)-groups. If \(U_A\) denotes the signed contribution of this many-row packet after full native completion, then
\[
\frac{\left|\sum_{A\ne0}U_A\right|}
     {\left(\sum_{A\ne0}|U_A|^2\right)^{1/2}}
=(1+o(1))\sqrt{g-1}.
\]
Thus a distribution-free power improvement over the Cauchy–Schwarz factor in aggregation over \(A\) fails even on a growing packet at one start.

### Finding the common window

Fix \(g\asymp X^{21/100}\), let \(p\asymp X^{7/125}\) and \(r\asymp R=X^{67/500}\) vary over primes, and keep \(5B/4\le q=pgr\le63B/50\). Put \(M=216\cdot13^2\) and \(L=X^{1/15}\). Use centered determinant rows
\[
L\le b_0\le2L,\qquad .53b_0<t<.58b_0,\qquad
c=(tq-24)/b_0,\qquad
(a_\pm,b_\pm)=(t,b_0)\pm Mj(c,q).
\]
Take \((b_0,t)\equiv(199,223)\) or \((37,61)\bmod M\) for phases \(73\) and \(181\), and require \(q\equiv1\bmod M\). The corresponding choices \((b_0,t,q)\equiv(2,4,1)\) or \((1,0,2)\bmod5\) handle the prime \(5\) for \(j\equiv0\bmod5\). Require \((t,b_0)=1\) and \(q\equiv24\bar t\bmod b_0\). These conditions give \(c\equiv1\bmod M\), determinant \(24\), and the original phase and fixed-\(13\) state. Every original CRT sheet modulus \(W\) is a unit at \(q\).

**Row count.** For fixed \(p\), discard \(b_0\) divisible by \(p\). Each remaining \(b_0\) has \(\gg\varphi(b_0)\) admissible \(t\), by Möbius inversion in its fixed progression. These give distinct reduced classes for \(r\bmod 5Mb_0\). The prime main term summed over \(t\) is \(\gg R/\log X\) per \(b_0\). Bombieri–Vinogradov applies because \(1/15<67/1000\). Multiplying its maximum-residue error by at most \(O(L)\) choices of \(t\) still leaves \(O_D(LR/(\log X)^D)\). Summing over \(p\) gives \(\gg L X^{7/125}R/(\log X)^2\) rows. There are no repeated rows, since \(b_0<q\) is uniquely determined by \(b_0c\equiv-24\bmod q\). [Bombieri–Vinogradov theorem](https://doi.org/10.1112/S0025579300005313)

**Good pairs and one start.** On each row there are \(\gg X^{1/10}/(\log X)^4\) choices of \(j\) with both levels in a fixed compact interior band and \(S_\ell=0\) on both branches at every allowed positive prime. The four norm polynomials exclude at most eight residues at each split \(\ell\ge17\). Padding to eight gives dimension four, with CRT remainder \(O(8^{\omega(d)})\). The level \(X^{9/100}\) has sifting parameter \(11.52>\beta_4\). The two levels satisfy \(m_+-m_-=Mj(tc+b_0q)=O(\sqrt X\,L)=o(H)\). Put their midpoints into bins of width \(H/4\). There are \(O(X^{1/3})\) bins, and successive pairs on any one row are separated by \(\asymp q\sqrt X\gg H\). One bin therefore contains \(\gg X^{7/300}/(\log X)^6\) distinct rows. Start the original window half an \(H\) before that bin’s center. Both atoms of every selected row lie on its four-disk plateau. Fix the row mask to those rows. [DHR sifting limit](https://gauss.math.yale.edu/~ho2/doc/Affine22.pdf#page=29)

### Signed native sum at that start

The selected atoms have the **same actual Brun weight** \(\omega\) within a phase, with \(|\omega|\gg a_v\). In the original polynomial, the box-2 contribution is the difference of the two \(\partial_{13}P\) evaluations with box 2 on and off. At the selected states, each allowed positive coordinate moves from \(2/\ell\) down to \(2/\ell+y_\ell k_\ell^+(0)\). The mixed derivative with the fixed \(13\)-coordinate is \(\gg\prod_j Q_j\asymp a_v\) along this segment. Differentiating the original box product gives the product of the two odd truncations and the other even truncations, times \(1-\sum E_j/U_j\) over the undifferentiated boxes, plus nonnegative terms. The original box bounds control that factor and the odd truncations. Summing the changes over box 2 gives a negative weight of magnitude \(\gg a_v\). [Original Brun polynomial and local factors](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)

For each \(A\ne0\bmod g\), filter by \(h\equiv AWr^2\bmod g\) and remove \(p\mid h\). The \(g\)-lift progression has step \(pr\gg H/\sqrt X\). Each branch has its sole native atom on every smoothing ray, so its contribution to the \(g\)-filter is exactly \(\omega/g\). The \(r^2\) relabeling fixes lift address zero. Removing the single \(pg\)-filter costs, per branch,
\[
O_\xi\!\left(\frac{a_vX^\xi}{pg}
      \left(1+\frac{H}{r\sqrt X}\right)\right)
=\frac{|\omega|}{g}O_\xi(X^{-7/300+\xi}).
\]
This uses the original signed word envelope and the closed virtual interval, including equality atoms. The literal native endpoints are unchanged. On the selected common plateau the native equality corrections vanish at the tested start. [Pinned literal endpoints, smoothing, and word envelope](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

For \(N\) selected rows this gives \(U_A=(2N\omega/g)(1+O_\xi(X^{-7/300+\xi}))\), and \(\left|\sum_AU_A\right|\gg a_vX^{7/300}/(\log X)^6\). This lower bound concerns the fixed row mask and rules out a uniform bound \(O(g^{1/2-\eta}\|U\|_2)\) for any \(\eta>0\) in that method. It leaves the contribution of the other rows in the unrestricted sum open.

## Replay and scope

Run `sha256sum -c SHA256SUMS` and `python3 -I -B replay.py | cmp - receipt.txt`.
Run `python3 -I -B check_charts.py` for the independent modular chart check.
The finite receipt has reflected positive/negative angular rows. It is
not a finite enumeration of the growing all-positive angular packet.
The asymptotic counting shows existence of a mask and one common
start, not a lower bound for the unrestricted sum, and no Boolean
or whole-window numerical frontier claim.
