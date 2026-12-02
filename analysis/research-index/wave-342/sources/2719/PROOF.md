# Cross-phase compression for the original fixed-U D=13 qp3 bridge

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and receiver
tag 1694572635. Use the original positive R, negative L, high t
branch with blocks 34 and 36 out of k. The pinned precursor fixes

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k,
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

Put D=13H and F=q*p3. The 37 low-s choices s|P satisfy
s<=1588372. With E=F*s and the proved floor B=296728550909,
F*B^3>EU and E<EL. Therefore any original e=E*u in this
family has a residual part u with one or two prime factors,
counting multiplicity. The fixed signed height box is

    L=ceil(EL/E) <= u <= U=floor(EU/E).

All counts in this certificate concern the projected order and
original 17/19 square gates within the literal signed box. The
actual division u|R1 and the remaining square gates are separate
requirements for a genuine representation.

## One simple 3-adic root for all phases on each sign

D is a 3-adic unit, sigma=1 mod 3, and g=0 mod 3^35.
Let rho be the unique root of D^2*rho^2=sigma with rho=1 mod 3.
Use rho_phi=rho for phi=1 and rho_phi=-rho for phi=17.
The original phi gate on e mod 32 is preserved.

The original phase j requires
sigma-(D*e)^2 = 3^(2j) mod 3^(2j+1).
For that sign the exact class is

    e = rho_phi*(1+3^(2j)) mod 3^(2j+1).

Indeed its square gives sigma-(D*e)^2 =
-2*sigma*3^(2j) = 3^(2j) at that precision. Uniqueness in the
specified sign follows by subtracting the two square equations,
since the sum of two units in the same sign is a unit. For an
actual integer k the original T equals -D*e at the required
precision because g*k is a multiple of 3^35. One Hensel lift to
35 digits serves every phase here. The code independently compares
the formula to both literal phases from the precursor for j=1..17.

## Order union in six rules with phase-independent lower endpoints

The six residual block orders are 2448,2736,5168,7344,8208,46512.
A singleton has order modulus M_i and lower bound L_i, the
least value at least B which is 1 mod M_i. A pair has modulus
gcd(M_i,M_h) and floor L_i*L_h. Same-block pairs are included.
One rule (m,l) covers another (m',l') if m divides m' and
l<=l'. The address union of the 27 rules is the union of

    block labels   modulus       exact lower bound
    29              2448          296728552513
    30              2736          296728551649
    31              5168          296728554689
    29,30            144          88047833620086729243937
    29,31            272          88047834522141528883457
    30,31            304          88047834265768057632161

For example each of 32,33,35 has order divisible by one of 29,30,31.
Replacing a block by a dominating singleton lowers its floor and
weakens both the singleton modulus and every pair gcd modulus.
Pairs of equal replacements are covered by their singleton.
The verifier checks exact domination for all 27 rules.
Original candidate allocation labels can be recovered using
all 27 tests and are retained in the receipt. The reduced
rules generate the address union.

The six remaining rules have 3-part at most 9. For every j>=1
the phase residue of u is rho_phi/E modulo 9 because
1+3^(2j)=1 mod 9. Thus their 3-parts can all be decided once.
The unreduced labels can depend on j=1, as v3(7344)=v3(8208)=3.
There are 1,064 active band records whose allocation list changes
at j=1. In the real case s=193, phi=1, u=2 mod 323, the pair
label (32,33) is available at j=1 and absent for j>=2. The
lower envelope of the whole union remains the same.

Fix s,phi and r=u mod 323. The original joint 17/19 masks are
functions of E and r. With P0=32*323=10336, combine the e mod 32
gate with r to obtain one residue a0 for u at this modulus.
Every coprime part of an order rule divides P0. The applicable
rules in this residue yield one lower envelope, and the upper
floor comes from the original U. This gives one clipped band

    u=a0+P0*x,  A<=x<=C

for the order union and 17/19 masks, shared across all depths.
No addresses are visited to construct the bands.

## Disjoint phase counts via exact base-nine descent

Put alpha=(rho_phi/E-a0)/P0 in Z_3 and
gamma=rho_phi/(E*P0) mod 3. The phase is

    x = alpha + gamma*3^(2j) mod 3^(2j+1).

For each band count the residue class exactly between A and C.
A second count descends through base-nine digits of alpha. At
depth j, among x sharing the first 2j digits, write
x=r+3^(2j)*y. If the next base-nine digit of alpha is d_j,
the terminal branch requires y=d_j+gamma mod 3. The branch
continuing deep requires y=d_j mod 9. Count the terminal
class by two floor divisions, and pass the interval
[ceil((lo-d_j)/9),floor((hi-d_j)/9)] to the next layer.
The terminal and continuing branches are disjoint, since
gamma is a 3-adic unit. Starting at j=1, repeated descent
consumes the same one band. The implementation compares every
count with the direct independent residue formula.

For j=1..15, 2,427 active common band records replace 36,405
separate nonempty phase bands. They represent exactly
239186490336069978744440 necessary signed addresses. The receipt
gives each phase count, each physical signed interval and
all applicable labels. For example j=15 has 9293707339
projected addresses. The 1,035 unresolved signed intervals in
these phases retain their previous exact-divisor status.

## Why a single arithmetic progression of eligible points cannot span phases

Within fixed s and sign, all phase addresses have initial
nonzero digit relative to rho_phi/E in an even position 2j,
and that digit has a fixed specified value in F_3. If j<k,
the 3-adic valuation of the difference of any two of their
points is exactly 2j. The classes are disjoint.

Suppose three or more consecutive terms of an arithmetic
progression are all phase-eligible. Since every e is a 3-adic
unit, the step is a multiple of 3, so all terms use the same
sign. Let h be the 3-adic valuation of the step in the u
coordinate. If the difference from rho_phi/E has valuation
less than h, its leading digit is invariant and the terms
occupy a single phase. Otherwise the first three terms exhaust
the three digits at position h relative to the root. One of the
nonzero digits is forbidden when h is even, and both are
forbidden when h is odd. Thus no progression of at least three
consecutive eligible terms spans more than one phase.

For an actual control take the first signed u endpoints from
the separately pinned j=16 and j=17 certificates at s=1326817,
phi=1. The two endpoints and the subsequent equal-step point
all lie in the literal physical interval:

    103185695620678096080769   v3=32, unit=1
    103185932807262269116417   v3=34, unit=1
    103186169993846442152065   v3=32, unit=2

The valuations and first units concern sigma-(D*E*u)^2.
The third point fails the original lower-square condition.

The verifier independently regenerates the first/last indices,
both signs, and the projected address counts of all signed
j=16 and j=17 intervals, including the five zero intervals
at each depth. The two earlier union totals are recovered exactly,
1032634136 and 114737129, from their independent receipts.
The pinned setup replays both real seven-row anchors 1694572635
and 337744603, including both oriented Gaussian norms and their
difference, both heads, ordinary heights, all 49 exact valuations,
and 42 inert conditions. The true in-height qp3 divisor with both
original signed squares failing is also replayed as a control.
