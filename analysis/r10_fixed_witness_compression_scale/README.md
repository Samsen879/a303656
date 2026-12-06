# A fixed-witness two-coordinate compression obstruction in arbitrary output dimension

Set C=(3^540+5^270+7986363−3^113−5^200)/(441·39929), and take the specific primitive three-square witness v=(x,y,2370) reconstructed in the verifier. Its saturated orthogonal lattice has reduced basis u,w with Gram G=[[A,D],[D,B]], determinant C, and S=A+B+2D. For this v there is no integer matrix T, with any number of rows and exactly three columns, such that TᵀT=kI₃, 0<k≤100S and Tv has at most two nonzero coordinates. In particular a square scale k=s² requires s≥6775022407055006034323706021187465320667701848044143449685527965.

## Exhaustive necessary test

Let X be the at most two rows with nonzero product against v (add zero rows if necessary) and let P contain all the other rows. Since TᵀT is kI and XᵀX is singular, PᵀP has an eigenvalue k. Since Pv=0, P has rank 1 or 2. Its rows lie in the saturated lattice (the cross product of the integer basis equals ±v, and v is primitive).

**Rank 1.** Write nonzero rows of P as multiples of one primitive direction n. Then k=sum of squared multiples times |n|², so |n|²≤k. The two rows of X form an orthogonal basis in n-perpendicular, both of squared length k. Their cross product is an integer multiple of n and has squared length k². Hence |n|² is a perfect square. In this case rank one would also produce a genuine norm test: a rational orthogonal change of coordinates sends the unit rational normal n/|n| to the third axis, yielding a sum of two rational squares for C. Clearing a common denominator multiplies C by a square; the prime-valuation criterion for sums of two integer squares then gives the integer norm.

**Rank 2.** Expand the rows of P in the saturated basis. Their coefficient Gram matrix is F=[[p,q],[q,r]], positive definite. The two nonzero eigenvalues of PᵀP are k and another integer ell, because their sum t=Ap+2Dq+Br is integral. Their product is C(pr−q²). A necessary condition is the exact square
```
(Ap+2Dq+Br)² − 4C(pr−q²) = (k−ell)².
```
If k<C, an actual such eigenpair would give 1<gcd(C,k)<C, since C divides their product and both are positive and <C.

**Exact finite closure.** Put K=100S. Testing PᵀP≤KI₃ through the dual basis gives F≤KG^−1. Thus
```
1≤p≤KB/C, 1≤r≤KA/C, q²<pr,
(Cq+KD)²≤(KB−Cp)(KA−Cr).
```
The replay enumerates this integer region with exact endpoint inequalities. For rank one, apply the same dual bound to nnᵀ≤KI₃, giving i²≤KB/C and j²≤KA/C for n=iu+jw. It checks all 281 primitive directions up to sign inside the norm bound, and all 12,725,744 admissible positive-definite matrices. No square survives. It also reconstructs the smaller k<S certificate: three shortest possible directions and 40 exact templates, eliminated by 3,5,7,17 in counts 12,12,11,5.

Controls deliberately include actual successful cases 41 and 18, a genuine four-row rank-two compression for 425, and a four-coordinate content reduction for 21 that does not satisfy the theorem's two-coordinate hypothesis. Run `python3 verify.py` without `-O` (standard library only).

**Scope.** This is an obstruction for a specific input witness and bounded scale, not a lower bound on unrelated algorithms, and not a norm test or negative certificate for C. A different three-square witness or a larger scale is outside its exclusion. Original rank 7 remains UNKNOWN.
