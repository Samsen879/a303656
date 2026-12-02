# Mixed q on the signed fixed-U D=13 complement bridge

The receiver is tag 1694572635. The original signed sector has positive
R (trace), negative L, high t, and blocks 34 and 36 out of k. The
embedded byte-pinned proof fixes [EL,EU] and gives the literal equations

    e | N, k=N/e, d=H e, t=g k, H=f[34]f[36], g=3^22610
    L^2=sigma-(g k-13 H e)^2, M^2=L^2+52A.

The setup independently reruns both original seven-row anchors
1694572635 and 337744603 with ordinary height, both heads, the signed
Gaussian identities and their difference, all 49 exact valuations and all
42 inert nondivisibilities. The literal mixed complement
6065816916062199861209125813070686788456503315399162885777
is an in-height divisor, has residual multiplier q*p3 and j=2. Both
signed radicands pass the named local square checks and fail the exact
integer square tests. Its 80-term exact GCD control detects p3 at index 37.
A 20,493-term literal prefix of a j=47 lane gives a separate exact
integer-product comparison.

## Full factor-count bound across the remaining mixed q phases

Let R_stock be the product of the six residual blocks, already coprime
to the known prime-power stock P. The three literal primes are

    q=797493430081
    p2=18989666581892763852612577
    p3=55432752090077377.

Each occurs to power one in R_stock. Put R'=R_stock/(q*p2*p3).
The six disjoint blocks of R' retain exact orders M_i of 3 for each
prime factor. These are respectively 2448,2736,5168,7344,8208,46512.
Hence every such prime is 1 mod its assigned M_i.

The previously certified floor for primes in R' is 4,230,241,393.
Two new consecutive intervals end at

    floor(sqrt(EU/(q*p2)))           =  20,205,053,355
    floor(fourth_root(EU/q))         = 296,728,550,908.

Each bound is chosen by an entire multiplicity exclusion, not a scan
cutoff guessed from the data. In each interval, the progression of
integers 1 mod M_i exhausts the possible prime divisors of its block.
All twelve corresponding products have unit gcd with the assigned
cofactor. The pinned interpolation source computes the exact products
from block polynomials, even in the largest progression of 112,958,945
terms. The bound for all primes of R' is therefore

    B=296,728,550,909.

Every surviving mixed q candidate now factors as e=F s u, s|P, u|R',
where F in {q,q*p2,q*p3}. The included predecessor excludes simultaneous
p2,p3, and excludes all pure residual choices supported only by q,p2,p3,
so u>1. Counting primes of u with multiplicity, let k=Omega(u). Then

    F=q        implies 1<=k<=3
    F=q*p2     implies k=1
    F=q*p3     implies 1<=k<=2
    s <= floor(EU/(F B^k)).

For example the limit for s is 1,375,816,987 when F=q*p2 and 1,588,372
when F=q*p3 and k=2. All these bounds apply across the exact original
bridge, hence in particular at j<=35.

For finer allocations, let L_i=1+M_i ceil((B-1)/M_i), and let c_i be
the multiplicity assigned to the i-th remaining block. If W=product
L_i^c_i, each prime ell from block i must satisfy

    L_i <= ell <= floor(EU L_i / (F s W)),     ell = 1 mod M_i.

This follows by bounding every other factor with multiplicity. Also
u=1 mod gcd(M_i:c_i>0), which intersects the signed Hensel/CRT e phase
at fixed F,s without listing individual integers.

## A real large-known-factor subfamily computed by CRT counts

For i=22,23,24, take s=f[i] d0 with d0|P/f[i]. Height forces a single
extra prime from R' when q occurs, since EU/(q*f[i])<B^2. The same
bounds exclude p2, and EU/(q*p3*f[i])<B excludes any additional R'
factor in the p3 case. The pure q*p3 case was already excluded.

Enumerate only the admissible known d0 values, intersect the candidate
prime interval with its block order and the exact original j-phase,
and apply the two original radicand tests at 17 or 19 when the block
order fixes that residue. The j=1,...,21 ledger, before the actual
divisor test, is

    known block  d0 before CRT  d0 after CRT  labelled lanes  max j
       22             61            40            899         14
       23             61            35            788         12
       24             53            28            652         13

The predecessor excludes j>=22 for these contained known blocks.
The count uses interval endpoints, so it does not multiply every
prospective address. It does not establish existence of a remaining
prime divisor at any surviving label.

## Full phase exclusions for two named residual inclusions

For F=q*p2, compute the product of all complement quotients e/F having
j=11,...,35. For F=q*p3, use j=20,...,35. In each case the Hensel/CRT
lanes are cut by the exact original height interval. There are 16
nonempty lanes each, respectively 6,419,328 and 5,676,200 quotient
addresses. Every product has unit gcd with R_stock/F. The pure F
class was already excluded, so these close both declared ranges.
Along with the inherited mixed-q high-phase exclusion, F=q*p2 can
only remain for j<=10, and F=q*p3 only for j<=19.

The broader mixed q branch with neither p2 nor p3 is open in general,
subject to the proved bounds. This package makes no all-D=13 or
unrestricted fixed-U claim.
