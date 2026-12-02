# Signed conditional rows for the frozen class-8 prefix

Use the original cuts \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with integer width \(W=U-L\).
The \(N\) eligible labels are \((c,d)\ge0\) with
\(s_\lambda=3^c+5^d\le U\).
Keep their original exponent phases \(x=(c\bmod4,d\bmod2)\);
in particular the two labels of shift \(28\) have tags \(28,52\).
All moments sum over \(n\equiv8\bmod60\) and divide by the full \(W\).
The canonical norm count \(r(k)\) counts \(0\le a\le b\) with
\(a^2+b^2=k\), including \(r(0)=1\) and zero for \(k<0\).

The positive rational vector \(v\) is the frozen one.
The three scores are \(S_D=1-v_xv_y,\ S_Z=-1,\ S_V=-v_xv_y\).
Their second-moment contractions give respectively the square
drop and the negative unweighted and negative weighted moments.
The replay reconstructs the original score and its exact limiting
prefix. The new bound applies only to the finite prefix through
divisor \(4096\). All other moments and tails use the explicit
adaptive Rankin ledger in the pinned predecessor.

## Signed product expansion at one divisor

For an allowed prefix divisor \(r\), let \(\tau\) be its exact
divisor type, \(a_r\) its scalar weight, and
\(M=\operatorname{lcm}(120,r)\). The endpoint record of a label
consists of its phase, actual mark modulo 120, and residue modulo
\(r\). Write \(F_r(e,f)\) for the product of its signed score and
the exact nonnegative local kernel \(K_\tau\), with the indicator
of collision modulo \(r\). This is symmetric for the even
original shifts, and \(0\le K_\tau\le2\).
The separate scalar weight \(a_r\) is applied after the bound.

First use the entire exponent rectangle, whose two axis lengths
are \(n_3=C+1,\ n_5=D+1\), with \(C=\lfloor\log_3 U\rfloor\),
\(D=\lfloor\log_5 U\rfloor\).
For each base the empirical axis law \(\mu_i\) follows its
actual exponential powers modulo \(M\) and the original
exponent phase. Write its preperiod and period lengths as
\(h_i,p_i\), and its cycle law as \(\nu_i\).
Each period records the phase: the base-3 period is divisible
by 4 on projection to 5, and the base-5 period by 2 on
projection to 3. The limiting opposing endpoint law \(Q_r\)
is the pushforward of \(\nu_3\otimes\nu_5\). Its counts
\(n_x(s)\) and denominator \(D_r=p_3p_5\) are the pinned
joint cycle counts. The cycles can be counted modulo
\(\operatorname{lcm}(15,r)\) since projection to 5 and 3
already determines the missing phase information modulo 8.

Let
\[
 \Phi_r(e)=\sum_f Q_r(f)F_r(e,f),\qquad
 P_r=\sum_e Q_r(e)\Phi_r(e).
\]
For a fixed state on one axis, average \(\Phi_r(e)\) over
the other axis's cycle to obtain \(g_i\).
Its cycle average is \(P_r\). On the cycle of axis \(i\),
all these averages lie between the minimum and maximum of
\(\Phi_r(e)\) over the actual supported limiting endpoints.
Let \(\Omega_r\) be an upper bound on that oscillation.

For any axis whose length includes the complete preperiod,
write its cycle tail length as \(m=n_i-h_i=ap_i+j\)
with \(0\le j<p_i\). For \(\Delta_i=\mu_i-\nu_i\),
\[
 n_i\Delta_i(g_i)=
 \sum_{t<h_i}\bigl(g_i(t)-P_r\bigr)
   +\sum_{t=h_i}^{h_i+j-1}\bigl(g_i(t)-P_r\bigr).
\]
The first part uses the genuine preperiod states. For the
second part, comparing the means of the remainder and its
complement in the full cycle bounds its adverse part by
\[
 \frac{j(p_i-j)}{p_i}\Omega_r\le\frac{p_i}4\Omega_r.
\]
Also \(\|\Delta_i\|_1\le2(h_i+p_i/4)/n_i\) by the head
and cycle variation bounds. This holds with both phases in
the power axis state.

Take the product of the four axes from the two labels and
expand using \(\mu_i=\nu_i+\Delta_i\).
The four linear terms are \(2\Delta_3(g_3)+2\Delta_5(g_5)\)
by symmetry. For each \(j\ge2\) the terms with \(j\) differences
are bounded in absolute value by \(2B_S\) times the corresponding
elementary symmetric polynomial in the four \(\ell^1\) norms,
where \(B_S=\max|S|\). This is the signed product expansion:
the linear terms see the signed limiting conditional rows,
and a global absolute kernel bound starts only at degree two.
The signs of those higher-order terms need not be favorable.

## Exact conditional row computation

Set \(Q=2^{32}\). Use the directed integers
\(S^-_{xy}=\lfloor Q S_{xy}\rfloor\) only in the
computation of the adverse allowance.
For an endpoint with phase \(x\), actual mark \(z\bmod120\)
and residue \(s\bmod r\), compute the downward row value
\[
 \Phi_r^-(x,z,s)=
 \frac{\sum_y S^-_{xy} K_{\tau,\mathrm{num}}(z,y)n_y(s)}
 {720QD_r}.
\]
Here \(y\) denotes the eventual mark of the other endpoint;
\(K_{\tau,\mathrm{num}}=720K_\tau\), with the required type
compatibilities. The true value is at least this lower
value and at most \(2/Q\) larger, by \(0\le K_\tau\le2\)
and total opposing mass at most 1. All operations leading to
these directed bounds use integers and rationals.
For actual supported limiting endpoints take the largest
downward row value minus the smallest and add \(2/Q\) for
\(\Omega_r\). The upper bound \(P_r^+\) is the mean of the
downward rows over this limiting law plus \(2/Q\).
The limiting contraction used in the final ledger is computed
with the exact unrounded scores.

Preperiod expectations are computed by taking every preperiod
state against the other axis's cycle with its original phase.
This uses its actual mark \(z\) even when \(z\) differs from
the eventual tag. Let \(H_i^-\) be the downward sum of
these \(g_i\)'s over the \(h_i\) states. The directed
preperiod loss before division by \(n_i\) is at most
\(\max(0,h_iP_r^+-H_i^-)\).
Together with the cycle bound this gives the uniform
\(B^{-1}\) linear coefficient, where \(B=\lfloor\log_2 U\rfloor\),
by multiplying the axis 3 and 5 coefficients by \(2(5/3)\)
and \(2(5/2)\), respectively. These follow from the pinned
\(n_3\ge3B/5,\ n_5\ge2B/5\) inequalities for \(B\ge40\).
The uniform comparison uses \(B\ge2^{26}\), which includes
both heads at every modulus in the prefix.

Use the four norm caps
\[
 G_3/B,\ G_5/B,\ G_3/B,\ G_5/B,\qquad
 G_3=(10/3)(h_3+p_3/4),\quad G_5=5(h_5+p_5/4).
\]
The quadratic and higher caps are exactly the sum over
degrees \(j=2,3,4\) of their elementary symmetric
polynomials times \(2B_S\). The replay sums the coefficient
of each \(B^{-j}\) over \(r\) with its exact \(a_r\).
This supplies a reusable finite prefix bound once the
signed limiting row arrays and directed preperiod sums
are available.

## Deleted labels, equal shifts and physical availability

The raw rectangle and eligible label laws have variation
distance at most the deleted fraction, at most \(5/B\)
from the native bounds in the adaptive proof. For two labels
use twice that distance. If \(S_+=\max(0,\max S)\) and
\(S_-=\max(0,\max(-S))\), the signed kernel range has length
at most \(2(S_++S_-)\). Thus the loss at this deletion stage
is at most \(20(S_++S_-)/B\) per unit of prefix divisor weight.
It is priced separately from the axis remainder.

For an eligible pair let \(t=\max(s_\lambda,s_\nu)\).
Its true prefix term has multiplier
\[
 \mathbf 1_{s_\lambda\ne s_\nu}\,
     \frac{(U-t+1)_+-(L-t+1)_+}{W}.
\]
This is between zero and one. Inserting it can hurt a lower
bound only on the positive part of the signed kernel.
The pinned averaged availability deficiency bound is \(24/B\),
and the ordered equal-numeric-shift proportion is at most
\(8/B^2\). Hence the two further allowances per unit of
prefix divisor weight are \(48 S_+/B\) for integer
availability and \(16 S_+/B^2\) for equal-shift removal.
They vanish for \(S_Z,S_V\) by their signs. The physical
repeat correlations still have their own charge in the
second-moment ledger. The two labels of shift 28 remain
separate in its multiplicity count and in all phases.

These bounds combine the preperiod, cycle row, product remainder,
deletion, availability and equal-shift terms. All summed
coefficients of \(B^{-j}\) are nonnegative, so this prefix
envelope decreases with \(B\) for a fixed score. It applies
to both integer cuts, including jumps of either endpoint.

## Finite comparison and scope

Put \(q=\lfloor\log_2 B\rfloor\). Keep the adaptive proof's
physical repeat, order surplus, typed harmonic, far and
analytic allowances at the lower end \(B=2^q\) of the block.
Their block envelopes are nonincreasing for \(q\ge26\), proven
in that input. The actual finite unweighted and weighted
first moments both lie between \(m^-,m^+\), formed by
expanding the directed arctangent bracket for \(7\pi/3840\)
by \((289/6)2^{-q}+2^{-80}\).
This uses the true integer-normalized first-moment estimate,
including physical width \(W\), from the adaptive input.

For each score add the new prefix cost to its own remaining
allowances. With the exact limiting prefix and order term
this yields \(D_{\rm lo},Z_{\rm hi},V_{\rm hi}\), directed
bounds for the actual square drop, unweighted second moment
and weighted second moment. The latter uses the direct
score \(S_V\).
The actual weighted Cauchy–Schwarz quotient exceeds the
actual finite unweighted quotient whenever
\[
 D_{\rm lo}> Z_{\rm hi}\bigl(1-(m^-/m^+)^2\bigr).
\]
Indeed the exact criterion is \(D>Z(1-(m_v/m_0)^2)\).
The absolute lower support proportion on the full denominator
is \((m^-)^2/V_{\rm hi}\). Positivity of the frozen weights
preserves the support. The actual class size is
\(\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\le W/60+1\).
For \(q\ge26\), \(W\ge U/2\) gives \(60/W\le2^{-40}\).
The within-class lower support certificate is therefore
\[
 \frac{60}{1+2^{-40}}\frac{(m^-)^2}{V_{\rm hi}}.
\]
For every real \(X\ge2^{2^q}\) the current blocks of both
cuts have index at least \(q\). The envelopes above give the
uniform comparison from each checked start. These are statements
about witness support inside the single physical residue class.

## Directed results at the block starts

The uniform comparisons below apply to both cuts on the indicated
half-lines, with the actual first-moment allowance included.
The rows are upper allowances except for the reported lower support
and remaining positive room.

| Quantity | \(q=27\) | \(q=28\) |
|---|---:|---:|
| First-moment absolute error | \(<3.588697\cdot10^{-7}\) | \(<1.794349\cdot10^{-7}\) |
| Weighted prefix preperiod | \(<5.276087\cdot10^{-11}\) | \(<2.638044\cdot10^{-11}\) |
| Weighted prefix cycle rows | \(<5.501713\cdot10^{-10}\) | \(<2.750857\cdot10^{-10}\) |
| Weighted prefix product remainder | \(<1.247964\cdot10^{-10}\) | \(<3.119886\cdot10^{-11}\) |
| Weighted prefix deleted labels | \(<1.032712\cdot10^{-7}\) | \(<5.163557\cdot10^{-8}\) |
| Weighted prefix availability and equal-shift removal | \(0\) | \(0\) |
| Weighted total prefix | \(<1.039989\cdot10^{-7}\) | \(<5.196824\cdot10^{-8}\) |
| Weighted physical repeat allowance | \(<1.361344\cdot10^{-6}\) | \(<6.806719\cdot10^{-7}\) |
| Weighted finite order surplus | \(<2.311143\cdot10^{-8}\) | \(<1.155572\cdot10^{-8}\) |
| Weighted harmonic tail | \(<3.719471\cdot10^{-7}\) | \(<1.991508\cdot10^{-7}\) |
| Weighted far reciprocal tail | \(<5.105039\cdot10^{-8}\) | \(<2.552520\cdot10^{-8}\) |
| Weighted unequal-shift analytic | \(2^{-80}\) | \(2^{-80}\) |
| Room left for 86.8% after all costs | \(>3.686811\cdot10^{-7}\) | \(>1.4533184\cdot10^{-6}\) |
| Class-8 support lower certificate | \(>86.81411987\%\) | \(>86.85568283\%\) |

For every real \(X\ge2^{2^{27}}\) both original cuts thus exceed
the \(86.8\%\) target. For every \(X\ge2^{2^{28}}\) they exceed
\(86.85568283\%\). Both regimes have a strictly positive
actual weighted-versus-unweighted quotient margin.
At \(q=28\) the old weighted prefix allowance
\(3.762864403885\cdot10^{-6}\) is more than 72 times this
new one. The deletion price dominates the new prefix, and
the physical repeats dominate the remaining full budget.
At \(q=26\) this ledger gives about \(86.73203\%\), with
a deficit of about \(1.7762\cdot10^{-6}\) in weighted
second-moment units for the \(86.8\%\) target. The physical
repeat allowance alone exceeds the available finite-error
budget in that block. This describes the current envelope.
The range statements concern the physical class 8.

## Native and negative controls

The offline replay directly sums the mixed and the negative
weighted finite prefix on the original native cuts
\((0,188]\) and \((188,377]\). It checks the raw rectangle
contraction, the true integer-availability contraction and
the separate preperiod and row allowances with both labels
of shift 28. It verifies that deleting the equal-shift
extension and inserting availability cost zero for the
negative score. The synthetic kernel \(F(x,y)=-xy\) with
independent fair limiting signs has zero conditional rows
but gives a negative correction for biased finite signs.
Thus a bound that discards the product remainder fails.
The actual transient shift \(6\) has phase tag \(86\);
its odd-base numerator with shift \(8\) is 18, and substitution
of the eventual mark 86 would give zero. This tests use of
the actual preperiod marks.

Run **python3 -B verify.py** with Python 3.10 or later.
The proof files, sources and exact replay are plain local files.
