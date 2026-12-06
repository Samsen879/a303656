# Parity-resolved row widths for the class-8 weighted order charge

Use the frozen positive weights and the original labels
\((c,d)\) with shifts \(3^c+5^d\) in class \(8\bmod60\).
The physical cuts are \((L,U]=(0,\lfloor X\rfloor]\)
and \((\lfloor X\rfloor,\lfloor2X\rfloor]\).
Their width \(W=U-L\) is literal, and \(N\) counts the
eligible original labels. Each cut uses its own
\(B=\lfloor\log_2 U\rfloor\). The disjoint typed near
bound, first moment, far charge, and finite signed
comparison are those of the
[pinned disjoint certificate](sources/DISJOINT_PROOF.md).
Only the direct weighted order payment changes.

## 1. Count the row before applying its loss weights

Fix a tail divisor \(r\) of type \(\tau\), its compulsory
factor \(f\), and
\(\ell=\operatorname{ord}_{r/3^{v_3(r)}}(3)\).
Good endpoints have \(c,d>0\).
Fix a good target with its actual shift \(t\), original
tag \(y\), and then a positive source exponent \(d\).
Let \(n_d\) be the number of eligible positive \(c\)'s
for this \(d\). They form an initial integer interval.
The solutions to \(3^c+5^d\equiv t\bmod r\)
are contained in one residue class modulo \(\ell\).
If the \(3\)-adic part forces a genuine nonunit head,
there is at most one \(c\) and the same count bound
holds. Write \(m\) for the number of hits, so
\(m\le n_d/\ell+1\).

Let \(L_{xy}\ge0\) be the actual adverse good-good loss
from source tag \(x\) to target tag \(y\), with the
exact local kernel and type compatibility. Give each
source tag its original \(d\)-parity \(p(x)\).
For \(p=0,1\) put
\[
 Q_{y,p}=\max_{x:\,p(x)=p} L_{xy}.
\]
In a given source row let \(R\) be the maximum loss of
any tag that can hit the available compulsory or
optional screen for the actual target, with zero
when no tag can hit. Thus every actual hit on this
row has loss at most \(R\le Q_{y,d\bmod2}\). It
follows that the sum of its hit losses is at most
\[
 \frac{n_d}{\ell}\,Q_{y,d\bmod2}+R .
\]
This uses the actual positive \(c\)-width of the row.
It is valid for any of the pinned screens and also
for the mandatory-factor screen alone on the
unscreened reciprocal family.

To carry the old near allowance exactly, note that
\(R\) is bounded by the pinned first-digit surcharge.
If the largest or second largest loss is a possible
tag, the old shared threshold plus its excess pays
that loss. If neither is possible, any active loss
is at most the shared third-largest threshold.
If no positive-loss tag is possible both bounds
may use zero. Thus the old incomplete-row cost is
an upper bound for this new remainder for every
actual target and every screen. The inherited
disjoint near proof, including all disjoint lower
masses, can be used with no additional charge.

There is a concrete control against changing only
the remainder and retaining the old *per-row*
fractional main. At \(r=13,d=2\) and the literal
initial cut ending at 180, the four positive \(c\)
shifts are \(28,34,52,106\).
For target 28 the two hits are \(c=1,4\), and
\(\ell=3\). Give these two phases test loss 10
and the other phases zero. The old per-phase
order terms sum to \(20/3\). Adding just one
maximum of 10 gives less than the actual 20.
The parity width pays \(40/3+10\), which bounds
the row. The new order and remainder are proved
together.

## 2. Average widths by parity and then by target tag

Set \(a=1/8+11/B\). Each good phase has normalized
eligible mass at most \(a\) by the pinned finite phase
bound. For a fixed source parity, its actual normalized
width \(\sum_{d\equiv p(2)}n_d/N\) is the sum of four
such phase masses, so it is at most \(4a\).
The good target label mass for each original tag
\(y\) is at most \(a\). Therefore the good-good
order coefficient is bounded by
\[
 4a^2 Q_\tau,\qquad
 Q_\tau=\sum_y(Q_{y,0}+Q_{y,1}).
\]
The source and target mass caps are fixed-grid
upper bounds, and do not assume independent
exponent phases. This bound replaces the former
sum of two largest losses per target. The sum of
the two parity maxima is always bounded by that
former sum and can be strictly smaller when the
two largest losses have the same parity.

Expand \(4a^2=1/16+11/B+484/B^2\).
The pinned transient two-order coefficient still
contributes at most \(5T_\tau/B\), with actual
preperiod marks used as before. In the grouped
order envelope for \((b,i)\), use the new
limiting coefficient
\[
 \max_k Q_{b,i,k}/16
\]
and finite coefficient
\[
 \max_k\left[(11/B+484/B^2)Q_{b,i,k}+5T_{b,i,k}/B\right].
\]
Both use the original reciprocal-order envelope
for that group and the original cutoff \(4096\).
The order envelope covers all tail moduli.
The preserved disjoint harmonic bound is used on
the near interval and the preserved far bound
beyond it. This is an upper bound with the
same direct prefix, weighted score, and finite
repeat treatment.

The exact small controls test the weighted row
inequality at seven moduli on both
\((0,180]\) and \((180,361]\), including
literal availability of the unequal pairs.
Availability lies in \([0,1]\) on the exact
physical cut and its use can only reduce the
adverse charge. The genuine shift 6 with tag 86
and the two original tags 28,52 at numeric shift
28 are separately checked. The native all-four
optional-factor overlap control is retained.

## 3. Two exact thresholds and a uniform bridge

The first-moment geometry, finite signed drop and
unweighted second cap are unchanged. In particular
the directed comparison of the *actual* finite
weighted and unweighted quotients is the same
as before. It is checked at the adjacent pair
\(B=182298,182299\) and on the inherited later blocks.
The direct weighted support uses the new leading
and finite order caps, while its other charges
agree exactly with the disjoint proof.

Within a block the new finite order cap is a
maximum of nonnegative inverse-power sums and
hence decreases with \(B\). The other monotone
terms and the \(q=17\) analytic legality remain
as in the predecessor. The replay checks support
at the \(q=17\) floor, the two adjacent comparison
integers, and the later block starts through
\(q=20\).

For a uniform support bridge to the pinned higher
ranges, let \(s_*>0\) be the new limiting order
saving minus the *entire* new finite order charge
at \(B=2^{17}\). At all larger \(B\) this is
a lower bound on the improvement over the old
direct weighted second cap, since the old
finite order charge is nonnegative.
Every inherited later \(>86.8\%\) certificate
has a positive numerator \(n\) and upper cap
\(V\) with \(V<n/0.868\). Its first lower
is at most \((7/480)\mu_+\), where
\(\mu_+\) is the pinned upper angle for \(\pi/8\).
Consequently
\[
 n\le n_{\max}=60((7/480)\mu_+)^2.
\]
The new cap is at most \(V-s_*\);
this is positive because it bounds the
actual weighted second moment.
The improved support lower satisfies
\[
 \frac{n}{V-s_*}>
 \frac{1}{1/0.868-s_*/n}
 \ \ge\ \frac{1}{1/0.868-s_*/n_{\max}} .
\]
This transfers the order gain to the inherited
\(q\ge21\) half-line, keeping its own exact cut
and divisor split on every block. The checker
evaluates the rightmost rational bound.
It uses the original class count upper bound
\(W/60+1\), with the exact physical \(W\) on
each cut. The bridge does not borrow an
absolute support estimate for another class.

For every real \(X\ge2^{B_*}\) both literal
upper endpoints have bit length at least \(B_*\).
Immediately below that value the initial cut
has \(B=B_*-1\). The adjacent failed comparison
there is the limit of the joint directed
certificate.

## 4. Exact directed results

The limiting weighted order cap falls from about
\(2.49609693771\cdot10^{-4}\) to
\(1.74849292597\cdot10^{-4}\).
The exact saving lies in
\([0.000074760401173464,0.000074760401173465]\).
The uniform saving \(s_*\) after the pessimistic
finite order charge at the \(q=17\) floor is in
\([0.000074431469383606,0.000074431469383607]\).

At \(B=182299\), the predecessor support room was
\([-0.000000441300212069,-0.000000441300212068]\).
The new room is
\([0.000074332442682527,0.000074332442682528]\).
The direct weighted finite order charge there is
at most \(2.36484262930\cdot10^{-7}\). The disjoint
near harmonic cap is the same
\(1.817379845222\cdot10^{-6}\) upper value as before.

| \(B\) | Within-class support lower certificate | Actual finite comparison margin |
|---:|---:|---:|
| 131072 | \([0.896916209697376772,0.896916209697376773]\) | The comparison is outside the certified half-line |
| 182298 | \([0.897427269185537493,0.897427269185537494]\) | \([-1.07071196,-1.07071195]\,10^{-10}\) |
| 182299 | \([0.897427276209074869,0.897427276209074870]\) | \([6.5214903,6.5214904]\,10^{-11}\) |
| 262144 | \([0.897811222967872037,0.897811222967872038]\) | Positive |
| 524288 | \([0.898235525026496901,0.898235525026496902]\) | Positive |
| 1048576 | \([0.898442355096597017,0.898442355096597018]\) | Positive |

The inherited higher-block bridge is in
\([0.897465194031777914,0.897465194031777915]\).
Thus both literal integer cuts certify **more than
89.74272762% witness support within \(8\bmod60\)**
and strict finite weighted-versus-unweighted
improvement for every real \(X\ge2^{182299}\).
The first joint start for this ledger is determined
by the unchanged comparison, as the adjacent test
shows. The \(q=17\) floor support calculation is
a separate absolute-support diagnostic.

