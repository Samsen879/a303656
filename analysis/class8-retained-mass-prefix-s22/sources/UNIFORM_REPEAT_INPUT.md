# Phase-weighted physical repeats and the class-8 onset at \(s=26\)

Use the original cuts \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\) of integer width \(W=U-L\).
The original labels \(\lambda=(c,d)\ge0\) have shifts
\(s_\lambda=3^c+5^d\le U\), and there are \(N\) eligible labels.
Their phase is the original \(c\bmod4,d\bmod2\), recorded in
the usual eight tags modulo 120. The positive rational \(v\)
is the frozen weight vector. All moments sum over \(n\equiv8\bmod60\)
and divide by full \(W\). The three scores are
\(S_D=1-v_xv_y,\ S_Z=-1,\ S_V=-v_xv_y\); they give the square drop
and the negatives of the unweighted and weighted second moments.

This refines the physical repeat term while keeping the signed
prefix and adaptive tail safeguards. It certifies more than
\(86.83625866\%\) within class 8 on both cuts for every real
\(X\ge2^{2^{26}}\). The actual finite weighted Cauchy–Schwarz
quotient also exceeds the actual finite unweighted quotient
on both cuts throughout that range.

## 1. Separate self-pairs and genuinely distinct repeats

Let \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\) and let \(A_v\)
insert the original phase weights. Here \(r(k)\) counts canonical
\(0\le a\le b,\ a^2+b^2=k\), including \(r(0)=1\) and zero
for negative arguments. Define the physical common-shift count
\[
 R_I(s)=\sum_{\substack{L<n\le U\\n\equiv8\ (60)}}r(n-s)^2 .
\]
The equal-shift score contraction is exactly
\[
 (WN^2)^{-1}\sum_{\lambda,\nu:\,s_\lambda=s_\nu}
        S_{x(\lambda),x(\nu)}R_I(s_\lambda).
\]
The pair sum is ordered, including every self-pair.
For a lower bound on the contraction put \(w_x=(-S_{xx})_+\)
and \(B_S=\max |S_{xy}|\). For each distinct equal pair retain
\((-S_{xy})_+\); bounds below use the diagonal \(w_x\) when the
two phases coincide and \(B_S\) for transient cross-phase pairs.
These charges are for the physical repeat, separate from removing
the artificial equal-shift term from the divisor prefix.

Order a distinct equal pair by \(c<c'\). Then \(d>d'\), since
the two exponential coordinates are strictly increasing.
Writing \(a=c'-c>0,\ k=d-d'>0\), equality gives
\[
 3^c(3^a-1)=5^{d'}(5^k-1),\qquad
 c=v_3(5^k-1),\qquad d'=v_5(3^a-1).
\]
In particular for fixed \(k,d'\) there is at most one candidate,
since \(c\) and then \(3^a\) are forced.

If both labels are nontransient, then \(c,d'>0\);
the divisibilities imply \(2\mid k,\ 4\mid a\).
Hence both phases coincide and both actual marks equal that phase.
For \(4\mid a\),
\[
 d'=1+v_5(a/4)\le 1+\lfloor\log_5 C\rfloor,\qquad
 C=\lfloor\log_3 U\rfloor.
\]
This follows by applying the odd-prime valuation formula to
\(3^4=81\) and \(v_5(80)=1\). For completeness, when
\(p\mid z-1\) and \(p\) is odd, raising \(z\) to a \(p\)-th power
increases \(v_p(z-1)\) by one by the binomial theorem; raising
it to an exponent prime to \(p\) leaves the valuation unchanged
by the geometric sum. These give the indicated formula.

Write \(D=\lfloor\log_5 U\rfloor,\ B=\lfloor\log_2 U\rfloor\),
and \(q=\lfloor\log_2 B\rfloor\).
The adaptive proof gives \(D\le B/2,\ C\le B\).
Since \(5>4\) and \(\log_2 C<q+1\),
\(\lfloor\log_5 C\rfloor\le\lfloor q/2\rfloor\).
Counting \(k\)'s and possible \(d'\)'s and restoring both orders,
the number of fully nontransient distinct equal pairs is at most
\[
 B(1+\lfloor q/2\rfloor).
\]

For a transient distinct pair at least one of \(d'=0,\ c=0\)
occurs. If \(d'=0\) each \(k\le D\) has at most one candidate.
If \(c=0\), then for each \(a\le C\) the valuation fixes \(d'\)
and the equality fixes \(5^k\), so there are at most \(C\).
The ordered transient count is at most \(2(C+D)\le3B\).
This covers multiple repeats by counting ordered pairs and
requires no classification of which candidates occur.
The known pair at \(28\), \((1,2),(3,0)\), has \(d'=0\).
Its two distinct phase tags are \(28,52\); its cross contribution
is \(S_{28,52}+S_{52,28}\) times \(R_I(28)\) with the same
physical denominator.

## 2. A uniform line for each actual norm mark

For an even shift \(s\), the pinned directed-repeat proof
gives the forced norm reduction \(d_s\in\{2,4,18,36\}\).
First divide by 4 when \(s\equiv8\bmod4\), otherwise by 2.
If the reduced residue is zero modulo the inert prime 3,
divide by a further 9. The canonical bijections give
\(r(2k)=r(k)\) and \(r(9k)=r(k)\).
The exact reduced norm congruence is \(k\equiv j_s\bmod M_s\),
where \(M_s\in\{5,10,15,30\}\). These marks are determined by
actual \(s\bmod120\), including transient labels.
The positive norm interval has exact integer endpoints
\[
 X_1=\max(0,\lfloor(L-s)/d_s\rfloor),\qquad
 X_2=\lfloor(U-s)/d_s\rfloor .
\]
In particular \(X_2-X_1\le W/d_s+1\). This follows directly
by subtracting the floors if \(s<L\), and from \(U-s\le W\)
if \(s\ge L\). The zero atom is
\(\mathbf1_{L<s\le U,\ s\equiv8\ (60)}\), counted separately.

For these marks use the pinned majorant
\[
 \sum_{\substack{X_1<k\le X_2\\ k\equiv j\ (M)}}r(k)^2
 \le C_{M,j}(U)(X_2-X_1)+E_M(U).
\]
It follows from the Gaussian divisor convolution, the
classwise hyperbola split and the canonical axis correction,
as detailed in the included directed-repeat proof.
In its notation \(\mu_+\) bounds \(\pi/4\),
\(\rho_b\) is the residue density of \(x^2+y^2\) mod \(M\),
and \(\overline H_b\) is the directed harmonic head through
\(P=2^{16}\). Put
\[
 H_b^0=\overline H_b+
 \left(\frac{12M}{\sqrt P}+\frac{2M^2}P\right)\rho_b
       +\frac{\mathbf1_{b=0}}{2P}.
\]
The pinned harmonic continuation bounds the \(b\)-th input
by \(H_b^0+\mu_+\rho_b(7/20)(B+1)\) for the blocks used here.
Indeed it uses \((7/10)(\tfrac12\lceil\log_2 U\rceil-16)\)
and \(\lceil\log_2 U\rceil\le B+1\); dropping the
negative head offset gives the displayed bound.

For each actual mark \(s\) define nonnegative rational
\(\alpha_s,\beta_s\) by
\[
 \alpha_s B+\beta_s=
 \frac{\mu_+}{2d_s}
 \sum_{uv\equiv j_s\ (M_s)}
 \bigl(H_u^0+\mu_+\rho_u(7/20)(B+1)\bigr)\rho_v .
\]
Thus \(C_{M_s,j_s}(U)/d_s\le\alpha_s B+\beta_s\).
The 60 even mark calculations verify
\(d_s\max(\alpha_s,\beta_s)<2^{10}\).
The remainder in the pinned bound is
\[
 E_M(U)=56M\lceil U^{3/4}\rceil+
 \tfrac72(2M^2+1)\lceil\sqrt U\rceil+
 \bigl(2^{24}\lceil U^{1/3}\rceil+\tfrac12\bigr)\lceil\sqrt U\rceil .
\]
For \(M\le30\) this is at most \(2^{27}U^{5/6}\) by
bounding each ceiling by twice its argument.
The integer width perturbation and zero atom add at most
\(C_{M_s,j_s}(U)+1\). Since \(W\ge U/2\) and
\(B+1\le2^{B/2}\) at these scales, all these latter
costs divided by \(W\) are bounded by \(2^{29}2^{-B/6}\).
For \(q\ge25\) this is at most \(2^{-80}\).
We get the uniform bound
\[
 \frac{R_I(s)}W\le L_s(B)=\alpha_s B+\beta_s+2^{-80}
\]
on both exact cuts. In the code
\(L_*(B)=(\max_s\alpha_s)B+\max_s\beta_s+2^{-80}\)
bounds every even actual mark.

## 3. Four phase-aware repeat charges

Use the adaptive proof's exact-label bounds
\[
 N\ge6B^2/25,\qquad
 f_x\le 1/8+11/B,\qquad
 \nu_{\rm tr}\le5/B .
\]
Here \(f_x\) is the proportion of all eligible labels
that are nontransient and tagged \(x\), and \(\nu_{\rm tr}\)
is the transient proportion. In particular \(L_x(B)\)
uses the actual mark of every nontransient phase.

The adverse total repeat correlation is bounded by the sum
of the following four nonnegative quantities, writing
\(K=25/(6B^2)\):
\[
\begin{array}{c|l}
 \text{Self, good}&K(1/8+11/B)\sum_x w_x L_x(B)\\
 \text{Self, transient}&K(5/B)B_S L_*(B)\\
 \text{Distinct, good}&K^2B(1+\lfloor q/2\rfloor)\max_x w_x L_x(B)\\
 \text{Distinct, transient}&K^2(3B)B_S L_*(B).
\end{array}
\]
The two self terms sum label proportions with one remaining
factor \(1/N\). The distinct terms use ordered pair counts
over \(N^2\). These formulas retain exactly the original
integer \(W\) through the class norm bound.
The labels of shift 28 remain distinct through their
actual ordered cross score; the uniform transient bound
charges those two cross terms using \(B_S\).

Each expression is nonincreasing in \(B\) within a block of
fixed \(q\). At the next block start \(B=2^{q+1}\), each
nonnegative affine line \(L_s(B)\) grows by at most a
factor of two, while \(K\) decreases by a factor of four.
The slowly growing \(1+\lfloor q/2\rfloor\) is multiplied
by at most two, still dominated in its distinct term by
the powers of \(K\). Thus a block-start calculation
supplies these uniform repeat allowances on the full half-line.

## 4. Comparison with the actual finite first moments

The weighted prefix uses the signed-prefix bound
\(0.000000208247328247\) at \(q=26\).
For the \(q=25\) control, charge twice the three pinned
linear bounds (preperiod, cycle rows and deletion) and
sixteen times the pinned quadratic-and-higher upper
bound. The powers in the new prefix proof are \(B^{-j}\)
for \(1\le j\le4\). The weighted score is negative,
so the integer availability and equal-shift removal
costs remain zero. This comparison uses the existing
signed weighted prefix. The replay uses the older
adaptive clock bounds for \(S_D,S_Z\) only in the
separate relative-quotient comparison, where those
larger bounds still suffice.

All nonrepeat costs come from the signed-prefix and adaptive
inputs. The growing conductor cap's dyadic-block inequalities
already hold at \(q=25\):
\(104\cdot 2^{\lfloor q/2\rfloor}\le2^{q-6}\),
\(54+5(q+2)\le2^{q-6}\), and \(53+q+2\le2^{q-6}\)
there, and their induction steps persist for larger blocks.
The resultant pair allowance, and the separate geometric
first-moment remainder, are each at most \(2^{-80}\)
at \(q\ge25\).

The actual finite weighted and unweighted first moments
both lie in \([m^-,m^+]\), obtained by expanding the
directed bracket on \(7\pi/3840\) by
\[
 (289/6)2^{-q}+2^{-80}.
\]
For each of the three scores combine its limiting prefix,
limiting signed tail and explicit finite costs to form
\(D_{\rm lo},Z_{\rm hi},V_{\rm hi}\) for the square drop,
unweighted second moment and weighted second moment.
The test
\[
 D_{\rm lo}>Z_{\rm hi}\bigl(1-(m^-/m^+)^2\bigr)
\]
implies the true finite weighted quotient exceeds
the actual finite unweighted quotient.
This follows from the exact criterion
\(D>Z(1-(m_v/m_0)^2)\), using positive first moments.
The class-size conversion keeps the actual
\(J_I=\lfloor(U-8)/60\rfloor-\lfloor(L-8)/60\rfloor\);
\(J_I\le W/60+1\) and \(60/W\le2^{-40}\) on both cuts.
Thus the certified class fraction is at least
\[
 \frac{60(m^-)^2}{(1+2^{-40})V_{\rm hi}} .
\]
If \(X\ge2^{2^q}\), both cuts satisfy \(U\ge2^{2^q}\).
The nonincreasing block envelopes give the result for
every real \(X\) on that half-line.

## 5. Exact ledger and near miss

Here are the main weighted bounds. Each error entry is
an upper allowance. The replay breaks out all four
repeat contributions with directed decimal intervals.

| Item | \(q=25\) | \(q=26\) |
|---|---:|---:|
| First-moment absolute error | \(<1.435479\cdot10^{-6}\) | \(<7.177393\cdot10^{-7}\) |
| Signed weighted prefix | \(\le4.234834\cdot10^{-7}\) | \(\le2.082474\cdot10^{-7}\) |
| Weighted physical repeats | \(<1.852301\cdot10^{-10}\) | \(<9.261432\cdot10^{-11}\) |
| Finite order surplus | \(<9.244571\cdot10^{-8}\) | \(<4.622286\cdot10^{-8}\) |
| Typed harmonic | \(<1.287750\cdot10^{-6}\) | \(<6.929846\cdot10^{-7}\) |
| Far reciprocal | \(<2.042016\cdot10^{-7}\) | \(<1.021008\cdot10^{-7}\) |
| Unequal-shift analytic | \(2^{-80}\) | \(2^{-80}\) |
| Certified class-8 lower support | \(>86.77778083\%\) | \(>86.83625866\%\) |

At \(q=26\) the new weighted repeat cap improves the
old \(2.722687251284\cdot10^{-6}\) allowance by
more than a factor of 29000. The room left for the
\(86.8\%\) target after all costs exceeds
\(9.46382588\cdot10^{-7}\) in weighted second-moment units.
The actual relative quotient margin exceeds
\(2.1435565\cdot10^{-5}\) in the same units.

At \(q=25\) the current ledger is short by
\(5.80184735601\cdot10^{-7}\) in those units.
Even setting the repeat allowance to zero leaves a deficit
of \(5.79999505505\cdot10^{-7}\) in the nonrepeat ledger.
The typed harmonic allowance is the largest surviving
term there. These bounds concern the given envelope
and the frozen class-8 comparison.

## Native controls and cold replay

At \(k=2\) the valuation fixes \(c=1\). With \(d'=0\) the
power test is \(1+8=9\), giving the original collision at
28. With \(d'=1\) the candidate is \(41\) between \(3^3\)
and \(3^4\), a near miss even though the initial valuation
condition holds. A synthetic cross-tag score charges the
two ordered cross pairs at 28 on actual positive norm
occurrences. Coalescing their tags would lose this charge.

Native cuts with \(X=188+3/4\) and \(X=94+1/4\) check
the two labels and the exact marked norm counts, including
the original integer widths. Additional checks use
\(s=8,n=188\) for the inert scale 36, \(s=6,n=8\) for the
odd reduced mark, and \(s=2,n=8\) for an inert rejection.
The 60 even residue lines are compared with the exact
class majorant at \(U=2^{40}\) and \(2^{40}+1\).
The large-start computation is symbolic in \(B\).

Run **python3 -B verify.py** with Python 3.10 or later.
The source, proof, replay and manifest are plain local files.
