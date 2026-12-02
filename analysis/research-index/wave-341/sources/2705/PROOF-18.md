# Exact finite signed phase j=18 on the original fixed-U D=13 qp3 bridge

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d. Use receiver
tag 1694572635 in the original positive R, negative L, high t branch,
with blocks 34 and 36 out of k. The pinned precursor supplies
the literal endpoints and equations:

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

There is no change to the signs, the height or the actual stock.
Write F=q*p3=44207255603145529268429377537 and e=F*s*u, with
s|P and u dividing the literal residual stock
R1=R_stock/(q*p2*p3). The proved prime floor is B=296728550909.
For s<=1588372, the input is the 37 actual known-stock choices.
The two exact inequalities F*B^3>EU and F*s<EL imply
1<=Omega(u)<=2, with repetition counted. The inherited j>=20
proof and the preceding 99 signed-interval exclusions are
separate inputs.

The finite j=18 branch has 74 signed intervals. Five were
excluded by the earlier 17/19 pair-and-single obstruction,
at (s,phase)=(193,17),(577,1),(577,17),(6529,17),(55777,17).
This certificate closes the other 69, in both original signs.
After the separate j=19 closure, 1,173 intervals remain unresolved
within the original 1,307-interval ledger.

## Closed interval and joint square transfer

The original Hensel phase and inclusive ordinary-height endpoints
give a finite arithmetic progression I for u at every (s,j,phase).
The verifier checks E*a>=EL and E*last<=EU with E=F*s, and checks
that moving one stride out past either end leaves the height box.
For each of the six true order blocks put L_i=1+M_i*ceil((B-1)/M_i).
A singleton from i must occur at u>=L_i and u=1 mod M_i. A pair
from i,h must occur at u>=L_i*L_h and
u=1 mod gcd(M_i,M_h). Multiplicity is allowed, including i=h.
The complete old pair projection is matched to its exact digest,
and old pair and new singleton progressions are clipped inside I.

On the same u, read both original signed radicands modulo the fixed
panel 7,11,13,17,19,23,31,37,41,47,61,79,89. Every genuine residual
prime exceeds the panel primes, so u is a unit. At 17 cancel the
known power in N/e first. When v17(E)=1, T is divisible by 17
and the upper radicand has a forced square factor 17^2; the read
after division is periodic modulo 17 in u. The literal 41^2 unit
square table equals the lifts of the computed period-41 mask.

Use congruences on the progression index x of u=a+b*x, 0<=x<n.
Let P be the effective 17/19 period, dropping any prime dividing b
only once its fixed residue is checked. The 7 and 11 masks are
joined at period Q=77. The verifier checks gcd(P*b,Q)=1 on each
line. For each allowed old class r, the forward construction
tests the offsets r+P*t for 0<=t<Q, clipped at n; the reverse
construction independently forms Q-classes from the u-residues and
joins the P-classes by reverse CRT. Equal sorted least residues
certify the entire result modulo P*Q. On each such residue the number
of allowed indices is 1+(n-1-r)//(P*Q). Complete terminal lists are
compared once using actual u-residues and once independently
using the remaining masks in x. The extra CRT join advances
7 and 11 without changing the joint residue set.

Deduplication uses (s,j,phase,u) and records every possible order
allocation for that u. All true u divide R1. For any finite window
S, h=gcd(R1,product(S)) has gcd(h,u)=gcd(R1,u) for every u in S.
This follows by taking prime valuations. The receipt compares
this batch result with direct gcd for each enumerated u.
If an exact divisor were found, the two-block allocation would
also require gcd(u,R_i)*gcd(u,R_h)=u with both block floors;
one-block allocations would require divisibility by R_i. Literal
division e|N and both whole-integer square reads follow for genuine
allocations. Here all gcds are units.

## Exact finite results

    Newly excluded signed intervals      69
    Pair and singleton projections       372 + 113
    Labelled order addresses             56124453
    Labelled after 17/19                 26669806
    Labelled after 7/11 as well           8312609
    Labelled after full panel                 333
    Unique signed (s,j,phase,u)               160
    Signed intervals containing these         11
    Nonunit gcds with literal R1                0
    Exact residual divisors                    0

Each sign contains 80 of the 160 projected u-values. The receipt
provides them all with their inclusive native endpoints and block
allocations. The projections are finite necessary conditions.
The exact unit gcds close the 11 intervals having modular passes,
and the other 58 already have empty modular intersection.

Six labelled pair projections have one clipped address passing
the old 17/19 masks, all failing the joint panel. For example,
(s,j,phase)=(443713,18,17) and the (31,31) projection give
u=310765283019529235551601 and physical height coordinate
e=6095764823722695269936741994902882611432686060573734434481.

The genuine original in-height qp3 control
e=6065816916062199861209125813070686788456503315399162885777
has u=e/q on its real j=2 progression of step 7776. Place the
literal divisor at both an inclusive lower endpoint and an
inclusive upper endpoint of two clipped subintervals. The
batch gcd detects it on both, and its adjacent indices fail exact
division. Both whole-integer signed radicands of the control
remain nonsquares.

The pinned setup rechecks both true seven-row anchors
1694572635 and 337744603, including both oriented Gaussian
norms and their difference, the two heads, ordinary heights,
49 exact valuations, and 42 inert conditions.
