# A Smith-profile criterion for the ternary directional budget

This note concerns the residue count in [the correlated ternary toy model](https://github.com/Samsen879/a303656/pull/2740). It gives an arithmetic test using four small Smith profiles. The synthetic selector is \(x_1+x_2-x_3\in J\), with its original literal endpoints. No native application is asserted.

## Exact residue theorem

Write \(G=\mathbb Z/q\). For an active set of size \(d\), let \(M\in\operatorname{Mat}_d(\mathbb Z)\) be the active linear mode map, \(s\in\{\pm1\}^{1\times d}\) the displacement slab row, and \(v\in G^d\) the selector-frequency direction of order \(q\). In the toy model \(s=\sigma_A^\top\), \(v=\sigma_A\), and \(M\) is the active principal submatrix of the coupled quadratic matrix. A fixed affine translation of the output is allowed and leaves the line norms unchanged.

For a literal consecutive interval \(I\) of displacement levels, of cardinality \(W\le q\), put
\[
 C_I(b)=\#\{h\in G^d: Mh=b,\ s h\in I\bmod q\}.
\]
Use the directional norm
\[
 D_p(C_I)=\max_{b_0\in G^d}
       \left(q^{-1}\sum_{r\in G} C_I(b_0+rv)^p\right)^{1/p}
       \quad (1\le p<\infty).
\]
Define the kernel and image counts over \(G\) by
\[
 \kappa=|\ker M|,\qquad \kappa_0=\left|\ker\binom M s\right|,\qquad
 \nu=\left|\ker\begin{pmatrix}M&-v\\s&0\end{pmatrix}\right|,
 \qquad
 \ell=\frac{\kappa}{[G^d:\operatorname{im}(M\ \ v)]}.
\]
The other invariants are
\[
 g=\frac{q\kappa_0}{\kappa},\qquad
 \delta=\frac{\ell\nu}{\kappa},\qquad
 \tau=g/\delta .
\]
They are integers, \(\delta\mid g\mid q\), and \(\tau\mid q/\ell\). If \(W=ag+b\) with \(0\le b<g\), the exact formula is
\[
 D_p(C_I)^p=\frac{\kappa_0^p}{\ell\tau}
 \left(\tau a^p+\big((a+1)^p-a^p\big)
                     \left\lceil\frac{b}{\delta}\right\rceil\right).
 \tag{1}
\]
In particular \(D_1(C_I)=\kappa_0\lceil W/\delta\rceil/(\ell\tau)\). Opening or closing a literal endpoint is accounted for by its exact change to \(W\). The locations of the occupied lines can change, even when their maximal norm stays the same.

There is no residue enumeration in the test. For any integral \(r\times c\) matrix with nonzero Smith invariants \(a_1,\ldots,a_j\), its kernel size modulo \(q\) is \(q^{c-j}\prod_{i=1}^j(q,a_i)\) and its image index is \(q^{r-j}\prod_{i=1}^j(q,a_i)\). The invariant factors follow from determinantal divisors. The matrices above have dimensions at most four.

### Proof

The image \(s(\ker M)\subset G\) is \(gG\), since its size is \(\kappa/\kappa_0=q/g\). At a point \(b_0\) in the image with preimage \(h_0\), the possible levels are \(s h_0+gG\), with exactly \(\kappa_0\) preimages at each level.

The allowed values of \(r\) with \(rv\in\operatorname{im}M\) are \(r\in\ell G\). Indeed the order of \(v\) in \(G^d/\operatorname{im}M\) is the index ratio defining \(\ell\). Any output line meeting the image can be based at some image point \(M h_0\); a proportion \(1/\ell\) of its parameters then hit the image. Let \(U=\{(h,r): M h=rv\}\). It has size \(\kappa q/\ell\). The image of \(s h\) on \(U\) is \(\delta G\), because the zero fiber is the block kernel of cardinality \(\nu\). Modulo \(g\), the map \(r\mapsto s h\) for \(r\in\ell G\) is independent of the preimage and is a surjective homomorphism onto the \(\tau\)-element group \(\delta G/gG\). Its fibers all have the same size. This includes \(\ell=q\), when the only allowed parameter increment is zero and \(\tau=1\).

Consequently the values on a line are zero at parameters missing the image, and otherwise \(\kappa_0\) times the number of levels of \(I\) in the corresponding residue class modulo \(g\). On the occupied parameters these classes are uniformly distributed within one fixed class modulo \(\delta\). Every such fixed class occurs for some choice of \(h_0\), as \(s\) is surjective. Across the \(g\) residues each count is \(a\) except for a cyclic stretch of \(b\) residues with count \(a+1\). The maximal number of these higher residues in one class modulo \(\delta\) is \(\lceil b/\delta\rceil\). Counting the \(p\)-th powers gives (1).

## Arithmetic sufficient condition for the actual slab budget

Keep \(X=P^{80}\), \(q=P^{32}\), \(n=T=P^{64}\), \(m=2(P^{30}+1)\), \(B=P^{57}\), \(H=T/m\), \(L=B/m\), and \(Q_0=qB/n\). Here \(H\gg q\gg L\), and the literal slab levels lie inside an integer interval \(I\) with \(W=O(L)\). For any fixed residue vector \(h\bmod q\) and fixed literal level \(s h\in I\), there are \(O((H/q)^{d-1})\) actual lifts in the difference support. Choose \(d-1\) thick coordinates and then solve for the last using its coefficient \(\pm1\). Since \(W<q\), at most one level in \(I\) belongs to the residue vector. Restricting to the exact difference support or to nonzero active coordinates only reduces the count. Thus the actual normalized incidence is pointwise \(O(C_I)\); the same upper bound works if \(I\) encloses a more restrictive level set. The original hard selector \(J\) and its translated intersections stay literal; \(I\) only counts its possible difference levels.

For each active principal matrix, use the right side of (1) to define \(E_p=D_p(C_I)\). A table-free sufficient test for the earlier directional budget is
\[
 \min(E_1,E_2/\sqrt{Q_0})\ll
 \begin{cases}X^{9/40}&d=3,\\X^{1/20}&d=2,\end{cases}
 \qquad E_2\ll X^{1/32}\quad(d=1).
 \tag{2}
\]
Constants in the lattice normalization are fixed. This is an arithmetic criterion on the toy incidence.

## Two coupled rank-two controls

Let \(\sigma=(1,1,-1)^\top\). Both matrices below are symmetric and both have local Smith profile \((1,1,0)\) over the 5-power rings, with all proper principal submatrices invertible there.

For the passing example take \(M_+=3I-\sigma\sigma^\top\). Its kernel is \(G\sigma\), \(s(\sigma)=3\) is a unit, and the image is orthogonal to \(\sigma\). Thus \((\kappa,\kappa_0,g,\ell,\delta,\tau)=(q,1,1,q,1,1)\). Formula (1) gives \(E_1=W/q\), \(E_2=W/\sqrt q\). In particular the triple budget is \(O(L/q)=O(X^{-1/16})\) and all lower-dimensional tests pass by invertibility of the principal blocks.

For the other orientation take \(w=(5,-4,1)^\top\) and
\[
 M_-=\sigma\sigma^\top+\sigma w^\top+w\sigma^\top
 = \begin{pmatrix}11&2&-5\\2&-7&4\\-5&4&-1\end{pmatrix}.
\]
The kernel is \(G(1,2,3)^\top\), contained in \(s h=0\). Since \(w^\top\sigma=0\) and \(M_-w=42\sigma\), every point on the selector line belongs to the image. The equation \(M_-h=r\sigma\) forces \(s h=0\) because the coefficient of \(w\) is \(s h\) and \(\sigma,w\) are independent modulo \(q\). Thus \((\kappa,\kappa_0,g,\ell,\delta,\tau)=(q,q,q,1,q,1)\). For any nonempty \(I\) of width less than \(q\), \(E_1=E_2=q\). In particular the actual slab containing level zero attains this size up to constants. For each \(r\) the \(q\) residue preimages on \(s h=0\bmod q\) can be lifted by taking the first two coordinates positive in short inner thick intervals and putting \(h_3=h_1+h_2\) exactly. Each residue has \(\asymp(H/q)^2\) such lifts, nonzero in all three coordinates. They occur as differences of actual simultaneous shifts by starting in the interior and leaving room for these positive shifts. The resulting mixed norm is \(\asymp q/\sqrt{Q_0}=X^{39/160}\), exceeding the triple threshold by \(X^{3/160}\). The proper principal minors are units modulo 5, so this failure is confined to the triple test. It is a failure of the stated directional budget, not a lower bound for a signed sum.

The comparison uses identical ordinary local Smith profiles of \(M_+\) and \(M_-\). The augmented profiles with the slab row and selector direction distinguish them.

## Replay

Run python3 -IB check_smith_budget.py. It computes the invariant factors from minors and compares (1) with independent residue enumeration at moduli 5 and 25. The supplemental matrix \(\operatorname{diag}(1,1,5)\) at 25 exercises \(\ell=\tau=5\) and nonconstant levels within a line. For the two coupled models the replay also checks the actual lift counts on a finite level-zero slab, exact changes on both hard-selector endpoint atoms, and midpoint quadratic phases with the original arguments. Finite enumeration is only an independent control of the formulas.
