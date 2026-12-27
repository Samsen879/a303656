# CORE-X111 — Actual order-25 supply and the shared order-9 phase

A303656 remains unresolved. This note proves two same-target escape
bounds for the named P42/P43 palettes. Every escaped residual has exact
valuation zero at each selected prime. Other inert primes may divide it.

Inputs are the supplied P42 construction, P43 safe-row phase and coherent
height bound, and P44's nineteen-prime core and certified order-81 and
small ternary supply. The public integration snapshot for this note is
`73dadaf05cb4de8f29bb4055c78b1d1138d7ccd0`. Run
`python3 analysis/wave4/core-x111-order25-order9/verify.py` from the root
to replay the new finite arithmetic. The inherited P44 supply and core
verifiers were replayed separately.

## 1. Prime supply in the 5-primary extension

For an inert prime q (q = 3 mod 4), a nonempty divisibility mask in any
fixed odd row is a single class of j mod ord_q(25), where d = 1 + 2j.
The exact complete inert supplies at base-25 orders 5, 25, 75 are

| Order | Inert primes |
|---:|---|
| 5 | 11, 71 |
| 25 | 251, 9384251 |
| 75 | 151, 1989151, 49892851, 183794551 |

The verifier multiplies the complete prime factorizations of
Phi_m(25), verifies each factor by trial division and checks its order.
The essential fact for the lift is that the order-25 and order-75
supplies have only six primes in total.

We also tighten the inherited P44 supply bounds at 45, 135 and 405.
The residual factor 60081451169922001 at order 45 is prime by a full
Lucas certificate with witness 22, and is split. At 135 and 405 the
remaining cofactors have no divisor q = 2m+1 mod 4m through 10^7.
Every inert prime of exact order m has that form. The cofactor sizes
allow at most 12 and 40 distinct inert factors above 10^7, respectively.
Adding the known inert factors gives 2, 13 and 41 at orders 45, 135
and 405. This bounds every possible factor of both unfactored cofactors.

## 2. P43 safe row: all orders dividing 405 or 75

Fix the original P43 phase C = 57457 mod 131670, K = 4 mod 2310, at
the same actual target of the P42 construction. Write C = 57457 + 131670u
and take c = 1. Retain all fourteen paths and the original auxiliaries.
The original six possibly active ternary roots have digits
n = 3^C + 5^alpha mod q. Their divisibility equation is
5*25^j = 3^C + 5^alpha - 3 mod q. Exact phase enumeration gives

| q | alpha | Condition |
|---:|---:|---|
| 7 | -5 | j = 0 mod 3 |
| 19 | -4 | j = 2 mod 9 |
| 5167 | -7 | u = 10 mod 41 and j = 5 mod 9 |
| 271 | -10 | empty |
| 4159 | -19 | empty |
| 31051 | -1 | empty |

The order of 3^131670 is respectively 1, 1, 41, 1, 3, 115 in
these six fields. These are complete phase checks, including negative
centers evaluated by inverse powers. The two order-9 masks arise from
different row dependencies. Neither is replaced by a free target digit.
The table charges at most five of nine column phases. P43's other
fixed unit statements remain in force, including those at 3, 31, 11,
23, 43 and the six even-center roots. The original nonternary masks
have prime periods coprime to 2025 and total reciprocal weight <1/3.

In Z/405, discard the possible one mod-5 fiber hit by 71. Each
of the remaining fibers has 81 classes and at least 36 avoid the
old ternary masks. The single fresh order-81 prime removes at most
one per fiber. P44 exhausts fresh orders 9, 15 and 27 with zero
additional inert primes. Our tightened supply bounds at orders
45, 135, 405 remove at most 18 + 39 + 41 = 98 classes in total
over all fibers.

Each surviving j mod 405 has five lifts mod 2025. Each fresh order-25
or order-75 prime removes at most one of these lifts, since its
modulus has exactly one additional factor of 5 beyond 405.
A fiber mod 5 can contain a completely blocked five-lift set only
if at least five of the six primes have their class in that fiber.
There is at most one such fiber, even if some masks are empty.
Discarding it and the fiber for 71 leaves at least three fibers.
At least 3*35 - 98 = 7 classes mod 405 survive there, and each
has an escaping lift mod 2025. This also handles orders 3 and 1
through the old palette. In particular, all inert primes with
base-25 order dividing 405 or 75, together with the old palette,
cannot supply a complete divisibility core on this row.

For 0 < theta < eta < 1 use the actual interval
n^theta <= 5^(1+2j) <= n^eta, of length
V = (eta-theta) log(n)/(2 log(5)) + O(1). Its residuals exceed
n/2 for sufficiently large n. One surviving class mod 2025 gives
W >= floor(V/2025) cells. An ordinary mask of prime period p
coprime to 2025 hits at most W/p + 1 cells. Hence the actual escape
count on this class is at least (1-sigma)W - N, where sigma is
the total reciprocal ordinary-period weight and N is the number
of ordinary masks. For the old palette N = O(sqrt(log n)) by
P42/P43 coherence, uniformly in the allowed depths.

The statement also allows one fixed-center coherent unary path
from each fresh root, as in P44. Ordinary periods are their inert
parents, all coprime to 2025. Paths remain disjoint by uniqueness
of the exact parent order, and 71 cannot be an ordinary child
because its order 5 is split. For the P44 roots the added tail
bound <1/200 still applies, and the seven new roots in the table
add less than sum(2/q), by doubling. The verifier checks
1/3 + 1/200 + sum(2/q) < 2/5. With fixed centers, P44's height
argument bounds N = O(sqrt(log n)) for the enlarged bounded
number of paths as well. Thus 3*floor(V/2025) > 5N is a
sufficient actual-height gate for all these paths together.

## 3. Every P42 target: a joint seed for orders dividing 75

Without the P43 refinement, use P44's full P42 positive rectangle
c = 1 + 2i, d = 1 + 2j, with widths U,V proportional to log n.
Its fixed nineteen-prime core has column period 592515, and the
remaining old masks have prime periods coprime to that period,
total reciprocal weight <1/14 and count O(sqrt(log n)).

At the common column j=0, the prescribed four digits give the
following exact bad rows.

| Prime | n mod q | Forbidden i |
|---:|---:|---|
| 7 | 1 | 0 mod 3 |
| 19 | 12 | empty |
| 163 | 80 | 21 mod 81 |
| 487 | 295 | 135 mod 243 |

The last two masks lie inside that of 7. The other order-9 root,
5167, can remove only one i mod 369 on this same column for any
actual n. In particular P44's independent sum of reciprocal row
orders <20/21 can be charged with the 19, 163 and 487 terms
deleted. For the seven fresh roots in section 1, the reciprocal
base-9-order costs sum to

    1/35 + 1/125 + 1/4692125 + 1/25 + 1/994575
         + 1/24946425 + 1/30632425.

Adding these to 20/21 - 1/9 - 1/81 - 1/243 gives less than 11/12.
Each of the at most 23 surviving row masks has endpoint cost at
most one. Thus more than U/12 - 23 actual rows avoid the joint
fixed palette at j=0. This selection uses the actual target n.

For any such row, retain j=0 mod 2962575, the lcm of 592515
and 75. This preserves all fixed units, including those at
orders 9, 25 and 75. The old tail stays charged by its same
coprime prime periods since 2962575 adds only a factor 5.
On W >= floor(V/2962575) columns there are at least
(1-sigma)W - N escapes, using the P44 tail bounds above.
The same positive row and column conclusions hold eventually
at every P42 target, for the entire old palette plus all
inert primes whose base-25 orders divide 75.

All escaping labels in both statements are in the physical
menu. Odd target parity also excludes zero globally because
each shift 3^c+5^d is even. These results concern named
palettes. They neither prove a Gaussian norm at an escaped
label nor establish the conjecture or a counterexample.
