# Fixed-U D=13 qp3 phase 16, signed projection union and exact bit masks

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and receiver
tag 1694572635. Use the original positive R, negative L, high t
branch with blocks 34 and 36 outside k. The pinned predecessor
fixes the exact inclusive height box and both signed equations:

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

Write F=q*p3=44207255603145529268429377537, e=F*s*u, s|P and
u|R1=R_stock/(q*p2*p3). In the low-s family s<=1588372, the
certified floor B=296728550909 satisfies F*B^3>EU and F*s<EL,
so u has either one or two prime factors counted with multiplicity.

## Stride applicability and exact interval union

For both original signs the native progression is u=a+b*x,
0<=x<n and b=32*3^(2j+1). The program checks both closed physical
height endpoints and the adjacent indices beyond each endpoint.

The actual order blocks have M_i equal to
2448,2736,5168,7344,8208,46512. For a prime from i the relative
congruence is u=1 mod M_i and the lower floor is
L_i=1+M_i*ceil((B-1)/M_i). For a pair from i,h these become
gcd(M_i,M_h) and L_i*L_h. The pair formula includes i=h.
Every original M_i divides 32*3^3*323. For every j>=1 here,
323*b is a multiple of each M_i and hence of each pair modulus.
The index stride of an eligible projection is d=M/gcd(M,b),
so d divides 323, exactly. This establishes the transfer
condition without using arithmetic on unknown prime sizes.

Within each native x residue modulo 323, every clipped
projection is either empty or a tail up to the same closed
upper height. Retaining the earliest start gives its exact
union, with at most 323 tails. A second construction reads the
literal order congruence and lower height directly on each
323-class and confirms every start and every label. The
input pair ledger is regenerated and checked against its pinned
digest. Omitted pair projections were already excluded by the
exact 17/19 reads. All nonempty singleton projections are used.
At j=16 the measured stride ratio histogram is:
1: 43, 17: 119, 19: 175, 323: 151.

## Independent terminal screening

The native 17/19 joint square tests are constant over each
323 residue. Merge the fixed 7,11,13 panel at period 1001
through forward offsets and reverse CRT. Both constructions
check the same complete set of closed-tail starts (c);
the common step is S=323323. The remaining primes are
23,31,37,41,47,61,79,89, as in the previous phase. Original
normalizations at 17 and exact unit lifts at 41^2 are retained.
For every prime both square conditions belong to the same u.

The Python terminal path certifies a packed slice of at most
2048 indices x=c+S*t. For fixed p the checks on u=a+b*x are
periodic in t modulo p. Build a p-bit word from the literal
residue calculation, duplicate it by binary shifts, AND the
words for all remaining primes, and mask to the exact slice
length. A set bit identifies one surviving index. There are
no floating arithmetic tests of membership.

The independent C++17 path reads the remaining conditions in
index residues x mod p and visits every index in each CRT
tail once. It verifies the step residues are distinct and
counts every visited index. The two paths compare the complete
ordered survivor lists and their total address counts. The
C++ path uses checked uint64_t progressions, which cover all
here, including the native length 16,551,802,878. The Python
path uses arbitrary precision. Each recovered label is
verified against the original u residue and floor.

Every genuine u divides the literal R1. Direct gcd on each
candidate is compared with the window method: for
h=gcd(R1,product(window)), gcd(h,u)=gcd(R1,u) for every term.
This follows by taking prime valuations. If a full divisor is
present, the verifier checks its correct native block allocation,
exact e|N and both signed whole-integer squares. All terminal
gcds here are units.

## Exact j=16 ledger

There are 74 original signed intervals over the 37 known
low-s choices. Five already closed under the previous 17/19
certificate are (s,phase)=(193,17),(577,1),(577,17),(6529,17),
(55777,17). This increment closes all 69 remaining intervals
of j=16. After the distinct phase 17,18,19 certificates,
1,035 intervals from the original remainder are open.

    pair and singleton projections       372 + 116
    labelled addresses                  4546080457
    labelled after 17/19                2160258913
    union addresses                      2125287687
    union after 17/19                   1032634136
    union after 17/19/7/11/13             297101526
    nonempty 323-tails                        5647
    terminal unique signed addresses         13122
    signed intervals with terminal passes       27
    actual nonunit gcds with R1                   0
    exact divisors                                0

The union counts include all singleton rows and the retained
pair rows. The receipt lists every final projected integer
with its block provenance: 6808 at phase 1 and 6314 at
phase 17. These are necessary addresses, each ruled out by
exact inventory divisibility.

For the native endpoint control s=1326817, the two starts
are 103185695620678096080769 and 103185700187606203123121,
step 177889938129776736 and length 12474 in both signs.
The union has 656 points in 17 tails on either sign. The
17/19 masks leave 310 and 308; the next three leave 88 and
87. Both complete intersections are empty.

The genuine in-height qp3 control at
e=6065816916062199861209125813070686788456503315399162885777
appears at either inclusive end of a two-address cut of its
real native j=2 progression u=e/q. Both adjacent addresses
fail actual division, while both signed integer radicands of
the control are nonsquares. The pinned original anchors
1694572635 and 337744603 are independently rebuilt and
checked for both oriented Gaussian norms, their difference,
both heads, ordinary heights, 49 exact valuations and
42 inert conditions.
