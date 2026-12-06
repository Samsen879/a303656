# Signed parity width in the class-8 finite comparison

Use the frozen positive weights, original labels
\((c,d)\) of shifts \(3^c+5^d\), and actual class
\(8\bmod60\) of the
[pinned parity-order proof](sources/PARITY_ORDER_PROOF.md).
The literal cuts are
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
Each uses its actual \(W=U-L\), eligible-label
count \(N\), and \(B=\lfloor\log_2 U\rfloor\).
Both labels of shift 28 retain their original
tags 28 and 52, and the actual preperiod shift
6 retains tag 86. The finite first ratio, signed
prefix, and physical repeat convention are pinned.

## 1. Apply the row-width argument to the adverse part

The mixed score is \(S_D(x,y)=1-v_xv_y\).
It can have either sign. The score for the
negative unweighted energy is \(S_Z(x,y)=-1\).
The tail uses the exact nonnegative local kernel
\(K_\tau(x,y)\) for each divisor type and actual
mod-120 marks, including compatibility. At a
specific tail divisor let \(A\) be the literal
integer availability of the unequal pair divided
by \(W\), so \(0\le A\le1\). For either score
\(S\), define the adverse loss
\[
 L_{xy}=(-S(x,y)K_\tau(x,y))_+ .
\]
The exact signed term satisfies
\[
 A S(x,y)K_\tau(x,y)\ge -A L_{xy}\ge -L_{xy}.
\]
The positive scalar divisor weight preserves the
inequality. This argument applies to the tail
lower bound. The prefix contraction remains the
full signed one and the directed restriction
cost for its endpoint deletion and availability
is unchanged.

For a fixed good target \(y\) and a fixed
positive source exponent \(d\), let \(n_d\)
be the actual width in eligible positive
\(c\)'s. They form an initial interval.
The solution count for a collision modulo \(r\)
is at most \(n_d/\ell+1\), with
\(\ell=\operatorname{ord}_{r/3^{v_3(r)}}(3)\).
This includes the possible singleton at a
genuine nonunit head. Every hit lies in one
source \(d\)-parity. Use
\[
 Q_{y,p}=\max_{x:\,d(x)\equiv p\bmod2}L_{xy}.
\]
The adverse row sum is at most
\((n_d/\ell)Q_{y,d\bmod2}+R\), where \(R\)
is the maximum among eligible losses after a
necessary screen. Indeed the width contribution
can use the whole source-parity maximum and
the remainder only the screened maximum.
The pinned first-digit remainder or its older
unfiltered cap both dominate \(R\).
No new optional screen or residue hypothesis
is needed for this comparison improvement.
Both old near bounds remain valid for their
respective cut and reciprocal families.

Put \(a=1/8+11/B\). The width in either source
parity, divided by \(N\), is at most \(4a\);
each good target tag has eligible mass at
most \(a\). Sum the width bound to obtain the
same order expression as for the direct
weighted score, now with adverse rows for
each of the two comparison scores:
\[
 \frac1\ell\left(4a^2Q_\tau+\frac5B T_\tau\right),
 \qquad Q_\tau=\sum_y(Q_{y,0}+Q_{y,1}).
\]
The actual two-order transient height \(T_\tau\)
uses the preperiod marks. The existing transient
harmonic remainder and physical repeats remain.
The target/source parity counts are upper bounds
on one fixed labelled rectangle. They need
no independence assumption.

Use the original grouped reciprocal-order
envelopes, with the limiting coefficient
\(\max_k Q_\tau/16\) and the finite coefficient
\[
 \max_k\bigl[(11/B+484/B^2)Q_\tau+5T_\tau/B\bigr].
\]
The same envelopes apply to all divisors beyond
4096. The signed tail reduction increases \(D_{\rm lo}\)
for the mixed drop \(D=Z-V\), and decreases
\(Z_{\rm hi}\) through the improved bound for
the negative unweighted score. In these expressions
\(Z,V\) are the true finite unweighted and weighted
second moments, with the original repeats and
denominator \(W\).

## 2. Algebra and native controls

For the actual finite weighted and unweighted
first moments \(m_v,m_0>0\), weighted improvement
is equivalent to
\[
 \frac{m_v^2}{V}>\frac{m_0^2}{Z}
 \quad\Longleftrightarrow\quad
 D>Z\bigl(1-(m_v/m_0)^2\bigr).
\]
The verifier uses the old lower ratio
\(r_*\le m_v/m_0\) from the coupled first moment
and the nonnegative penalty
\(\chi=\max(0,1-r_*^2)\).
It checks \(D_{\rm lo}-Z_{\rm hi}\chi>0\).
Replacing \(Z\) by \(V\) or dropping the square on
the ratio is unsound. The test uses actual
nonnegative arrays
\((1,1,0,0)\) and \((3/4,1/4,0,0)\),
with identical positive support. Both incorrect
tests pass, but the true weighted quotient is
smaller than the unweighted one.

The parity must be the *source* parity of the
chosen fixed row. A synthetic mixed-score control
uses the native mod-13 collision between shift
8 from \((1,1)\) and shift 34 from \((2,2)\),
with positive kernel. Assign negative score on
that pair and its reverse, and positive scores
elsewhere. For target 34 the adverse source
height is zero in the target's even parity
and positive in the actual odd source parity.
An empty hit set also shows why one may not
multiply a signed negative height by an upper
count to bound a loss from above.

The native replay sums the true signed row
contractions, with their literal integer
availability, at five small moduli on each of
\((0,180]\) and \((180,361]\).
It observes both signs of the actual frozen
mixed score in nonzero contributions and
checks the adverse parity-width lower
bound on every row. It checks the right
endpoint singleton, the two tags of shift 28,
and the actual mark of shift 6.

## 3. Uniform comparison and extension to block 16

For each of \(S_D,S_Z\), the leading order
saving minus the entire new finite order
allowance at \(B=2^{16}\) is positive.
Call these directed uniform savings
\(s_D,s_Z\). Each finite expression is
nonincreasing in \(B\); the old finite
order cost is nonnegative. Thus for
\(B\ge2^{16}\) the net changes satisfy
\[
 D_{\rm lo}^{\rm new}-D_{\rm lo}^{\rm old}\ge s_D,
 \qquad
 Z_{\rm hi}^{\rm old}-Z_{\rm hi}^{\rm new}\ge s_Z.
\]
The comparison penalty \(\chi\) is unchanged.
The comparison margin therefore improves by
at least \(s_D+\chi s_Z\). This checks the
direction all the way through the pinned
higher-block half-line, without assuming
uniform harmonic bounds with a new cutoff.
The exact replay also checks the succeeding
block floors through \(q=21\).

In block \(q=16\), \(2^{16}\le B<2^{17}\),
the inherited short divisor split applies
because every physical gap is below
\(2^{2^{17}}\). The first geometry and
repeat inequalities are the same as before.
For the carried unequal-shift analytic
expression, \(\lceil(B+1)^{1/4}\rceil\le32\)
and \(B+9<2^{18}\).
The first exponent contribution after
\(-B/16\) is at most
\(54+5\cdot18+104\cdot32=3472\).
Since \(B/16\ge4096\), this term is
at most \(2^{-624}\).
The other has exponent at most
\(53+18-B/6\), so the sum is below
the carried \(2^{-80}\).
The first and repeat lattice terms
\(2^{19-B/2}\) and \(2^{29-B/6}\)
also satisfy that cap.

The adjacent comparison integer is found
within \(q=16\), where every finite error
is a nonnegative inverse-power sum or a
maximum of such sums. The first lower
increases, its upper decreases, both
ratio lower choices increase, and
\(D_{\rm lo}-Z_{\rm hi}\chi\) is
nondecreasing there. The direct weighted
support in \(q=16\) uses the pinned direct
parity-order formula with the coarser,
unfiltered typed harmonic bound.
This avoids a separate replay of the
optional screens in the new block.
The actual support there passes with
room. For \(q\ge17\), the sharper pinned
direct support floor records and their
monotone bridge remain valid. None
depends on the mixed or unweighted
order allowances being refined here.

Each cut uses its own literal bit length.
For real \(X\ge2^{B_*}\) the two upper
endpoints are at least \(2^{B_*}\).
Immediately below that threshold the
initial endpoint has \(B=B_*-1\).
The adjacent failed comparison identifies
the first joint half-line of the stated
ledger, with no claim about the actual
quotients below it.

## 4. Exact directed results

| Score | Limiting order saving | Uniform improvement for \(B\ge65536\) |
|---|---:|---:|
| Mixed drop \(S_D\) | \([0.000017835645266560,0.000017835645266561]\) | \([0.000017712759599923,0.000017712759599924]\) |
| Negative unweighted \(S_Z\) | \(0.000068283875362500\) | \([0.000067719414753188,0.000067719414753189]\) |

At the new passing integer \(B=116355\), the original
comparison margin is in
\([-0.000017855349486896,-0.000017855349486895]\).
Refining only the mixed score gives
\([-0.000000006601340138,-0.000000006601340137]\).
Refining both gives
\([0.000000000355698471,0.000000000355698472]\).
The unweighted cap is thus decisive at this adjacent
integer under the stated bounds.

| \(B\) | Directed finite comparison margin |
|---:|---:|
| 116354 | \([-6.9721332,-6.9721331]\,10^{-11}\) |
| 116355 | \([3.55698471,3.55698472]\,10^{-10}\) |
| 131072 | \([5.552531529388,5.552531529389]\,10^{-6}\) |
| 262144 | \([2.7395650944675,2.7395650944676]\,10^{-5}\) |
| 524288 | \([3.8258448666820,3.8258448666821]\,10^{-5}\) |
| 1048576 | \([4.3675842008075,4.3675842008076]\,10^{-5}\) |
| 2097152 | \([4.6306008792413,4.6306008792414]\,10^{-5}\) |

The checker recovers the predecessor's original
comparison failure and pass at \(182298,182299\)
under its original two order payments. The direct
weighted support and first moment at all printed
points agree exactly between the new and old
comparison calculations. The smaller \(q=16\)
cut uses the coarser harmonic support allowance
described above.

The uniform support floor after taking the
minimum with the pinned higher direct-support
proof lies in
\([0.895156209256752901,0.895156209256752902]\).
Consequently every real \(X\ge2^{116355}\)
gives **more than 89.51562092% witness support
within \(8\bmod60\)** and strict finite
weighted improvement on both original cuts.
The adjacent comparison failure gives the
first joint threshold for the stated
directed certificate.

