# Low-depth blocks for the native fixed-U D=13 problem

Keep the native \(3-2i\) direction and set \(T=6+4i\).
The two raw corner coordinates are \(W_\pm\), with positive norms
\(N_\pm=(U\pm B)/2\). The transformed coordinates are
\[
 L+iR=T W_-=(b-13a)+i(t-13d),\quad
 M+iN=T W_+=(b+13a)+i(t+13d).
\]
At fixed \(U\) the linked equations are
\(M^2-L^2=52A,\ N^2-R^2=52S\).
The literal linear inverse gives the axes by dividing respective
differences by 26 and sums by 2.

## Exact disjoint blocks and a geometric cap

Fix finitely many known split factors of each \(N_\pm\). If a selected
rational prime has exact exponent \(e\), assign its two Gaussian prime
exponents as \((j,e-j)\). Include the mandatory ramified 2-primary
factor and the forced \((3+2i)^{v_{13}(N_\pm)}\) from the native direction.
Let \(G_\pm\) be the resulting Gaussian factors, and write
\(W_\pm'=G_\pm Z_\pm\) for a new literal point in the block.
The stripped norm \(n_\pm=N_\pm/N(G_\pm)\) is a 13-unit.

Also fix one lower norm-one rotation address modulo \(q=13^k,\ k\ge1\).
The prior linked-rotation proof, including its nonunit extension,
assigns exactly one upper address. Because the forced Gaussian prime
above 13 cancels first, the stripped \(Z_\pm\bmod q\) are specified
even at a nonunit anchor. These labels form a disjoint partition of
all actual pairs. At either corner, fixing that resulting corner
determines the other in its paired address: its real and imaginary
squares follow from the two linked equations and their signs are
fixed by the nonzero mod-13 coordinates.

Here is a cap independent of the unknown Gaussian factors.
Work on one stripped circle \(|Z|^2=n\) and write \(z=Z\bmod q\).
Every difference of two distinct points in the block is \(qv\).
Subtracting their equal integer norms gives
\[
 2\langle Z,v\rangle+q|v|^2=0.
\]
Thus \(\langle z,v\rangle=0\bmod q\) and \(v_x\equiv v_y\bmod2\).
The index of that lattice in \(\mathbb Z^2\) is exactly \(2q\),
since one coordinate of \(z\) is a unit mod 13 and \(q\) is odd.
The determinant of any two independent differences is therefore
a nonzero multiple of \(2q^3\).

Split the circle into eight closed eighths by the axes and diagonals,
and project each to its smaller absolute coordinate. This projection
is one-to-one within an eighth; its length is at most
\(W=\lfloor\sqrt{n/2}\rfloor\).
The other coordinate is a function with slope bounded in absolute value
by 1, so a chord with projected length \(s\) has length at most
\(\sqrt2\,s\). For three points ordered by projection with total
projected span \(h\), use the product of the three chord lengths divided
by \(2\sqrt n\) for their absolute determinant. The two successive
projected gaps have product at most \(h^2/4\). It follows that
\[
 2q^3\le\frac{\sqrt2 h^3}{4\sqrt n},\qquad
 h^6\ge32\,nq^6.
\]
Three distinct points on a circle are noncollinear. Since \(h\) is
a multiple of \(q\), every such triple spans
\(qH\) with \(H=\lceil(32n)^{1/6}\rceil\), or more.
The odd and even subsequences of the sorted projections each have
successive gaps at least \(qH\). Thus on an eighth with a certified
projected interval of integer width \(W'\le W\) the exact count is
bounded by
\[
 2\left(\left\lfloor\frac{W'}{qH}\right\rfloor+1\right).
\]
Use the whole-circle bound \(16(\lfloor W/(qH)\rfloor+1)\) without an
interval restriction. Bounds from the two corners can be minimized.
There is also a two-point cap via the shortest nonzero tangent-lattice
norm \(m(z,q)\), obtained by Gauss reduction. Its projection gap is at
least \(q\lceil\sqrt{m(z,q)/2}\rceil\). The replay checks the Gauss
minimum independently on a reference block and uses the exact
three-point cap for the whole circle.

This turns a height-box restriction into a concrete cap if the
projected intervals are small. On the full circles the bound is
\(O(n^{1/3}/q)\). Refining an address alone multiplies the number of
blocks by 13 as the main term in the cap divides by 13. In particular
\(96(12q/13)\,16(\lfloor W/(qH)\rfloor+1)>
96(12/13)\,16W/H\). This identity describes the limit of this complete
coarse cover, without making an assumption about actual occupancies.

## What the known factors can decide locally

At both genuine seven-row anchors use the selected primes
\(5,17,53,5501,956353,5301533\).
The five primes other than 17 occur with exponent one in precisely one
of the two raw norms. At such a prime, independently conjugate *both
transformed* corners to exchange the Gaussian allocation. This preserves
both linked squares and both raw norms. Since \(T\) and 26 are units at
the prime, the resulting exact p-adic axes obey both original products;
the signs of \(d,t\) are both reversed in that local component.

At 17 the old allocation is \((1,1)\) for both fixtures. The two other
allocations are also genuinely liftable. The transformed norms and
linked constant modulo 17 are respectively \((9,0,8)\) and \((0,8,8)\).
For the first choose upper real coordinate \(M=2\); the lower coordinate
squares modulo 17 are \(13,13\). For the second choose lower real
coordinate \(L=1\); the upper coordinate squares are \(9,16\).
The selected zero-norm corner's remaining coordinate has square
\(-M^2\) or \(-L^2\), also a nonzero square mod 17.
All the needed square roots have unit derivative, and they lift at
every precision. The selected corner now has a unit split component and
another of valuation 2. Conjugating both transformed corners exchanges
the two extreme allocations. The script checks these literals through
precision \(17^5\).

Thus all \(3\cdot2^5=96\) allocation labels are locally attainable,
independently of the 13-adic address, which is itself liftable to all
depths. Real ordinary height is witnessed by the original real anchor,
and one may keep the old components at 2, 3, and every other prime.
This gives compatible separate-place witnesses for every joint block.
It does not give an actual positive integer pair with those separate
local selections, and explains the limitation of a sieve using only
these individual places.

## Exact replay

Both seven-row integers are reconstructed, including both signed Gaussian
norms and their difference, ordinary height, both heads, 49 exact
valuations, and all 42 inert tests. Per anchor the script constructs
1,152 blocks at \(q=13\) and 14,976 at \(q=169\). The latter whole-circle
caps have respectively 14,686 and 14,685 decimal digits. On the full
circles the cap first reaches 16 at depths 13,185 and 13,184 respectively,
as an analytic bound with no high-depth address scan. The corresponding
exact integer cap hashes are emitted by the script. The small
three-point control uses a literal common circle and verifies determinant
divisibility independently of either frozen fixture.

The open condition at low depth is that the two stripped Gaussian
coordinates are actual integers in the same height box and satisfy
the two linked squares simultaneously. No new native fixed-U pair
or exclusion of the entire wide box is asserted.
