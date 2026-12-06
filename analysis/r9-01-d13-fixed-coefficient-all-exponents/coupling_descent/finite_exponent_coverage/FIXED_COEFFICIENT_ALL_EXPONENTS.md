# Fixed c=1103/1000: all nonzero integer exponents are excluded in the original mother domain

## 1. Exact statement

Keep the complete frozen receiver U with label1694572635, D=13, the original
A,S, four integer roots, 13 direction, both original physical endpoint pairs,
both stock branches J=f[34] and J=f[36], and exact e*k=N.  Use the same actual
anchors Z_*=L_*+iT_* and W_*=M_*+iV_* reconstructed from the pinned source.

For the fixed rational coefficient c=1103/1000, consider the family

    Z=theta Z_*, W=F_c(theta^n)W_*,
    |theta|=1, theta in Q(i), n a nonzero integer.

**Theorem.** For every such integer n and every such rational source phase
theta, the displayed graph has no original mother-axis lift in either stock
branch.  The proof does not replace either physical window, any integer
division, the direction, or the stock predicate.  It eliminates a necessary
coupling, integer-coordinate, or original-window condition before stock.

This theorem does not claim unrestricted SourceCoverage, does not cover
arbitrary coefficients c, and does not assert that every n lacks nonanchor
rational coupling roots.  The growth and final height arguments only exclude
original mother lifts.  Both exact source anchors remain rational coupling
points, but they are outside the original mother domain.

The result is stronger than the previously proved residue class n=2+132k.
That class also has a positive real original-window intersection for every
k>=0, by the companion exact bracket and winding arguments.  Thus the full
family contains a separately certified physically nonvacuous subfamily of
unbounded degree.  This new all-exponent result does not require proving real
feasibility for every other exponent.

## 2. Fixed panel, ordinary residues, and both anchor derivatives

The panel was fixed before computation:

    [7,11,19,23,31,43,47,59,67,71,79,83,103,107,
     127,131,139,151,163,167,179,191,199,211,223,227,239,251].

Every listed prime is3 modulo4.  The actual sigma and Omega are nonzero in
each characteristic.  Prime103 is bad reduction for the Möbius map because
1103-1000=103; it is recorded and never used as a certificate.  The remaining
27 primes are usable.  No further prime was added after seeing the results.

At an ordinary source point theta on the finite norm-one group, the graph
value theta^n depends on n modulo p+1.  Directly evaluate the original
coupling residual

    M(theta^n)^2-L(theta)^2-52A

at every nonanchor source, without expanding a polynomial of degree depending
on n.  An exponent residue is ordinary-good precisely when all these values
are nonzero.  Source phase theta=1 and theta=-1 are omitted only from this
ordinary test; they are accounted for by the two exact divided-numerator
limits below.

Put lambda=(1-c)/(1+c)=-103/2103.  The normalized divided-numerator values at
the source anchors are

    L_*T_*-n M_*V_* lambda                         at theta=1,
    n M_*V_* lambda-L_*T_*                        at theta=-1, n even,
    n M_*V_* lambda^(-1)-L_*T_*                   at theta=-1, n odd.

Both must be nonzero modulo p.  These values depend on the **signed** n
modulo p, while the ordinary test depends on the signed n modulo p+1.
Thus the complete one-sided test is periodic modulo p(p+1).  Negative n is
not silently identified with positive n or with a conjugate output.

The finite-values-and-two-jets theorem proves soundness: clear the original
coupling denominators, which are units at every projective source point by
inertness and good reduction, and remove exactly the two source-anchor
factors.  If the ordinary values and both divided limits are nonzero, the
remaining homogeneous numerator has no projective root modulo p.  It has
no rational projective root either.  Therefore only the two original source
anchors can satisfy rational coupling, and those fail the original domain.

The replay stores the complete ordinary zero-count table for n mod p+1,
the first root as a failure witness whenever one exists, all accepted
residues, the precise anchor formula, and a hash of every complete residual
table.  Each finite signed exponent is assigned its first successful prime
in the fixed order.  Selected exponents are also checked with separate binary
exponentiation rather than the table-building recurrence.

## 3. Exact finite result and the formerly blind exponent66

The growth theorem in DENOMINATOR_GROWTH.md already excludes every
abs(n)>=63067 in the original mother domain.  Apply the fixed panel only to

    -63066 <= n <= -1 and 1 <= n <= 63066.

The exact finite outcome is:

| Item | Count |
| --- | ---: |
| Signed nonzero exponents in range | 126132 |
| Covered by the fixed finite-field panel | 126131 |
| Covered positive exponents | 63066 |
| Covered negative exponents | 63065 |
| Uncovered positive exponents | 0 |
| Uncovered negative exponents | 1 |

The entire uncovered signed list is

    [-48271].

This is the complete list, not a displayed sample.  It is saved separately
in remaining_exponents.json.  Exponent66 is closed by prime47; exponent-66
is closed by prime7.  Their complete normalized projective quotient values
and separate anchor limits are in coverage_receipt.json.  Their different
first primes illustrate why the exponent sign is retained.

The original 11,23,43 panel's reflection obstruction at multiples of66 was
a boundary of that fixed local test.  It did not imply that those original
mother graphs were possible.  The predeclared additional primes now supply
genuine certificates, and no claimed mother counterexample is inferred from
the older local root.

## 4. Close the one remaining exponent without expanding the prime panel

For any primitive rational norm-one phase

    theta=(X+iY)/h, h>0, gcd(X,Y,h)=1,

the fixed-coefficient denominator theorem gives the necessary integer-output
condition

    h^|n| <= 2103^2 Omega0, Omega0=Omega/136.

At the single remaining signed exponent n=-48271, exact full-integer
comparisons yield

    8^48271 <= 2103^2 Omega0 < 9^48271.

Thus h<=8.  A primitive norm-one denominator is odd.  Denominators3 and7
are impossible because modulo either of those inert primes a sum of two
squares is zero only when both coordinates are zero, contradicting
primitivity.  Denominator1 consists of the four rational Gaussian units;
all four were checked against the actual original L window and fail it.
Therefore the only nonunit possibility is h=5.

The complete primitive phases of denominator5 are

    (X,Y)=(+/-3,+/-4) or (+/-4,+/-3).

These eight are forced by a universal height bound.  They are not found by
factoring or searching for a divisor of C, R, Omega, A, S, F, G, H or N.
For each phase, calculate the actual negative-circle coordinates

    L=(X L_*-Y T_*)/5,
    T=(X T_*+Y L_*)/5.

The exact results are:

| X | Y | L numerator mod5 | T numerator mod5 | In original L window |
| ---: | ---: | ---: | ---: | --- |
| 3 | 4 | 0 | 0 | no |
| 3 | -4 | 3 | 1 | yes |
| -3 | 4 | 2 | 4 | no |
| -3 | -4 | 0 | 0 | no |
| 4 | 3 | 4 | 3 | no |
| 4 | -3 | 0 | 0 | no |
| -4 | 3 | 0 | 0 | no |
| -4 | -3 | 1 | 2 | no |

The unique phase in the original L window is (3-4i)/5.  It also meets both
original literal t-trace inequalities, which is saved as a real physical
control.  But its actual L and T have nonzero denominator5 remainders3 and1;
it is not an integer negative-circle point and cannot come from four integer
roots.  Every other possible phase fails the original L window.  This
closes n=-48271 at a necessary original-coordinate gate.

## 5. Proof assembly and scope

There are three disjoint branches:

1. If |n|>=63067, the proved phase denominator lower bound exceeds the
   actual positive-circle integer denominator upper bound for every
   nonunit source; units fail the original L window.
2. If 1<=|n|<=63066 and n!=-48271, a listed good-reduction prime rules out
   every nonanchor rational coupling source; the two anchors fail the
   original domain.
3. If n=-48271, the same height inequality forces the exhaustive eight
   denominator5 phases after the unit and inert small-denominator cases;
   none is both an integer negative-circle point and in the original L
   window.

These prove the all-nonzero-integer-exponent original-mother theorem.
The theorem excludes a specified nonlinear subfamily at fixed c.  It does
not conclude that all nonlinear external-source constructions fail, does
not supply a new original-axis witness, and does not replace integer
lifting by circle membership, local points, or real crossings.

No new prime panel, unknown norm factorization, residual perfect-power
test, or search through unknown norm divisors appears in the assembly.

## 6. Replay and independent comparison

From this directory, run

    python verify_fixed_c_coverage.py PATH_TO_FIXED_INPUTS

The new script imports the already frozen fresh R9 data loader, not an R8
core.  It writes coverage_receipt.json, remaining_exponents.json and
first_prime_assignment.json.  It does not alter the previously frozen
certificates.  The receipt distinguishes the126131 finite-field exclusions,
the one height-patch exclusion, and the infinite growth tail.

The separate nonlinear_structure referee uses homogeneous half-angle powers
of q+ip to recompute the finite tables, rather than this script's direct
finite-circle recurrence.  It independently found the same sole remaining
exponent-48271 and independently checked the h<9 patch and all eight actual
denominator5 phases.  Complete comparison receipts are stored in the
referee's late_exponent_referee directory, not imported by this producer.
