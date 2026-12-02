# Disjoint optional-divisor screens for the class-8 near term

Use the original phase labels for \(3^c+5^d\), the same
positive frozen score, and physical class \(8\bmod60\)
from the [mod-13 proof](sources/OPTIONAL13_PROOF.md).
The exact integer cuts are
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
Their own \(W=U-L\), eligible label count \(N\), upper
bit length \(B=\lfloor\log_2 U\rfloor\), and actual
availability are retained. Only the direct weighted
typed near allowance is replaced. The first moment,
signed comparison, cutoff, order, and all other charges
are pinned.

## 1. Complete conductor signatures

Fix the optional primes \(\mathcal S=\{7,11,13,17\}\).
They are the four smallest primes outside the special
type primes \(2,3,5\). The choices are fixed before
the threshold calculation. For a divisor \(r\) write
\(J(r)=\{p\in\mathcal S:p\mid r\}\).
The exact signatures \(J\subseteq\mathcal S\) are
disjoint. Their meaning is presence or absence,
and all exponents at a present prime are allowed.
In particular a divisor in several singleton screens
belongs to only one signature.

Let a compulsory divisor type \(\tau=(b,i,k)\)
have \(f=2^b3^i5^k\) and forbidden primes
\(\mathcal F_\tau\subseteq\{2,3,5\}\) as in the
pinned proof. In a signature \(J\),
\[
 r=f\left(\prod_{p\in J}p\right)n,\qquad
 (n,\prod_{p\in F_J}p)=1,\quad
 F_J=\mathcal F_\tau\cup(\mathcal S\setminus J).
\]
Write \(\delta_J=\prod_{p\in F_J}(1-1/p)\) and
\(f_J=f\prod_{p\in J}p\). The relative-to-integers
density of the cell is \(\delta_J/f_J\).
For the exact near endpoints \(4096<r\le2^P\),
inclusion-exclusion and partial summation give the
directed reciprocal lower
\[
 L_J=\max\left\{0,\frac{\delta_J}{f_J}\frac{56}{81}(P-12)
                         -\frac{2^{|F_J|+1}}{4096}\right\}.
\]
Indeed the coprime counting discrepancy is at most
\(2^{|F_J|}\) for every real endpoint in \(n\).
Its two endpoint and integral errors add to at most
\(2^{|F_J|+1}/4096\) after dividing by \(f_J\).
The logarithm lower uses \(56/81<\log 2\) from the first
two terms of its positive series.
The predecessor upper \(U_\tau\) on the unsplit
reciprocal mass is kept.

The exact density check sums all cells to the original
type density. With that density divided out, summing
the four separate marked densities gives
\(\sum_{p\in\mathcal S}1/p\), whereas their union is
\(1-\prod_{p\in\mathcal S}(1-1/p)\).
The difference is the density counted an extra time
or more when signatures overlap. These identities are
only about divisor counting. They make no independence
assertion about exponent clocks or local scores.
The verifier directly enumerates the exact reciprocal
masses on \((4096,65536]\) as a finite control for
all eight types and every signature.

## 2. Pay each reciprocal mass once using true projected rows

For any available screen \(A\subseteq J\), a divisor
in this cell forces a collision modulo
\(f\prod_{p\in A}p\). We compute the pinned first-digit
weighted incomplete-period coefficient \(K_A(B)\)
at that modulus. Available screens are the four
singletons and the two genuine joint screens
\(\{7,17\}\) and \(\{11,13\}\). The joins are
two fixed nearby pairs and use finite products of
their actual clocks. The method needs no large
simultaneous modulus for all four marks. The original
coefficient has \(A=\varnothing\) and is \(K_0(B)\).

For a joined screen use the *same* source exponent for
all required digits. The source positive powers are
counted modulo \(f\prod_{p\in A}p\), including genuine
preperiod states. The target mean is from the one
joint marked law modulo its least common multiple
with 120. The two projected base cycles and their
finite head/remainder corrections are taken at
this actual joint modulus. In particular the true
target phase, source phase and residues remain tied
together. The kernel retains its type \(\tau\)
and the inherited nonnegative adverse row weights.
At transient endpoints the carried two-order bound
uses their actual marks. The underlying order terms
remain valid and have the same budget.

For cell \(J\) let
\[
 k_J=\min\{ K_0(B),K_A(B):A\subseteq J
                               \text{ an available screen}\}.
\]
Each candidate is a bound throughout the cell, so the
minimum is a bound. Write \(H_J\) for its true reciprocal
mass and \(H_{\rm all}=\sum_J H_J\). Then the direct
typed weighted near charge, before the positive type
scalar, is bounded by
\[
 \sum_J H_J k_J
 =H_{\rm all}K_0-\sum_{J\ne\varnothing}H_J(K_0-k_J)
 \le \left(U_\tau-\sum_{J\ne\varnothing}L_J\right)K_0
       +\sum_{J\ne\varnothing}L_J k_J .
\]
The last representation uses nonnegative multipliers
since the marked lower masses are disjoint. It handles
an overlapping divisor once, even if several local
profiles are applicable. In particular it never
adds their separate savings. As an exact synthetic
negative control, a unit mass with baseline cost 1
and two screens of cost zero admits a total saving
of 1. Subtracting both unit savings would imply a
negative upper cost.

The replay also takes the minimum with the pinned
mod-13-alone cap for each type. This protects the
earlier bound when the coarser discrepancy of a
newly split small cell is unhelpful. Since every
\(K_A(B)\) is a nonnegative inverse-power bound,
the resulting typed charge is nonincreasing within a
block. The version without joint screens uses the
same disjoint masses and allows a separate exact
measurement of the benefit of those two joint
projections.

## 3. Native overlap and exact availability

There is a native obstruction to combining separate
source possibilities. For target shift \(28=3+5^2\)
and source \(d=6\) with tag 28, the required
\(3^c\) is \(28-5^6\). For \(c\equiv1\bmod4\),
the modulo-25 test requires \(c\equiv1\bmod20\),
whereas the modulo-11 test requires \(c\equiv5\bmod20\).
Each is attainable separately. Their conjunction
has no exponent. The type \((0,0,2)\) has positive
adverse weight on this tag. The replay also has
the unequal positive joint control
\(3^{21}+5^{12}\) against shift 28 modulo 275.

A larger native control has a gap divisible by all
four optional primes. Put \(r=7\cdot11\cdot13\cdot17
=17017\), with base-3 order 240. Use the original
labels \((1,2),(241,2)\) of shifts 28 and
\(t=3^{241}+25\). They have a positive kernel for
type \((0,0,0)\), and \(r\) is in the near interval.
The test records just the single full signature.
At \(X=t+7/4\), the literal endpoints are
\(t+1\) and \(2t+3\). Integer availability for the
pair is two on the initial cut and full \(W\)
on the dyadic cut. The source and target labels
remain distinct. Both labels of numeric shift 28
and true positive preperiod controls are also
retained from the exact smaller-cut replay.

The actual eligible unequal-pair availability
\(((U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+)/W\)
lies in \([0,1]\) on each literal cut. Thus the
adverse bounds apply with their original physical
normalization. Repeated shifts retain their pinned
physical term. Neither the first lower nor the
actual finite weighted-versus-unweighted quotient
comparison uses any of the new screening allowances.

We search the original \(q=17\) interval with the
same first and signed analytic legality as the
mod-13 proof. Inside a block the support lower
increases since the first lower increases and the
second cap decreases. The exact checker tests the
adjacent bit lengths, each later block start, and
the pinned \(q\ge21\) bridge. Each cut uses its own
literal \(U\). Immediately below
\(X=2^{B_*}\) the initial cut has \(B=B_*-1\),
so a failed adjacent check there locates the first
half-line certified by this envelope.

## 4. Directed results

The exact leading reciprocal densities relative to a
type give a singleton sum in
\([0.369512840101075395,0.369512840101075396]\)
and union in \([0.323029911265205382,0.323029911265205383]\).
The overcount is between 0.046482928835870012 and
0.046482928835870013 of the whole type at the
density level. It is about 4.65 percentage points
of the type, before weighting by the signed loss
profiles. The proof pays only disjoint lower masses.

At \(B=182299\) the support deficits are as follows.
All rows use the same certified first and finite
signed comparison.

| Charge rule | Directed support room at 86.8% |
|---|---:|
| Pinned mod 13 | \([-6.64677483870,-6.64677483869]\,10^{-7}\) |
| Complete signatures with singleton screens | \([-4.46767898395,-4.46767898394]\,10^{-7}\) |
| Complete signatures with the true joint pairs | \([-4.41300212069,-4.41300212068]\,10^{-7}\) |

The certified weighted near saving at this bit length
is in \([2.23377271800,2.23377271801]\,10^{-7}\),
about 33.6% of the earlier deficit. The genuinely
joint pairs contribute an additional
\([5.467686325,5.467686326]\,10^{-9}\) beyond the
disjoint singleton estimate. The remaining deficit
is explicit and the comparator already passes there.

| \(B\) | Directed support room | Actual finite comparison margin |
|---:|---:|---:|
| 212281 | \([-4.122466,-4.122465]\,10^{-12}\) | \([4.432674064294,4.432674064295]\,10^{-6}\) |
| 212282 | \([8.424079,8.424080]\,10^{-12}\) | \([4.432800931651,4.432800931652]\,10^{-6}\) |

At the new passing integer the old near charge is
in \([0.000001752100520786,0.000001752100520787]\)
and the new one is in
\([0.000001560195813889,0.000001560195813890]\).
It remains the largest finite charge.
The support bracket there is
\([0.868000003225591017,0.868000003225591018]\).

The joint result holds for every real \(X\ge2^{212282}\).
Both original cuts have **more than 86.8% witness
support within \(8\bmod60\)**, and their actual finite
weighted quotients strictly exceed the unweighted
ones. The adjacent failed check is the preceding
integer of this fixed directed ledger.

