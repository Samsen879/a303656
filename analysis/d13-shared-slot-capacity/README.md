# Shared D13 slot capacities and a reduced stock-ratio exclusion

This increment uses the receiver 1694572635, the original signed
physical cuts, and the verified #3469/#3472 phases F=f34 at
tau=3124 and G=f36 at tau=19486. Its lower-depth exclusion uses
one fixed modulus, with no scan of the remaining ternary depths.

## A factorization-free region excluded at every remaining depth

Write ks=t_*/(3^3124 G) for the anchor coefficient and use z=k
on the F branch, z=13e on the G branch. The physical cuts give
the literal closed z interval [L,H] on each branch. The genuine
stock requires z to divide N on F and z/13 to be an integer
divisor of N on G. In either case, write the reduced ratio as

    z/ks = u/v with gcd(u,v)=1 and v>0.

Every genuine ratio has v|ks. The four mandatory retained TV
primes 101,131,139,9187 force z=±ks individually at their own
places. The inherited phase gives v3(z²-ks²)>=1. All these
primes are coprime to ks. Thus the reduced ratio satisfies

    u = c*v mod M,  M=3*101*131*139*9187=50687683149,

where c ranges over the 32 exact sign classes, including the
modulus 3. The v denominator must be coprime to M on an
original ratio. The count below may safely include other
points of the congruence lattice before that check.

Use the exact bound

    B = floor(sqrt(floor((M*ks-1)/(H-L)))).

For two pairs in a given lane with denominators at most B,
their cross determinant is divisible by M. Its absolute value
is at most (H-L)*B²/ks, strictly less than M. The determinant
is zero, so every such pair is on a single rational ray.
This also handles nonprimitive points and their multiples.

The lattice count uses u=c*v+M*y. With D=ks*M the number
of choices for y at v is exactly

    floor((H-ks*c)*v/D) + floor((ks*c-L)*v/D) + 1.

Summing over 1<=v<=B uses a Euclidean floor sum. To verify the
reduction, first remove the integer parts of both affine
coefficients. With 0<=a,b<m, write a*n+b=m*n'+b'.
Interchanging the two counts below the line gives the sum with
parameters (n',a,m,b') from the one with (n,m,a,b). This is
because the number of original indices i for level j is
floor((a*n+b-m*j)/a) for 1<=j<=n'. The case a=0 ends at
once. This handles the signed affine coefficients exactly,
without a traversal of denominators.

A prefix search recovers the first pair in each occupied lane.
For its reduced ray (u,v), the first permitted multiple in the
lane is M/gcd(M,u-c*v). The checker verifies this and the total
multiplicity, then tests v|ks. A ray failing that test contains
no genuine coefficient, irrespective of its lattice multiples.

| Phase | Denominators completely excluded | Nonempty sign lanes | Distinct reduced rays | Rays with v dividing ks |
|---|---:|---:|---:|---:|
| F tau=3124 | 1 through 1,241,222 | 4 | 3 | 0 |
| G tau=19486 | 1 through 2,140,780 | 4 | 4 | 0 |

There are five lattice pairs in each of the two closed boxes
after summing the lane counts. In F the reduced ratio
564093/363794 appears through its third multiple in two
lanes. The replay retains both occurrences. This exclusion
requires neither the W factorization nor a larger ternary
exponent. Equivalently, it excludes the high common-factor
region where ks/gcd(z,ks) is at most the stated bound.

## Two-line capacity on one original physical point

The following addition requires a single original signed point
(L',M',T',V') common to the two projections. In particular the
plus stock axes, with their directed signs, must agree
literally and both original root equations must hold. On the
physical signs L'<0<M', the two ordinates then give exactly

    P2=(-T'^2,L'*T'*V'),  P4=(-T'^2,M'*T'*V').

Only on this premise are the retained W2 and W4 prime powers
pooled. The replay checks the original W stock gcd is one,
and the separate unit tests from #3472 still apply. Statements
below count distinct maximal prime-power factors of the
pooled retained product. More generally they apply to a list
of pairwise coprime retained powers. They do not combine
packets on unrelated physical axes.

For the common R8 coordinate q, each retained W prime power
divides exactly one of q-qs and q+qs. Let Q be the union of
all four exact signed q intervals. This does not assume the
short box or require the two multipliers to have the same
phase sign. Set

    B_minus=floor(max_(q in Q)|q-qs| / 3^6249),
    B_plus=max_(q in Q)|q+qs|.

The divisor 3^6249 is compulsory on q-qs and is coprime to
the retained W powers. Every power greater than B_minus
must therefore occupy q+qs. The exact native comparison
(B_minus+1)^2>B_plus allows at most one such power across
the two retained W stocks. In particular the subfamily with
one such retained power from each W stock is impossible.
B_minus has 27471 bits. The receipt pins its exact integer
by digest.

There is a separate occupancy theorem using the z slots.
Write es=N/ks and J1=13*3^16362*F*es. Because ks is a unit
at all retained W primes and J=ks*J1, the two high slots can
be divided by ks. Use the four effective slots

    z-ks, z+ks, G*z-J1, G*z+J1.

Let C_low be the maximum magnitude of either low slot at the
two inclusive z endpoints, and let C_high be the analogous
maximum for the high slots. The square load of each retained
W power occupies exactly one slot. The threshold

    B_z = max(floor(sqrt(C_low)), floor(C_high^(1/4)))

forces every power larger than B_z off both low slots. Two
such powers cannot occupy the same high slot, since the square
of their product is greater than C_high. Thus at most two
such powers occur across the two lines. The exact B_z values
have 17065 bits on both branches. These capacity theorems
neither factor the two W stocks nor claim that an admissible
packet actually contains a power in the stated size class.

## Exact adverse to automatic W-slot separation

The opposite signs of the original W owner equations force
different *high q* signs when both powers occupy q+qs. They
do not force different z slots.

The local countercontrol uses the genuine W2 prime 244843 and
W4 prime 10477, and the four mandatory TV primes. It constructs
one z and one q inside the actual F coefficient and positive
short q intervals. Both W primes enter the same z-ks slot
to their second power and the same q+qs slot, with opposite
high q signs as required. Both calculated Delta values have
exact valuation 6249 and belong to the original real signed
cut. They even agree modulo 3^6250 times the square of the
product of the six primes, an exact 10037-bit modulus. Their cross-multiplied numerators differ, so there is no common
exact Delta. The proposed z and q also fail their stock/divisor
tests. This is a residue and height control with no claim of
one actual shared point.

The inherited genuine f34/f36 real stock controls, the two
seven-row anchor contracts, all signed endpoints, and both
literal k=N/e checks are replayed by the byte-pinned
predecessors. No new synchronization claim or GitHub write
is involved.

## Offline replay

sources.json maps all required byte-pinned public files.
Place the five original inputs under one directory and use
the exact phase and cross-slot Python sources:

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase.py /path/to/cross.py | cmp receipt.json -

The saved checker was replayed with the public pinned
arithmetic and the verified original bridge endpoints.
