# Comparable predecessors with two shared physical shifts

Inputs: #3850 and #3852. This is a limitation of lifts that use finitely
many target shifts, even when actual predecessors share Gaussian
coordinates on two overlapping shifts.

For every J >= 1 there are distinct physical shifts s1,s2 such that
for every integer U >= s2 there are fixed positive, distinct gaps
g_0,...,g_(J-1), all 3 modulo 9, and arbitrarily large odd represented
targets n with these properties:

* Every physical shift s <= U has a positive residual at n with an
  inert prime of valuation exactly one.
* Each m_j=n-g_j is represented at BOTH s1 and s2, and the
  representations across all 2J incidences share one coordinate x.
  The other coordinates are fixed as n grows.
* The target and every predecessor are congruent modulo 3.
  Every predecessor is congruent to 1 modulo 9 and n is 4 modulo 9.
  In particular the predecessors are comparable even in the sense
  m_j/n -> 1 and their pairwise distances stay bounded.

## Proof

Set k=max(2,J), s1=10, s2=3^(2+2^k)+1 and W=(3^(2^k)-1)/4.
Repeated squaring shows that 2^k divides W: at k=1 the quotient is
2, and each squaring multiplies it by an even integer. Also
W>2^(2k) for k>=2, by induction from W=20 at k=2. For 0<=j<J
put u_j=2^j, v_j=W/u_j. Thus u_j<v_j, and u_j+v_j strictly
decreases with j since u+W/u strictly decreases below sqrt(W).
Define L_j=s1+9(u_j+v_j)^2. Since s2-s1=36W,

    L_j = s2+9(v_j-u_j)^2.

Choose a physical shift S=3+5^(6h) exceeding U and all L_j.
It is 4 modulo 9. For every distinct physical shift s<=U
with s not congruent to 1 modulo 9 choose a distinct prime
p_s=3 mod 4 exceeding S+U. Such primes are infinite: four
times a product of any proposed finite list minus one has
a prime factor 3 mod 4 outside the list.

Impose x=b=0 modulo 9, x odd and b even. At each p_s^2
impose x^2+b^2=s+p_s-S. This is a unit modulo p_s. Any
unit is a sum of two squares modulo p_s: the squares
and the unit minus squares each have (p_s+1)/2 residues.
At least one coordinate is nonzero, so adding a suitable
multiple of p_s to that coordinate lifts to p_s^2.
Apply CRT separately in x and b. Fix a nonnegative b in
its class and let x grow along its positive class.

Take n=S+x^2+b^2 and m_j=x^2+L_j. Then g_j=S+b^2-L_j>0
are distinct, fixed and 3 modulo 9. The displayed two formulas
for L_j give the actual Gaussian representations with common
real part x. Every s<=U congruent to 1 modulo 9 has n-s=3
modulo 9. The other shifts have n-s=p_s modulo p_s^2.
An inert prime dividing a sum of two squares divides both
coordinates, so valuation one obstructs every one of these
target residuals. Meanwhile S itself gives a physical
representation of n with both powers pure.

## Scope

The two shared shifts and the number of predecessors can be fixed
before the target cutoff U is prescribed. The gaps depend on U.
All associated norms are positive. The same n underlies every
incidence and every target obstruction. In contrast with predecessor
tests in a fixed lower interval, these predecessors approach the
target in relative distance and have exactly coupled coordinates.
The represented target always uses a shift above U. A lift that can
select from the growing full target menu, or that imposes a prescribed
bound on the gaps as a function of U, is outside this limitation.
