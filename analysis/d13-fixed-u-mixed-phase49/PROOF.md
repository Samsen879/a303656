# Mixed residual factors and exact high phases on the frozen D=13 bridge

## Scope and inherited controls

The original fixed U has receiver tag 1694572635. We retain the
positive-R, negative-L high-t bridge and 192-bit complement sector
where blocks 34 and 36 are absent from k. Write

    H=f[34] f[36], N=N0/H, e=N/k, d=He, t=gk, g=3^22610.

The exact interval [E0,E1] is replayed from the original source.
Every literal e in that interval uniquely decomposes as s r with
s in the previous known prime-power inventory P and r in the
remaining product R from blocks 29,30,31,32,33,35. This follows
from N=f[28] P R, gcd(P,R)=1 and the already certified prime
f[28]>E1. The previous proof excludes r=1, r=q alone, and
j>=50, where q=797493430081 and j=v3(L)=v3(M).
Both original seven-row anchors are rebuilt and checked for ordinary
height, both heads, the signed Gaussian norms and their difference,
49 exact valuations and 42 inert nondivisibilities.

## Two genuine further factors and selected-curve certificates

The checker certifies

    factor                     reduced block       multiplicity  order of 3
    p2=18989666581892763852612577    29, after q removal   1          2448
    p3=55432752090077377             32                   1          7344.

Primality follows by base-2 Pocklington using respectively the known
factors (14022781,7717664509) and (269572596143) in p_i-1.
Those auxiliary factors are proved prime by trial division. Exact
division against the frozen products and reduction of the order
modulo its prime divisors prove the remaining table entries.

The independent extraction certificate uses Montgomery projective
arithmetic on the original cofactor for each block. With first
scalar K=lcm(1,...,15000), of bitlength 21628, the first Z-coordinate
is a unit. The selected Suyama parameters 68 and 34 and additional
prime multipliers 148859 and 84313 give exact Z-coordinate GCDs
p2 and p3 respectively. The verifier uses one fixed curve per
cofactor, 21627 first-ladder iterations and the stated final scalar.
It requires no replay of the exploratory curve search.

## Complete six new residual classes

For each listed r, the exact s interval is [ceil(E0/r),floor(E1/r)].
A meet-in-the-middle join over all native s|P generates each literal
complement e once. The verifier checks e|N, the original height,
gcd(e,R)=r and the mandatory f[25]|k. Its cut table is

    r          literal  ternary square phase   both f[25] squares   signed axis in height
    p3            873           100                    29                    2
    q p3          124            16                     7                    2
    p2            239            30                    13                    0
    q p2           11             0                     0                    0
    p2 p3           7             1                     0                    0
    q p2 p3         0             0                     0                    0

Exactly 1254 literal in-height complements occur, 135 of them
actually mixing q with a new factor. For every field survivor, the
previous inverse-square result determines at most one signed axis.
All four whose axis is in height fail both w|13A/g and the same-axis
quartic modulo f[25]. Thus all six new residual classes are empty
before full trace evaluation.

The literal mixed divisor

    e=6065816916062199861209125813070686788456503315399162885777

has residual multiplier q p3. It has k=1 mod 864 and j=2. The two
actual original radicands are local squares at 2,3,13,17,19,f[25].
The unique recovered axis is in the a interval, yet fails the
integer division and the correlated quartic, whose value is

    3662350905771592594161235814220717388939018819689832343 mod f[25].

The verifier checks both radicands directly as integer nonsquares.
This is a literal mixed-divisor local positive and exact negative,
with the original selectors.

## Complete phase 49 and the high mixed-q sector

On the original bridge the exact common ternary square phase j
forces

    sigma-(13He)^2 = 3^(2j) mod 3^(2j+1).

Indeed both original radicands have this reduction since g and
52A are divisible at the required precision, and the leading
square unit is 1 mod 3. With unit derivative the two roots are
obtained by exact Hensel lifting. Intersecting with the necessary
e=1 or 17 mod 96 gives two closed integer progressions.
Their common step is 32*3^(2j+1).

For full j=49, clip both progressions at [E0,E1]. Each contains
23677511 terms. Every consecutive batch (at most 64 terms) has
unit GCD of its exact product with R. Thus none of the 47355022
literal addresses contains a residual stock prime. The inherited
exclusion of r=1 then closes the entire j=49 layer, including the
sector with none of blocks 22,23,24.

For the mixed-q sector write e=q u. As q is prime to the phase
step, each residue for e divides to one residue for u modulo the
same step, clipped at ceil(E0/q) and floor(E1/q). A mixed e needs
u to have a prime in R/q. For every phase j=37,...,49 the exact
GCD of each product batch with R/q is one. The address count
across these mixed-q quotient lanes is 18866942. Thus any
possible number involving q plus another residual factor must
have j<=36. This argument handles an arbitrary number of other
residual factors, not just the two newly extracted ones.

The two proofs together make 66221964 term checks in 1034729
exact product batches. Tests beyond j=49 are inherited and
are not replayed. The optional GMP helper uses balanced integer
products and literal GCDs, with identical Python arithmetic
available as the reference verifier. A native helper control
takes u=e/q for the literal mixed control above and returns p3
from its one-term GCD; u=1 gives a unit.

The conclusions concern only this fixed-U branch and the exact
sectors named. Mixed residual products outside the enumerated
support in lower phases, and other j<=48 residual families,
remain open subject to the earlier closures.
