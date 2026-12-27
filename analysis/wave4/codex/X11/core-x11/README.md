# CORE-X11 · Actual lifts and a moving-prime cost bound

Inputs: CORE-X5–X7 from #3837–#3839 on wave4/integration.
An inert prime means a prime congruent to 3 modulo 4. A witness
for a positive residual has odd valuation. A shared prime at a
target witnesses at least two distinct shifts there.

## Actual lifts in the CORE-X7 gap

For every integer n in (24114532, 43046722), a full-menu witness
certificate using 3 and arbitrary inert primes p >= 1000 needs at
least eleven distinct p >= 1000 that witness only one menu shift
each. This allows arbitrary additional shared primes and all odd
valuation depths. It excludes actual lifts for certificates with
at most ten such singleton primes. The class here uses only odd
prime witnesses.

The complete menu S is the set of 3^c+5^d for 0 <= c <= 15 and
0 <= d <= 10. Its maximum is the left endpoint, and the first
outside shift is the right endpoint. There are 175 distinct shifts.
For each s, form P[s] from the inert prime divisors >= 1000 of all
nonzero differences s-t. A prime outside P[s] cannot witness s
and another shift at the same target. For p in P[s], inspect the
entire bucket t = s mod p and count a shared witness only if odd
valuation holds for s and at least one other member.

Choose a parity e with 5^e different from n modulo 3. In the
c >= 1 grid of this parity choose twelve anchors with the smallest
(|P[s]|,s). Prime 3 cannot witness any anchor. If fewer than two
anchors have shared witnesses, eleven anchors need distinct
singleton primes. Otherwise some pair of anchors s,t is shared.
Enumerate every p in P[s], q in P[t]. For p=q retain the branch
exactly when the shifts agree modulo p, and use modulus p.
For p != q use modulus pq and representative
b = s+p*((t-s)*inverse(p,q) mod q). Visit only the interval lifts,
starting at b+(floor((L-b)/D)+1)D for modulus D and lower endpoint L.
Retain a target if it has the required parity escape and both
shared witnesses at genuine odd valuation. This includes every
target with two shared anchors.

| e | Distinct seeded targets | Maximum shared anchors | Minimum deficit capped at 12 |
|---|---:|---:|---:|
| 0 | 45812 | 4 | 12 |
| 1 | 51195 | 5 | 12 |

The deficit counts shifts in the full S with s different from n
modulo 3 and with no shared witness. They each need a singleton.
The table is obtained by the accompanying standard-library replay.
There is no scan over the target interval. Since p^3 exceeds the
upper endpoint for p >= 1000, the positive odd valuations in this
test are all exactly one. The singleton factors alone cost more
than 1000^11 in the distinct-prime product, above the gap width.

## Growing order-adaptive class

Fix X >= 9 and C=floor(log_3(X-6)). For any target n in [X,2X],
choose d in {0,1} with 5^d different from n modulo 3. The C shifts
3^c+5^d for 1 <= c <= C are distinct and strictly below n. For
p > 3 write h_p=ord_p(3). The exact number of labels in a congruence
class of c modulo h_p is at most ceil(C/h_p). Each prime can see
only one such class, for any fixed target and chosen d. Odd
valuation can only reduce its coverage.

If an exceptional panel covers at most A<C of these shifts, and
all remaining primes satisfy ceil(C/h_p) <= C log(p)/B for some
B>0, then at weight W=sum log(p) over the remaining primes there
are at least max(0, C-A-CW/B) uncovered shifts in the row. In
particular complete coverage requires W >= B(1-A/C).
Taking A=0 and B=(1+delta)log X shows that the moving class defined by
this inequality with any fixed delta>0 costs more than the width
of every gap in [X,2X], even using each distinct prime only once.

For a size-only subfamily with log(p) >= T, use
p <= 3^h_p-1, so ceil(C/h_p) < C log(3)/T+1. The uncovered bound
then uses W(C log(3)/T^2+1/T) in place of CW/B. With A=0 and
T=alpha sqrt(log(3) log X), any fixed alpha>1, the lower bound
on complete weight divided by log X tends to alpha^2.
This is a certificate budget obstruction for arbitrarily many
moving primes, even with sharing. Any implementation using fixed
prime-power depths pays at least the distinct-prime product.

## Physical certification

For a CRT branch b modulo D in (L,U), the number of actual
lifts is max(0, floor((U-1-b)/D)-floor((L-b)/D)).
Check odd valuations at the very same lift. If exhaustively
assigned primes fail to cover a shift, the shift remains
uncovered regardless of the modulus. A surviving lift is an
actual counterexample only after verifying every distinct legal
shift has an inert prime of odd valuation, or supplying another
valid nonnorm certificate for any remaining shifts. A sum of
two squares divisible by an inert prime has both coordinates
divisible by that prime, so its valuation must be even.

The large-modulus result by itself only excludes a width
guarantee. Even a modulus above the upper endpoint can have an
actual lift. The finite exclusion of at most ten singletons
uses the lift enumeration separately. Eleven or more
singletons, other small odd primes, and a dyadic component
are outside that exclusion. A303656 remains open here.

Replay from the repository root:

    python3 -I analysis/wave4/codex/X11/core-x11/verify.py
