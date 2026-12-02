# Finite signed divisor prefix for the frozen class 8 score

This calculation uses the original integer cuts \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with \(X=2^{2048}+3/4\).
Their widths are respectively \(2^{2048}\) and \(2^{2048}+1\).
Let \(\Lambda=\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d\le U\}\) and
\(N=|\Lambda|\), where \(U\) is the upper endpoint of the cut.
Use the original canonical \(r(k)\) with \(0\le a\le b\),
\(a^2+b^2=k\), \(r(0)=1\), and \(r(k)=0\) for \(k<0\).
The phase \(x(\lambda)\) is determined by \(c\bmod4,d\bmod2\)
in the pinned eight-tag order.

The score \(S_D\) is the published \(1-v_xv_y\) with the exact rational
positive weights \(v\) from the pinned certificate. The other contraction
uses \(S_Z=-1\) in every entry, the negative unweighted second moment.
The divisor cutoff \(R=4096\), all kernel numerators and the order
envelopes are the pinned ones. The square-drop lower margin before
finite perturbations is \(0.000031255556441\) to \(0.000031255556442\).
This proof gives a directed finite prefix on both cuts and an audit
of the separate costs used with it.

## Exact joint finite law

The finite convolution uses one of five groups for the base-\(3\)
coordinate (exponent zero or positive exponent classes modulo 4), and
one of three groups for the base-\(5\) coordinate (zero or positive
classes modulo 2). Each of the fifteen resulting endpoint groups
determines both the original phase and the actual residue \(s\bmod120\).
For example \(s=6\) from the label \((0,1)\) has phase \(86\).
The base-\(3\) and base-\(5\) powers have periods 4 and 2 modulo 120
after their respective exponent zero. We keep those zero groups as
distinct endpoint groups.

At an allowed divisor modulus \(r\), count the powers of each base by
residue mod \(r\) in its groups on the full exponent rectangle.
The cyclic convolution of the two marginal count arrays gives the
exact joint histogram in each endpoint group. Complete periods
contribute their multiplicities in these arrays, and all incomplete
periods and preperiod positions use the actual powers. The replay
forms each one-dimensional array directly in one pass over its
power list for that modulus. It evaluates the convolution as an
ordinary polynomial multiplication, then folds degrees modulo \(r\).
Subtract each ineligible corner address, retaining its own residue,
group and weight. On the two actual cuts there are four and zero
such addresses, respectively. This operation uses \(N=1141715\)
and \(1141719\) with no rectangle-law normalization.

Each allowed \(r\) has the pinned nonnegative weight \(a_r\).
In the histogram sum use \(K_r(s,t)\), the pinned kernel numerator
divided by 720, evaluated at the actual residues of both shifts
modulo 120. A collision mod \(r\) imposes the supplementary
compatibilities for the deep dyadic, 3 and 5 factors. Matrices are
summed with the exact \(a_r\) and the raw products of counts.
Each ordered endpoint pair is counted, including both orders
of unequal phases. The baseline limiting contraction is computed
by the pinned joint cycle law, using its own complete cycles.
The algebra below compares these two contractions directly.

### Signed availability with one weighted incidence

Write
\[
 G_{\lambda\nu}=\sum_{\substack{r\le R\\ r\ {\rm allowed}}}
       a_r\,\mathbf1_{r\mid s_\lambda-s_\nu}K_r(s_\lambda,s_\nu),\qquad
 \delta(s)=\frac{(s-L-1)_+}{W},\quad W=U-L.
\]
For the finite calculation extend \(G_{\lambda\nu}\) to every
pair, including equal numerical shifts. This is a finite kernel
sum. For eligible \(s,t\), the exact integer availability is
\[
 \frac{(U-q+1)_+-(L-q+1)_+}{W}=1-\max(\delta(s),\delta(t)),\qquad q=\max(s,t).
\]
For any symmetric score \(S\), define
\[
 \begin{aligned}
 C(S)&=N^{-2}\sum_{\lambda,\nu}G_{\lambda\nu}S_{x(\lambda),x(\nu)},\\
 M(S)&=N^{-2}\sum_{\lambda,\nu}G_{\lambda\nu}S_{x(\lambda),x(\nu)}\delta(s_\lambda),\\
 T(S)&=N^{-2}\sum_{\lambda,\nu:\ \delta(s_\lambda),\,\delta(s_\nu)>\eta}
             G_{\lambda\nu}S_{x(\lambda),x(\nu)}.
 \end{aligned}
\]
The availability-weighted all-pair sum is \(C(S)-2M(S)+R(S)\),
where \(R(S)\) uses \(\min(\delta(s),\delta(t))\) in place of the
single weight in \(M(S)\). This uses the symmetry of the collision
kernel and original score. For a nonnegative score \(S\),
\[
 0\le R(S)\le\eta C(S)+T(S)
\]
since the minimum is at most \(\eta\) unless both labels are in the
terminal set, where it is at most 1. Thus the sign of each remaining
term controls which side of the inequality it enters.
Use \(\eta=2^{-14}\) on the initial cut. On the dyadic cut use \(\eta=0\),
since only four eligible labels have positive \(\delta\) there. They are
\((1290,882),(1291,882),(1292,881),(1292,882)\).
The entire minimum correction on that cut is supported on their ordered pairs.

The code computes \(M_h(S)\) with integer-incidence weights
divided by \(H=2^{32}\). In the initial window choose the
label weight
\[
 \bigl(\lfloor H3^c/W\rfloor+\lfloor H5^d/W\rfloor\bigr)/H.
\]
Its difference from \(\delta(s)\) in absolute value is at most
\(e=2/H+1/W\). The numerator is additive in the two axes, so the
weighted histogram is the sum of the two cyclic convolutions
with exactly one weighted marginal. In the dyadic window use
\(\lfloor H(s-L-1)_+/W\rfloor/H\) and \(e=1/H\). Only shifts
above \(L+1\) need to be considered for the dyadic weights.
The terminal set and these weighted incidences can all be found
by bisecting the original power rows. At this scale, they
require only a small fraction of the full grid.
In both cases
\[
 |M(S)-M_h(S)|\le e\,C(|S|).
\]
Integer arrays are packed with radix \(2^{64}\). Each packed
coefficient, including in the sum of two weighted products, is
bounded by \(2H(C_3+1)(C_5+1)<2^{64}\), where \(C_3,C_5\)
are the two maximum exponents, so arithmetic creates no carries
between coefficients. Residue arrays are folded before the
actual deletion and terminal corrections. The power lists,
the terminal list and the signed score are never replaced
by products of marginal phase laws.

### Equal numerical shifts and the directed prefix

Let \(E(S)\) be the exact artificial equal-shift sum with its
availability and the finite extension of \(G\).
Self-pairs contribute their exact counts and shift sums per group.
For different labels with equal shift, take \(c<c'\), \(d>d'\),
and let \(k=d-d'>0\). Then
\[
 c=v_3(5^k-1),\qquad
 3^{c'-c}=1+5^{d'}(5^k-1)/3^c.
\]
The first formula follows since \(3^{c'-c}-1\) is a 3-unit.
For each possible \(k,d'\) the second formula is checked against
the table of powers of 3. This is exhaustive in the original grid
and retains both label orders. The replay finds one unordered
distinct-label coincidence at the two large cuts, the two labels
\((1,2),(3,0)\) of shift 28. Since \(r\mid0\) for all allowed
moduli, the weights \(a_r\) in this correction can be summed by
kernel type first. Subtracting \(E(S)\) removes the artificial
equal main term exactly. The physical equal-shift correlations
are accounted for separately below.

For \(S_\pm=(\pm S)_+\), with \(S=S_+-S_-\), the finite
unequal-shift prefix belongs to
\[
 \left[
 C(S)-2M_h(S)-E(S)-2eC(|S|)-\eta C(S_-)-T(S_-),\ 
 C(S)-2M_h(S)-E(S)+2eC(|S|)+\eta C(S_+)+T(S_+)
 \right].
\]
For a lower bound on \(Q_I(S)\), the usable directed prefix loss
is the limiting signed prefix minus the displayed lower endpoint.
The old blanket total variation allowance serves only as the comparison.

## Other finite costs

**First moment.** Per group, let \(n_C\) be the number of labels
with shift at most \(C\) and \(b_C\) their shift sum. For the
initial cutoff \(C\), the smooth count length is \(C n_C-b_C\).
Subtract the values at \(U\) and \(L\) in the order \(U-L\).
Contract with \(v_x\rho(8-s)\), where \(\rho\) is the exact
coordinate-pair residue density mod 60, and divide by \(WN\).
The canonical angular factor is \(\mu=\pi/8\). Multiply by its
pinned rational lower and upper bounds and include the boundary
allowance \(2\cdot60^2\rho_{\max}(\lceil\sqrt U\rceil/3+12)\max v/W\)
from the finite interface. Thus the first-moment interval uses
the actual phase-and-availability law and the same canonical wedge.

**Physical repeat.** For equal shifts a correlation is
\(\sum_{n\in I,\ n\equiv8\ (60)}r(n-s)^2\).
For the lower bound on the score only negative entries can hurt.
Using the exact ordered equal-shift counts, including self-pairs,
charge \(B_2(U)/(WN^2)\) times the sum of the negative-score
magnitudes on those pairs, where \(B_2(U)\) is the elementary
square-sum cap from the pinned finite interface. This is separate
from the exact artificial equal-main subtraction above.

**Tail.** The replay prints the pinned limiting adverse allowance
and the active signed-tail surcharge separately, at the inherited
secondary cutoff \(\lfloor\sqrt U\rfloor+1\) and \(k=4\).
They are evaluated separately for \(S_D\) and \(S_Z\).
These budgets use their own theorem, with no cutoff change or
assumption of cancellation between the tail and the prefix.

**Analytic unequal shifts.** For \(S_D\) use the independently
pinned conductor allowances \(1.333108930\cdot10^{-14}\) and
\(5.261015298\cdot10^{-14}\). The unweighted negative score
has absolute mass 1, whereas the pinned absolute score masses
for \(S_D\) each exceed \(1/3\). The same uniform per-pair
allowances from that proof therefore give upper bounds of
three times the printed allowances for \(S_Z\).
Only the unequal numerical shifts enter these analytic costs.

The errors connect to the old certificate by adding the
directed prefix loss, the physical repeat allowance, the finite
tail surcharge and the analytic unequal-shift allowance to
the appropriate limiting-score comparison. The first-moment
interval is an independent numerator input. A finite support onset remains open.

## Cost comparison on the fixed cuts

The table shows rounded bounds for the frozen square-drop score. The
first row is a signed change in the normalized first moment, while the
next rows are upper allowances in the second-moment comparison.

| Cost or change | Initial cut | Dyadic cut |
|---|---:|---:|
| First moment minus its limiting value | between \(-1.116\cdot10^{-5}\) and \(-1.115\cdot10^{-5}\) | between \(3.437\cdot10^{-6}\) and \(3.438\cdot10^{-6}\) |
| Old absolute prefix allowance | \(<0.123498\) | \(<0.123495\) |
| New directed prefix loss | \(<1.553\cdot10^{-6}\) | \(<3.704\cdot10^{-7}\) |
| Physical repeat allowance | \(<0.002744\) | \(<0.005493\) |
| Extra finite signed-tail allowance | \(<0.000797407\) | \(<0.000797533\) |
| Analytic unequal-shift allowance | \(\le1.333108930\cdot10^{-14}\) | \(\le5.261015298\cdot10^{-14}\) |

The prefix loss on each cut fits within the frozen square-drop
margin. The physical-repeat cap and the extra finite tail
cap each exceed that margin. ROOT_REPLAY.txt gives directed
decimals for these terms and for the independently evaluated
negative unweighted score. The comparison concerns the
available bounds on the costs.

## Controls and replay

At \(X=75+1/4\), direct label enumeration checks every tested
histogram, exact availability, artificial equal extension,
physical repeated counts and the directed prefix against an
explicit ordered-pair sum on both cuts. The shifts \(6,8\)
give positive numerator 18 at \(r=1\); replacing 6 by its phase
86 gives zero. Both physical availabilities are positive.
At \(r=25\) the joint limiting collision for tags \(8,28\) is
\(1/320\), whereas multiplication of the residue and tag marginals
gives \(1/1280\).

A direct pass over the eligible labels at modulus 4093 matched
the count, incidence and terminal histograms on both large cuts.

Run **python3 -B verify.py** using Python 3.10 or later. The full
large-cut calculation uses only standard-library integer and
rational arithmetic and can take a few minutes.
