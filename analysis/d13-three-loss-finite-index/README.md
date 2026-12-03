# D13 finite index and packed arithmetic for a proposed three-loss packet

This is a conditional verifier for a specified original E2 or E4
packet in the phase ell^j=±1 mod 11305. It distinguishes a
common large saturation prime, the exact finite reduction of
a signed h, and the exponent progression from #3441 and #3447.
It does not require factoring any of the three ordinate stocks.

## The common prime from certified finite group orders

Write F_W,F_T,F_V for the original good ordinate stocks. The
proposed packet supplies three distinct, proved good primes
p_W,p_T,p_V with v_(p_i)(F_i)=1. Check this by exact division
twice, and put D=prod(F_i/p_i) and P=p_W*p_T*p_V. Fix

    L = max(36, floor(sqrt(max(F_W,F_T,F_V)))).

In the inherited single-loss range ell>L, the actual three
primes differ from ell and ell divides every finite group order
N_i=#E(F_(p_i)). All N_i are divisible by 4 by the split
two-torsion. Therefore ell must divide the integer

    g = odd_part(gcd(N_W/4,N_T/4,N_V/4)).

This condition uses certified N_i as inputs. Hasse gives
N_i/4<p_i<(L+1)², so g<(L+1)². In particular at most one
eligible prime divides g. A certificate can reject immediately
if g<=L. Otherwise put B=floor(g/(L+1)). If the short modular
product through B is feasible, compute

    q = g / gcd(g, B!).

An eligible ell occurs to exponent one, is greater than B, and
has its entire cofactor g/ell at most B. Thus q must be exactly
ell if such a prime exists. If q<=L or q is certified composite
there is no eligible prime. If q is certified prime greater
than L, it is the sole candidate. The factorial product needs
only reduction mod g and does not factor g. If B is outside
the supplied work budget, the exact one-prime capacity still
holds. Nothing here supplies unmeasured point counts for
arbitrary large p_i.

## One product-ring test for a specified common h

Keep the literal interval for h from Delta=C*D²*h and the
actual original Delta cuts. At a proposed loss place p_i
write e_i for its root in the order W,T,V, so e=(-b,0,a).
Let d_i be the product of the two differences from that root.
For the shifted point Q_i=R-tau_i one has

    x(Q_i)=e_i+d_i/Z,  Z=-C*D²*h.

Require that Z be a unit mod P and that the affine cubic at
each x(Q_i) be a nonzero square in its own field. A single CRT
gives X mod P with X=e_i*Z+d_i at each place, hence one
projective x-coordinate (X:Z) over the product ring.

Write A=b-a, B=-a*b for this paragraph. The x-only formulas for
doubling and differential addition are

    dbl(x:z) = ((x²-B*z²)² : 4*x*z*(x²+A*x*z+B*z²)),
    da((x:z),(y:w); (u:v))
        = (v*(x*y-B*z*w)² : u*(x*w-y*z)²).

The differential-addition input (u:v) is the fixed point
difference. The binary ladder uses Q as this difference,
starting from infinity and Q. Both components of its fixed
difference are nonzero in each field. To see the absence of
base points, consider one constituent field. Doubling has
no simultaneous zero on a nonsingular curve. In differential
addition, equality of the two abscissae with nonzero difference
means the input points are opposites and the difference is
their double up to sign. If the numerator also vanished, the
duplication formula would give x=0 for the difference, a
contradiction. When either input is infinity the formulas
give the other abscissa. Thus the chart works through infinity
and no inversion over the product ring is needed.

After multiplying by a scalar k, gcd(Z_k,P) records exactly
which of the three points were killed. With the prime ell
chosen above, gcd(Z_ell,P)=P and the nonzero point tests
certify order exactly ell in all three fields. This is one
O(log ell) projective calculation modulo P and a gcd. It
can also certify an adverse partial support, without conflating
one surviving field with the whole packet.

The inherited loss range gives v_ell(N_i)=1 because
N_i/4<ell². Thus the finite place test for [ell^j]R=P_i with
a genuine loss is identical for every j>=1. Equivalently,
after the torsion translation it tests nonzero points of
order ell. The product of these finite moduli cannot separate
j values for a fixed h once the exact order test passes.
The already proved dyadic and 19-adic addresses and the
common 11305 sign give the exact remaining j progression
for these local gates. They can be used before any further
global computation. This statement is at the actual primes
p_i to the first power.

For a survivor, preserve the original integer gate by testing
T²+Delta, V²+Delta, L²-Delta and M²-Delta as appropriate to
the original signed bridge. On the positive T,V branch,

    t'=(r_V+r_T)/2,  d'=(r_V-r_T)/26

must be integral, of the stated stock and physical height.
With the original designated J and tau, recover
e=d'/(3^(22610-tau)*J) and k=t'/(3^tau*(H/J)) exactly and
check e*k=N and k=N/e. A local multiplier class alone does
not verify these equations or the global elliptic identity.

## Native controls

The replay checks both original seven-row receivers and the
native W,T,V hashes, the original L and t endpoints, plus both
genuine f34/f36 stock controls with exact k=N/e, real signs
and both missing-square checks. It independently extracts the
two small E4 control factors from the original stocks by one
bounded gcd with 65536!, then proves the prescribed control
primes and exact stock divisibility.

| Curve | proposed W,T,V factors | exact finite group orders | common odd g |
|---|---|---|---:|
| E2 | (244843,101,9187) | (244168,112,9164) | 1 |
| E4 | (10477,101,9187) | (10368,120,9000) | 3 |
| E4 | (10477,139,9187) | (10368,124,9000) | 1 |

All three original physical h intervals are [1,0], and the
large-prime condition also excludes every row. No control is
a genuine admissible packet.

The one-component candidate-recovery control uses the E2
field at 244843 and the relaxed field threshold 494. It gives
g=30521, B=61 and recovers the prime 1327 with no factorization
of the ordinate or of g. The affine point (114515,224061)
independently has that exact prime order. A budget of 60
returns unresolved for that one-component control. The true
packet gcd of 1 then rejects it.

On the first E4 row, the finite arithmetic control deliberately
uses ell=3, outside the inherited ell>=37 range. For the same
h=455340286520, all three labeled finite reductions pass at
j=144, 288 and 2880. Two dyadic digits and one 19-adic digit,
joined with phase +1, give j=144 mod 2736. Thus j=288 fails
the coupled gate while the two other exponents pass. This is
an exact test of what the finite moduli can and cannot see.
Changing the T-place to 139 yields common g=1, and the packed
denominator test at 3 and at 9 detects only the genuine W,V
support 10477*9187=96252199. Componentwise affine scalar
multiplication agrees with each packed test.

## Replay

sources.json lists the immutable public dependency commits,
paths, local names and file SHA-256 values. Arrange these
files under one dependency root.

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/dependencies | cmp receipt.json -

The arithmetic was replayed in memory with the public pinned
inputs, with the original bridge endpoint hashes enforced.
This package contains no copied raw predecessor inputs and
requires no GitHub write. It leaves the original prime cutoff,
ambient rank, and the existence of a global witness unchanged.
