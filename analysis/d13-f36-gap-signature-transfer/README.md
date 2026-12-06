# Signed gap classes covered by the native f36 stock certificate

## Scope and result

Keep receiver 1694572635 on frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d, the original
f36 phase tau=19486, both directed cuts and the literal
integer quotient k=N/e. Keep both original squares and the
two specified known-line divisions on the same point, with
the signs and multipliers of #3508. Put

    v=v19(Delta),       v17(Delta)=4,
    Z=sigma2*m2-sigma4*m4,
    h=Z/(70*17*19^(v+2)).

As in #3524, impose v3(Delta)>=7825. The following are
excluded by transfer of its original stock result:

| v19(Delta) | Covered unit h classes | Number modulo 6137 |
|---|---|---:|
| 3 | h=1366 mod 6137 | 1 |
| 4 | h=74 mod 323 | 19 |
| >=5 | h is nonsquare mod 17, and 19 does not divide h | 2736 at each depth |

Thus eighteen additional classes at depth four and 2735
additional classes at every tail depth are excluded without
any new stock traversal. The nonsquares modulo 17 are
3, 5, 6, 7, 10, 11, 12 and 14. This result retains the
actual physical point hypotheses and makes no claim about
the remaining gap classes or other ternary or stock phases.

## Exact signature equivalence

The signed difference formulas of #3508 give two units
depending on h. Write V0=V_*/19, C=212*(alpha/361),
and a=(70*17*h)/C mod361. The signature at the precisions
of #3524 is

    Delta/17^4 = (70/10)*19^(v+2)*h mod 17,
    Delta mod 19^5 = 19^v*(a+c_v*a²) mod 19^5,
    c_v=19^(v-2)/(2*V0²) mod 361.

Use the second formula when v=3 or 4 and zero when v>=5.
The inverse at 19 is exact because c_v²=0 mod361.
In particular a -> a+c_v*a² permutes the units modulo 361.
At v=4 the second signature needs only h mod19. At v=3
it needs the entire h mod361. At v>=5 no h digit at 19
enters these coefficient lanes.

At 17, 19 is 2 and generates the group of squares modulo
17, of order eight. The tail signatures from the eight
previous depth representatives v=5,...,12 therefore
use exactly one square coset of h mod17. For each allowed
new h and every actual v>=5, choose the unique v0 modulo
eight satisfying

    19^(v+2)*h = 19^(v0+2)*1366 mod 17.

A representative v0 in 5,...,12 always exists when h is
a nonsquare. Its projected 19 digit is also zero. Thus the
new point's coefficient address lies in that already checked
stock sector. This does not turn a point of depth v into a
point of depth v0. It identifies two necessary congruences
on the same literal stock variable.

## Exact affine limit for reuse

For each unit signature the original x=e/17 has four
residue classes modulo 17^3 and four modulo 19^4. The
literal signed formulas are

    z=221*x,       V'=H*z+K/z,       T'=K/z-H*z.

They give the signature uniquely from any resulting CRT
address. At 19 a residue V' divisible by 19 and specified
modulo 19^4 gives its square modulo 19^5. At 17 the
normalization V'/17 gives Delta/17² modulo 17^3. Thus
different signatures have disjoint x addresses, and the
two separate ternary signs and original interval subtraction
do not merge them.

Here is a sharper signed coefficient form at depth three.
Fix the low gap digits and put h_j=h+323*j. Set

    eta = 70*17*17/C mod19.

Changing h to h_j changes Delta mod19^5 by 19^4*eta*j
because it changes a by a multiple of 19 while c_v is
divisible by 19. In each of the four root charts, with y
the old residue of x mod19^4, the new coefficient is

    x_j = y+19³*j*eta/(2*(V'(y)/19)*V'_x(y)) mod19^4.

The derivative V'_x=221H-K/(221x²) reduces to 2*221H,
a unit at 19. The signed unit V'(y)/19 is also nonzero.
This proves that the shift gives all nineteen distinct last
digits over each of the four parent roots modulo 19^3.
The actual slopes in ascending old-chart order are 17,17,2,2
modulo 19. The eighteen translated depth-three classes
have 29,225 new projected addresses collectively, with
no stock verdict from this transfer. The other tail square
coset similarly has 12,987 projected addresses. All
projected CRT classes have at least fifty addresses in the
same literal interval. Thus no extra class is silently
eliminated by endpoint emptiness in this projection.

An exact positive symmetry preserving the Laurent trace
would have to send z to itself or to K/(H*z), from the
factorization of the difference of the two squared traces.
The latter replaces T' by -T' and leaves the original
directed cut. Exchanging e and k would instead send x to
N/(289*x). For the actual interval [a,b] the replay verifies
289*b²<N and H*(221*b)²<K. Therefore neither substitution
can fill the uncovered labels within these original cuts.

## Offline replay and controls

Fetch the SHA-pinned files in sources.json. The two data
aliases belong under INPUTS. Run

    python3 -I -B replay.py INPUTS PHASE.py STOCK.py STOCK_RECEIPT.json

and compare stdout to receipt.json. The proof reconstructs
both protected anchors, both directed endpoints, and the
previous 16,231-address digest and ten owner counts. It
uses the already certified empty quotient result of #3524.
It does not redo the old terminal stock checks. The two
individual adverse checks, h=1689 at v=3 and h=2449 in
the v=5 square coset, are distinct integer coefficient
addresses in the exact real height box. Both satisfy their
own projected residues, both are outside the inherited
address set, and neither gives an integer k=N/e. They
serve as projection controls and carry no integer witness
or whole-class stock claim.
