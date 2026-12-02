# Exact count and stock exclusion

## Signed map and bounded count

The compact #3031 inventory has 53 rows. Remove the single
closure in #3031 and the two exact signed closures in #3033
to obtain the 50 open keys. The shortlist comprises the first
three rows in increasing order of their exact transferred
signed progression lengths.

For each shortlisted key, $e=Fsu$ lies in the original inclusive
height interval. Merge the original classes modulo 32 and
$3^{19}$ with the archived residue modulo 323. Retain only the
original allocations that survive the earlier full unit covers.
Each finite progression has stride $D=12013134522912$.
At a unit gate prime $p$, an original allowed residue $v=e/F$
gives the following index condition on a band $u=a+Di$.

$$
i+aD^{-1}\equiv v(sD)^{-1}\pmod p.
$$

The replay constructs one nine-gate wheel per denominator and
translates it to each signed band. The cyclic join counts the
indices exactly. The replay streams only its joined indices
to count the additional gates at 7 and 13. Two opposite
traversals for the selected key independently agree on all
23,929 indices before those additional gates.

Each of the two wheel constructions requires 134,166 small
CRT combinations and retains 126,528 rows. The 13 translated
bands produce 74,346 indices across the three keys. The stock
stage uses 18,921 scalar gcds, leaving 11,079 of the 30,000
budget. The other two keys use zero stock tests.

## Nonunit 17-adic gate

Write $T=gk-13He$, with $k=N/e$ when the original division
holds. The pinned order-cap proof gives
$\sigma\equiv9\pmod{17}$ and
$\sigma+52A\equiv17^2\pmod{17^3}$. The replay verifies
$v_{17}(N)=2$ from the exact original dividend.

Let $c=g(N/17^2)$. For $e=17w$ with $17\nmid w$,
the trace $T$ is divisible by 17. The upper radicand divided
by $17^2$ has residue $1-(cw^{-1}-13Hw)^2$ modulo 17.
The lower radicand has residue 9. This gives the depth-one
check for the two count-only signs.

For $e=17^2w$ with $17\nmid w$, the trace satisfies
$T\equiv cw^{-1}\pmod{17}$. Thus the lower and upper
radicands must have square residues modulo 17 given by

$$
\bigl(9-(cw^{-1})^2,\;-(cw^{-1})^2\bigr).
$$

This is the depth-two check for the selected key. Its live
band has $u\equiv1\pmod{17}$ and yields $(13,4)$. The
control with $u\equiv2\pmod{17}$ satisfies the original
sign, depth and height, and yields $(10,1)$. The residue 10
is a nonsquare modulo 17.

## Singleton and pair both use block 31

For the selected key the exact support is $(31)$ or $(31,31)$.
Each block-31 prime is $1\bmod16$, so its square is
$1\bmod32$. The selected original phase has $u\equiv17\pmod{32}$.
A pair in this stock must therefore use distinct primes. Both
allocations require the entire $u$ to divide the authenticated
block-31 stock. A gcd greater than 1 would remain in the receipt.
If that gcd equals $u$, the replay checks the literal original
quotient.

The replay reconstructs $N$ from its pinned cyclotomic formula
and verifies its digest, the exact quotient $N/(Fs)$ and
the divisibility of that quotient by the block-31 stock.
For a genuine candidate the original integer $k=N/e$ must
satisfy both equations

$$
L^2=\sigma-(gk-13He)^2,\qquad M^2=L^2+52A.
$$

All 18,921 projected candidates have gcd 1 with the stock,
so the two exact allocation classes are exhausted before the
square tests.
