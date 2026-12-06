# Phase-resolved first moments and adverse rows for class 8

The two physical cuts are \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with their actual integer
width \(W=U-L\). The labels \(\lambda=(c,d)\ge0\) are eligible when
\(s_\lambda=3^c+5^d\le U\), and \(N\) counts them with multiplicity.
The original phase is \(c\bmod4,d\bmod2\), labeled by its eventual
residue modulo 120. In particular the two labels of shift 28 retain
their distinct phase tags. All moments sum over the physical class
\(J=8\bmod60\) and divide by \(W\).

Write \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\), where \(r(k)\)
counts canonical \(0\le a\le b,\ a^2+b^2=k\), including \(r(0)=1\)
and zero for negative arguments. The frozen positive vector \(v\)
inserts its original phase weights into \(A_v(n)\).
The scores are \(S_D=1-v_xv_y,\ S_Z=-1,\ S_V=-v_xv_y\).
The second-moment contractions are respectively the square drop,
the negative unweighted moment and the negative weighted moment.

The two changes in the ledger use finite phase information.
The first-moment enclosure enumerates the signed tails of its
two genuine preperiods and bounds the physical availability with
their exact weighted rows. The harmonic and order corrections
sum the actual signed row heights with finite phase upper masses.
The repeat lemma and the frozen score retain their pinned inputs.

## 1. Exact first-phase expansion

Let \(\rho(k)\) be the proportion of coordinate residue pairs
modulo 60 with square sum congruent to \(k\). For \(w=v\) or the
all-ones vector define the nonnegative table
\[
 g(c,d)=w_{x(c,d)}\rho(8-3^c-5^d)
       \qquad (0\le c\le4,\ 0\le d\le2).
\]
After the genuine head \(c=0\), its row repeats with period 4;
after \(d=0\), its column repeats with period 2. All entries
therefore use the actual shift residue and original phase.
For example \((0,1)\) has shift 6 and phase 86.
The actual density \(\rho(8-6)\) is four times
\(\rho(8-86)\), a negative control for replacing this head
by its eventual mark.

Write \(\nu_p\) for the uniform distribution on the \(p\)
positive cycle states, with mass zero at the head.
For an axis of length \(n\), let \(j=(n-1)\bmod p\).
Its law on the head and cycle states is exactly
\[
 \nu_p+\frac{\Delta_{p,j}}n,\quad
 \Delta_{p,j}=\delta_0+\sum_{a=1}^{j}\delta_a-(1+j)\nu_p .
\]
This identity follows by counting the complete cycles after
the one head. Use \(p=4,2\) for the two axes and take their
product. Its limiting mean is \(f=7/480\) for both \(w\)'s,
verified by the exact table and frozen centering. The raw
rectangle mean minus \(f\) is exactly
\[
 \frac{(\Delta_4\otimes\nu_2)g}{C+1}
 +\frac{(\nu_4\otimes\Delta_2)g}{D+1}
 +\frac{(\Delta_4\otimes\Delta_2)g}{(C+1)(D+1)},
\]
where \(C=\lfloor\log_3 U\rfloor,\ D=\lfloor\log_5 U\rfloor\).
The replay enumerates all four and two remainder states,
with sign retained, and takes the minimum and maximum of each
numerator. Using \(C\ge3B/5,\ D\ge2B/5\) with
\(B=\lfloor\log_2 U\rfloor\) gives coefficients \(5/3,5/2,25/6\)
for their \(B^{-1},B^{-1},B^{-2}\) caps.
The deleted label part costs at most \(5\operatorname{osc}(g)/B\)
in either direction, by the pinned rectangle deletion bound.
In particular the result is a directed enclosure of the
eligible unweighted-in-availability phase mean, with the
frozen weights already inside \(g\).

## 2. First moment with physical availability

The smooth first-moment length for a label is
\((U-s)_+-(L-s)_+\). Its deficiency from \(W\) is \((s-L)_+\)
on the eligible set. The exact inequality
\[
 \frac{(s-L)_+}{W}\le\frac{s}{U}
\]
holds because \(0\le s\le U\) and \(L\ge0\).
For \(s>L\), it is equivalent to \(sL\le UL\). It is equality
for the initial cut and bounds the dyadic loss using its
actual integer endpoints. Apply it to the nonnegative
weighted density \(g\). The normalized availability loss
before multiplication by the canonical angle is at most
\(\sum_\lambda s_\lambda g(\lambda)/(UN)\).

For each fixed \(c\)-state, take the mean of its \(d\)-cycle.
Let \(M_3\) be the maximum of these five row means. Let \(E_3\)
be the maximum positive signed head-plus-remainder numerator
over every row and the two \(d\)-remainders.
Then the finite row sum is at most
\((D+1)M_3+E_3\). Define \(M_5,E_5\) by interchanging the
axes, using the four possible \(c\)-remainders. Extend the
positive sum \(\sum_\lambda s_\lambda g\) to the full rectangle.
The geometric sums of \(3^c\) and \(5^d\) are at most
\(3U/2\) and \(5U/4\), respectively. With \(N\ge CD\) this
gives the explicit loss cap
\[
 E_{\rm avail}(B)=
 \frac{(5/2)M_3+(25/8)M_5}{B}
 +\frac{25}{6B^2}
     \left(\tfrac32(M_3+E_3)+\tfrac54(M_5+E_5)\right).
\]
Indeed \((D+1)/N\le5/(3B)+25/(6B^2)\), and the
analogous \(C\)-factor is at most \(5/(2B)+25/(6B^2)\).
All the row constants are exact with the actual phase weights.

Multiply the first-moment lower-end loss by the upper
directed angle \(\mu_+\) for \(\pi/8\); add the old lattice
error at most \(2^{19}/\sqrt U\).
The upper endpoint uses \(\mu_+\) and the upper signed
phase and deletion costs. Availability is nonnegative
loss, so it contributes only to the lower endpoint.
At \(B\ge2^{23}\) the lattice error is at most \(2^{-80}\).
Both finite first moments now have their own directed
interval, especially the weighted lower \(m_v^-\)
and unweighted upper \(m_0^+\) needed for comparison.

## 3. Phasewise adverse order and harmonic coefficients

Keep the exact divisor types \(\tau=(b,i,k)\) and the same
cutoff \(T=2^{(q+2)(5q+8)}\), where \(q=\lfloor\log_2 B\rfloor\).
For target phase \(y\), take the three largest coefficients
\(L_{1,y},L_{2,y},L_{3,y}\) of the actual adverse row
\((-S_{xy}K_\tau(x,y))_+\). Set
\[
 M_y=L_{1,y}+L_{2,y},\qquad Q_y=M_y-2L_{3,y}.
\]
The original shared-cap bound contributes \(M_y/2\)
times the target's phase surplus over \(1/8\) to the
order correction. Its other good-label term is
\(4 f_y[(L_1-L_3)\delta_{a_1}+(L_2-L_3)\delta_{a_2}]\),
with \(\delta_x=(f_x-1/8)_+\).
Use the established \(f_y\le a=1/8+11/B\),
\(\delta_x\le11/B\), and transient mass at most \(5/B\).

All possible transient records are the actual endpoint
pairs (original tag, actual \(s\bmod120\)) from
\(c=0\) or \(d=0\) in the same \(5\)-by-\(3\) table.
The complete endpoint set adds the eight cycling
records. For each type take \(T_\tau\) to be the maximum,
over a transient endpoint, of its largest outward plus
largest inward adverse kernel against this set.
This is a finite exact computation with the genuine heads
and the actual score. It bounds the transient charge in
both orders. Hence the finite order surplus coefficient
has the bound
\[
 O_\tau\le
 \frac{11}{2B}\sum_y M_y+\frac{44a}{B}\sum_y Q_y
 +\frac{5}{B}T_\tau .
\]
Multiply the maximum over the two \(5\)-types by the
corresponding \((b,i)\) envelope and sum. The limiting
order allowances \(\Lambda(S)\) stay pinned.

For the harmonic contribution use the inherited \(d\)-fiber
caps \(e\le2/B,\ e_x\le1/B\).
For a good target phase \(y\), the common mass and the top
two per-phase caps charge at most
\((2L_3+L_1-L_3+L_2-L_3)/B=M_y/B\).
Sum against the finite phase upper masses rather than the
maximum target row. The transient total here uses \(e\) once
more. Thus
\[
 H_\tau\le\frac{a}{B}\sum_y M_y+\frac{10}{B^2}T_\tau .
\]
Multiply by the exact type coefficient \(c_\tau\) and the
pinned reciprocal harmonic bound \(\mathcal H_\tau(q)\)
and sum. The replay prints \(M_y,Q_y,T_\tau\) for each of
the three scores and each type, and the resulting order
and harmonic charges by type. The cap includes the
\(11/B\) finite excess over the limiting phase mass.
A synthetic phase with mass greater than \(1/8\) and
positive row height is a control for that necessary term.

## 4. Other terms and the two physical support comparisons

The direct weighted prefix keeps the signed-prefix linear
coefficient from the pinned \(q=26\) replay. Its three directed
linear terms sum to \(0.000000207748135328\) at that block.
Use their sum times \(2^{26-q}\). The quadratic, cubic and
quartic caps are computed with the same elementary symmetric
polynomials in
\[
 G_3,G_5,G_3,G_5,\qquad
 G_3=(10/3)(h_3+p_3/4),\quad G_5=5(h_5+p_5/4).
\]
Here \(h_i,p_i\) are the exact clocks at
\(\operatorname{lcm}(120,r)\). The fixed prefix sums the
polynomials over its existing \(r\le4096\) with weights \(a_r\).
Their contribution is at most \(2B_S\) times the sum of
coefficients divided by \(B^2,B^3,B^4\).
The weighted score remains negative, so the directed
availability and equal-shift subtraction costs are zero.

For \(S_D,S_Z\) in the relative-quotient test one may bound
the limiting conditional row oscillation by
\(2(S_++S_-)/\ell\), with
\(\ell=\max(\ell_3(r),\ell_5(r))\) the greater projected
axis period modulo \(r\).
In fact the limiting opposing residue law is a convolution
of two uniform cycle residue laws, and each of its point
masses is at most \(1/\ell\). The bound also holds against
an arbitrary actual head endpoint. The linear signed
product argument from the prefix proof therefore prices
each clock by this smaller range times \((G_3+G_5)/B\).
The product remainder uses the same polynomial as before.
Insert its prescribed deletion, availability and
equal-shift-removal charges separately. This ancillary
relative comparison uses only the fixed prefix clocks,
without enumerating a new panel of correlations.

The repeat lemma is reused conservatively from its \(q=25\)
block when \(q<25\) by multiplying by \(2^{3(25-q)}\).
Its four bounds have nonnegative powers of \(1/B\) up to
degree 3, with the distinct count's factor
\(1+\lfloor q/2\rfloor\) decreasing when \(q\) decreases.
The class norm remainder is still bounded by \(2^{-80}\)
at \(q\ge23\) from \(2^{29}2^{-B/6}\).
The unequal-shift analytic remainder has the same tiny
bound. In the previous conductor argument simply use
\(\lceil(B+1)^{1/4}\rceil\le 2^{\lceil(q+1)/4\rceil}\).
The inequality \(104\cdot2^{\lceil(q+1)/4\rceil}
\le2^{q-6}\) holds at \(q=23\), and persists because
the left side grows by at most two per block. The other
two linear comparisons in the conductor bound hold
from the same block. The far reciprocal charge is the
existing \(3B_S2^{-q}\).

Combining the ledger gives \(D_{\rm lo},Z_{\rm hi},V_{\rm hi}\)
for the actual square drop and two second moments.
The condition
\[
 D_{\rm lo}>Z_{\rm hi}\max(0,1-(m_v^-/m_0^+)^2)
\]
certifies the true finite weighted quotient advantage.
For absolute support use \( (m_v^-)^2/V_{\rm hi}\) on full \(W\).
The integer class size is
\(\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\le W/60+1\),
and \(W\ge U/2\) gives \(60/W\le2^{-40}\).
Thus the within-class certificate is at least
\(60(m_v^-)^2/((1+2^{-40})V_{\rm hi})\).
All first allowances decrease by powers of \(B^{-1}\).
The new near and order envelopes also decrease between blocks:
the harmonic numerator \(\mathcal H_\tau(q)\) grows by at most two,
while its multipliers \(B^{-1},B^{-2}\) decrease by at least two
at the next block start. The other pinned envelopes decrease,
so testing one starting block covers all larger real \(X\)
on both original cuts.

## 5. Directed result on both cuts

The bounds below are uniform in all real \(X\ge 2^{2^q}\). The last
column is the weighted second-moment room at the 86.8% target after
all costs. Every displayed lower bound is rounded down.

| \(q\) | Class-8 support lower bound | Room after all costs |
|---:|---:|---:|
| 23 | 86.75693721% | between \(-1.125280\cdot10^{-6}\) and \(-1.125279\cdot10^{-6}\) |
| 24 | 86.82621425% | more than \(6.8446374\cdot10^{-7}\) |
| 25 | 86.86138903% | more than \(1.60224289\cdot10^{-6}\) |

At \(q=25\), changing only the first-moment enclosure and retaining
the predecessor's directed weighted second-moment cap
\(0.002266513666202790\) already gives 86.82118303% on both cuts.
The weighted first-moment allowance drops from \(1.435479\cdot10^{-6}\)
to less than \(3.862\cdot10^{-9}\). Of the latter, the deleted labels
cost less than \(2.284\cdot10^{-9}\), and the integer availability
costs less than \(1.579\cdot10^{-9}\). The linear preperiod and
cycle losses vanish in the lower direction, and the bilinear loss is
less than \(5.6\cdot10^{-17}\).

The new direct weighted second-moment allowances at \(q=25\) are
individually bounded above as follows. The order and harmonic rows
with their full phase and divisor types appear in the replay.

| Term | Upper allowance |
|---|---:|
| Prefix | \(4.17493102643\cdot10^{-7}\) |
| Physical repeats | \(1.85230097\cdot10^{-10}\) |
| Signed order surplus | \(1.357086937\cdot10^{-9}\) |
| Typed near-tail harmonic | \(3.35714834268\cdot10^{-7}\) |
| Far reciprocal | \(2.04201543847\cdot10^{-7}\) |
| Unequal-shift estimate | \(2^{-80}\) |

The corresponding predecessor order and harmonic allowances were
\(9.2445707415\cdot10^{-8}\) and \(1.287749258638\cdot10^{-6}\), rounded
up. The current harmonic allowance is smaller by a factor of more
than 3.83. The actual weighted-versus-finite-unweighted comparison
has strictly positive directed margin at every tested block floor.
For \(q=23\) the first-adjusted room is less than \(2.552023\cdot10^{-6}\).
Even the prefix and typed near-tail harmonic alone total more than
\(2.843212\cdot10^{-6}\) in this ledger. This is a near miss for the
certificate at that floor. The support statements concern only the
physical class \(8\bmod60\) with the same frozen score and original
denominators.

## Exact controls

The replay reconstructs the first phase table for both
\(v\) and the all-ones score, including all genuine heads.
It checks every remainder pair for the two cycle lengths
and verifies directly on tractable original label grids
that the actual dyadic availability loss is below the
weighted shift-sum cap, with equality on the initial cut.
It also checks the finite native order and harmonic row
coefficients against the new phase-resolved upper
envelopes for all three scores.
Run **python3 -B verify.py** with Python 3.10 or later.
This evaluates the fixed prefix and those small controls.
