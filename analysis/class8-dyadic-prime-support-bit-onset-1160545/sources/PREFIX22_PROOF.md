# A retained-mass bound for the class-8 prefix

The result concerns the original physical cuts
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with their literal integer
denominator \(W=U-L\). Witness labels \((c,d)\) have shift
\(s=3^c+5^d\). They are eligible when \(s\le U\). As in the
[pinned phase proof](sources/PHASE_LEDGER_PROOF.md), the score is
formed from the same positive rational phase weights \(v_x\). Each
label keeps its exponent phase and its actual residue, including
both labels of shift 28 and all preperiods. The physical class is
\(8\bmod60\).

## 1. Nonnegative kernel restriction

Let \(\mu\) be a probability law on labelled endpoints, let \(E\)
be a predicate of mass \(0<\kappa\le1\), and let
\(\nu=\mu(\,\cdot\,\mid E)\). Suppose \(P(x,y)\ge0\) and let
\(A(x,y)\in[0,1]\) be any multiplier on retained ordered pairs.
Then
\[
 \nu^{\otimes2}(AP)
   =\kappa^{-2}\mu^{\otimes2}(
       {\bf1}_{E\times E} AP)
   \ \le\ \kappa^{-2}\mu^{\otimes2}(P).
\]
The exact identity uses the actual conditioned law. The inequality
discards nonnegative contributions. It also holds for a positive
sum of kernels with different endpoint residues and common \(\kappa\).
Equivalently, for the nonpositive signed kernel \(-P\), the right
side with the minus sign gives a lower bound.

For a two-label law with one retained label, a kernel supported on
the retained square makes the factor \(\kappa^{-2}\) sharp. A signed
kernel with \(P(x,x)=1\) on the retained label, \(P(y,y)=-1\) on the
deleted label, and zero cross terms has full mean zero and retained
mean one. Thus the restriction bound needs the sign hypothesis.
The verifier checks both examples.

## 2. Apply it to the frozen weighted prefix

Put \(B=\lfloor\log_2 U\rfloor\), \(C=\lfloor\log_3 U\rfloor\),
\(D=\lfloor\log_5 U\rfloor\), and \(M=(C+1)(D+1)\). Let \(\mu\)
be uniform on the entire exponent rectangle
\([0,C]\times[0,D]\), and let \(N\) count eligible original labels.
Then \(\kappa=N/M\). All \(c<C,\ d<D\) are eligible, giving
\(N\ge CD\) and \(M-N\le C+D+1\).
The inherited clock inequalities \(C\ge3B/5,\ D\ge2B/5\)
hold for \(B\ge40\), and imply
\[
 \kappa^{-1}
 \le 1+\frac{C+D+1}{CD}
 \le 1+\frac5B .
\]
This is a bound on the ratio of label counts. The physical integer
denominator \(W\) is the same before and after applying the lemma.

For each allowed prefix divisor \(r\le4096\), use the nonnegative
kernel
\[
 P_r(\lambda,\lambda')=a_r v_{x(\lambda)}v_{x(\lambda')}
          K_{\tau(r)}(\lambda,\lambda')\,{\bf1}_{r\mid s_\lambda-s_{\lambda'}} .
\]
Here \(a_r\ge0\) is the inherited scalar weight and \(K_{\tau(r)}\)
is the exact kernel of the actual marks and divisor type. Zero
numerical gaps may be included in the raw rectangle by extension.
For eligible labels, the physical multiplier at \(t=\max(s_\lambda,
s_{\lambda'})\) is
\[
 A_{L,U}(\lambda,\lambda')
 ={\bf1}_{s_\lambda\ne s_{\lambda'}}\,
    \frac{(U-t+1)_+-(L-t+1)_+}{W}.
\]
It belongs to \([0,1]\) on each literal cut. This is the integer
availability, with a single endpoint at \(t=U\) when appropriate.
The established analytic allowance also covers the smooth-to-integer
difference if one begins with the continuous pair main term.
Equal shifts stay in the physical repeat budget, with their two
separate phases at shift 28.

Let \(P_\infty\) be the exact joint-cycle prefix energy for the
weighted score, computed by the pinned prefix matrix contraction.
Let \(E_{\rm axes}(q)\) be the old signed preperiod, cycle-row, and
higher product allowances for the **raw rectangle**, at \(B\ge2^q\).
The two directed linear coefficients at \(q=26\) are
\(0.000000000105521738\) and \(0.000000001100342512\), scaled by
\(2^{26-q}\), with the existing exact higher coefficients.
There is no deletion or availability cost in \(E_{\rm axes}\).
These axis arguments apply at \(q=22\). Modulo
\(\operatorname{lcm}(120,r)\) every 3-head has length at most seven and
every 5-head at most five for \(r\le4096\). Both entire heads are
present, and the signed bounds cover every terminal remainder.
The cycle contraction and transient sums preserve labels and marks.

The raw energy is at most \(P_\infty+E_{\rm axes}\). Apply the
restriction lemma to the raw energy before comparing with
\(P_\infty\). The total new weighted prefix allowance is
\[
 E_{\rm axes}(q)+
 \left[(1+5\cdot2^{-q})^2-1\right]
       \left[P_\infty+E_{\rm axes}(q)\right].
\]
Thus the deletion is paid only on the actual full-prefix energy
upper bound. This replaces the adverse total-variation deletion
charge. The mixed-score finite comparison and the separate
unweighted energy cap use their pinned prefix allowances.

## 3. Carried constraints at \(q=22\)

For an upper endpoint in block \(q=22\), \(h\le U<2^{2^{23}}\).
The [pinned prime-support proof](sources/RANKIN23_PROOF.md) treats
all \(h<2^{2^{24}}\), so its cutoff \(T=2^{560}\) and far sum
\(2^{-28}\) apply with room in its bit budget. The phasewise
near term uses the \(B\ge2^{22}\) caps with this same \(T\).
The order surplus and the first moments use the old phase formulas
at \(B\ge2^{22}\). The repeat term uses the previously certified
monotone polynomial from \(q=25\), multiplied by \(2^{3(25-22)}\)
as in the phase proof. The exponent degree is at most three and
the multiplicity logarithm decreases when the floor is moved down.

The inherited analytic expression at \(B\) is
\[
 2^{54}(B+9)^5 2^{-B/16+104\lceil(B+1)^{1/4}\rceil}
       +2^{53}(B+9)2^{-B/6}.
\]
For a block \(q\ge22\), \(B+9<2^{q+2}\) and
\(\lceil(B+1)^{1/4}\rceil\le2^{\lceil(q+1)/4\rceil}\).
At \(q=22\) the quantities
\(54+5(q+2)\), \(104\cdot 2^{\lceil(q+1)/4\rceil}\),
and \(53+q+2\) are at most \(2^{q-6}\), as checked in the replay.
Each grows by a factor at most two per block. Therefore each
analytic term is at most \(2^{-B/32}\). Their sum is at most
\(2^{-80}\) throughout the new block. The first lattice term
\(2^{19}2^{-B/2}\) and repeat lattice term \(2^{29}2^{-B/6}\)
also lie below \(2^{-80}\). These are upper bounds on the original
quantities with physical denominator \(W\).

Write \(m_v^-\) and \(m_0^+\) for the directed finite weighted
first lower bound and unweighted first upper bound. If
\(D_{\rm lo}\) is the square-drop lower bound and \(Z_{\rm hi}\)
the unweighted second cap, the exact comparator is certified by
\[
 D_{\rm lo}>Z_{\rm hi}\max\{0,1-(m_v^-/m_0^+)^2\}.
\]
The absolute within-class support bound with weighted second cap
\(V_{\rm hi}\) is \(60(m_v^-)^2/[(1+2^{-40})V_{\rm hi}]\).
Indeed the literal class count is
\(\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\le W/60+1\)
and \(W\ge U/2\) on the two cuts, giving \(60/W\le2^{-40}\)
at these scales.

## 4. Native controls

At \(X=723/4\), the cuts are \((0,180]\) and \((180,361]\).
Both have at least one deleted label. The verifier directly
compares full-rectangle energy, eligible energy and the true
integer-availability unequal-shift energy at five moduli
\(1,7,16,25,81\). It checks the strict inequality at modulus 1,
the single integer available at a right endpoint, the two marked
copies of shift 28 and the genuine shift-6 mark (phase 86).
The synthetic controls in Section 1 test the exponent-two
mass normalization and the sign requirement.

## 5. Directed numerical result

On an endpoint in block \(q=22\), the carried first-moment lower
bound for the weighted score is greater than
\(0.005726830713352120\). At the 86.8% target it leaves
\(2.539791938145\cdot10^{-6}\) to
\(2.539791938146\cdot10^{-6}\) of weighted second-moment room
before finite allowances. The exact limiting prefix energy lies in
\([0.002014895907334616,0.002014895907334617]\).

The table entries are upper allowances on the same moment,
rounded upwards. The \(q=23\) short Rankin split is already
carried in each column.

| Allowance | Carried \(q=22\) | Retained-mass \(q=22\) |
|---|---:|---:|
| Raw rectangle prefix excess | \(1.47145120529\cdot10^{-7}\) | \(1.47145120529\cdot10^{-7}\) |
| Deleted labels | \(3.304676337248\cdot10^{-6}\) | \(4.804239878\cdot10^{-9}\) |
| Total finite prefix | \(3.451821457777\cdot10^{-6}\) | \(1.51949360406\cdot10^{-7}\) |
| Physical repeats | \(9.4837809437\cdot10^{-8}\) | same |
| Signed order surplus | \(1.0856756995\cdot10^{-8}\) | same |
| Typed near harmonic | \(4.11294834354\cdot10^{-7}\) | same |
| Far reciprocal | \(6.381298246\cdot10^{-9}\) | same |
| Unequal-shift analytic | \(2^{-80}\) | same |

The room after all allowances changes from
\([-0.000001435400218661,-0.000001435400218660]\) to
\([0.000001864471878710,0.000001864471878711]\).
The actual finite weighted-versus-unweighted quotient comparison
has positive directed margin at least \(0.000025759476333136\).
The support lower certificate on a \(q=22\) cut lies in
\([0.868714451360418653,0.868714451360418654]\).

Each cut selects its own block from its literal \(U\). For every
real \(X\ge2^{2^{22}}\), either \(q=22\) on the cut and the present
result applies, or \(q\ge23\) and the pinned short Rankin
half-line gives a support certificate above \(0.8682408084\)
with a positive finite comparison margin. Thus both literal cuts
have **more than 86.82408084% witness support within class 8**
throughout the new half-line. The stronger local certificate
**86.87144513%** applies whenever the upper endpoint of the
particular cut lies in block \(q=22\).

