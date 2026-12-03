# A radius barrier for the original Gap-24 mixed mass

Work in the unselected pool with \(H=CX^{2/3}\), \(\beta/2<b<\beta<1/87\), \(L=1+\log X\), and the original two phases \(\alpha=73,181\bmod216\). Real starts range over \(J=[U,V]\subset[X/3,X]\) of length
\[
 \Delta\ge C_B X^{5/6+b}L^{46/3},
 \qquad \mu=H/L^2 .
\]
For each native top \(\rho=(Q,u)\) define \(r_*(\rho)\) as the least Euclidean length of a primitive integer solution \(s\) to \(\det(\rho,s)=3\). This is the least primitive origin radius compatible with any even bottom in that top, across all translates and phase marks.

**Barrier.** For any \(1\le R\le\sqrt X\) and fixed integer \(k\ge2\), the absolute contribution to the normalized start mean of any original mixed phase product from pairs with \(\min(r_*(\rho_i),r_*(\rho_j))\le R\) is
\[
 \ll_k \mu^2\left(R/\sqrt X+\varepsilon_k(X)\right)^{1-1/k},
 \qquad \varepsilon_k(X)\ll_k L^{-12}(\log(2L))^{O_k(1)} .
 \tag{1}
\]
This holds for any additional pair mask, including separated pivots and unequal anchors, and for coefficients bounded by a fixed multiple of the original hit weights. Thus all \(o(\sqrt X)\) primitive origins together supply \(o(\mu^2)\) at the stated start scale. The bound uses a thick-interval upper estimate followed by the exact start integral. No pointwise \(H\)-width estimate for reduced origins is used.

## 1. Exact primitive origin multiplicity

Write \(A=Q^2+u^2\), with \(Q,u\equiv659,656\bmod1080\), \(0<u<Q\), primitive top and \(X/10^6\le A\le X/1000\). For a native bottom \((z,w)\) with \(Qw-uz=6\), the two norms are \(m=A+z^2+w^2-12\) and \(m+24\). Since \(Q\) is odd and \(u\) even, \(w\) is even. Since \(m\) is odd in either phase, \(z\) is even as well. Thus \(b_0=(z/2,w/2)\) has determinant 3 with \(\rho\).

Every integral solution for an origin is \(s_n=b_0-n\rho\) with \(n\in\mathbb Z\), by primitivity of \(\rho\). Put \(c_0=\rho\cdot b_0\). Then
\[
 A\|s_n\|^2=(c_0-nA)^2+9.
\]
A nonprimitive \(s_n\) has gcd 3. Modulo 3 the vectors \(b_0,\rho\) are collinear, \(\rho\ne0\), so exactly one residue class \(n\equiv n_3\bmod3\) is nonprimitive. Consequently the exact number of primitive origin representations of this bottom at radius \(R\) is
\[
 \#\{n\in\mathbb Z:\ (c_0-nA)^2+9\le AR^2,\ n\not\equiv n_3\bmod3\}.
 \tag{2}
\]
The formula is independent of the phase, anchor and choice of \(b_0\) in the coset, since another \(b_0\) merely shifts the index. For \(A\gg X\) the closest primitive origin is unique. The nearest unrestricted projection has \(|c_0-nA|\le A/2\), with no half-integer tie since \(A\) is odd. If that origin is divisible by 3, the two adjacent indices are allowable and have unequal lengths since zero projection would force \(A\mid9\). The closer adjacent index is minimal. In particular \(r_*(\rho)\le\sqrt{A+9/A}<\sqrt X\) for large \(X\). In a ball of radius \(o(\sqrt X)\) even the unrestricted coset has at most one representative by the spacing \(\sqrt A\). At larger radii (2) explicitly counts overlap. The estimates below assign every original address to its single least origin. No reparametrization can create extra copies of a small-origin address.

## 2. Weighted thick-count upper bound with an origin cut

For \(1\le R\le\sqrt X\), a norm interval \(I=(Y_0,Y_1]\subset[X/4,2X]\) of length \(E\ge C_B X^{5/6+b}L^{46/3}\), and a fixed positive integer \(k\), let \(M_{\alpha,q,R}^{(k)}(I)\) count the original \(q\)-labelled weights \(w_q(A)^k\) from tops with \(r_*(\rho)\le R\), in phase \(\alpha\). The residue-at-5 gate may be kept, or summed over its three original values. We prove
\[
 \sum_q M_{\alpha,q,R}^{(k)}(I)
 \ll_k \frac{E}{L^{k+1}}\frac{R}{\sqrt X}
       + X^{5/6+b}L^{7/3-k}(\log(2L))^{O_k(1)} .
 \tag{3}
\]

Choose the primitive minimizer \(s\) from Section 1. Its formula for the actual bottom is \((z,w)=2s+j\rho\) with even integer \(j\), and \(|j|=O(1)\) uniformly on the high tops, since \(\|(z,w)\|\ll\sqrt X\), \(\sqrt A\gg\sqrt X\), and \(R\le\sqrt X\). For an upper bound, sum over these boundedly many \(j\) with the extra exact affine cut \(|z-jQ|\le2R\). This is a necessary condition for the selected origin and includes any overlaps only in the upper bound. The determinant relation gives \(|w-ju|\le 2R+6/Q\). Hence
\[
 |m+12-(1+j^2)A|\ll R\sqrt X
\]
when \(1\le R\le\sqrt X\). For this \(j\), the contributing tops therefore lie in a squared-radius band of width \(O(E+R\sqrt X)\). In the bottom coordinate,
\[
 m=a_0+\frac A{Q^2}(z+6u/A)^2,\qquad a_0=A+36/A-12.
\]
On the norm cut there are at most two intervals in \(z\), with total length \(O(E/\sqrt X)\), because \(Y_0-a_0\asymp X\) and \(Q\asymp\sqrt X\). Their intersection with the affine cut has length \(O(\min(R,E/\sqrt X))\). The literal phase and anchor density per unit \(z\) is \(O(1/(qQ))\) at each top. In particular, the companion digit remains part of that density when \(q\mid Q\), as in the pinned joint completion.

We use a positive arithmetic upper weight, only for these bounds on positive powers. Let \(D(A)=A(A-6)(A+6)\) and
\[
 V(A)=\prod_{\substack{p\le\sqrt L,\ p\equiv1\bmod4\\p\mid D(A)}}(1-2/p)^{-1}.
\]
The omitted exceptional product is bounded: the reciprocal sum from \(\sqrt L\) to \(L\) is \(O(1)\), and only \(O(L/\log L)\) primes larger than \(L\) can divide \(D(A)\ne0\). The original weights therefore obey \(w_q(A)^k\ll_k L^{-k}V(A)^k\). No lower bound is inferred from this replacement.

The weighted top sum for \(V(A)^k\) in an annulus of squared width \(S\) is \(O_k(S+X^{1/2+o(1)})\) on the relevant scale. To see this, expand with the nonnegative factors \(c_k(p)=(1-2/p)^{-k}-1\ll_k1/p\). For each squarefree \(d\) in the expansion, the monic degree-six polynomial \(D(Q^2+u^2)\) in \(u\) gives at most \(6^{\omega(d)}d\) top residue pairs modulo \(d\). On each class the annulus has at most \(O(S/d^2+\sqrt X/d+1)\) lattice points by the area and perimeter estimate. The resulting expansion is bounded by
\[
 S\prod_{p\le\sqrt L}(1+6c_k(p)/p)
 +\sqrt X\prod_{p\le\sqrt L}(1+6c_k(p))
 +\prod_{p\le\sqrt L}(1+6p c_k(p))
 \ll_k S+X^{1/2+o(1)} .
\]
Products here and below run over the retained split primes. Dropping the top wedge and primitivity only enlarges this upper sum. For \(S=O(E+R\sqrt X)\) we may absorb the smaller term into an enlarged band of that size, since \(E\gg X^{5/6}\). Consequently the continuous zero mass of the exact clipped interval for a fixed anchor is at most
\[
 \ll_k \frac{(E+R\sqrt X)\min(R,E/\sqrt X)}{q\sqrt X\,L^k}
 \ll_k \frac{ER}{q\sqrt X\,L^k}.
 \tag{4}
\]
The last inequality is \((x+y)\min(x,y)\le2xy\) with \(x=E\) and \(y=R\sqrt X\), after accounting for the two factors of \(\sqrt X\).

For the nonzero error use the pinned affine completion with this upper weight. At fixed \(Q\) the normalized Fourier norm of \(V(Q^2+u^2)^k\) is
\[
 \le\prod_{p\le\sqrt L}(1+6c_k(p))\ll_k(\log(2L))^{d_k}
\]
for some fixed \(d_k\); each single residue indicator has Fourier norm one. The two \(L\) factors for real-affine completion and endpoint majorants and the \(L^3\) from divisor averaging are unchanged. The cost per affine piece is consequently
\[
 O_k\!\left(X^{3/4}\sqrt q\,L^{5-k}(\log(2L))^{d_k}\right).
\]
This keeps the original rational anchor branches and the shared-pivot companion digit. Approximate the original curved endpoints by \(K\) affine pieces with strips of width \(O(\sqrt X/K^2)\). Clipping each piece by the two fixed affine caps \(jQ\pm2R\) creates only a bounded number of affine subpieces at each pivot, by splitting at pairwise affine crossings. Equality points can be assigned to either adjoining piece with their actual half-open membership; the pinned endpoint majorant applies. The difference between the clipped true and approximating intervals lies within the original boundary strips since intersecting both with the same interval cannot increase their symmetric difference. Thus no additional \(R\)-dependent strip width enters. The total zero mass of these strips is \(O_k(X/(qL^kK^2))\), using the full weighted top envelope. The two exact physical cuts are retained throughout.

Balance the two errors at \(K=\lceil X^{1/12}q^{-1/2}L^{-5/3}(\log(2L))^{-d_k/3}\rceil\). Its unrounded value tends to infinity uniformly on the dyad. Per anchor the resulting error is \(O_k(X^{5/6}L^{10/3-k}(\log(2L))^{2d_k/3})\). Sum it over the literal split dyad, using \(\#\mathcal Q\ll X^b/L\) and \(\sum_{q\in\mathcal Q}q^{-1}\ll1/L\) in (4). This proves (3). This is a bound for a positive moment of the true weights. Signed Brun combinations were not replaced by a positive main term.

## 3. From the thick upper bound to the mixed radius barrier

Let \(F_{\alpha,R}(Z)\) be the original total positive hit weight in phase \(\alpha\) at start \(Z\), restricted by \(r_*(\rho)\le R\). Put \(F_\alpha=F_{\alpha,\sqrt X}\). Exact time membership is \(J\cap[m-H,m)\cap[a_0+H,\infty)\). The bulk condition is automatic here. Fubini in \(s\in[0,H]\) for the actual real intervals \((U+s,V+s]\), followed by (3), gives
\[
 \mathbb E_J \sum_{i\ {\rm live\ in}\ \alpha,\ r_*(\rho_i)\le R} w_i^k
 \ll_k \frac{H}{L^{k+1}}\left(R/\sqrt X+
       \frac{X^{5/6+b}L^{10/3}(\log(2L))^{2d_k/3}}{\Delta}\right).
\]
The term after \(R/\sqrt X\) is \(O_k(L^{-12}(\log(2L))^{2d_k/3})\). Use a common enlarged \(\varepsilon_k\) for powers \(1,2,k\). The original pointwise unweighted short count is \(O(H/L)\) after summing anchor labels. The elementary finite-sum power inequality therefore gives \(\mathbb E_J F_{\alpha,R}^h\ll_k\mu^h(R/\sqrt X+\varepsilon_k)\) for \(h=1,2,k\). In particular \(\|F_\alpha\|_k\ll_k\mu\).

For \(p=k/(k-1)\), interpolate the restricted first and second moments to get \(\mathbb E_J F_{\alpha,R}^p\ll_k\mu^p(R/\sqrt X+\varepsilon_k)\). Hölder now bounds each \(\mathbb E_J F_{\alpha,R}F_{\alpha'}\) by the right side of (1), and summing the two phase directions proves the asserted union bound. Original signed margins use coefficients \(1,1,-3\) across the residue classes. Taking absolute values termwise on this small-origin part costs at most 9, so (1) applies to that signed part without any positive inference about the complementary sign.

In particular the necessary mixed positive lower bound \(\gg \mu^2\) for a simultaneous clipped-margin theorem must come from pairs where both primitive origins have size comparable to \(\sqrt X\). At those radii a single origin line has length \(O(H/X)\) in its line parameter on a critical window, so complete individual anchor periods cannot supply it. A truly joint estimate on the short real endpoints for the macroscopic-origin and separated-pivot families, together with the adverse signed residue terms there, remains open.

## Offline replay and pins

Run python3 -I -B verify.py. The exact checks use the sibling native rational Brun fixture pinned at SHA-256 0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d and cover both phases, the primitive hole in (2), a genuinely macroscopic nearest primitive origin, both physical endpoint atoms, and the finite clipping and annulus congruence identities. The asymptotic scope is the thick-start bound proved above.

- [Original real-cut, short count and logarithmic pivot completion](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca.
- [Original affine real endpoint and positive exceptional-product inputs](../a303656-gap24-graded-affine-mean/PROOF.md), SHA-256 c8390cc7a1efbbdf7723b443e578dcd272a0e9f74f4a5f5a0b61200f063a42bd.
- [Earlier separated-pivot seed and pointwise small-origin capacity](https://github.com/Samsen879/a303656/pull/3377).
