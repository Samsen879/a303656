# A second-moment incidence bound for the moving ternary toy grids

Keep the scales and hard selector of [the moving-grid example](https://github.com/Samsen879/a303656/pull/2722). Let
\[
 P=5^k,\quad X=P^{80},\quad n=T=P^{64},\quad q=P^{32},\quad
 m=2(P^{30}+1),\quad B=P^{57},\quad H=T/m,\quad L=B/m,\quad u=\sqrt q.
\]
Thus \(H\gg q\gg L\), \(B/T=L/H\), and \(qB/T\) grows by a power. The signs are \(\sigma=(1,1,-1)\). Let \(I_i\) be consecutive integer intervals of length at most \(T\) and let \(J=(0,B]\cap\mathbb Z\), with either endpoint free to change inclusivity. The estimates also allow translated selectors of length \(O(B)\), with the same length bounds after translation.

## Exact two-direction input

Let \(|f_i(x)|\le1\). At every nonzero shift \(mh\) in the difference support, assume
\[
 f_i(x+mh/2)\overline{f_i(x-mh/2)}
 =\frac1n\sum_{a\bmod n}c_i(h,a)
   e\big((a/n+\gamma_i(h))x\big),\qquad
 |c_i(h,a)|\le\sqrt n\,u
 \tag{1}
\]
on the integer midpoint lattice. This can equally be an identity on the relevant midpoint intervals. Here \(e(t)=\exp(2\pi i t)\). Split the motion into a fixed reference center, an exact integer relabeling \(a\mapsto b=a+\kappa_i(h)\bmod n\), and a remainder of size \(\le1/(2n)\), as in the previous note.

After relabeling, require \(c_i(h,a)\) to vanish unless \(b\bmod q\in F_i(h\bmod q)\). In the moving one-class case \(F_i\) is a function from residues to residues; more generally \(F_i(r)\) may be a set of residues. Write
\[
 k_i(b)=\#\{r\bmod q:b\in F_i(r)\},\qquad
 V_i^2=q^{-1}\sum_{b\bmod q}k_i(b)^2,\qquad \bar V_i=\max(1,V_i).
\]
These are the inverse occupancies of the actual recentered labels, while \(F_i\) describes the incidence in the other direction. For a complete function \(F_i\), the exact tail condition uses
\[
 V_i^2=1+\frac1q\sum_{b:\,k_i(b)>1} k_i(b)(k_i(b)-1).
 \tag{2}
\]
For a relation the initial 1 is replaced by \(q^{-1}\sum_r |F_i(r)|\). The bounds also hold for incidence masks that contain all actual nonzero modes. The sharpness test below uses a one-class mask with its occupancies attained.

Under \(\prod_i\bar V_i\ll X^{1/40}\), the signed sum satisfies
\[
 \left|\sum_{\substack{x_i\in I_i\\x_1+x_2-x_3\in J}}\prod_i f_i(x_i)\right|
 \ll_\epsilon X^\epsilon T^{7/4}\sqrt B
 \asymp X^{-1/160+\epsilon}(mn)^{3/2}.
 \tag{3}
\]
Subpower slack in the hypothesis can be absorbed in \(\epsilon\). Formula (2) is the sufficient exceptional-set condition for this result. It permits arbitrarily large individual multiplicities within the second-moment budget, even when their maxima give a power loss in the earlier argument.

## Proof of the joint and axis estimates

Let \(E_D(t)=\min(CD,\|t\|^{-1})\) for a fixed large \(C\), including the finite value at zero, and \(\Lambda=1+\log(2T)\). These kernels majorize every exact hard kernel of the stated length. Replacing each rounding remainder by zero costs a bounded factor, by \(E_D(t+v)\le(1+CD\|v\|)E_D(t)\) and \(D\le O(T)\).

For \(d=2,3\) active coordinates, fix the full modes \(b_i\bmod n\). There are at most \(\prod_i k_i(b_i)\) possible tuples of residue classes of \(h_i\bmod q\). In any such tuple, fix \(d-1\) coordinates first. They have \(O((H/q)^{d-1})\) choices. The thin slab restricts the last coordinate to an interval of length \(O(L)\), which permits \(O(1)\) values in its class. This count is uniform in the signs and the fixed midpoint intervals. Divide by \(H^{d-1}L\) and include \(u^d\) for the coefficient weights in (1), leaving \((\sqrt n)^d\) to the signed application.

Define the actual mode-weighted grid
\[
 A_i(\theta)=\frac1n\sum_{b\bmod n} k_i(b\bmod q)
       E_T(\sigma_i\theta+b/n+\gamma_i^0).
\]
It has period \(p_0=q/n\). The joint normalized majorant \(\mathfrak M_d\) is bounded by
\[
 C_d\frac{u^d}{q^{d-1}L}
 \int_{\mathbb R/\mathbb Z} E_B(\theta)\prod_i A_i(\theta)\,d\theta.
 \tag{4}
\]
This bound retains the exact inverse occupancy at each recentered mode before averaging.

On one period use probability measure. For \(s\ge1\),
\[
 \|A_i\|_{L^s([0,p_0),\,d\theta/p_0)}
 \ll \Lambda \|k_i\|_{\ell^s(\mathbb Z/q,\,{\rm avg})}.
 \tag{5}
\]
To see this, write \(n(\sigma_i\theta+\gamma_i^0)=r+t\) with \(r\) integral, \(0\le t<1\). At fixed \(t\), the \(q\) values for \(r\) are translates of a nonnegative convolution on \(\mathbb Z/q\). The convolution weights, after summing over their \(q\) residues, have total \(n^{-1}\sum_{b\bmod n}E_T((b+t)/n)=O(\Lambda)\), by the nearest point and the harmonic sum. Minkowski on the finite group and integration in \(t\) give (5). A reversal of the parametrization and a fixed translation preserve one-period measure.

Fold \(E_B\) into \([0,p_0)\). For any \(t\) its folded weight in probability measure is
\[
 p_0\sum_{j=0}^{n/q-1}E_B(t+jp_0)\ll qB/n+\Lambda
\]
by the same nearest-point and harmonic count. Use Hölder with all exponents \(d\) in (4) and (5). For \(d=2\) this uses \(V_i\) directly. For \(d=3\), \(\|k_i\|_{\ell^3({\rm avg})}\le q^{1/6}V_i\) follows from the finite counting-measure inequality \(\|k_i\|_3\le\|k_i\|_2\). Since \(qB/n\gg\Lambda\), substitution and \(u=\sqrt q\) give in both dimensions
\[
 \mathfrak M_d\ll \Lambda^d\,\frac qH\,\prod_{\text{active }i} V_i .
 \tag{6}
\]

For an axis, the actual active interval at any fixed inactive pair has length at most \(B+1\). The admissible displacement satisfies \(|h|\ll L\), so any one class mod \(q\) gives \(O(1)\) displacements. At fixed \(b\bmod q\), put
\[
 W_b=\frac1n\sum_{j=0}^{n/q-1} E_B\big((b+jq)/n+\gamma_i^0\big).
\]
If \(d_b\) denotes the distance of \(b+n\gamma_i^0\) to \(q\mathbb Z\), the nearest point contributes \(O(\min(B/n,1/d_b))\) with the natural value at \(d_b=0\). The rest contributes \(O(\Lambda/q)\). Counting \(O(1)\) residues in each distance unit and splitting the squared sum at \(n/B\) shows
\[
 \sum_{b\bmod q}W_b^2\ll B/n+\Lambda^2/q\ll B/n.
\]
The axis majorant is thus
\[
 \mathfrak M_1\ll \frac uL\sum_b k_i(b) W_b
 \ll \frac{q}{\sqrt{HL}} V_i.
 \tag{7}
\]
All interval translations are absorbed in absolute envelopes after the exact endpoint factors have been retained.

## Signed application

Use the same simultaneous shifts with \(0\le mh_i\le cT\), \(|\sum_i\sigma_i mh_i|\le cB\), for fixed small \(c>0\). Their number \(N\asymp H^2L\) follows by choosing two thick coordinates and then the thin one. Average exact translates, apply Cauchy on the union of size \(O(T^2B)\), and use that every difference has multiplicity at most \(N\). For \(\delta_i=mh_i\), \(s=\sum_i\sigma_i\delta_i\), the exact midpoint support is
\[
 x_i\in(I_i+\delta_i/2)\cap(I_i-\delta_i/2),\qquad
 \sum_i\sigma_i x_i\in(J+s/2)\cap(J-s/2).
 \tag{8}
\]
Every translated end in (8) has its original inclusivity. For \(d\ge2\), fix the inactive coordinates and apply the exact Fourier interval selector before using (4). For \(d=1\) use the literal interval cut by the fixed inactive coordinates. The remaining normalization after (6) or (7), including complete magnitudes and the inactive choices, is \(m^{3-d}T^{d/2}\). The zero displacement costs \(O(m^3)\).

Divide the normalized Cauchy bracket by \(T^{3/2}\). The zero displacement, axes, pairs and all three active coordinates cost at most
\[
 O\left(
 X^{-3/40}
 +X^{-1/32}\sum_i V_i
 +\Lambda^2 X^{-1/20}\sum_{i<j} V_iV_j
 +\Lambda^3 X^{-1/40} V_1V_2V_3
 \right).
 \tag{9}
\]
This proves (3), since \(\bar V_i\ge1\). For genuine signed examples with growing multiplicity, keep the previous chirps \(f_\rho(x)=n^{-1/8}e(\rho x^2/(2mn)+x^2/(200T^2))\), using \(\rho=5^{\lfloor4k/3\rfloor}\) in all three coordinates. The recentered residue is \(b=\rho h\bmod q\). Each nonempty inverse fiber has size \(K=(\rho,q)=\rho\), so \(V_i=\sqrt K\) and \(\prod_i V_i\le X^{1/40}\). This retains the actual nonzero off-grid remainder and gives a genuinely growing-multiplicity signed transfer.

## Sharpness of the occupancy threshold for the positive majorant

For each coordinate take the function \(F(r)=0\) on \(0\le r<K\) and \(F(r)=r\) elsewhere. Then
\[
 V^2=(K^2+q-K)/q.
\]
Use \(\sqrt q\ll K\ll L\). Realize the incidence by taking the reference harmonic \(a=h\bmod n\) and recentering by \(-h/n\) on the exceptional block, with the same small remainder \(mh/(100T^2)\). Outside that block keep the integer label unchanged. On the exceptional block the actual mode is \(b=0\).

Choose \(h_i=qz_i+r_i\), \(0\le r_i<K\), with \(z_3=z_1+z_2\). Choose \(qz_1,qz_2\) in a fixed short interval of positive size proportional to \(H\) well inside the shift support. There are \(\asymp(H/q)^2K^3\) choices and \(|h_1+h_2-h_3|\le2K\ll L\). These differences can all be taken with multiplicity \(\gg H^2 L\) from the simultaneous shifts: take the base shift in a fixed inner thick box and within \(cB/4\) of the center of the slab, leaving room for the positive differences and their slab shift. For \(|\theta|\ll 1/T\), each of their three selected mode factors has \(n^{-1}E_T\gg1\) and \(E_B\gg B\). Therefore the actual positive branch majorant is
\[
 \mathfrak M_3\gg
 \frac{u^3}{H^2L}(H/q)^2K^3\frac BT
 =\frac{K^3}{\sqrt q\,H}
 \asymp \frac qH V^3 .
 \tag{10}
\]
For \(K\asymp X^{5/24+\delta}\), \(0<\delta<31/240\), this grows as \(X^{3\delta}\). Thus the product second-moment exponent in (3) is sharp for controlling the positive majorant uniformly with no information about placement of the exceptional residues. The mask construction is a statement about completion profiles and their lattice geometry. The signed transfer above uses actual correlations (1), and (10) supplies no signed lower bound for arbitrary functions beyond that hypothesis.

## Exact replay and endpoints

The two endpoint changes are the exact signed sums on levels \(0\) and \(B\) at the original arguments. They commute with (8) by set intersection, including the case of an empty shifted selector. The exact replay uses a finite affine example with inverse size five and a finite concentrated incidence with one inverse fiber of size four. It checks both occupancy directions, actual off-grid remainders, the full thin-slab residue construction, all four literal endpoint conventions and the original signed phases. Run python3 -IB check_incidence_moment.py from this directory. All finite checks use the Python standard library and integer or rational arithmetic.
