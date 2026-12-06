# D=13 fixed U: interpolated complement certificates

This increment concerns the original receiver tag 1694572635, positive R,
negative L, high t, and precisely the inherited 192-bit complement bridge with
blocks 34 and 36 absent from k. The embedded predecessor defines H=f[34]f[36],
N=N0/H, e=N/k, d=He and t=gk, with g=3^22610. It certifies N=f[28] P R, the
coprimality of the known and residual parts, and f[28]>EU. Here [EL,EU] is the
exact complement interval, R is the remaining inventory from blocks
29,30,31,32,33,35, and every prime of R exceeds 4,230,241,392. Each genuine
complement therefore has e=s r with s|P and r|R. The exact source conditions
include L^2=sigma-(gk-13He)^2 and M^2=L^2+52A.

The predecessor finite certificates exclude all e with residual support
contained in q,p2,p3, including empty support. Here the three distinct
multiplicity-one primes are q=797493430081, p2=18989666581892763852612577
and p3=55432752090077377. The predecessor also excludes j>=49 in this
bridge and mixed q at j>=37. Use its own full replay to recheck those
predecessor exclusions. The new launcher verifies the source hash and
replays its setup, both original anchors and the internal factor proofs,
then executes the new certificates. The two original seven-row anchors are
1694572635 and 337744603. Their full signed Gaussian identities including
their difference, both heads, ordinary height, 49 exact valuations, and
42 inert nondivisibilities are recomputed through the byte-pinned inputs.

## Exact progression product

For a lane e=F u the two possible phase progressions are constructed by
Hensel plus CRT and clipped to the exact interval. They use the reduction
sigma-(13He)^2=3^(2j) mod 3^(2j+1) and e=1 or 17 mod 96, with
j=v3(L)=v3(M). The lane e=F u needs only the product of the u values modulo
R/F. When its GCD with R/F equals 1, every u value individually has unit
GCD with R/F. The code computes the product of all addresses, including
the final incomplete block.

For a lane a+b i of length n and a power-of-two block length D, put
F_h(X)=product_{i=0}^{h-1}(a+b(D X+i)). Start with the values of F_1 at
0,1 and obtain F_{2h}(j)=F_h(j) F_h(j+h/D). At intermediate doublings
there are 2h+1 new points. At the last doubling only floor(n/D) points
are needed, at most D+1.

Over Z/mZ, values f(0),...,f(h) give, at x=alpha/lambda+j,
   
    f(x) = lambda^(-h) product_{i=0}^h (alpha+lambda(j-i))
           * sum_i (-1)^(h-i) f(i) /
             [i! (h-i)! (alpha+lambda(j-i))].

Here m=R/F. This is the Lagrange identity with the common product
extracted. The missing integer arguments on the left use alpha=h+1,
lambda=1. The right uses alpha=h, lambda=D. In the former case all new
integer evaluation nodes lie outside 0,...,h. In the latter case the
numerators of j+h/D-i are nonzero integers with absolute value <=D^2+D.
The integer node differences and lambda also have size <=D^2+D. The
replay checks D^2+D < 4,230,241,393, hence all required denominators
are units even though m is composite. Batch inversion and a sliding
product give all inverses and prefactors. The sum is a convolution
using the inverse-denominator sequence, with the output index h+j.

Both arrays are packed as nonnegative exact GMP integers in a radix
2^w. Set w to a multiple of 64 at least
2 bitlength(m)+bitlength(min(array lengths)). Every coefficient is
below that radix, so one exact integer product recovers the convolution
without cross-coefficient carry. Reduction of the unpacked coefficients
modulo m is exact. Outside of convolutions the geometrically increasing
stages take O(D+n/D) residue operations including the final block and
tail products. There are at most 2log2(D) convolutions of geometrically
increasing lengths and O(D) live residue storage. The unit-GCD case
requires no individual GCD or product visit in the complete blocks.
If the GCD is nonunit, the implementation descends only into blocks
with a nonunit GCD and reports the exact individual terms there. For fixed
m and D chosen on the order of sqrt(n), the algorithm replaces n modular
products by O(sqrt(n)) residue operations, plus the convolution cost,
provided the unit-bound hypothesis holds. This does not assert a
wall-clock speedup on every machine or a bound for arbitrary composite m.

## Results

* Full j=48. Two lanes each have 213,097,600 terms, represented by
  13,006 complete blocks of length 16,384 and a 7,296 term tail.
  Both products have unit GCD with R. A genuine complement must then
  have r=1, already excluded. This closes all 426,195,200 addresses
  in the stated j=48 sector, independent of blocks 22 through 24.
* Mixed q at j=36. Two quotient lanes for e=q u, each of length
  75,467,777, have unit GCD with R/q. The pure residual q class was
  already excluded. Together with the predecessor, mixed q remains
  possible only at j<=35 in this bridge.
* Mixed p2 p3 at j>=7. Set F0=p2 p3. The only nonempty new quotient
  lanes for 7<=j<=49 are at j=7,...,12, with lengths in the checker.
  All 605,924 addresses have unit GCD with R/F0 by the lane products.
  Pure F0 and j>=50 were already excluded.
* In the remainder j<=6, a residual part containing p2 p3 and more
  must be p2 p3 times a single further prime of exponent one:
  EU/(p2 p3)=5,873,279,604,646,971 is below (4,230,241,393)^2.
  In any phase the triple q p2 p3 leaves a quotient at most 7,364,
  so no further residual prime occurs. The predecessor has exactly
  zero literal complements of pure triple support. Thus the entire
  q p2 p3 inclusion class is empty.
* For the low mixed p2 p3 class, the possible known part s is at most
  1,388,402 and comes from 37 genuine divisors of P. A further prime
  ell in residual block i obeys ell=1 mod its certified order M_i.
  The verifier intersects this with the exact j-phase progression and,
  where M_i is divisible by 17 or 19, checks the two corresponding
  signed-square projections. At v17(e)=1 it divides the upper radicand
  by 17^2 before looking modulo 17, as in the literal formula in the code.
  There are 23 allowed s labels and 14 excluded labels. The counts of
  (s,i,j,side) progression intersections for j=1,...,6 are
  56,55,55,53,45,31. The 23 labels are necessary and need the actual
  prime divisor plus both integer square equations.

The exact mixed e=6065816916062199861209125813070686788456503315399162885777
is an in-interval divisor of N with gcd(e,R)=q p3 and j=2. Both literal
signed radicands are positive and locally square at 2,3,13,17,19,f[25],
while both are integer nonsquares. It also fails the recovered axis
divisibility condition. The interpolation replay independently recovers
p3 at the control's literal quotient e/q (index 37), matches all nonunit
positions against integer GCDs, and compares exact modular products
against a Python integer-product reference for the 80-term control and
a 20,493-term prefix of the actual j=48 progression.

No new fixed-U representation is asserted. The remaining cases within
this bridge include other residual supports below j=48 and the indicated
single-additional-prime cases. The broader fixed-U problem and unrestricted
D=13 are outside the certified coverage.
