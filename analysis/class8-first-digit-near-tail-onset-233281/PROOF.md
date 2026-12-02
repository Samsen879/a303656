# First-digit conditioning of the class-8 typed near tail

Use the frozen positive weights and original labels \((c,d)\) with
shift \(3^c+5^d\), on class \(8\bmod60\).
The physical integer cuts are \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). Each has its own
\(W=U-L\), \(N\) eligible labels and \(B=\lfloor\log_2 U\rfloor\).
The clipped first lower bound, all signed finite comparison terms,
and the divisor split are those of the
[pinned first-geometry proof](sources/FIRST_GEOMETRY_PROOF.md).
Only the direct weighted typed near allowance changes.

## 1. Charge the incomplete exponent rows after the first digit

For a near divisor \(r\) of type \(\tau=(b,i,k)\), use its mandatory
factor \(f=2^b3^i5^k\), with \(b=0,4\), \(i=0,2\), \(k=0,2\)
as in the pinned typed tail. Put \(M=\operatorname{lcm}(120,f)\).
Let the good labels mean \(c,d\ge1\).
Their actual marks modulo 120 equal their original phase tags.
Fix a good target endpoint with phase \(y\) and actual shift residue
\(t\bmod f\). The nonnegative adverse weighted row entries
\(L_x\) for good source tag \(x\) use the exact type kernel,
including all previously imposed compatibility conditions.
Let \(L_1,L_2,L_3\) be the largest three, with original top
tags \(x_1,x_2\) for the first two. Put \(\lambda=L_3\).

At a source exponent \(d\ge1\), a source tag \(x\) is **possible**
if its \(d\)-parity matches and some positive \(c\) in its
\(c\bmod4\) phase satisfies
\[
 3^c\equiv t-5^d\pmod f .
\]
This condition uses the exact residue sets of both true
positive exponent heads and the complete cycles at \(M\).
It is necessary for an eligible collision modulo \(r\), since
\(f\mid r\). A row is active if at least one possible \(x\) has
\(L_x>0\). Define the first-digit charge
\[
 R_{\tau,y,t}(d)
   = \lambda\,{\bf1}_{\text{active}}
     +(L_1-\lambda){\bf1}_{x_1\ {\rm possible}}
     +(L_2-\lambda){\bf1}_{x_2\ {\rm possible}} .
\]
This charges just one shared remainder for the active
source tags, plus the two previous excess terms on their
respective possible rows.

For rigor, fix \(d\) and solve the collision modulo \(r\)
along its eligible \(c\)-interval. Put
\(\ell=\operatorname{ord}_{r/3^{v_3(r)}}(3)\).
The solution set is contained in one residue class mod
\(\ell\). If the \(3\)-adic target has valuation below
\(v_3(r)\), there is at most one \(c\). Otherwise
the coprime part gives one residue class among the
eligible exponents beyond the head. The first case
also fits the same upper counts. The total of admissible
\(c\)'s from the positive-loss tags is therefore bounded by
the unrestricted \(c\)-interval length divided by \(\ell\),
plus one only if the row is active. The count in a
fixed phase is bounded by its \(c\bmod4\) interval length
times \(\gcd(4,\ell)/\ell\), plus one only if that phase
is possible. The total cap uses the full contiguous
interval before restricting to the active phases.

Split the loss at \(\lambda\) as in the pinned shared-cap
argument. Its order terms are unchanged upper bounds. Its
incomplete periods can be charged at most \(R_{\tau,y,t}(d)\).
This is true for any target residue, without any independence
assumption between the target phase and its first digit.

## 2. Uniform phase average with two explicit finite errors

Let \(h_3,p_3,h_5,p_5\) be the ordered heads and periods of
the two bases at \(M\). In particular \(h_3,h_5\ge1\).
The d-phase parity is included in \(p_5\).
Write \(\bar R(y,t)\) for the exact mean of \(R_{\tau,y,t}(d)\)
over the positive complete base-5 cycle. Let
\(H_\tau=\max_y(L_{1,y}+L_{2,y}-L_{3,y})\), which bounds
the whole range of \(R\) from above. On the actual
\(d=1,\ldots,D\) rectangle side,
\[
 \sum_{d=1}^D R_{\tau,y,t}(d)
  \le D\bar R(y,t)+
      (h_5-1+p_5/4)H_\tau .
\]
There are \(h_5-1\) possible positive preperiod indices.
A partially completed cycle of length \(j\) differs in its
sum from \(j\bar R\) by at most
\(j(1-j/p_5)H_\tau\le(p_5/4)H_\tau\). All complete cycles
are exact. Extending to the full \(d\) side only enlarges
the true eligible fiber count.

Let \(J_\tau\) be the exact expectation of \(\bar R(y,t)\)
under the joint target law of \((y,t)\) from the two
complete axes at \(M\). The verifier forms the law by
counting the actual marked pair residues. For the actual
good target law, with its weights still normalized by all
\(N\) eligible labels, the corresponding weighted mean is
at most
\[
 J_\tau+\frac{A_\tau H_\tau}{B},\qquad
 A_\tau=5+\tfrac53(h_3+p_3/4)+\tfrac52(h_5+p_5/4).
\]
Indeed extend the nonnegative function to the full
eligible law on marked endpoints. Its total variation
from the complete-axis law is at most \(A_\tau/B\),
by the two true heads and cycle remainders and the pinned
\(5/B\) rectangle deletion fraction. The variable has
range \(0\le\bar R\le H_\tau\). In particular this is an
average over the joint law and retains correlations of
the residue and phase.

Use \(N\ge CD\) and \(C\ge5B/8-1\) from \(3^5<2^8\).
For the present scales \(B\ge40\) this gives
\[
 D/N\le1/C\le 8/(5B)+3/B^2.
\]
Also \(1/N\le25/(6B^2)\) by the pinned arithmetic.
Keep the existing two-order transient height
\(T_\tau\) and its harmonic charge \(10T_\tau/B^2\).
Thus the new upper coefficient for the typed reciprocal
sum is
\[
 \left(\frac8{5B}+\frac3{B^2}\right)
   \left(J_\tau+\frac{A_\tau H_\tau}{B}\right)
 +\frac{25}{6B^2}(h_5-1+p_5/4)H_\tau
 +\frac{10}{B^2}T_\tau .
\]
Multiply by the same typed scalar and the same directed
reciprocal sum on \(4096<r\le 2^{255}\).
The order envelopes and high-divisor allowance stay fixed.
The unrestricted integer availability lies in \([0,1]\),
so these adverse estimates apply on both original cuts
with their exact physical \(W\). Equal shifts and their
two separate shift-28 tags remain in the carried repeat term.

## 3. Native controls and exact real half-line

The native replay covers the cuts \((0,180]\) and
\((180,361]\) at \(X=723/4\). It compares every good
target in these cuts against its actual eligible source
\(d\)-row charges and checks the finite complete-cycle
plus remainder bound for every divisor type. Both labels
of shift 28 and the actual shift 6 with tag 86 are kept.

Two local negative controls check why the complete
cycle alone or the phase parity alone can be inadequate.
For \(f=9\), the label \((1,1)\) has shift 8 and uses
the positive \(3\)-axis head. At the same \(d=1\),
the stable positive \(3\)-axis gives target residue 5
instead of 8. For \(f=16\) the source tag 28 at
\((1,2)\) and \((1,4)\) has the same d-parity, but shifts
28 and 628 have different residues. The shallow type
\((4,0,0)\) kernel is active for target and source mark 28.
Thus the first digit can exclude rows that are counted
by parity alone.

The target mean and error coefficients are exact rational
constants. Their final bound is a sum of nonnegative inverse
powers of \(B\). Within any block the combined directed
support room is nondecreasing, as in the pinned proof.
The signed finite comparison uses its unchanged directed
bounds, which pass from \(B=182299\).
The algebra of the clipped first bound applies also in
block \(q=17\): it needs the same geometry inequalities at
\(B\ge40\), and the two head contributions \(4/U\) and
first lattice remainder are below their pinned tiny
bounds there. The carried \(q=17\) analytic envelope is
checked by the signed-endpoint replay. No first-moment
constant or signed comparison allowance is changed.

The replay checks adjacent integers and every succeeding
block floor before the pinned higher ranges. Each cut uses
its own literal integer \(U\), so \(X\ge2^{B_*}\) implies
\(B\ge B_*\) on both. Immediately below \(2^{B_*}\) the
initial cut has \(B=B_*-1\). An adjacent failure therefore
describes the first real half-line certified by this ledger.

## 4. Directed results

At \(B=262144\), the start of \(q=18\), the weighted near
allowance decreases from the bracket
\([0.000002920114905708,0.000002920114905709]\) to
\([0.000001475509285932,0.000001475509285933]\).
This is a reduction greater than 49%. The largest new typed
charges are \(8.36743805026\cdot10^{-7}\) for \((0,0,0)\)
and \(4.25546585138\cdot10^{-7}\) for \((4,0,0)\).
The floor clears the 86.8% target by at least
\(2.89827941424\cdot10^{-7}\) of weighted room and certifies
more than 86.81109881% within the class there.

| \(B\) | Directed support room at 86.8% | Directed finite comparison margin |
|---:|---:|---:|
| 233280 | \([-1.738653,-1.738652]\,10^{-12}\) | \([6.855994508390,6.855994508391]\,10^{-6}\) |
| 233281 | \([9.590004,9.590005]\,10^{-12}\) | \([6.856099479845,6.856099479846]\,10^{-6}\) |
| 262144 | \([2.89827941424,2.89827941425]\,10^{-7}\) | \([9.551102766403,9.551102766404]\,10^{-6}\) |

At the passing bit length \(B=233281\), the weighted near
allowance is at most \(1.658297149450\cdot10^{-6}\).
The support lower bracket is
\([0.868000003672000856,0.868000003672000857]\).
The replay checks that the only differing direct weighted
charge at the tested integers is the typed near term.
The first lower bound and finite signed comparison agree
exactly with the old calculation. It also recovers the
previous adjacent threshold \(378559/378560\) with the
unfiltered near allowance.

Thus the joint result holds for every real \(X\ge2^{233281}\).
Both original integer cuts have **more than 86.8% witness
support within \(8\bmod60\)** and each actual finite weighted
quotient strictly exceeds its unweighted counterpart.
This is the first joint threshold of the stated ledger.
The adjacent failure is a directed budget result.

