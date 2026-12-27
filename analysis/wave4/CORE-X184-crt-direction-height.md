# CORE-X184 — Exact height tests for CRT directions

Let R = n - 3^c - 5^d > 0. All tests below concern this exact integer. They apply unchanged at a least P58 target n = ν_m. They neither settle A303656 nor supply a full-menu counterexample.

## Prescribed directions

Take pairwise coprime prime powers q_j and projective directions d_j = (a_j,b_j) over Z/q_j, each with at least one unit coordinate. Put M = product q_j. An integral vector z lies in all prescribed directions precisely when it lies in L = {z : det(d_j,z) = 0 mod q_j for all j}. Each determinant map is onto and the CRT makes their product onto. Thus L has index M in Z². For the interpretation as a prescribed projective direction of a norm vector, assume gcd(R,M)=1. Then any lattice vector of norm R automatically has a unit local scalar everywhere. At an inert p with p | R, strip forced powers first if using that local constraint. An odd valuation rules out the residual, since p | x²+y² forces p | x,y.

Choose a shortest nonzero lattice vector u by exact two-dimensional Gauss reduction. It is primitive in L because otherwise dividing it by an integer gives a shorter vector of L. Complete to an oriented lattice basis (u,v), with det(u,v)=M. Write A=u·u and B=u·v. For z=h u+k v the exact identity is

    A R = (A h+B k)^2+M² k²   when z·z=R.

Conversely, for each integer k with M² k² ≤ AR, put D=AR-M² k². Test whether D is a square w² and at least one of ±w is congruent to Bk modulo A. In that case h=(±w-Bk)/A is integral and h u+k v has norm R. This is a necessary and sufficient forced-coordinate criterion. Symmetry permits k≥0 if only existence is required. All operations are integral.

If A>R there is no solution. If M²>AR, the transverse coordinate k is forced to zero. In that case a solution exists exactly when R/A is an integer square. In particular, if M>R there is at most one unoriented lattice line at target height. The transverse bound is sharp from A and M alone, even for a soluble inert direction. For the horizontal direction modulo 7, use u=(1,0), v=(0,7), and R=50. Here R is a unit modulo 7, R ≡ 1 mod 7, and the first eligible nonzero slice k=1 contains (1,7), an exact norm. At R=49 the boundary is attained as a lattice height even though this boundary residual is not a unit.

Two concrete controls. For R=25 prescribe horizontal modulo 7 and vertical modulo 191. The local points (5,0) and (0,5) have norm 25, but the lattice is 191 Z × 7 Z and its minimum nonzero norm is 49. For R=2 and the horizontal direction modulo 7 the local point (3,0) has norm 2 mod 7. Here A=1, the only possible slice is k=0, and the square test fails. Thus neither finding a local norm nor finding a lattice vector shorter than the target certifies exact equality.

## Refinement count at an unchanged target

For an inert odd p and p ∤ R, exactly (p+1)/2 projective directions modulo p admit a vector of norm R modulo p. Indeed F_(p²)^× has a surjective norm with kernel of size p+1, and each direction intersects the norm fibre in exactly two opposite points when it intersects at all. Each soluble projective direction modulo p^e has exactly p^h soluble direction refinements modulo p^(e+h). In a local chart, choose a unit coordinate to normalize to 1. Its slope has p^h lifts, and the scale squared is R divided by 1+s². The denominator is a unit by inertness. The scale is a unit and its two roots lift uniquely by the invertible derivative 2t. Thus all p^h slope lifts work.

Fix any tuple of soluble directions on distinct inert primes p ∤ R at specified precisions e_p. Refining by h_p digits yields exactly H = product p^h_p jointly soluble tuples, by independence. At most r_2(R)/2 of these tuples can contain an exact norm of height R. Each nonzero exact vector determines a single tuple and its opposite determines the same tuple. In particular the unsuccessful proportion is at least max(0, 1-r_2(R)/(2H)). By the Gaussian prime factorization, r_2(R)≤4τ(R), so H>2τ(R) guarantees a bad refinement even if the original tuple contains a genuine representation. The inequality can also use the exact count of representations through the parent tuple, in place of r_2(R). Neither the target nor the legal exponents change.

At any least P58 target ν_m>4, one can use the actual inert test prime 191 with either (c,d)=(0,0) or (1,0). The two residuals ν_m-2 and ν_m-4 are positive and differ by 2, so at least one is a unit modulo 191. Start with any soluble direction on that residual, and independently fix any other available soluble directions at coprime inert primes. Then refining only at 191 with 191^h>2τ(R) already guarantees a locally soluble CRT tuple for which no exact representation realizes the directions. This applies even if the residual is represented. It requires neither moving to another member of the target progression nor claiming 191 obstructs that residual as a sum of two squares. A selector that finds a surviving tuple must supply additional information about height. The forced-coordinate criterion tests such a tuple but does not guarantee one across the menu.

Provenance: X181 and the role of 191 are taken from the supplied campaign context. The theorem uses only a fixed integer least target and does not require an inferred value of ν_m or an inferred P58 prime list.
