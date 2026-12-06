# Optional divisor conditioning of the class-8 near allowance

Use the original label \((c,d)\) with shift \(3^c+5^d\),
the frozen positive weights, and the physical class \(8\bmod60\).
The exact cuts, normalizations, first moment, signed comparator
and divisor split are those of the
[pinned first-digit proof](sources/FIRST_DIGIT_PROOF.md).
Thus the cuts are \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with exact width \(W\)
and \(B=\lfloor\log_2 U\rfloor\) calculated separately.
Only the direct weighted typed near charge varies.

## 1. An obstruction to extra 2-adic digits in the dominant even type

For \(e\ge4\), the powers of 3 in one fixed positive
\(c\bmod4\) phase attain every lift modulo \(2^e\)
of \(3^c\bmod16\). To see this, \(3^4=81=1+16\cdot5\).
If \(v_2(x-1)\ge4\), then \(x+1\equiv2\bmod16\), so
\(v_2(x^2-1)=v_2(x-1)+1\).
It follows that \(3^4\) generates the subgroup
\(1+16\mathbb Z/2^e\mathbb Z\), of order \(2^{e-4}\).
Multiplying by the residue of the phase representative
gives the claimed coset. Positive exponents include a full
cycle even for phase zero.

For type \((4,0,0)\), the mandatory factor is 16.
Replacing it by a higher power of two therefore adds no
restriction on the previous first-digit source test when
\(d\) and the target are fixed. This is a statement about
that screen with the full positive phase orbit. The verifier
checks the lifts at \(e=4,5,6,7,8\).
It is the reason to use the extra prime 13 here.

## 2. One disjoint optional family, with a directed reciprocal saving

For each type \(\tau=(b,i,k)\), put \(f=2^b3^i5^k\)
as in the predecessor. Among its near divisors,
the subfamily \(13\mid r\) also forces a collision modulo
\(13f\). The other divisors use only the original screen.
For the marked family use the same weighted first-digit
row expression, with possible source powers tested modulo
\(13f\). The local kernel type stays \(\tau\).

The complete-axis target law is counted jointly at
\(\operatorname{lcm}(120,13f)\). It retains actual
residues together with source and target tags. The genuine
positive preperiods are included in source possibility
sets. Their finite target and source errors use the actual
head lengths and periods at this modulus. The new replay
only needs the possible target records on the exact
complete cycles for its mean. The global row-height bound
covers every other target record in the finite variation
term, including any actual preperiod or deleted label.
No independent product of the mod-13 and compulsory
factor phase distributions is used.

Write \(K_0(B)\) for the predecessor typed incomplete
period coefficient, and \(K_{13}(B)\) for the newly screened
one, in both cases including the same inherited transient
height. Each is a sum of nonnegative inverse powers of
\(B\), and the old order terms still dominate.
For a literal interval \(4096<r\le2^P\), let \(H\) denote
its reciprocal mass in the entire type and \(H_{13}\) the
mass with \(13\mid r\). If \(H\le U_\tau\),
\(L_\tau\le H_{13}\), and \(0\le L_\tau\le U_\tau\), a
directed upper charge before the positive typed scalar is
\[
 H K_0-H_{13}(K_0-K_{13})_+
 \ \le\ (U_\tau-L_\tau) K_0+
           L_\tau\min(K_0,K_{13}).
\]
This uses \(K_0\) on all divisors and subtracts only a
certified saving on a subfamily. It remains valid where
the extra finite clock cost outweighs the extra screen.
The two coefficients on the right are nonnegative, so
this bound is nonincreasing with \(B\). A marked **lower**
mass is essential. For total mass 10, actual marked
mass 1, baseline cost 5 and saving 2, the true charge is
48. Subtracting a merely upper marked mass of 3 would
produce 44.

Use \(U_\tau\) from the pinned typed reciprocal bound.
To obtain \(L_\tau\), let \(\mathcal P\) be the primes
among \(2,3,5\) forbidden in the exact type, and write
\(\delta=\prod_{p\in\mathcal P}(1-1/p)\).
The marked family consists of \(r=13f n\) with
\((n,\prod\mathcal P)=1\). This includes every positive
power of 13. Inclusion-exclusion gives an absolute
counting discrepancy at most \(2^{|\mathcal P|}\)
from \(\delta x\) at every real \(x>0\).
Partial summation between the exact real endpoints
\(4096/(13f),2^P/(13f)\) gives
\[
 L_\tau=\max\left(0,\frac{\delta}{13f}\frac{56}{81}(P-12)
                -\frac{2^{|\mathcal P|+1}}{4096}\right).
\]
The discrepancy term is the sum of the two endpoint
errors and the integral error, divided by \(13f\).
Here \(56/81<\log 2\) follows from the first two
positive terms in \(2\sum_{j\ge0}(1/3)^{2j+1}/(2j+1)\).
Even if the lower endpoint in \(n\) is below 1,
the same counting estimate and partial summation apply.
This avoids charging a second full harmonic discrepancy
for a disjoint upper decomposition.

The two-order transient bound, order-envelope charge,
far charge, and the retained positive prefix are those
already pinned. All weights and exact marks are preserved.
The physical availability factor is in \([0,1]\) for
each eligible unequal pair on its exact cut. As before,
the adverse bound with that factor replaced by 1 is
valid with the original denominator \(WN^2\).
Physical repeated shifts use their separate original tags.

## 3. Finite controls and threshold

The mod-13 source screen has a native negative example.
The target \((5,2)\) has shift 268 and original tag 28.
For source tag 28, the powers of 3 with \(c\equiv1\bmod4\)
give \(\{1,3,9\}\bmod13\). At \(d=2\) the target
requires 9, which hits. At \(d=4\), with the same
source phase, it requires 7, which cannot hit.
The original type-\((0,0,0)\) kernel has positive loss
at these tags. A separate unequal pair, shifts 8 and 34
from \((1,1)\) and \((2,2)\), gives an active gap divisible
by 13. The replay prices its literal availability on
the initial and dyadic cuts at \(X=2803/4\).
It also retains the two labels of shift 28 and genuine
heads in the small two-cut first-digit tests.

The cutoff \(P=255\), the signed finite comparison and the
first-geometry formulas are fixed. The inherited \(q=17\)
geometric and analytic checks are replayed. Within that
block the improved charge is nonincreasing as above, and
all other support bounds have their pinned monotonicity.
The unchanged signed comparison clears its earlier
threshold \(B=182299\). Test both original adjacent
support integers, each higher block floor, and the
pinned \(q\ge21\) bridge. Each cut uses its own literal
upper endpoint. Just below \(X=2^{B_*}\), the initial
cut still has \(B=B_*-1\), so its failed adjacent test
identifies the first half-line for the stated envelope.

## 4. Directed results

At the new passing integer the weighted near cap falls from
\([0.000001699547706529,0.000001699547706530]\) to
\([0.000001633834002447,0.000001633834002448]\).
The saving exceeds \(6.5713704081\cdot10^{-8}\).
Its largest two pieces are \(4.4840082325\cdot10^{-8}\) or more
for type \((0,0,0)\) and \(1.0552270622\cdot10^{-8}\) or more
for type \((4,0,0)\). Type \((4,0,2)\) has zero guaranteed
saving under the nonnegative lower-mass test.

| \(B\) | Directed support room at 86.8% | Actual finite comparison margin |
|---:|---:|---:|
| 227625 | \([-2.520950,-2.520949]\,10^{-12}\) | \([6.247570247585,6.247570247586]\,10^{-6}\) |
| 227626 | \([9.110544,9.110545]\,10^{-12}\) | \([6.247680521517,6.247680521518]\,10^{-6}\) |
| 262144 | \([3.46891781422,3.46891781423]\,10^{-7}\) | \([9.551102766403,9.551102766404]\,10^{-6}\) |

The support lower bracket at \(B=227626\) is
\([0.868000003488421936,0.868000003488421937]\).
The original split leaves a deficit exceeding
\(6.5704593538\cdot10^{-8}\) at this same bit length.
The near charge remains the largest finite payment.
The support ledger at the unchanged comparison threshold
\(B=182299\) still has deficit at least
\(6.64677483869\cdot10^{-7}\), so this refinement does not
reach that comparison threshold. The exact replay checks
that the certified first moment and actual finite
weighted-versus-unweighted comparison are unchanged.

The joint certificate now holds for each real \(X\ge2^{227626}\).
Both original cuts have **more than 86.8% witness support
within \(8\bmod60\)**, and their actual finite weighted
quotients strictly exceed their unweighted quotients.
This is the first start for this directed ledger and fixed
screen. The adjacent fail/pass is a statement about that
certificate.

