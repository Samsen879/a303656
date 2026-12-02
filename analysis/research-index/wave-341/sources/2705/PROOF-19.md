# Exact finite signed phase j=19 on the original fixed-U D=13 qp3 bridge

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and the receiver
tag 1694572635 in the original positive R, negative L, high t branch,
with blocks 34 and 36 out of k. The byte-pinned predecessor fixes the
literal integer system

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k,
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

Write F=q*p3 and e=F*s*u, where s|P and u divides the actual remaining
stock R1=R_stock/(q*p2*p3). In this branch
F=44207255603145529268429377537, the proved residual prime floor is
B=296728550909, and F*B^3>EU. Thus u has at most two prime factors
counting multiplicity. The selected small-stock branch has
s<=1588372, so F*s<EL and u=1 is unavailable.

The preceding certificate has 1,307 unclosed small-stock signed
intervals. This increment closes its full terminal phase j=19:
65 previously unclosed intervals. The nine previously closed
j=19 intervals are inherited. The remaining 1,242 other signed
intervals of the input are outside this calculation.

## Joint necessary conditions before factorization

The exact labelled signed progression I for u comes from the
original Hensel phase and both clipped ordinary-height endpoints.
For genuine residual block i the exact prime order M_i implies
ell=1 mod M_i. Put L_i=1+M_i*ceil((B-1)/M_i). A single prime must
visit the ordered progression with lower endpoint at least L_i;
a pair from i,h must have its product in the progression cut by
u>=L_i*L_h and u=1 mod gcd(M_i,M_h). An unordered pair permits
i=h, including a repeated prime. The minimum-cost terminal check
depends only on the projected integer u.

For every projection impose both original radicand-square
conditions on the *same* u modulo the fixed panel

    7 11 13 17 19 23 31 37 41 47 61 79 89.

This uses the signed trace T=g*N/(F*s*u)-13*H*F*s*u. All residual
prime factors exceed the panel primes, so u is a unit at each.
Cancel the known power v17(F*s) in N/e before taking the
residue. If v17(F*s)=1, both contributions to T are multiples
of 17; the upper radicand has a forced 17^2, and its square
test after division depends only on u mod 17. The program
checks 17^2|N and 17^2|(sigma+52*A). At 41 it checks the full
unit table modulo 41^2 and uses its exact period-41 projection.
Other panel tests use both radicands modulo the respective prime.
The panel is fixed from the prior selector and the native
inert/orientation primes 7 and 13. No unknown primes are enumerated.

Intersect the exact 17/19 index classes by two independent
methods, a direct period table and reverse CRT, and compare the
complete surviving integers using u-space and index-space
secondary reads. Old pair projections are reconstructed and
matched to the predecessor's exact digest. Single-block
progressions are reconstructed by two generalized CRTs. Deduplicate
only within a signed interval and retain all eligible allocations.

A necessary factorization-free test is u|R1. Independently,
gcd(u,R1) is computed directly and by a product window: for a
window S let h=gcd(R1, product(S)); for each u in S,
gcd(u,R1)=gcd(u,h). This is exact at every prime valuation.
If there is a full divisor hit, for a two-block allocation
coprimality gives its individual parts gcd(u,R_i), gcd(u,R_h);
their product must be u and each part must meet its block floor.
For a one-block allocation test u|R_i. Every retained true
allocation is then checked with literal e|N and the two whole
integer squares. The observed unit gcds exclude the whole family
already at the first exact divisor test.

## Results and controls

    signed intervals                    65
    pair / single projections           347 / 84
    labelled order addresses            6236010
    labelled visits after 17 and 19      2963323
    labelled terms after full panel      26
    unique (s,j,phase,u) addresses       13
    nonunit gcds with R1                 0
    exact divisors                       0

The 13 addresses lie in four signed lanes and the receipt
contains every lane, its literal endpoints, modular windows
and selection digests. There are also 27 old pair projections
with one clipped address passing the 17/19 masks. The fixed
secondary masks reject them. For example the original
(s,j,phase)=(74593,19,17) projection (31,31) has the single
address u=1835924019716167523655665 and the actual height
coordinate e=6054054587466154110164023105871585865108551719914547453265.

The original genuine signed qp3 divisor control is
6065816916062199861209125813070686788456503315399162885777.
With u=e/q its native j=2 progression has step 7776. Place
this true divisor at the inclusive upper endpoint of one
two-address subinterval and the inclusive lower endpoint of
another. The gcd certificate detects it in both, while the
adjacent address fails exact division in each case. It is in
the original ordinary-height range and its two exact integer
radicands are nonsquares.

Original anchor tags 1694572635 and 337744603 are independently
reconstructed by the pinned setup, including both oriented
Gaussian norms, their difference, both heads, ordinary heights,
all 49 exact valuations and all 42 inert conditions.
