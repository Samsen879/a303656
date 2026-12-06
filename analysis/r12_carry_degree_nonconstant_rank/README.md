# Minimum carry degree on a nonconstant-rank old zero set

**A two-free-variable carry can require degree four over \(\mathbf F_5\) even after arbitrary reordering of the old points that preserves their weights.** The same original-equation fixture has minimum degree two over \(\mathbf F_3\). Its Jacobian rank drops at the intersection of two branches, and both branches contain a genuine next-layer obstruction.

### Carry classes and a degree test

Let \(Z\) be the old field gate’s zero set and \(M(z)\) its Jacobian. For a chosen lift of an old root, write \(c(z)\) for the next divided carry. The intrinsic obstruction at that point is
\[
[c(z)]\in \mathbb F_p^m/\operatorname{im}M(z).
\]
Changing the last-digit representative adds \(M(z)\eta\). An invertible change of next-digit coordinates preserves the image, so it preserves compatibility and the next-digit weight.

In a fixed output frame, a representative of total degree at most \(d\) exists exactly when the class lies in the image of polynomial evaluation followed by these pointwise quotient maps. Equivalently, for every family of rows \(\lambda_z\) such that
\[
\lambda_zM(z)=0,\qquad
\sum_{z\in Z}z^\alpha\lambda_z=0\quad(|\alpha|\le d),
\]
one must have \(\sum_z\lambda_zc(z)=0\). This is a finite linear test. For a prescribed polynomial coordinate change, apply it to the transported class and images.

There is a simpler complete test for the cross \(Z=\{(u,v):uv=0\}\) with old gate \((uv,0)\). The origin has rank zero, and every other point has rank one with image \(\mathbb F_p(1,0)\). Thus the first component of a representative can be chosen constant, equal to its required value at the origin. The second component must represent a scalar function on the cross. A degree-\(\le d\) representative is equivalent to two univariate degree-\(\le d\) polynomials agreeing at the origin. For arbitrary weight-preserving rearrangements, partition the \(2p-2\) off-origin scalar values into two lists of size \(p-1\), order them on the two axes, and interpolate with the common origin value. The condition is that both interpolants have vanishing coefficients above degree \(d\). This tests the full finite permutation group. An obstruction for that group also excludes every polynomial coordinate change in the stabilizer of the earlier loci and weights.

In particular, a degree-\(\le p-2\) representative must have sum zero on **each** axis, since \(\sum_{t\in\mathbb F_p}t^j=0\) for \(0\le j\le p-2\).

### Original equations with nonconstant rank

For any \(r\ge2\), fix \(X,W,Y,Z\equiv0\bmod p^r\) and use the quadratic source
\[
F=\left(
p^{r-1}X+Y^2,\quad
p^{r-1}W+Z^2,\quad
YZ,\quad
X^2+W^2-p(XY+WZ)+p^2(Y^2+Z^2)+p^{r+2}(Y+Z)
\right).
\]
With \(Y=p^ru,\ Z=p^rv\), the low rows give \(X=-p^{r+1}u^2,\ W=-p^{r+1}v^2\) at their required precisions. Substitution and division by \(p^{2r}\) give the two-variable gate
\[
G(u,v)=\bigl(uv,\ p^2[h(u)+h(v)]\bigr)\pmod{p^3},
\qquad h(t)=t^4+t^3+t^2+t .
\]
The unused top digits of the low variables do not affect the high residuals. Each accepted \((u,v)\bmod p^k\) therefore has exactly \(p^{4r-2}\) original-coordinate realizations at level \(p^{2r+k}\).

On any old lift modulo \(p^2\), the second carry component is \(h(\bar u)+h(\bar v)\). On the lifted axes with the second digit set to zero the first carry component is zero. At both \(p=3\) and \(p=5\), the scalar carry is zero at the origin and nonzero at exactly \((1,0),(0,1)\), with value \(4\bmod p\) at each. Its sum off the origin is \(8\bmod p\ne0\). Every weight-preserving rearrangement fixes the origin, so two zero axis sums are impossible. The minimum degree is therefore \(p-1\): degree four over \(\mathbb F_5\) as displayed, and degree two over \(\mathbb F_3\) using \(h(t)=2(t^2+t)\) as a field function.

**The output-frame restriction matters.** The obstruction permits polynomial changes of the input coordinates and constant invertible output mixing. If arbitrary point-dependent output frames are allowed, the canonical-section class in this example has a degree-one representative. Use the identity frame except on \(u+v=1\), where the frame sends \(e_1\) to \(e_2\) and \((0,4)\) to \(e_1\). This is a polynomial frame on the field grid, using \(1-(u+v-1)^{p-1}\) as its selector. In the transported cokernel, \((u+v,0)\) represents the class. Thus minimum degree depends on which output frames are admitted.

### Exact counts and exhaustive replay

At the third layer, two rank-one first digits are rejected. Above the origin, write the second digits as \((a,b)\); their first carry is \(ab\), so exactly \(2p-1\) of those pairs pass. The gate counts for \(k=1,2,3\) are therefore
\[
2p-1,\qquad 3p^2-2p,\qquad p^2(4p-5).
\]
Multiply each by \(p^{4r-2}\) for original-coordinate counts. I exhaustively checked the raw gate residues at \(p=3,5\), \(r=2,3\), and all degree possibilities in the larger rank-preserving permutation class. For \(r=2\), the original counts were \((3645,15309,45927)\) at \(p=3\) and \((140625,1015625,5859375)\) at \(p=5\).


Run `python3 -B verify.py` for the exhaustive finite cases, the linear dual witness and the explicit moving-output-frame control. For this dual witness take the second output component, with coefficient 1 at all nonzero cross points and 2 at the origin: that is the sum of the two axis sums, and it annihilates every monomial of total degree at most \(p-2\). After any permitted permutation the originating point remains fixed by the rank split and the total off-origin carry stays \(8\bmod p\); this proves the claimed lower degree bound directly. The first carry coordinate at some higher second-digit lifts may matter at the origin, so claims about the changeable output frame are explicitly only for the canonical section of the first digits.

These are an exact finite-level fixture and a general finite evaluation/cokernel test, not an integer lifting result or an obstruction when arbitrary pointwise output frames are allowed.
