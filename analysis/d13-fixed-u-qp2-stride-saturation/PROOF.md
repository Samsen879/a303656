# Fixed U, qp2: local saturation of the existing progression steps

Frozen repository: Samsen879/a303656.
Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.

This is a new audit of the 17 surviving (s,i) pairs and j=1,2,3.
It reads the byte-pinned prime-split certificate as input and does not
repeat the earlier modular-product scans. Use the original fixed U,
same signed physical interval [EL,EU], t=g*k, d=H*e, k=N/e, and
e=F*s*ell with F=q*p2. All counts are by progression label. No
remaining pair is declared closed by integer divisibility.

## Exact obstruction for a same-step local test

For an ell progression with step b, the compatible primes are those
dividing b. One always has 2,3,11,41. Each individual step has exactly
the additional primes in the table below. Write h=v_p(e), u=e/p^h.
Whenever p divides the ell step, u modulo p and h are fixed, and
h<=v_p(N) on the whole progression. Thus k=N/e is integral in Z_p:
use (N/p^h)/u. Factoring the raw e-step F*s*b gives spurious apparent
compatibility from primes dividing F*s. The quotient uses u, so such
a prime need not have a constant normalized reading along the ell
progression. The true unit-part progression step is (F*s/p^h)*b.

Put Q=Sigma-R^2, R=g*N/e-13*H*e, and Q'=Q+52A.

* At 2 each e is 1 or 17 mod 32, R=12 mod 32 and both radicands are 4
  mod 32. Each has valuation 2 and unit 1 mod 8. Thus both are squares
  in Z_2. Since v_2(A)=4, the two original a,b valuations are 1 and 3.
* At 3 the exact j-phase gives Q,Q'=3^(2j) mod 3^(2j+1), because t is
  divisible by 3^22610 and v_3(52A)=22610. This gives two squares of
  valuation 2j. Their sum/difference gives the original unordered
  allocation {j,22610-j} to 13a,b.
* At 11 and 41 all selected residues give two nonzero square units.
* At 17 and 19 the table records normalized residue pairs. Each
  entry is two nonzero squares. In the h=1 rows at 17 the pair is
  Q,Q'/17^2, otherwise Q,Q'. In detail, v_17(N)=2 and
  (Sigma+52A)/17^2=1 mod 17. For e=17u,
  R=17*(g*(N/17^2)/u-13Hu), so the normalized reading depends only
  on u mod 17 and is constant on the progression. For h=0,2 the
  trace itself suffices modulo 17. At 19, N is a unit and e mod 19
  fixes the unnormalized reading.

| s | i | Lines | Extra step primes | h17 | mod 17 normalized | mod 19 |
|---:|---:|---:|:---|:---|:---|:---|
|17|31|480|17,19|1|(9,2)|(11,11)|
|193|30|240|19|—|—|(1,1)|
|289|31|480|17,19|2|(13,4)|(4,4)|
|769|29|240|17|0|(8,16)|—|
|769|30|240|19|—|—|(16,16)|
|769|31|480|17,19|0|(8,16)|(16,16)|
|769|32|160|17|0|(8,16)|—|
|769|33|160|19|—|—|(16,16)|
|769|35|240|17,19|0|(8,16)|(16,16)|
|3281|29|240|17|1|(9,1)|—|
|3281|32|160|17|1|(9,1)|—|
|6529|30|240|19|—|—|(4,4)|
|6529|33|80|19|—|—|(4,4)|
|13073|29|240|17|1|(9,9)|—|
|13073|30|240|19|—|—|(16,16)|
|13073|32|80|17|1|(9,9)|—|
|13073|33|80|19|—|—|(16,16)|

Every square unit at an odd prime has a Hensel square root. This gives
the two original roots to arbitrary depth at every compatible prime,
for **every address** in all 4,080 progressions. There are zero
additional same-step exclusions in the original square/Gaussian
integrality test. The verifier checks 22,080 lane-prime profiles.

The Gaussian coordinates impose no extra condition here. Choose any
local square roots L,M, put T=(M-L)/2, bminus=(M+L)/2, a=T/13, and
W=(L+iR)/(2*conj(z)), z=3-2i. Then abminus=A and dt=S. At odd step
primes the Gaussian division is by units, and at 2 both L,R are even
so W is integral. At 13, although it does not divide the step, any
13-unit e (in particular any actual prime address) also passes:
N and R are units, both radicands are -R^2 mod 13, and selecting
L=M=-5R mod 13 gives both a and W integral. The four corner norm
identities and their two original products follow over each Z_p from
the exact two squares and dt=S. They are tested on one local sample
per pair and compatible prime, plus one 13-unit sample per pair.
The real endpoint comparisons give positive R and the ordered real
sign L<0, M>0 across the original interval. Neither assertion supplies
one rational solution or forces e to divide N over the integers.

## Exact improvement when changing the step is allowed

The result above leaves 17/19 only when absent from the step. On those
pairs, impose the missing prime as a separate projection. Every true
ell is a unit there by the inherited prime lower bound. A nonzero
square unit is accepted at arbitrary depth. For missing 19 all
accepted initial residues are square units in both radicands. For
missing 17, the only zero branches are two simple zeros of Q in
each of s=193,769,6529, and Q'=8 mod 17 on them. The derivative of Q
at such a root is -2*(13*H*F*s)^2*ell mod 17, hence a unit.

In a zero branch at depth d, the nonzero sibling digits specify an
exact valuation d and its first unit. Accept just the even valuations
with square unit; exactly one sibling continues as a zero. Stop once
the 17-power exceeds the largest original lane length of the pair:
there is at most one term per lane meeting each such terminal root
class, as the lane step is a unit at 17. At these singletons inspect
the exact numerator Sigma*e^2-(g*N-13*H*e^2)^2. The denominator e^2 is a
square unit on these branches. This eliminates any indefinite
truncation in the 17-adic count. No traversal of the original integer
addresses is needed. The code prints all per-pair accepted unit
classes, terminal congruences, and exact resulting counts.

| Extra projection | Labelled addresses | Runs and singleton labels | Sum of ceil(sqrt(run length)) |
|:---|---:|---:|---:|
| None | 1,749,609,443,049 | 4,080 | 51,913,680 |
| Exact missing 17 or 19 gate | 1,219,846,805,950 | 63,514 | 91,418,232 |

There are 401 singleton terminal tests, of which 93 pass at 17.
Thus the longer periods eliminate 529,762,637,099 projected addresses,
but enlarge the independent-run interpolation workload proxy. All
17 pairs still have projected addresses. These figures include
label multiplicity and do not claim any actual residual divisor count.

The input checks both original seven-row anchors 1694572635 and
337744603, the original heights, both heads, exact oriented norms and
their difference, 49 exact valuations and 42 inert nondivisibilities.
The literal mixed qp3 divisor is rebuilt with k=N/e and its two
integer nonsquares. That same negative now additionally passes
explicit original Gaussian-coordinate lifts at 2,3,11,13,17,19,41.
No high-layer scan is run.
