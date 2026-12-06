# Positive marked fibre covers for the class-8 direct support bound

Retain the original labels \((c,d)\) with shifts \(s=3^c+5^d\),
the frozen positive phase weights \(v_x\), and the represented
class \(8\bmod60\). The physical cuts are
\((0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\).
For each literal \((L,U]\) put \(W=U-L\), retain the full eligible
label count \(N\), and take \(B=\lfloor\log_2 U\rfloor\).
Both labels of numerical shift 28 remain in \(N\), with their
different phase tags. The physical repeats and true head marks
keep their original charges.

Only the positive direct harmonic tail changes here. At \(B=4096\)
that term was the largest finite direct charge. The existing
signed comparison, direct first and prefix bounds, phase-order
allowance, and far and analytic charges are carried.

## 1. A common marked fibre with two positive capacities

Write \(C=\lfloor\log_3 U\rfloor\), \(D=\lfloor\log_5 U\rfloor\).
Good labels have both exponents positive.
For a near-tail divisor \(r\) of type \(\tau\), let \(f\mid r\)
be the compulsory type factor and let \(\ell\) be the eventual
order of the base 3 sequence at \(r\).
Fix positive \(d,e\) and a residue \(z\bmod f\).
The source \(c\)-row belongs to \(d\) and the target \(c'\)-row
belongs to \(e\). In both rows count only the labels
on this residue fibre. Their native phase-tag sets are denoted
by \(A(d,z),A(e,z)\), and their actual eligible multiplicities
by \(n_x(d,z),n_y(e,z)\).

The physical pair matrix on these two rows has nonnegative
entries \(H_{xy}\), defined by summing the actual availability
\[
 \frac{(U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+}{W}
\]
over the unequal collision pairs of the given tags.
This factor lies between zero and one. Equal numerical
pairs retain their inherited separate contribution.
If \(r\mid s-t\), both labels have the same \(f\)-residue \(z\).

For a fixed source, the hit exponents in the opposing row
lie in a single class modulo \(\ell\), or the nonunit part
forces one head exponent. In the latter case its valuation
determines that exponent and excludes the stable part.
Both cases give at most \(C/\ell+1\) hits. The eligible
opposing row is an initial exponent interval of length at
most \(C\). The same argument holds with the ends exchanged.
Consequently the row and column sums of this one physical
matrix satisfy
\[
 \sum_y H_{xy}\le n_x(d,z)(C/\ell+1),\qquad
 \sum_x H_{xy}\le n_y(e,z)(C/\ell+1).
\]
These inequalities use the eligible labels in the fibre at the
outset. They use both literal physical endpoints before upper
bounding availability.

Let \(K_{xy}\ge0\) be the direct weighted local loss on
the compatible tag pair, namely \(v_xv_y\) times its
local kernel, with zero for incompatible entries. Good
tags equal their actual marks modulo 120. Nonnegative
potentials \(u_x,v_y\) with \(u_x+v_y\ge K_{xy}\) give
\[
 \sum_{x,y}K_{xy}H_{xy}
 \le (C/\ell+1)
 \left(\sum_x u_x n_x(d,z)+\sum_y v_y n_y(e,z)\right).
\]
Both capacities constrain the same matrix. This bound is
for a positive kernel. It uses no cancellation from the
mixed signed score.

## 2. Exact nonnegative potentials and the joint clock mean

Enumerate the true positive head and a full ordered cycle
of each axis modulo \(M=\operatorname{lcm}(120,f)\).
This gives the fibre phase sets in Section 1 for every
possible pair of positive \(d,e\) states. For each phase
vertex its limiting capacity is its exact multiplicity
in the base-3 complete cycle at that particular residue.
This is generally different across fibres. A possible
head-only vertex has zero limiting count and retains its
true finite charge below.

For a feasible pair of fibre states, round each exact
nonnegative loss upward to a multiple of \(2^{-32}\).
For each distinct positive integer height \(\lambda\) in
that scale, form the bipartite graph of edges of height
at least \(\lambda\). Find a minimum-weight vertex cover
with the two limiting capacities as vertex weights.
There are at most four vertices on each side. For any
subset chosen on the left, the uncovered left edges force
a unique minimal set on the right. Enumerating all left
subsets gives a directed exact cover cost.
Add its selected vertices to the potentials with coefficient
equal to the difference between this height and the
preceding one. For any edge all levels at most its height
supply a cover, so the resulting nonnegative potentials
satisfy the required inequality. The replay checks this
for each constructed matrix. This is a feasible dual
construction. Its use requires no claim of global optimality
for the weighted matrix cost.

Now extend the right side of the positive inequality to
all \(1\le c,c'\le C\) and \(1\le d,e\le D\).
This can only enlarge it, and the denominator remains
\(N^2\). Define the nonnegative function on the extended
rectangle with axes \((c,d,e)\) by
\[
 F_\tau(c,d,e)=
   u_{d,e,z(c,d)}\bigl(x(c,d)\bigr)+
   v_{d,e,z(c,e)}\bigl(x(c,e)\bigr).
\]
Here \(z(c,d)=3^c+5^d\bmod f\) and \(x(c,d)\) is its original
tag. A potential is zero when the other row cannot meet
that fibre. The two sums over the source and target
base-3 index can use the same index in this expression,
by renaming the dummy index of the second sum.
There is no identification of original pair labels, and the
actual residue is never replaced by an independent phase
marginal.

Write \(M_\tau^{\rm fin}\) for the average of this function
over the full \(C,D,D\) rectangle. Summing the inequalities
of Section 1 and dividing by \(N^2\) yields the good-good
bound
\[
 \frac{C^2D^2}{N^2}\left(\frac1\ell+\frac1C\right)
 M_\tau^{\rm fin}\le
 \left(\frac1\ell+\frac1C\right)M_\tau^{\rm fin}.
\]
The last step is valid because all labels with \(c<C,d<D\)
fit \(U\), so \(N\ge CD\). This is an upper bound on
the original eligible positive energy.

Let \(M_\tau\) be the complete-cycle joint average of
\(F_\tau\). The code calculates it with the exact native
fibre counts and base-5 clock multiplicities.
If an axis has head \(h\ge1\) and period \(p\), the positive
exponent empirical law differs from its complete cycle by
total variation at most \((h-1+p/4)/n\) at length \(n\).
The positive head contributes at most \((h-1)/n\) and
an incomplete cycle with \(j\) states contributes
\(j(1-j/p)/n\le p/(4n)\).
The relevant axis lengths exceed their heads in this block.
Apply the bound to all three axes using the actual ranges
of the joint function. With \(F_{\max}\) the maximum of
the combined potential over all positive head and cycle
states, this gives
\[
 M_\tau^{\rm fin}\le M_\tau+\frac{E_\tau}{B},\qquad
 E_\tau=F_{\max}\left[
 \tfrac53(h_3-1+p_3/4)+5(h_5-1+p_5/4)\right].
\]
Thus the positive head states with zero limiting weight
are still present in the finite error. The full exponent
rectangle is used only after the physical bounds have given
nonnegative potentials. No signed lower bound is inferred
from this enlargement.

## 3. Retain the old order and pay the new harmonic term

The inherited good-good order factor for this direct
kernel is \(4(1/8+11/B)^2 Q_\tau\), where \(Q_\tau\)
is its sum of source-parity maxima over target tags.
The replay checks
\[
 (Q_\tau/16-M_\tau)B+11Q_\tau\ \ge E_\tau
\]
at both integer ends of \(4096\le B\le8191\), for every
type. The left side is affine, so this implies
\(M_\tau+E_\tau/B\le Q_\tau/16+11Q_\tau/B\) through
the block. It is bounded by the inherited good-good order
factor. The old leading and finite order envelopes therefore
still suffice for the \(1/\ell\) part of Section 2.

Use \(C\ge5B/8-1\) from \(3^5<2^8\), so
\(C^{-1}\le8/(5B)+3/B^2\). With the pinned transient
height \(T_\tau\), original divisor scalar \(a_\tau\)
and carried near cutoff power \(L_\tau\), the new direct
harmonic allowance by type is
\[
 a_\tau\mathcal H_\tau(12,L_\tau)
 \left[
  \left(\frac{8}{5B}+\frac{3}{B^2}\right)
            \left(M_\tau+\frac{E_\tau}{B}\right)
       +\frac{10T_\tau}{B^2}\right].
\]
The transient allowance, including its genuine marks, is
unchanged. Take the minimum with the old nonnegative
harmonic allowance where useful. No reciprocal mass is
reassigned, and the far cutoffs and charges are unchanged.
An exact ablation keeps the full joint residue states but
sets \(u=0\) and takes \(v_y=\max_x K_{xy}\).
It isolates the effect of giving the same collision matrix
both capacities.

The new charge and all retained direct second costs decrease
inside the fixed earlier block. The unchanged first lower
bound increases. The support numerator keeps the pinned
\(60/(1+2^{-40})\) factor using the exact class census
bound \(W/60+1\) and \(W\ge U/2\).
The signed finite comparison is replayed independently from
its previous upward-rounded boundary coefficients.
Each cut uses its own \(B\). The pinned \(B\ge8192\)
results bridge both cuts individually and keep all stronger
support floors at their original starts.

## 4. Physical and residue controls

The replay checks the two directional inequalities for
native labelled pairs on \((0,180]\) and \((180,361]\).
It retains both original tags of shift 28, the actual mark
of shift 6, and the physical top singleton on each cut.
A positive \(2\)-by-\(2\) test puts weight 7 on two entries
in one row. With unit capacities the joint upper charge is
7 and the column-only charge is 14. Increasing that source
row's capacity to two changes the joint charge to 14.
A mark-only cap cannot distinguish these cases.

There is a native compulsory-residue control at \(r=16\).
Shifts \(28,268,628\) all have the positive tag 28.
The first two collide modulo 16 and the third misses
the residue of 28. The normalized positive pair cost of
the first two is real on each original cut at
\(X=628+3/4\), with the literal separate availability
lengths. Another exact control uses the actual near-tail
divisor 6643 on the good labels of shifts 28 and
\(3^{13}+25\), with both physical availabilities retained.


## 5. Directed result

At the lower block floor \(B=4096\), the old direct
near harmonic allowance is in
\([0.000054218421637091,0.000054218421637092]\).
It exceeds every other finite direct charge. The next
largest charge is the prefix, in
\([0.000029562094548586,0.000029562094548587]\).
The carried direct budget is short by more than
\(3.0391778\cdot10^{-5}\) at the 86.8% target.

| At \(B=4096\) | Direct near harmonic | Direct budget room at 86.8% |
|---|---:|---:|
| Carried | \([0.000054218421637091,0.000054218421637092]\) | \([-0.000030391778134039,-0.000030391778134038]\) |
| Joint residues with only target-side potentials | \([0.000024421462801299,0.000024421462801300]\) | \([-0.000000594819298248,-0.000000594819298247]\) |
| Both capacities on the same marked fibre | \([0.000021324002394393,0.000021324002394394]\) | \([0.000002502641108658,0.000002502641108659]\) |

The two-direction bound therefore pays for the direct
support target at the floor. The frozen signed comparison
still has directed margin in
\([0.000001818668111425,0.000001818668111426]\) there.
The support floor itself is in
\([0.868962937513485471,0.868962937513485472]\).

Each cut's bound continues throughout \(4096\le B\le8191\).
The inherited \(B\ge8192\) bridge supplies a higher floor
on each cut when it crosses the boundary. Hence both
original literal cuts have **over 86.89629375% support
within \(8\bmod60\)** and strict improvement of the frozen
weighted Cauchy–Schwarz quotient over the actual finite
unweighted quotient for every real **\(X\ge2^{4096}\)**.
The stronger floors at \(2^{6144}\), \(2^{8192}\), and
the later pinned scales retain their starts.
The proof is confined to these class-8 cuts and this priced
range.
