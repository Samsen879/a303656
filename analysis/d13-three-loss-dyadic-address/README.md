# R7-02 exact dyadic address for a three-loss packet

This extends the phase-11305 three-loss certificate for the frozen
D=13 receiver 1694572635. It uses the original E2 and E4 factors,
signs, physical endpoints and normalized common square difference.
The statement concerns hypothetical odd division on the known
elliptic lines.

## Necessary condition on the common integer

Let m=ell^j>1 with ell odd and m=±1 mod 11305. In the single-loss
range, take any specified authentic packet of three lost primes
with the retained cofactor product D from the predecessor. Write

    Delta = r_T²-T² = r_V²-V² = W²-r_W² = C*D²*h
    C = 2^7*17²*3^6249*19³,    D odd.

For a genuine division [m]R=P_i the following hold on either curve:

    v2(h) = v2(m²-1)-3 = v2(ell²-1)+v2(j)-3
    odd(h) = -odd(m²-1) mod 8.

Here odd(u) is the signed integer u/2^v2(u). Thus even j excludes
all odd h, which are a nonsquare class of Delta since v2(Delta)=7.
More generally, a candidate h must satisfy v2(h)>=v2(j). In the
odd-h case, ell must be 3 or 5 mod 8 and j must be odd. The
odd-unit equation can reject h candidates of the right valuation
as well.

For every r>=1 the result extends to an exact bijection

    m mod 2^(r+2), up to sign   <->   h mod 2^r

for the local x-coordinate. The bijection depends on the curve
and D. Given the h selected by the two odd loss places, the
dyadic class recovered from that integer must contain ell^j.
Given ell^j, the unique dyadic class of h may instead be joined
to all three odd loss residue sets before any signed interval
traversal.

## Proof and exact normalization

Let s=2 on E2 and s=34 on E4. Write a0=a/s², b0=b/s² and the
scaled equation y²=x³+c2*x²+c4*x with c2=b0-a0, c4=-a0*b0.
The pinned source gives a0=b0=5 mod 8 on both curves. The
scaled anchor and division points have negative square x
coordinates. The signed identity for the scaled V and T roots
forces T/s and r_T/s to have valuation one. In particular
v2(T)=v2(r_T)=2. Translating both points by tau_T=(0,0) gives
formal points Q_P and Q_R with parameter z=-x/y of valuation
one. Indeed x(P+tau_T)=a0*b0/(T/s)², and the same formula holds
with the hidden root. Also [m]Q_R=Q_P since m is odd.

For a formal parameter z set A=1/x. Substitution gives

    A = f(z²),  f(w)=w*(1+c2*f(w)+c4*f(w)²)
    f(w)=w+c2*w²+O(w³)  in Z_2[[w]].

For inputs in 4 Z_2, both the divided difference of f and f(w)/w
are 1 mod 16 because c2=0 mod 8. The invariant differential
is z*A'(z)/(2*A(z)) dz. With A=z²*g(z²) its coefficient is
1+z²*g'(z²)/g(z²). Integrating gives the formal logarithm

    log_E(z)=z+(c2/3)*z³+O(z⁵)  in Z_2[[z]].

The denominators from integration are all odd. For arguments in
2 Z_2 the logarithm's divided differences, including between a
point and the negative of a second point, are 1 mod 16 by the
same coefficient bound. The linear term makes the logarithm
an isometric automorphism on the parameter domain 2 Z_2. Write
z_P and z_R for the two translated parameters. The exact
identities log_E(z_P)=m*log_E(z_R) and
(r_T/T)²=f(z_R²)/f(z_P²) now give

    Delta*m² / (T²*(1-m²)) = 1 mod 16  in Z_2.

For example, the factor f(z_R²)-f(z_P²) divided by
z_R²-z_P² is 1 mod 16. The last difference is the product of
the parameter difference and sum, whose logarithms multiply
to (1-m²)*log_E(z_R)². Dividing by the anchor f-value gives
the displayed identity. Since odd(T²)=1 mod 8, m²=1 mod 8,
and C/128=1 mod 8, taking valuations and odd parts proves the
first result. The second valuation equality follows from
v2(x^j-1)=v2(x-1)+v2(j) for x=ell²=1 mod 8.

For arbitrary odd dyadic units m and n, the same calculation
with log_E(Q_P)/m and log_E(Q_P)/n gives

    v2(h(m)-h(n)) = v2(m²-n²)-3

when m is not ±n. Of m-n and m+n exactly one has valuation one.
Consequently h(m)=h(n) mod 2^r exactly when
m=±n mod 2^(r+2), and the two finite sets both have cardinality
2^r. This also states the limit of the gate. With m a free odd
integer, every dyadic h residue is compatible with either
chosen m residue ±1 mod 11305 by CRT. The prime-power condition
and the genuine odd loss packet still matter.

## Interval and replay algorithms

Set u=(s/2)²*a0*b0, an odd unit. For a translated point use
w=1/(4*x). The original and hidden addresses satisfy

    w_P = (T/4)²/u
    w_R = w_P + 8*kappa*h,  kappa=(C/128)*D²/u.

The x-only formulas on the integral model with coefficients
A'=4*c2, B'=16*c4 are

    w(2P) = 4*w(P)*(1+A'*w(P)+B'*w(P)²)/(1-B'*w(P)²)²
    w(P+Q) = (w(P)-w(Q))² /
               (w(P-Q)*(1-B'*w(P)*w(Q))²).

They follow from the duplication and chord formulas for
y²=x³+A'*x²+B'*x. A binary ladder uses the starting point
as its fixed difference, with odd w(P-Q), so all denominators
are units. To compute h mod 2^r, apply the ladder to w_P with
m^(-1) mod 2^(r+3), then use the exact difference equation.
The cost is O(r) modular operations at r+3 bits.

The independent inverse check constructs z²/4 from 4*w=f(z²),
lifts its odd square root congruent to 1 mod 4, and takes the
ratio of the two formal logarithms. It recovers one sign of m
mod 2^(r+2) from h. That ratio also gives a direct gate when h
is already fixed by the odd CRT pair.

For a specified true packet, substitute h=h2+2^r*x into the
closed signed h interval and all three odd residue sets.
The endpoints for x are ceil((lo-h2)/2^r) and
floor((hi-h2)/2^r). Transform each odd residue y into
(y-h2)/2^r modulo its own lost prime. This retains the proof
of at most one signed lift per pair. One can list only pairs
that meet the interval by sorting second-place CRT weights
modulo p_T*p_V. Each first-place weight translates the interval
into at most two sorted index ranges. Two binary searches
per range avoid traversing the integer interval. The last
odd residue set is tested against the lifted value, with h=0
removed. A survivor
still needs both original square checks and the exact global
division identity.

## Native controls and scope

At r=24 the replay reconstructs both anchors, validates their
exact original contracts, checks k=N/e and all four signed
physical endpoints, and verifies the E2/E4 owner hashes.
It uses the actual mandatory lock product in each model as
D for controls and preserves the old 11305 phase.

| Curve | m | Required h mod 2^24 | v2(h) | odd(h) mod 8 |
|---|---:|---:|---:|---:|
| E2 | 37^48 | 9822384 | 4 | 3 |
| E2 | 139^144 | 11820496 | 4 | 5 |
| E4 | 37^48 | 10822448 | 4 | 3 |
| E4 | 139^144 | 8578896 | 4 | 5 |

All four controls are inside the literal signed Delta cut.
Adding 32 to each selected h leaves its valuation and cut
unchanged and fails the exact local check. Forward ladder,
inverse ladder and logarithm agree in each case. All eight
control differences have odd 2-adic valuation and are
nonsquares. These exercise the native local gate with actual
coefficients. They assert neither a full eligible prime triple
nor integer roots at the corresponding h values.

Run with the pinned siblings in the parent directory.

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py .. | cmp receipt.json -

The proof leaves the prime cutoff, ambient rank and global
integer witness status unchanged. It uses no prime scan,
R8-02 synchronized genus-two computation or remote write.

Stage the [#3436 proof and pinned replay files](https://github.com/Samsen879/a303656/tree/1d830b6e3a465e48a31ca501eefd60a1f7cf2659/analysis/d13-three-loss-compatibility)
under the sibling name `a303656-r7-02-three-loss-compatibility`. Its README
lists the earlier immutable sibling inputs. Run `python3 -I -B replay.py .. | cmp receipt.json -`
from the packet directory.
