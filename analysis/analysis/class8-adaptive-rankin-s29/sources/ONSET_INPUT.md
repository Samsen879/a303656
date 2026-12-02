# A local stability interval and a uniform class-8 support onset

Use the ordinary canonical witness count \(r(k)\) for \(0\le a\le b\),
\(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let
\(s_\lambda=3^c+5^d\) for original labels \(\lambda=(c,d)\ge0\).
At a physical window \(I=(L,U]\), the labels with \(s_\lambda\le U\)
are counted by \(N\), and \(W=U-L\). Use
\[
 A(n)=\frac1N\sum_\lambda r(n-s_\lambda),\qquad
 A_v(n)=\frac1N\sum_\lambda v_{x(\lambda)}r(n-s_\lambda)
\]
with the pinned positive rational score weights \(v\).
The phase \(x(\lambda)\) is determined by \(c\bmod4,d\bmod2\).
The two labels of shift \(28\) retain their phase tags \(28,52\).
All moments before conversion to a within-class proportion are
divided by full \(W\), summing \(n\equiv8\bmod60\).

The two cuts are always \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). This bundle proves both of
the following.

- For \(M=2^{2048}\) and \(X_*=M+3/4\), the support within class 8
  exceeds \(85\%\) on both cuts for every real
  \(X\in[X_*-M/600,\ X_*+M/900]\).
- For every real \(X\ge X_0=2^{2^{72}}\), it exceeds \(86.8\%\) within
  the class on both cuts. The actual finite weighted Cauchy–Schwarz
  quotient also exceeds the actual finite unweighted quotient there.

The proofs give two separate ranges. They leave the intervening
scales between the local interval and this uniform onset unpriced.

## Exact local transfer from the finite anchor

At \(X_*\) the initial width is \(M\) and the dyadic width is \(M+1\).
The pinned exact finite comparison bounds the class-8 support
count divided by \(W\) from below by \(p_a=0.01418980261076271\)
and \(p_d=0.01420219230420224\), respectively. Those are directed
rational lower endpoints from the actual finite first and second
moments. If \(n\) is a supported integer in the intersection of an
anchor cut and a new cut, its positive witness has \(s_\lambda\le n\)
and is eligible on the new cut. So the support count on the new
cut is at least \(p_i W_*\) minus the number of anchor class-8
integers removed at an endpoint.

Put \(h=|X-X_*|\). For the initial cut, moving right loses no
anchor points and the new width is at most \(W_*+h+1\).
Moving left loses at most \(h+1\) integer positions and the new
width is at most \(W_*-h+1\). These follow directly from the floor.
For the dyadic cut, moving right loses only at the lower end,
at most \(h+1\) integer positions. Moving left loses only at the
upper end, at most \(2h+1\) positions. Since
\[
 \lfloor2X\rfloor=2\lfloor X\rfloor+
                 \lfloor2(X-\lfloor X\rfloor)\rfloor,
\]
the new dyadic widths are bounded above by \(W_*+h+1\) and
\(W_*-h+1\), respectively. These are independent bounds at
every real \(X\), including the jump points.

An integer strip of width \(D\) contains at most \(D/60+1\)
class-8 integers. Write \(\beta=(17/20)/60=17/1200\).
The count sufficient to certify \(85\%\) of the new class is at
most \(\beta W+17/20\). Thus the support count minus this latter
quantity is bounded below by
\[
 (p_i-\beta)W_* - c_{i,\mathrm{side}} h - 3,\qquad
 \begin{array}{c|cc}
       &\text{left}&\text{right}\\ \hline
 a &1/60-\beta& \beta\\
 d &2/60-\beta& 1/60+\beta .
 \end{array}
\]
The constant 3 dominates the width, strip and class-cardinality
rounding costs. Each slope is positive. Insert \(h=M/600\)
on the left and \(h=M/900\) on the right. The four lower slacks
are all greater than \(1.26\cdot10^{-6}M\), certified by
integer and rational arithmetic. This uses inclusion of the
actual witnessed integers in the intersections. The first
moments, phase histograms and support ratios may vary with \(X\).

## Uniform label bounds for arbitrary large cuts

Put \(B=\lfloor\log_2 U\rfloor\), \(C=\lfloor\log_3 U\rfloor\) and
\(D=\lfloor\log_5 U\rfloor\). The bounds below apply for \(B\ge12\)
unless a larger start is specified. We have \(C,D\le B\),
\(C+1>B/2\) and \(D+1>B/3\).
The full exponent rectangle has \((C+1)(D+1)\) addresses.
Its interior \(c<C,d<D\) is eligible since
\(3^c+5^d\le U/3+U/5\). Thus \(N\ge CD\ge B^2/12\);
the final inequality uses \(C\ge B/3,\ D\ge B/4\).
Both the deleted rectangle fraction and the actual transient
fraction are at most \(36/B\), since each numerator is at most
\(C+D+1\). The fiber cap \(e=(D+1)/N\) is at most \(24/B\).
These use integer extrema at the current \(U\).

Let \(S_1=\sum_\lambda s_\lambda\). Counting on the full
rectangle bounds this by \((11/4)(B+1)U\) from the two
geometric sums. On both cuts \(W\ge U/2\), so
\(S_1/(WN)\le132/B\).
The complete ordered equal-shift count \(Q_{\rm eq}\) obeys
\(Q_{\rm eq}\le N+D(D+1)\). Indeed for a pair of different
labels with equal shift, order their \(d\)'s as \(d>d'\);
then \(c<c'\) and
\[
 c=v_3(5^{d-d'}-1),\qquad
 3^{c'-c}=1+5^{d'}(5^{d-d'}-1)/3^c.
\]
There is at most one candidate for each \(d,d'\).
Hence \(Q_{\rm eq}/N^2\le300/B^2\). Both original labels of
every such value retain their ordered contributions.

## Uniform first moment, prefix and physical repeat errors

The signed scores used below have absolute entries at most 4.
The exact frozen weights satisfy \(0<v_x<2\).
For each \(r\le4096\) use the augmented modulus
\(M_r=\operatorname{lcm}(120,r)\le491520\).
On each power axis its head length is at most 20 and the
unit-period length is at most \(M_r\).
The unit-period records the original phase because the
base-3 period projected to 5 is divisible by 4, and the
base-5 period projected to 3 is divisible by 2.
The uniform law on a finite axis of length \(n\) is a mixture
of complete cycles and at most \(20+M_r\) remaining
positions. Its total variation distance from the uniform
cycle law is at most \((20+M_r)/n\).
For the product, add the two distances, and add \(36/B\)
for deletion of the terminal strip. Pushing forward to
actual residues and original phases gives the uniform
one-label bound
\[
 \tau_r\le\frac{36+5(491520+20)}B<\frac{2^{22}}B.
\]
The joint pushforward preserves actual transient residues.

The pinned first-moment boundary estimate is
\(2C_U\max v/W\) with
\(C_U=3600\rho_{\max}(\lceil\sqrt U\rceil/3+12)\).
Using \(\rho_{\max}\le1,\ \max v<2,\ W\ge U/2\) gives
a bound \(2^{19}/\sqrt U\). The remaining availability
and phase cost is at most \(2(S_1/(WN)+\tau_1)\),
since \(\pi/8<1\). The limiting first moment for both
the weighted and unweighted scores is \(m_\infty=7\pi/3840\)
by the pinned exact centering. Hence the two finite
first moments each lie within
\[
 E_m(B)=2^{24}/B+2^{19}2^{-B/2}
\]
of \(m_\infty\).

For the prefix, the normalized availability deficiency is
at most \(a_I\le2S_1/(WN)\le264/B\).
The pinned formula for pair-score bound \(B_S\le4\)
charges
\[
 2B_S\sum_{r\le4096} a_r
     \bigl(a_I+Q_{\rm eq}/N^2+2(2\tau_r-\tau_r^2)\bigr).
\]
Indeed the two draws use a product law on the original
labels. The variation from the limiting joint collision
law has the stated bound, and the other two terms insert
integer availability and remove the equal-shift extension.
Use \(2(2\tau_r-\tau_r^2)\le4\tau_r\),
\(300/B^2\le25/B\), and
\(\sum_{r\le4096}a_r\le(3/8)(1+\log4096)<4\).
The prefix error is at most \(2^{30}/B\).

For repeats, the square-sum cap from the finite-window
interface is
\[
 (R+1)^2+8U(2+\lceil\log_2 R\rceil),\qquad R=\lfloor\sqrt U\rfloor.
\]
It is at most \(12BU\) at \(B\ge12\).
Multiplying by \(B_S Q_{\rm eq}/(WN^2)\) therefore gives
at most \(2^{15}/B\). This coarser analytic envelope
suffices at the uniform onset; the sharper classwise
diagonal cap already enters the actual anchor.

## Uniform near and far tail errors

Maintain the pinned limiting order envelopes and the associated
top-two row coefficients. On the full exponent rectangle the
original phase law has variation distance at most \(7/B\) from
its uniform eight-tag law. The per-residue discrepancy for
\(c\bmod4\) is at most \(1/(C+1)\) and that for \(d\bmod2\)
at most \(1/(D+1)\), giving the two variation bounds \(4/B,3/B\).
Add \(36/B\) for the deleted addresses. If \(f_x\) is the
nontransient mass of phase \(x\), then
\((f_x-1/8)_+\le43/B\).

For each allowed divisor type, the adverse row coefficients are
at most \(8\) since the kernel is at most 2 and \(B_S\le4\).
The prior shared-cap calculation reserves its old limiting
top-two coefficient over \(1/\ell_3\). Its finite order
surplus, before multiplication by the appropriate order sum,
is at most \(2\cdot8\cdot8\cdot43/B+16\cdot36/B\).
These are the two tag overflow terms and the transient
endpoint term. The four pinned envelope caps sum to less
than 1, so the resulting surplus is at most \(2^{13}/B\).

The older harmonic coefficient before the weight \(a_r\)
is bounded by \(16e\) for the good endpoints because
\(L_3+(L_1-L_3)+(L_2-L_3)\le16\), and by \(16e\) for
the transient endpoint term. Here \(e=(D+1)/N\le24/B\)
also bounds each phase fiber charge. The actual forced-residue
fibers can only reduce that cap. Use a uniform
upper bound \(2^{10}/B\) for this coefficient.

Set \(k=\lceil\sqrt{B+1}\rceil\) and split the tail at
\(T=2^{40k}\). The harmonic charge through \(T\) is at most
\[
 \frac{2^{10}}B(1+\log T)\le\frac{2^{17}}{\sqrt B},
\]
using \(a_r\le3/(8r)\) and \(k\le2\sqrt B\). The extra
order surplus described above is charged separately.

For each nonzero shift gap \(h\le U\), a Rankin weight gives
\[
 \sum_{r\mid h,\ r>T}\frac1r
 \le T^{-1/2}\prod_{p\mid h}(1-p^{-1/2})^{-1}.
\]
There are at most \(B+1\) distinct primes in \(h\).
The \(i\)-th such prime is at least \(i+1\). For \(x=p^{-1/2}\)
use \(-\log(1-x)\le x/(1-x)\le4x\).
The sum of the first \(q\) terms \((i+1)^{-1/2}\) is at
most \(2\sqrt q\) by integration. Thus the product is at
most \(\exp(8k)\le2^{16k}\), using \(\log2>1/2\).
Multiplying by \(T^{-1/2}\) and by the score-kernel weight
at most \(8(3/8)=3\) gives the uniform far cost
\(3\cdot2^{-4k}\).
The count is over unequal gaps throughout this bound.
The order envelopes are used only for the order piece;
the near and far arithmetic errors above vanish with \(B\).

## A growing conductor envelope for unequal shifts

Use the six explicit pair charges in the effective ledger
and the conductor-average proof. The chart radius \(T_c\)
satisfies \(T_c^2\le2U\), the positive determinants \(J\)
satisfy \(J\le U\), and the sum of chart sector/class caps is
less than \(2^{19}\). There are at most two prefixes per
chart. The averaged completion factor is
\[
 {\mathcal D}(J)=\sum_{gd\mid J}\frac{\tau(d)^2}{(gd)^{3/4}},
\]
which also bounds \(\sigma_{-1}(J)\). For each \(p\mid J\)
its local factor is at most \((1+x)/(1-x)^4\) for
\(x=p^{-3/4}<2/3\). The logarithm of this factor is at
most \(13x\). Summing over \(q\le B+1\) primes and using
\(\sum_{i=1}^q(i+1)^{-3/4}\le4q^{1/4}\) gives
\[
 \mathcal D(J)\le 2^{104\lceil(B+1)^{1/4}\rceil}.
\]
This extends the finite conductor product bound to
every \(U\).

Use \(K=\lceil U^{1/16}\rceil\) for the cover. Then
\(K+B_K\le165K\le330U^{1/16}\) and
\(G_K\le656/K\le656U^{-1/16}\).
The conductor-average multiplier
\[
 5+3240\cdot12^2(1+\log(60T_c))^2(1+\log T_c)^3
 \le 2^{19}(B+9)^5 .
\]
Since \(T_c^{7/4}\le2U^{7/8}\), the completion
charge over all charts is at most
\(2^{50}(B+9)^5 U^{15/16}\mathcal D_*\), where
\(\mathcal D_*\) is the uniform cap above.
The area charge is at most
\(2^{31} U^{15/16}\mathcal D_*\).
For the totient charge use
\[
 \sum_{g\mid J}g B_1(T_c/g)
 \le \tau(J)T_c(2H_{\lfloor T_c\rfloor}+1)
 \le 2^{24}U^{1/3}\,2\sqrt U\,(B+5).
\]
Here \(\tau(J)\le2^{24}J^{1/3}\) was proved in the conductor
input, and the harmonic inequality follows from
\(H_n\le1+\log n\).
Using the sector/class cap and the variation factor 20,
this stage costs at most \(2^{49}(B+5)U^{5/6}\).

The \(A=1\) arithmetic deletion over at most four charts
is at most \(2^{32}U^{5/6}\) by the pinned
\(32T_c\tau(J)\) per chart.
The actual boundaries and integer availability cost at most
\(8\sqrt U+2^{22}U^{1/3}\) by the same six-stage ledger.
Thus after normalization and pair-score factor, using
\(W\ge U/2\), the unequal-shift error is at most
\[
 2^{54}(B+9)^5\,2^{-B/16+104\lceil(B+1)^{1/4}\rceil}
       +2^{53}(B+9)\,2^{-B/6}.
\]
All pairs retain the original integer cuts. This uses a
growing conductor product envelope, with no fixed finite-scale
prime support assumed.

To bound this expression on a whole half-line, put
\(q=\lfloor\log_2 B\rfloor\). For \(q\ge72\),
\(B+9<2^{q+2}\) and
\(\lceil(B+1)^{1/4}\rceil\le2^{\lfloor q/2\rfloor}\).
Each of \(54+5(q+2)\) and \(104\cdot2^{\lfloor q/2\rfloor}\)
is at most \(2^{q-6}\). Verify at \(q=72\); the right
side doubles when \(q\) increases and the left sides grow
by factors at most two. Also \(53+q+2\le2^{q-6}\).
It follows that the two terms are each at most \(2^{-B/32}\).
These estimates cover every dyadic block beyond the start.

## The uniform weighted comparison

Let \(B_0=2^{72}\). For \(X\ge 2^{B_0}\), both cuts have
integer \(U\ge2^{B_0}\), hence \(B\ge B_0\). The preceding
bounds give the following allowances on each cut, for the
same frozen scores \(S_D=1-v_xv_y,\ S_Z=-1,\ S_V=-v_xv_y\).

| Uniform allowance | Upper bound |
|---|---:|
| First-moment absolute error | \(2^{-48}+2^{-60}\) |
| Prefix | \(2^{-42}\) |
| Physical repeat | \(2^{-57}\) |
| Finite order surplus | \(2^{-59}\) |
| Harmonic tail | \(2^{-19}\) |
| Far tail | \(2^{-80}\) |
| Unequal-shift analytic | \(2^{-80}\) |

Let \(E\) be the sum of the six second-moment allowances.
Compute the exact limiting prefix \(P(S)\) and pinned
limiting adverse order term \(\Lambda(S)\) with the frozen
weights. Then
\[
 \begin{aligned}
 D_I&\ge P(S_D)-\Lambda(S_D)-E=D_{\rm lo},\\
 Z_I&\le -P(S_Z)+\Lambda(S_Z)+E=Z_{\rm hi},\\
 V_I&\le -P(S_V)+\Lambda(S_V)+E=V_{\rm hi}.
 \end{aligned}
\]
Here \(Z_I=\mathbb E_I A^2,\ V_I=\mathbb E_I A_v^2\) and
\(D_I=Z_I-V_I\), summing class 8 and dividing by \(W\).
The direct \(S_V\) tail uses the signed support graph
of this score in the same pinned bound.
The order and prefix replays are exact rationals.

Let \(m^-,m^+\) be the endpoints for each first moment,
formed with the directed arctangent bounds for \(\pi/8\)
and the first-moment error in the table.
Because \(v_x>0\), the two functions have identical
positive support. The finite weighted comparison to the
actual finite unweighted Cauchy–Schwarz quotient is
certified by the strict inequality
\[
 D_{\rm lo}>Z_{\rm hi}\bigl(1-(m^-/m^+)^2\bigr).
\]
Indeed the exact test is \(D_I>Z_I(1-(m_v/m_0)^2)\).
The replay also verifies
\[
 \frac{(m^-)^2}{V_{\rm hi}}
 >
 \frac{(m_\infty^+)^2}{0.002315202-0.000031255556442}.
\]
Thus the full-denominator certificate exceeds the stronger
published comparator using an upper price for that reference.
For a within-class bound use the integer count
\(J_I=\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\).
It is at most \(W/60+1\).
Since \(W\ge 2^{B-1}\), \(60/W\le2^{-40}\);
the exact comparison in the replay gives
\[
 \frac{60}{1+2^{-40}}\frac{(m^-)^2}{V_{\rm hi}}>0.868 .
\]
This proves the uniform class bound at the declared start.
No enumeration of integers of magnitude \(X_0\) is required.

The most expensive uniform allowance at the start is the
harmonic cap \(2^{17}/\sqrt B\). Against the \(86.8\%\)
threshold the available weighted second-moment headroom
is about \(2.56\cdot10^{-6}\) before finite errors, so this
coarse harmonic bound by itself needs \(B\) of order
\(2.6\cdot10^{21}\). The native marked fibers paid at
\(X_*\) have a much sharper local estimate. Extending that
finite refinement uniformly to much smaller \(X\) remains
a separate quantified gap.

## Offline controls

The replay checks exact class-loss counts and integer or
half-integer jump behavior on native-sized cutoffs. It
then checks all four local endpoint slacks at the actual
anchor, the rational growth constants at the dyadic-block
start, and the frozen score and exact uniform comparator.
The parent archive bytes and the two directed anchor
support decimals are checked in the package build.

Run **python3 -B verify.py** with Python 3.10 or later. The
uniform growth part is symbolic in \(B\); the offline run
reconstructs the small divisor prefix and never constructs
the tower-scale integer \(X_0\).
