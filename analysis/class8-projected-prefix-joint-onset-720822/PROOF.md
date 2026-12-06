# Projected-cycle bound for the class-8 raw prefix

Use the frozen positive phase weights \(v_x\), original labels
\((c,d)\) of shifts \(3^c+5^d\), and the original physical class
\(8\bmod60\). The cuts are
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
The physical denominator is the literal \(W=U-L\) on each cut.
Each cut has its own \(B=\lfloor\log_2 U\rfloor\).
The prior proof and divisor split are pinned in
[the dyadic-support certificate](sources/DYADIC20_PROOF.md).

## 1. A projected-cycle bound for signed products

For one divisor \(r\le4096\), use four independent exponent
variables \(a=(c,d,c',d')\) with bases \(b=(3,5,3,5)\).
For each axis write the raw rectangle law modulo
\(M=\operatorname{lcm}(120,r)\) as \(\mu_i=\nu_i+\delta_i\).
The law \(\nu_i\) is the uniform complete cycle after the
genuine preperiod at \(M\). The signed difference \(\delta_i\)
uses the original preperiod states as well as the finite
remainder of the cycle. Since the complete period of base 3
is divisible by 4 and that of base 5 by 2 at \(M\), the
joint records keep the exponent phases.

The signed kernel has the form
\[
 F_r(a)=K_r(a)\,S_{x(a),y(a)}
       {\bf1}_{\,b_0^{a_0}+b_1^{a_1}\equiv
                  b_2^{a_2}+b_3^{a_3}\pmod r},
 \qquad |K_r(a)|\le2,\quad |S_{xy}|\le E .
\]
The kernel uses actual marks modulo 120 and the exact local
divisor type. Let \(I\) be the indices using \(\delta_i\) in an
expansion term, and let the remaining indices use \(\nu_i\).
If \(j\notin I\), fix every variable except \(a_j\).
The congruence fixes one required value of \(b_j^{a_j}\bmod r\).
Writing
\[
 \ell_i(r)=
   \operatorname{ord}_{\,r/b_i^{v_{b_i}(r)}}(b_i)
\]
with order 1 for unit modulus, the projection of \(\nu_j\) to
the powers modulo \(r\) is uniform on the \(\ell_j(r)\)
distinct projected cycle values. Indeed the \(M\)-preperiod is
at least the \(r\)-preperiod, and the \(M\)-period is a multiple
of the \(r\)-period. Thus the conditional hit probability is
at most \(1/\ell_j(r)\), even when the fixed endpoints are
preperiod states. Taking absolute values of the signed measures
on \(I\) yields
\[
 \left|\int F_r\,d\left(\bigotimes_{i\in I}\delta_i\right)
                   d\left(\bigotimes_{i\notin I}\nu_i\right)\right|
 \le \frac{2E}{\max_{i\notin I}\ell_i(r)}
                   \prod_{i\in I}\|\delta_i\|_1 .
\]
Use denominator 1 for \(I=\{0,1,2,3\}\). The argument works
for any signs of \(S\), and takes a maximum over individually
available intact axes. It makes no multiplication assumption
about conditional collision probabilities.

A native negative control for using the full joint period in
that denominator is \(r=7,\ M=840\). The base-3 joint period
is 12, but the projection to 7 has period 6. With \(d=2\) and
opposing shift 28, both \(c=1\) and \(c=7\) in one joint cycle
hit the collision. Their actual marks are 28 and 52 and both
class-8 kernels are positive. The conditional mass is \(1/6\).
The replay also uses \(r=9\), where the intact base-3 projection
is a singleton, while the signed 3-axis still contains the
actual heads \(3^0,3^1\).

## 2. Pricing the true raw rectangle

Let \(h_i,p_i\) be the genuine head and period lengths at \(M\).
The pinned product expansion proves
\(\|\delta_i\|_1\le G_i/B\), where the base-3 and base-5 constants
are \((10/3)(h_3+p_3/4)\) and \(5(h_5+p_5/4)\), respectively.
Both complete heads fit in every rectangle at the present
scales. For \(k=2,3,4\), replace the old elementary symmetric
coefficient by
\[
 C_k=\sum_{\substack{r\le4096\\r\ {\rm allowed}}}a_r
       \sum_{\substack{I\subseteq\{0,1,2,3\}\\ |I|=k}}
       \frac{\prod_{i\in I}G_i}{\max_{i\notin I}\ell_i(r)} .
\]
The original weights \(a_r\) and all allowed divisor types
remain exact. The resulting higher surcharge is
\(2E\sum_{k=2}^4 C_k/B^k\).
There is a gain for degrees two and three. The degree-four
coefficient is the same, since no complete cycle survives.
The limiting prefix energy itself and the pinned linear signed
preperiod and cycle corrections are the same.

For the weighted energy the resulting raw rectangle upper
surcharge is inserted before applying the pinned retained-mass
bound \((1+5/B)^2\) to the full nonnegative prefix energy.
The positive weights and exact physical integer multiplier
\[
 {\bf1}_{s\ne t}\frac{(U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+}{W}
\]
are as in the pinned proof. The original tag pair 28 and 52
at numeric shift 28 remains in the physical repeats. The signed
drop and negative unweighted score use the same projection
improvement in their higher raw-rectangle error, since the
lemma is valid for any signs. Their lower-order and physical
charges keep the pinned bounds. The replay computes each signed
term directly at \(r=7,9\) on the raw rectangles for
\((0,180]\) and \((180,361]\), and checks the resulting exact
projection bounds and the true preperiod records.

## 3. Carried cut and error bounds

For blocks \(18\le q=\lfloor\log_2 B\rfloor\le20\), keep the
fixed \(2^{255}\) cutoff and reciprocal far bound \(2^{-27}\).
The pinned Rankin proof applies to all positive \(h<2^{2^{21}}\);
this contains every unequal physical gap at these endpoints.
No new cutoff selection is made. The order, first moments,
and exact repeat polynomials use their existing coefficients
at the actual integer \(B\).

The conductor and lattice checks extend down to \(B=2^{18}\).
For \(q\ge18\), the comparison
\(104\cdot2^{\lceil(q+1)/4\rceil}\le2^{q-6}\) starts with
\(3328\le4096\) at \(q=18\). Also \(54+5(q+2)\) and
\(53+q+2\) are at most \(2^{q-6}\) there and at larger blocks.
These bound the two pinned analytic terms by \(2^{-B/32}\)
each. Their sum, the first lattice quantity \(2^{19}2^{-B/2}\)
and the repeat lattice quantity \(2^{29}2^{-B/6}\) are below
their respective \(2^{-80}\) bounds. Finite phase and tag
estimates need only the pinned inequalities at \(B\ge40\).
The exact q-dependent repeat multiplicity factor
\(1+\lfloor q/2\rfloor\) is used on each block.

Let \(D_{\rm lo},Z_{\rm hi},V_{\rm hi},m_v^-,m_0^+\) have their
pinned finite meanings. Verify separately
\[
 \frac{60(m_v^-)^2}{(1+2^{-40})V_{\rm hi}}>0.868,
 \qquad
 D_{\rm lo}-Z_{\rm hi}\max\{0,1-(m_v^-/m_0^+)^2\}>0.
\]
The first is within class \(8\bmod60\), using the literal class
size bound \(W/60+1\) with \(W\ge U/2\). The second compares
the actual finite weighted quotient with its unweighted
counterpart. Inside each block the newly projected coefficients
are nonnegative and attached to inverse powers of \(B\).
All carried phasewise error bounds have the same monotonicity.
The first-moment lower bound increases and the upper bound
decreases. Hence both tests improve within a block.
The verifier searches each block separately and checks every
subsequent block start, preserving any repeat-factor changes.
For \(q\ge21\) it uses the pinned succeeding block and
half-line certificates.

For each cut and each real \(X\), thresholds use its literal
integer endpoint. If \(X\ge 2^{B_*}\) both endpoints are at
least \(2^{B_*}\). Immediately below that real threshold the
initial cut has \(B=B_*-1\), so an adjacent failed ledger
check identifies the start certified by this fixed envelope.
It gives no estimate for the actual onset below it.

## 4. Directed results

The rectangle coefficients before multiplication by \(2E B^{-k}\)
have the following directed upper values.

| Degree | Pinned | Projected |
|---:|---:|---:|
| 2 | 492149.923741423918 | 1001.687570874473 |
| 3 | 997467754.974803967 | 709359.058878296 |
| 4 | 973104704566.265409483 | 973104704566.265409483 |

At the previous onset \(B=1160545\), the exact raw weighted
rectangle allowance falls from the bracket
\([0.000001741780485178,0.000001741780485179]\) to
\([0.000000073131224591,0.000000073131224592]\), a decrease by
a factor greater than 23.8. The far and near divisor payments
stay pinned.

| \(B\) | Room at 86.8% | Actual finite quotient comparison margin |
|---:|---:|---:|
| 404539 | \([-4.747649,-4.747648]\,10^{-12}\) | \([-2.4440124181668,-2.4440124181667]\,10^{-5}\) |
| 404540 | \([1.631716,1.631717]\,10^{-12}\) | \([-2.4439986471667,-2.4439986471666]\,10^{-5}\) |
| 720821 | \([1.126683176442,1.126683176443]\,10^{-6}\) | \([-4.1161802,-4.1161801]\,10^{-11}\) |
| 720822 | \([1.126685165681,1.126685165682]\,10^{-6}\) | \([2.198242,2.198243]\,10^{-12}\) |

The support inequality alone is certified on both cuts for
every real \(X\ge2^{404540}\). The comparison remains short
by at least \(2.4439986471666\cdot10^{-5}\) at that endpoint
scale in the directed ledger. The first threshold certifying
**both support above 86.8% and strict finite weighted
improvement** is \(X\ge2^{720822}\), with all actual
original cuts and tags as above. The support lower estimate at
the joint passing integer is greater than 86.84316190%.
The replay checks the succeeding block starts and uses the
pinned higher ranges for the half-line. The adjacent failures
concern this fixed envelope and the stated tests.

