# Adaptive Rankin cutoff for the frozen class-8 support onset

The original physical cuts are \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). Write \(U,L,W=U-L\)
for their upper endpoint, lower endpoint and width. Let \(N\)
count the original labels \((c,d)\ge0\) with \(s=3^c+5^d\le U\).
The unweighted and frozen weighted witness counts are
\[
 A(n)=N^{-1}\sum_\lambda r(n-s_\lambda),\qquad
 A_v(n)=N^{-1}\sum_\lambda v_{x(\lambda)}r(n-s_\lambda),
\]
where \(r\) counts canonical \(0\le a\le b,\ a^2+b^2=k\),
with \(r(0)=1,\ r(k)=0\) for \(k<0\).
The phase \(x\) records the original \(c\bmod4,d\bmod2\).
Both labels of shift 28 retain their distinct phase tags.
The three scores are \(S_D=1-v_xv_y,\ S_Z=-1,\ S_V=-v_xv_y\).
All class moments sum over \(n\equiv8\bmod60\) and divide by
full \(W\).

The same frozen score certifies over \(86.8\%\) within class 8
on both cuts for every real \(X\ge2^{2^{29}}\). It certifies
over \(86.85\%\) for every real \(X\ge2^{2^{30}}\), exceeding
the previous uniform bound \(86.825158351209355\%\) at the
start \(2^{2^{72}}\). It also certifies strict improvement
over the actual finite unweighted Cauchy–Schwarz quotient
on both cuts in the new ranges. These are class-8 witness
support statements.

## 1. Adaptive control of the large divisors

Put \(B=\lfloor\log_2 U\rfloor\) and \(q=\lfloor\log_2 B\rfloor\).
Write \(L(q)=(q+2)(5q+8)\) and use the block-dependent
\[
 \alpha=\frac1{q+2},\qquad T=2^{L(q)}.
\]
For any nonzero gap \(h\le U\), Rankin's elementary inequality gives
\[
 \sum_{\substack{r\mid h\\r>T}}\frac1r
 \le T^{-\alpha}\prod_{p\mid h}(1-p^{-1+\alpha})^{-1}.
\]
There are at most \(B+1\) distinct primes in the gap. If they
are listed in increasing order, the \(i\)-th is at least \(i+1\).
Also \((i+1)^\alpha\le2\) because \(i+1\le B+2\le2^{q+2}\).
For \(q\ge2\), the factor at 2 is bounded by 4, and for \(p\ge3\)
the number \(x=p^{-1+\alpha}\) is below \(1/2\), so
\(-\log(1-x)\le2x\).
The sum of these logarithms is at most
\(4\sum_{i=1}^k(i+1)^{-1}\le4\log(k+1)\) if \(k\) primes occur.
Consequently
\[
 \prod_{p\mid h}(1-p^{-1+\alpha})^{-1}
 \le4(B+2)^4\le4\cdot 2^{4(q+2)},\qquad
 \sum_{r\mid h,\ r>T}r^{-1}\le4\cdot2^{-q}.
\]
This uniform gap cap uses the changing exponent to control the
prime-support product. For comparison, at \(B=2^{29}\) the new
\(\log_2 T\) is 4743, while \(40\lceil\sqrt{B+1}\rceil\) in the old
uniform split is 926840.

The actual unequal-shift expansion has positive divisor weight
at most \(3/(8r)\) and kernel at most 2. If \(B_S=\max|S|\),
the far loss is at most \(3B_S2^{-q}\) after summing labels and
dividing by \(N^2\). The exact integer availability factor
divided by \(W\) is at most 1. This step applies only to the
nonzero gaps. Equal shifts enter the physical repeat budget.

## 2. Native capacities for the harmonic portion

Put \(C=\lfloor\log_3 U\rfloor,\ D=\lfloor\log_5 U\rfloor\).
For \(B\ge40\), the inequalities \(3^5<2^8,\ 5^3<2^7\)
give \(C\ge3B/5,\ D\ge2B/5\) after taking floors.
Also \(D\le B/2\), because \(5^D\ge2^{2D}\) and \(2D<B+1\).
The rectangle interior \(c<C,\ d<D\) is eligible, so
\[
 N\ge CD\ge6B^2/25.
\]
The whole rectangle misses at most \(C+D+1\) terminal addresses.
There are also at most that many labels with an exponent zero.
Dividing by \(CD\) bounds each such accounting fraction by
\(1/C+1/D+1/(CD)\le5/B\). The sum of shifts \(S_1\) on the
eligible set is at most
\(\frac32(D+1)U+\frac54(C+1)U\) by the two geometric sums.
Since \(W\ge U/2\) on both exact cuts,
\[
 \frac{S_1}{WN}
 \le\frac{3(1+1/D)}C+\frac{(5/2)(1+1/C)}D
 \le\frac{12}B.
\]
The last inequality uses \(C\ge24,\ D\ge16\).

For the good labels (both exponents positive), the \(d\)-fiber
rounding cap \(e=(D+1)/N\) is at most \(2/B\), since
\((D+1)/(CD)\le(17/16)(5/3)/B\).
Each individual tag has at most \((D+1)/2\) positive \(d\)'s
in its prescribed parity, so its own fiber charge is at most
\(1/B\). This uses the exact phase parity.
The total variation of the rectangle tag law from the uniform
eight tags is at most \(2/(C+1)+1/(D+1)\).
Adding the deletion fraction gives less than \(11/B\).
In particular \((f_x-1/8)_+\le11/B\) for the actual
nontransient phase mass \(f_x\).

Use the pinned shared-cap row inequality. For target phase \(y\),
let \(L_1,L_2,L_3\) be the three largest adverse kernel entries
with the exact score and the eventual mod-120 phases. At a
tail modulus \(r\) the order term uses
\(\ell_3=\operatorname{ord}_{r/3^{v_3(r)}}(3)\).
The finite harmonic charge from the good labels is at most
\[
 L_3\frac2B+(L_1-L_3)\frac1B+(L_2-L_3)\frac1B
 =\frac{L_1+L_2}B .
\]
The target masses sum to at most 1. For a given type \(\tau\),
write \(M_\tau(S)=\max_y(L_1+L_2)\), computed exactly from
the fixed score and pinned kernel. For a transient endpoint,
use its actual residue and a maximum in each of the two orders.
Those maxima are at most \(2B_S\) each. Its total weight across
the two orders is at most \(4B_S(5/B)\), and the all-label
fiber charge is at most \(2/B\). Thus
\[
 H_\tau(S)\le M_\tau(S)/B+40B_S/B^2.
\]
Any exact productive residue screen decreases the corresponding
individual fiber counts. The uniform proof uses the parity
caps above for all eligible cuts.

The inherited order coefficient keeps its limiting contribution
\(\Lambda(S)\). The two finite good-label overflow terms are
bounded by \(176B_S/B\) each. For the first, sum
\((f_y-1/8)_+(L_1+L_2)/2\) across eight phases. For the second,
sum \(4f_y\) times the two adverse differences times
the corresponding \((f_x-1/8)_+\). Each row has
\(L_1+L_2\le4B_S\). The transient order term is at most
\(20B_S/B\). The finite order correction is therefore at most
\[
 \frac{372 B_S}B\sum_{b,i}\mathcal E_{b,i},
\]
where the \(\mathcal E_{b,i}\) are the four pinned order envelopes
above the prefix.

For the near sum use exact divisor types, as in the finite
native-tail proof. The type \(\tau=(b,i,k)\) has entries
\(b=0,4\), \(i=0,2\), \(k=0,2\), where nonzero values give the
minimum valuations. Put \(f_\tau=2^b3^i5^k\) and let \(P_\tau\)
be the product of the primes whose type entry is zero. This type
consists exactly of \(r=f_\tau m\) with \((m,P_\tau)=1\).
The scalar in \(a_r=c_\tau/r\) is \(1/16\) for odd type and
\(3/8\) otherwise. Let \(\delta_\tau=\prod_{p\mid P_\tau}(1-1/p)\).
Inclusion-exclusion gives count discrepancy at most
\(2^{\omega(P_\tau)}\) at real endpoints for the coprime
\(m\)'s. Partial summation on \((4096/f_\tau,T/f_\tau]\)
then gives the reciprocal bound
\[
 {\cal H}_\tau(q)=\frac{\delta_\tau}{f_\tau}\frac7{10}(L(q)-12)
              +\frac{2^{1+\omega(P_\tau)}}{4096}.
\]
The two endpoints plus the integral cost at most
\(2^{1+\omega(P_\tau)}/4096\) after dividing by \(f_\tau\).
The main logarithm uses \(\log 2<7/10\).
The near allowance is therefore
\[
 E_{\rm harm}(S,q)\le\sum_\tau
        c_\tau {\cal H}_\tau(q)
       \left(M_\tau(S)2^{-q}+40B_S2^{-2q}\right).
\]
This is an \(O(q^2 2^{-q})\) harmonic allowance in place of
the previous \(2^{17}/\sqrt B\) scale. The replay keeps the
exact rational type factors and row heights.

## 3. Price the prefix and repeats at the new start

For every prefix modulus \(r\le4096\) let \(M_r=\operatorname{lcm}(120,r)\).
On the 3-axis let \(h_3,p_3\) be the preperiod and eventual
period of the powers modulo \(M_r\), and similarly \(h_5,p_5\).
Each period records its phase because the base-3 period projected
to 5 is divisible by 4, and the base-5 period projected to 3
is divisible by 2.

A finite axis of length \(n\) has variation distance at most
\((h+p/4)/n\) from its uniform cycle law. The head costs at
most \(h/n\). If the positive cycle tail has length \(n-h\)
with remainder \(j\) modulo \(p\), its variation distance from
the cycle law is \(j(p-j)/(p(n-h))\). After multiplying by
\((n-h)/n\), this is at most \(p/(4n)\). An empty tail is
covered by the head cost. Adding both axis costs and the
deletion cost \(5/B\) gives a joint one-label TV bound \(A_r/B\), where
\[
 A_r=5+\frac53(h_3+p_3/4)+\frac52(h_5+p_5/4).
\]
This law retains the actual residues and phase together.
The exact replay checks the minimal unit orders by modular
powers. It computes
\[
 P_0=\sum_{r\le4096}a_r,\qquad
 P_1=\sum_{r\le4096}a_r(24+4A_r)
\]
on the 1506 allowed moduli. Their directed brackets are
\(0.303438848482974627\) to \(0.303438848482974628\) and
\(221.126500780790285286\) to \(221.126500780790285287\).

The equal-shift ordered count \(Q_{\rm eq}\) obeys
\(Q_{\rm eq}\le N+D(D+1)\). Indeed for different equal
labels with \(d>d'\), the valuation \(v_3(5^{d-d'}-1)\)
fixes \(c\), and their equality then fixes \(c'\) if it exists.
Here \(Q_{\rm eq}/N^2\le8/B^2\) because
\(1+(D+1)/C\le15/8\) and \(N\ge6B^2/25\).
In the prefix the normalized availability deficiency is at most
\(2S_1/(WN)\le24/B\). The two-label variation is at most twice
the one-label variation, and the signed integrand has range
length at most \(4B_S\). Together with the equal-shift extension
subtraction this gives the pinned prefix bound with the new inputs,
\[
 E_{\rm pre}(S)\le2 B_S(P_1/B+8P_0/B^2).
\]
The coefficients are exact finite prefix sums.

For the actual repeated-shift part, use the pinned bound
\(B_2(U)=(R_0+1)^2+8U(2+\lceil\log_2 R_0\rceil)\), with
\(R_0=\lfloor\sqrt U\rfloor\), for the full sum of \(r(k)^2\).
Since \(\lceil\log_2 R_0\rceil\le B/2+1\), it is at
most \((4B+28)U\le5BU\) for \(B\ge40\).
Multiplying by \(B_S Q_{\rm eq}/(WN^2)\) gives
\(E_{\rm rep}(S)\le80 B_S/B\), using the original \(W\).

## 4. First moments, analytic pair cost and block uniformity

The limiting first moment for each of \(A,A_v\) on this class,
divided by full \(W\), is \(m_\infty=7\pi/3840\) by the exact
centering of \(v\). The finite first-moment cost is the sum of its
lattice boundary cost and the availability and phase costs.
For the weighted score \(0<v_x<2\), the pinned lattice
allowance is at most \(2^{19}/\sqrt U\), obtained from
\(2\cdot3600\rho_{\max}(\lceil\sqrt U\rceil/3+12)\max v/W\).
The same upper bound holds for weights 1. The two arithmetic
costs together are at most \(2(12+A_1)/B\), where \(A_1=145/12\).
Hence the common first-moment allowance at the first block
\(B\ge2^q,\ q\ge26\), can be taken to be
\[
 E_m(q)=\frac{289}{6}2^{-q}+2^{-80}.
\]
It applies to both actual first moments and both integer cuts.

For unequal shifts use the growing conductor bound of the prior
onset proof, for pair score of bound 4 and actual \(W\):
\[
 2^{54}(B+9)^5\,2^{-B/16+104\lceil(B+1)^{1/4}\rceil}
          +2^{53}(B+9)\,2^{-B/6}.
\]
Its dyadic-block proof works already at \(q\ge26\).
In fact \(B+9<2^{q+2}\) and
\(\lceil(B+1)^{1/4}\rceil\le2^{\lfloor q/2\rfloor}\).
Each of \(54+5(q+2)\) and \(104\cdot2^{\lfloor q/2\rfloor}\)
is at most \(2^{q-6}\), checked at \(q=26\); the left sides
grow by factors at most two as \(q\) increases.
Also \(53+q+2\le2^{q-6}\) by the same induction.
Thus the two analytic terms are each at most \(2^{-B/32}\).
For \(B\ge 2^{26}\) their sum is at most \(2^{-80}\);
the first lattice cost is also at most \(2^{-80}\).

The prefactors proportional to \(B^{-1}\) or \(B^{-2}\)
are bounded by the value at \(B=2^q\).
The only growing numerator of the finite tail budget is
\({\cal H}_\tau(q)\). Because
\[
 2(L(q)-12)-(L(q+1)-12)=5q^2+8q-19>0
\]
for \(q\ge2\), it grows by at most two per block.
Its multiplier \(M_\tau(S)2^{-q}+40B_S2^{-2q}\)
decreases by at least two. All first, prefix, repeat,
order and tail allowances therefore have nonincreasing
block envelopes. The two negligible lattice and analytic
bounds in this ledger are constant. A single block-start
calculation with these inequalities proves the bound on
the whole corresponding half-line.

## 5. Actual weighted support comparison

Use the exact finite error sum \(E(S)\) from the above
ledger. The limiting prefix \(P(S)\) and the limiting
signed order allowance \(\Lambda(S)\) are reconstructed
with the pinned rational score. The data give
\[
 \begin{aligned}
 D_{\rm lo}&=P(S_D)-\Lambda(S_D)-E(S_D)\le D_I,\\
 Z_{\rm hi}&=-P(S_Z)+\Lambda(S_Z)+E(S_Z)\ge Z_I,\\
 V_{\rm hi}&=-P(S_V)+\Lambda(S_V)+E(S_V)\ge V_I,
 \end{aligned}
\]
where \(D_I=Z_I-V_I,\ Z_I=\mathbb E_I A^2,\ V_I=\mathbb E_I A_v^2\).
In particular the weighted denominator uses the direct
negative weighted score, with its own tail and prefix
allowances. The frozen \(v_x\)'s are positive, so \(A\)
and \(A_v\) have the same support. Let \(m^-,m^+\)
be the directed first-moment endpoints common to both
actual finite first moments using the arctangent bounds
on \(m_\infty\) and \(E_m(q)\).

The weighted finite Cauchy–Schwarz quotient exceeds the
unweighted one if \(D_I>Z_I(1-(m_v/m_0)^2)\).
The replay certifies the stronger sufficient inequality
\(D_{\rm lo}>Z_{\rm hi}(1-(m^-/m^+)^2)\).
For an absolute support floor use \((m^-)^2/V_{\rm hi}\)
on the full denominator. The true number of class-8 integers
is
\[
 J_I=\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor
 \le W/60+1 .
\]
Here \(60/W\le2^{-40}\) because \(W\ge U/2\). Thus the
within-class fraction is at least
\[
 \frac{60}{1+2^{-40}}\frac{(m^-)^2}{V_{\rm hi}}.
\]
This includes the first-moment perturbation and integer
class conversion. On both cuts \(X\ge 2^{2^s}\) implies
\(U\ge 2^{2^s}\) and hence \(q\ge s\).
The replay compares the true weighted denominator against
the threshold appropriate to each first-moment lower bound.
It also exceeds the historical strong square-drop
comparator, using the upper-directed historical numerator
and upper endpoint of the published drop bracket.

The weighted finite contributions at the two new starts
are directed above as follows.

| Allowance | \(s=29\) | \(s=30\) |
|---|---:|---:|
| First-moment absolute error | \((289/6)2^{-29}+2^{-80}\) | \((289/6)2^{-30}+2^{-80}\) |
| Prefix | \(<1.881433\cdot10^{-6}\) | \(<9.407162\cdot10^{-7}\) |
| Physical repeat | \(<3.403360\cdot10^{-7}\) | \(<1.701680\cdot10^{-7}\) |
| Finite order surplus | \(<5.777857\cdot10^{-9}\) | \(<2.888929\cdot10^{-9}\) |
| Typed harmonic | \(<1.063890\cdot10^{-7}\) | \(<5.671367\cdot10^{-8}\) |
| Far reciprocal | \(<1.276260\cdot10^{-8}\) | \(<6.381299\cdot10^{-9}\) |
| Unequal-shift analytic | \(2^{-80}\) | \(2^{-80}\) |

The replay gives class-8 bounds larger than \(86.8\%\) and
\(86.85\%\), respectively. The earlier numerical uniform
certificate \(86.825158351209355\%\) is preserved at the
second start. At block \(q=28\) this ledger gives about
\(86.71364\%\); its largest weighted error is the prefix
at \(3.762865\cdot10^{-6}\), versus about
\(1.992\cdot10^{-7}\) for the harmonic error.
This quantifies the next bottleneck in this envelope.
The starts are sufficient thresholds for the two guarantees.

## Exact controls and offline scope

The replay directly checks native nonempty reciprocal tails
on the gaps \(268-28,\ 15628-28,\ 567772-8\) with short
cutoffs and directed rational fractional powers.
It checks exact phase cycle remainders and order minimality,
native exponent-fiber caps and repeated labels on both
integer cuts at tractable sizes. It also checks the growth
inequalities and all block-start first and second costs,
reconstructing the frozen rational score.
The proof covers all real \(X\) in the new uniform ranges
through the dyadic-block inequalities. The offline replay
does not construct the tower-scale integers.

Run **python3 -B verify.py** with Python 3.10 or later and
compare against **ROOT_REPLAY.txt**. See **SOURCES.md** for
the pinned ancestors and copied bytes.
