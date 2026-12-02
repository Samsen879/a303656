# The signed interval selector for the original fixed-U D=13 qp3 bridge

Frozen repository main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The receiver has tag 1694572635. Fix the original positive R,
negative L, high t bridge with blocks 34 and 36 excluded from k.
The embedded caps archive pins the integer formulas and the exact
inclusive ordinary-height endpoints:

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k
    R_signed=g*k-13*H*e
    L^2=sigma-R_signed^2, M^2=L^2+52*A.

Both lower and upper signed readings are retained. Any candidate must
give both genuine integer squares. The chosen bridge endpoints also
give R_signed>0 and 0<L^2<M^2, independently checked in the verifier.

Write F=q*p3=44207255603145529268429377537. For the fixed qp3
branch the pinned inputs give e=F*s*u, s|P, u|Rprime, with
P coprime to Rprime and Rprime=R_stock/(q*p2*p3). The high phases
j>=20 are already covered by the caps archive and its predecessors.
For the six actual remaining blocks, every prime belongs to its
stated exact order of 3, with M_i=2448,2736,5168,7344,8208,46512.
The proved prime floor is B=296728550909. Since F*B^3>EU,
Omega(u)<=2, counting repeated primes. The old f[20] class is
outside the three new conclusions below.

## Finite signed intervals and automatic allocation

Given s and a fixed one of the two signs at j, solve the exact
signed congruence for u. The pinned original Hensel class for e is
modulo 32*3^(2j+1). Intersect its pullback by e=F*s*u with
[ceil(EL/(F*s)),floor(EU/(F*s))]. Denote the finite progression
obtained by I. The verifier keeps its literal first and last
addresses. For each block, set

    L_i=1+M_i*ceil((B-1)/M_i).

A single prime from block i must be in I, at least L_i, and 1 mod M_i.
Two primes from blocks i,h must have product u in I with

    u >= L_i*L_h,    u = 1 mod gcd(M_i,M_h).

This holds also for i=h and for repeated prime factors. The latter
congruence describes the exact product image of the two order
subgroups in the units modulo lcm(M_i,M_h): at every prime power
choose the factor with the weaker congruence to carry the entire
target, and choose the other factor to be 1. Glue by CRT. This
claim concerns residue classes. Real prime size and divisibility
supply extra requirements.

The 17 and 19 exact local square reads can also be imposed on
u, even when it is a product. Both unknown primes exceed 19,
so u is a unit there. For 17, if v17(E)=1, N is divisible by
17^2 and T is divisible by 17. This makes T^2/17^2 modulo
17 a function of u mod 17; the pinned constant of the upper
radicand is also divisible by 17^2. For v17(E)=0 or 2 one may
use the unnormalized squares modulo 17 after cancellation in N/e.
The checked finite lists include square value zero when permissible.

Use alternate generalized CRT to confirm both endpoints of
each pair progression, then count allowed addresses by two methods:
a circular remainder count and a direct sum over at most 323
residue classes. Thus an empty union over all unordered pairs
certifies Omega(u)<=1 on that signed interval. A second empty
union over individual blocks eliminates u>1 on that interval.
If e>=EL also excludes u=1, the complete signed interval is empty.
The selector treats a nonempty union as a relaxation.

## Three disjoint native exclusions

1. **Pure stock.** For u=1 and f[20] absent, the verifier finds 121
   actual divisors s in the exact height interval. Two independently
   built lists agree, one from a bounded product recursion and the
   other from a sorted meet-in-the-middle interval join on two
   disjoint sets of prime-power factors. Direct division e|N and
   both full integer square tests are run separately on every
   candidate. Every candidate has both radicands nonsquare.

2. **Single prime on three new known-factor families.** Include all
   native s divisible by one of f[17]=385090502977,
   f[18]=26226987237313, f[19]=36075741132577, with f[20] absent.
   The bridge has F*f[17]*B^2>EU and F*f[17]*p2>EU. Within
   1<u and s<=floor(EU/(F*B)), the exactly generated menu has
   58 known factors. The direct product recursion is independently
   matched against a partition by the first of the three factors.
   The u=1 portion is included in conclusion 1.

   There are 699 labelled finite signed/order progressions.
   They contain 12,576,651,035 addresses after the fixed 17/19
   residue veto and before the adaptive selector. Each line uses
   the cheaper of two CRT rectangles according to the verified
   exact visit count plus the number of residue pairs. There are
   112,551,767 CRT visits and 110,490 final terms. These are
   labelled address counts.

   For every line, one accumulation uses balanced exact integer
   chunks with residue checks in u. Its companion transposes the
   CRT, solves the remaining masks in the index and reduces after
   every factor. Counts, index sums and complete residues agree.
   Every product has unit gcd with its assigned actual block.
   Therefore no actual residual prime in this family can pass
   both original square conditions.

3. **99 complete small-stock signed intervals.** For s<=1588372
   the global height comparison allows the two-factor case.
   There are 37 known divisors s and 1,406 labelled signed
   intervals for j=1,...,19. Of 29,526 unordered block-pair
   projections, 11,566 pass order and height and 7,045 pass
   the additional 17/19 square masks. Exactly 99 intervals have
   empty pair union. Every one also has empty single-block
   union after the same square masks, and F*s<EL excludes u=1.
   This is a full exclusion in those 99 intervals, proved
   without product enumeration. The receipt lists their
   literal (s,j,phase) keys. The other 1,307 small-stock
   intervals retain at least one two-prime projection.

The two original seven-row anchors 1694572635 and 337744603 are
verified again with ordinary heights, both signed Gaussian norms and
their difference, both heads, 49 valuations and 42 inert conditions.
The original arithmetic qp3 negative is also replayed as a true
in-height divisor with two nonsquare integer radicands. The new
conclusions are scoped to the original fixed-U bridge and the
families given above.
