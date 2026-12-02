# An exact integer bit-length onset for the class-8 ledger

This proof uses the frozen positive phase score, original labels
\((c,d)\), and shifts \(3^c+5^d\) of the
[pinned retained-mass certificate](sources/PREFIX22_PROOF.md).
The two literal cuts are \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). Each has its own
\(B=\lfloor\log_2 U\rfloor\), number \(N\) of eligible labels,
and physical integer width \(W=U-L\). Counts use class \(8\bmod60\).
The two labels of shift 28 have their separate original tags
28 and 52. Genuine preperiods keep their actual residues, for
example shift 6 having original phase 86.

## 1. Evaluate at an integer lower bound for \(B\)

For \(2^{20}\le B<2^{22}\) set \(q=\lfloor\log_2 B\rfloor\).
Substitute this integer \(B\) directly into the inverse-\(B\)
polynomials for the first moments, prefix and signed order and
harmonic tails. This is justified by the bounds at the physical
\(B\) from the phase proof. The former choice \(B=2^q\) was only a
common lower bound for a block. Throughout these two blocks the
carried reciprocal cutoff and far sum are \(T=2^{560}\) and
\(2^{-28}\). Indeed every gap satisfies
\(0<|s-t|\le U<2^{2^{22}}<2^{2^{24}}\), the hypotheses of the
[pinned Rankin bound](sources/RANKIN23_PROOF.md).
The signed row computation retains all eight phases and the exact
tail divisor types. The near and far cut still partitions the
integer divisor interval at \(T\).

For the weighted prefix let \(P_\infty\) be the exact limiting
prefix energy, and \(E_{\rm axes}(B)\) the raw-rectangle
preperiod, cycle-row and higher product surcharge of the
[pinned q=22 proof](sources/PREFIX22_PROOF.md). The cost at
integer \(B\) is
\[
 E_{\rm pre}(B)=E_{\rm axes}(B)
   +\bigl[(1+5/B)^2-1\bigr]\bigl[P_\infty+E_{\rm axes}(B)\bigr].
\]
The factor uses the true ratio of raw rectangle and eligible
label counts, bounded by \(1+5/B\), and the nonnegative energy
kernel. The availability factor on an ordered pair at
\(t=\max(s,s')\) uses the exact integers
\((U-t+1)_+-(L-t+1)_+\), divided by \(W\). Equal numerical shifts
are excluded from this multiplier and counted in the separate
physical repeat term. Both heads are fully present and all
clock remainders are covered because \(B\ge2^{20}\).
The original mixed-score and unweighted prefix charges remain
as in the pinned finite relative comparison.

## 2. Restore the full physical-repeat formula

The inherited q=22 proof allowed a coarse transport of the
q=25 repeat bound by \(2^{3(25-q)}\). The same physical proof
gives a more informative evaluation at each actual \(B\).
For an even actual mark \(s\), including a transient mark,
write \(L_s(B)=\alpha_s B+\beta_s+2^{-80}\) for the
[pinned uniform norm line](sources/UNIFORM_REPEAT_INPUT.md).
Let \(L_*(B)\) use the separate maximum coefficients. The
remainder behind each line is at most
\(2^{29}2^{-B/6}\le2^{-80}\) here, as checked by the new
geometry floor. The \(W\)-normalized estimate handles the
actual reduced interval and zero atom as in that proof.

For a score \(S\) write \(w_x=(-S_{xx})_+\),
\(E=\max|S_{xy}|\), and \(K=25/(6B^2)\).
The four repeat charges on the physical cuts are
\[
\begin{split}
 K(1/8+11/B)\sum_x w_x L_x(B),&\qquad K(5/B)E L_*(B),\\
 K^2 B(1+\lfloor q/2\rfloor)\max_x w_x L_x(B),&
 \qquad K^2(3B)E L_*(B).
\end{split}
\]
Their arguments use \(N\ge6B^2/25\), good phase fractions
bounded by \(1/8+11/B\), and transient fraction at most \(5/B\).
The ordered distinct-good count is at most
\(B(1+\lfloor q/2\rfloor)\) and the ordered distinct-transient
count at most \(3B\). These exact-label inequalities have the
same proof in the present two blocks. In particular
\(\log_2 C<q+1\), so if \(5^j\le C\), then \(2j<q+1\)
for \(j>0\), giving \(j\le\lfloor q/2\rfloor\).
This retains the original phase distinction at shift 28 in
the transient cross term. In the two blocks \(q=20,21\),
\(1+\lfloor q/2\rfloor=11\) throughout.

The unequal-shift estimate also remains valid at \(q=20\).
The pinned geometric argument uses
\(\lceil(B+1)^{1/4}\rceil\le2^{\lceil(q+1)/4\rceil}\).
The three upper comparisons
\(104\cdot2^{\lceil(q+1)/4\rceil}\le2^{q-6}\),
\(54+5(q+2)\le2^{q-6}\), and \(53+q+2\le2^{q-6}\)
hold at \(q=20\) and persist by dyadic growth.
The two analytic terms are at most \(2^{-B/32}\) each,
so their sum is below \(2^{-80}\).
The \(2^{19}2^{-B/2}\) first lattice error and
\(2^{29}2^{-B/6}\) repeat lattice error are below their
carried \(2^{-80}\) allowances as well.

## 3. Monotonicity and the exact real-\(X\) cut threshold

Write \(m_v^-(B)\), \(m_0^+(B)\), \(D_{\rm lo}(B)\),
\(Z_{\rm hi}(B)\), \(V_{\rm hi}(B)\) for the directed
weighted first lower, unweighted first upper, square-drop
lower, unweighted second upper, and weighted second upper.
The finite comparison and absolute support diagnostics are
\[
 \mathcal M(B)=D_{\rm lo}
   -Z_{\rm hi}\max\{0,1-(m_v^-/m_0^+)^2\},
 \quad
 \mathcal P(B)=\frac{60(m_v^-)^2}{(1+2^{-40})V_{\rm hi}}.
\]
The first formula tests the original finite unweighted
quotient. The second uses the literal class count
\(\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\le W/60+1\)
with \(W\ge U/2\) and \(60/W\le2^{-40}\).

Every prefix error in the preceding formula is a polynomial
in \(1/B\) with nonnegative coefficients. Each repeat term
after expansion is a sum or maximum of nonnegative inverse
powers of \(B\), since the multiplicity factor is constant
across both blocks. Each signed order and typed harmonic
surcharge has the same monotonicity. For order one can
take the maximum of the nonincreasing per-type expressions.
The far and tiny analytic allowances are constant. The
weighted first lower increases and the unweighted first
upper decreases as their nonnegative allowances compress.
The three limiting energies are fixed. These facts show
that \(\mathcal P(B)\) and \(\mathcal M(B)\) are
nondecreasing between \(2^{20}\) and \(2^{22}-1\)
where the denominators are positive. The positive lower
first and upper second bounds used here also follow from
their positive baseline values and nonnegative allowances.

We bisect integer \(B\), using the sign of
\(60(m_v^-)^2/[(1+2^{-40})\cdot0.868]-V_{\rm hi}\).
It is monotone by the same argument. The verifier checks
adjacent failing and passing integers. It separately checks
\(\mathcal M>0\) at the passing integer. This proves both
tests from there until the pinned q=22 block takes over.
The q=22 proof then bridges to the q=23 half-line.
No extrapolation in exponent phase or X is involved.

For real \(X\ge2^{B_*}\), the initial cut has
\(\lfloor X\rfloor\ge2^{B_*}\), and the dyadic cut's
upper endpoint also exceeds this threshold. Values
just below \(2^{B_*}\) have initial-cut \(B=B_*-1\).
For example at \(X=2^{B_*}-1/4\) the initial upper
endpoint is \(2^{B_*}-1\), and the dyadic upper endpoint
is \(2^{B_*+1}-1\) with width \(2^{B_*}\).
The two cuts therefore need their own bit lengths.
The adjacent failure quantifies the first threshold of
this declared envelope and does not test the actual
witness support at smaller X.

The replay checks these floor jumps at two small powers,
the single admissible integer at a literal right endpoint,
the two marked shift-28 labels, and the native retained-mass
examples on \((0,180]\), \((180,361]\). Its synthetic
negative controls check why the sign of the weighted
prefix and the power two in the mass ratio are required.
It also checks the original positive native modulo-120
kernel and its large-prime support control from the
q=23 proof.

## 4. Directed replay results

The full \(q=21\) block already passes using the carried cubic
repeat transport. At its start this ledger has room at least
\(3.46067761926\cdot10^{-7}\) at the 86.8% target and certifies
more than 86.81325231%. Evaluating the original four repeats at
\(B=2^{21}\) lowers their weighted allowance from
\(7.58702475491\cdot10^{-7}\) to \(2.964355212\cdot10^{-9}\).
The support bound on that entire block is more than 86.84220660%,
with finite relative quotient margin at least
\(0.000020147164437721\).

With the direct repeats, the exact integer controls are as follows.

| \(B\) | Directed room at 86.8% | Within-class support certificate |
|---:|---:|---:|
| 1048576 | \([-1.379665164748,-1.379665164747]\,10^{-6}\) | \(0.867472061861197566\) or higher |
| 1402085 | \([-1.493391,-1.493390]\,10^{-12}\) | \([0.867999999428202543,0.867999999428202544]\) |
| 1402086 | \([1.149027,1.149028]\,10^{-12}\) | \([0.868000000439946046,0.868000000439946047]\) |
| 2097152 | \([1.101805882206,1.101805882207]\,10^{-6}\) | \(0.868422066036856043\) or higher |

At the first passing integer the finite relative quotient margin
is at least \(0.000014428357777507\). The largest weighted costs
are the typed near harmonic \(1.230456729565\cdot10^{-6}\) and
the full prefix \(1.217328462182\cdot10^{-6}\), rounded up.
The prefix includes raw rectangle excess
\(1.202949155554\cdot10^{-6}\) and deleted-label surcharge
\(1.4379306629\cdot10^{-8}\).
The phasewise order surplus is at most \(3.2478126424\cdot10^{-8}\),
the far term at most \(6.381298246\cdot10^{-9}\), and the repeats
at most \(4.434431554\cdot10^{-9}\). At the \(q=20\) block
start the support ledger still has negative room if it charges
only the prefix and typed near harmonic. Paying the other residuals
at that block start cannot meet the target with these two allowances.

Therefore the frozen score proves **more than 86.8%** support
within \(8\bmod60\) on both literal cuts for every real
\[
 X\ \ge\ 2^{1402086}.
\]
The finite weighted quotient exceeds the actual finite unweighted
quotient on both cuts in this range. This is the first half-line
certified by this fixed ledger and split. The positive
\(q=22\) and \(q\ge23\) bridge bounds are stronger than the
certificate at its start.

