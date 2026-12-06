# Joint unequal-shift allowances on the two literal class-8 cuts

Keep the frozen weights, all original labels \(\lambda=(c,d)\)
with shifts \(s_\lambda=3^c+5^d\le U\), and the represented integers
in \(8\bmod60\). There are \(N\) eligible labels. The two cuts are
\((0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\).
On either \((L,U]\), use \(W=U-L\), \(B=\lfloor\log_2 U\rfloor\),
and canonical \(r(k)=\#\{(x,y):0\le x\le y,\ x^2+y^2=k\}\),
with \(r(0)=1\) and \(r(k)=0\) for negative \(k\). The two labels
at numerical shift 28 remain different labels, even when grouped
in an intermediate pair calculation.

The new analytic bound is \(2^{-838}\) on \(16384\le B\le24976\)
for each of the three normalized unequal-shift score errors. The
replay still charges the predecessor's \(2^{-80}\) in each
ledger. It isolates the previous failure at \(24976\), applies an
exact joint parity reduction, and uses an effective conductor bound
on the ensuing finite span. The pinned signed-prefix coefficient
is read as an outward rational upper endpoint.

## 1. Exact translated prefixes and a sharp two-sided interval bound

For an unequal numeric pair sort the shifts as \(s<t\), with
\(h=t-s\) and \(a=8-t\). In the weighted sum first record the
coefficient of the original ordered label pair. This ordering
step leaves both occurrences in the calculation. Define a prefix
key \(z=(q,m,b,x)\) to be the **actual** even translated gap \(q>0\),
the modulus \(m\), the residue \(b\bmod m\), and the exact right
endpoint \(x\ge0\). Its count is
\[
 C(z)=\sum_{\substack{0\le k\le x\\k\equiv b\pmod m}}r(k+q)r(k).
\]
A negative endpoint contributes zero; an endpoint zero can
contribute its singleton. The original class count is a signed sum
of these prefixes. A left endpoint produces the negative of the
prefix at that exact endpoint, so the subtraction is open there.

For \(v_2(h)=1\) use the direct mod-60 prefix at gap \(h\),
residue \(a\), and endpoint \(x\in\{U-t,L-t\}\).
For \(v_2(h)\ge2\), \(a\) is even. If \(a\equiv0\bmod4\) use the
part divisible by four, denoted by \(P_2\). If \(a\equiv2\bmod4\)
use \(P_1-P_2\). Here \(P_k\) is the mod-15 count after
dividing the gap, cutoff and variable by \(2^k\), with residue
\(2^{-k}a\bmod15\). If its gap is odd, double the transformed
gap, endpoint and residue. This uses the norm bijection
\(r(2k)=r(k)\). For an odd transformed gap the doubled pair has
gap \(2\bmod4\), so a contributing pair cannot have both
norms odd. Doubling is onto the represented pairs in the
rescaled residue. All endpoint scales are exact rational
multipliers of \(U-t\) or \(L-t\).

Write \(F(z)\) for the pinned slope for \((q,m,b)\) and
\(R(z)=C(z)-xF(z)\). Arbitrary original signed coefficients
multiply the signed prefixes. For each key let \(A_z\) be its
total signed coefficient. If \(\ell_z\le R(z)\le u_z\), the
aggregate normalized error lies in the interval
\[
 \frac1{WN^2}\left[
 c+\sum_z\min(A_z\ell_z,A_zu_z),\
 c+\sum_z\max(A_z\ell_z,A_zu_z)\right].
\]
Here \(c\) is the exact signed availability correction. In
detail, the original smooth length
\((U-t)_+-(L-t)_+\) differs from the integer length
\((U-t+1)_+-(L-t+1)_+\) by \(-{\bf1}_{L<t\le U}\).
Multiply this by the pinned original slope and label coefficient
before summing. The transformed smooth slopes combine to the
original smooth slope by the pinned pair main-term identity.
The formula follows by multiplying each directed interval by
its coefficient after collecting identical residuals. Both
endpoints are attained in the relaxed box in which distinct
key residuals are independently free in their given intervals.
Equal keys represent identical count and main-term values and
must share one residual. The box gives a bound when distinct
residuals also have extra correlations.
For the finite quotient comparator with a fixed
\(\lambda=\max(0,1-r_*^2)\), the combined analytic coefficient
of an ordered label pair in \(D-\lambda Z\) is
\(1-v_xv_y-\lambda\). It can be collected directly in the same
interval bound because both scores multiply the same true
correlation. The numerical certificate below carries the
old conservative per-score payments.

An exact class-8 cancellation occurs when \(v_2(h)=2\) and
\(t\equiv2\bmod4\). In \(P_1\) the gap is \(h/2\); in \(P_2\)
the gap \(h/4\) is odd and normalizes back to \(h/2\).
Both have cutoff \((U-t)/2\) and residue \(a/2\bmod15\),
and the same holds at the left endpoint, so \(P_1-P_2=0\).
The original slope is zero by the pinned mod-4 coefficient.
The cut's actual atom at \(n=t\) is impossible in that residue.
Thus this pair needs zero analytic allowance, even if each
individual transformed chart carries a large bound. For
\(v_2(h)\ge3\) with that offset, the two scaled gaps are
different. The exact replay exhibits surviving native atoms
in both cuts. Grouping just by parity, or discarding a
duplicate original label, is invalid.

## 2. Pay the admissible high-cost mod-4 classes together

For \(v_2(h)=1\) there is only refined odd chart \(O\). Its
determinant \(J=h/2\) is odd, so each \(g\mid J\) is odd.
In a fixed sector and modulo 4 a reduced top row multiplied by
\(g\) and the bottom row each have exactly one odd entry.
Their supports are opposite. At fixed reduced determinant
\(J/g\bmod4\), each support pattern has eight classes: the
even slots are free, one odd slot is free, and the second odd
slot is determined. The norm squared modulo 8 is 2 or 6.
Each occurs four times in either support pattern, since the
even slots independently contribute 0 or 4. Multiplication of
the top row by the odd \(g\) and sector sign changes and
permutations preserve this norm residue. The class
\(n-t\bmod4\) selects precisely one of these two norm residues
by \(\|M\|^2=2(n-t+J)\).
For each simultaneous odd-modulus class there are therefore
eight relevant refined classes, where the unfiltered count
used sixteen. No averaging over gap or cut is used here.

For \(v_2(h)\ge2\) there are at most two nonzero signed
components after grouping, and at most two unrefined charts
per component. The cancelled class just proved has none.
Consequently the aggregate regular sector/class multiplier
per original pair is at most \(8\cdot8\cdot2880<2^{18}\)
across all these cases, in place of \(8\cdot16\cdot2880<2^{19}\).
The original four chart cap on minor boundary and exceptional
charges still applies. In every remaining chart its
determinant is \(J=\beta h/2\) or \(\beta h/4\), where
\(\beta\le1\) is the actual scale. Its upper radius squared is
\(\kappa\beta(U-t+h/2)\) with \(\kappa=1,2\).
These are the original chart quantities. In particular
\(J\le h/2<U/2\), and \(T_c^2\le2U\).

## 3. A uniform finite conductor budget and the old adjacent miss

At the adjacent bit length \(B=24976\), the leading term of the
inherited analytic majorant divided by \(2^{-80}\) is exactly
\((24985/32768)^5\), between 0.2577 and 0.2578. Its other term
is below \(2^{-85}\). The former dyadic relaxation replaced
the polynomial factor by \(2^{75}\), spending all of \(2^{-80}\)
on the leading term and leaving a positive minor term.
Thus the old adjacent obstruction was a loss in the displayed
envelope. No distinction between the two actual cuts is needed
for this observation.

For the earlier span \(16384\le B\le24976\) use the actual \(J\),
then the exact uniform cap \(J<2^{24976}\) implied by its
displacement. The pinned averaged completion uses
\[
 {\cal D}(J)=\sum_{gd\mid J}\frac{\tau(d)^2}{(gd)^{3/4}},
 \qquad \sigma_{-1}(J)\le{\cal D}(J).
\]
At \(p^e\parallel J\) its factor is
\(\sum_{i+j\le e}(j+1)^2p^{-3(i+j)/4}\).
Extending the nonnegative double sum gives
\(f(x)=(1+x)/(1-x)^4\) with \(x=p^{-3/4}\). The function
\(f\) is increasing on \(0\le x<1\). Any supported prime list
for such a \(J\) fits the first 2,008 primes, with each
ordered member at least its corresponding initial prime.
The primorial through 17467 is below \(2^{24976}\); adjoining
17471 exceeds it. For \(M=2^{32}\) and each initial prime
use \(x<(1+\lfloor (M^4/p^3)^{1/4}\rfloor)/M\).
The replay verifies adjacent fourth powers and the exact
rational product. The result is \({\cal D}(J)<2^{57}\)
for every chart, independently of repeated prime exponents.

The pinned leading raw completion and wedge costs depend
linearly on the regular sector/class multiplier. Section 2
replaces \(2^{19}\) by \(2^{18}\) in those stages, so the two
coefficients \(2^{50}\) and \(2^{31}\) in the class-onset proof
become \(2^{49}\) and \(2^{30}\). Keep the old totient, tie,
exception and availability caps. Using the physical \(W\ge U/2\)
and score absolute bound 4, and summing the ordered unequal
label pairs with denominator \(N^2\), gives the two-sided
normalized analytic allowance
\[
 2^{53}(B+9)^5 2^{-B/16}{\cal D}_*
       +2^{53}(B+9)2^{-B/6},\qquad {\cal D}_*=2^{57}.
\]
On this entire span \(B+9<2^{15}\), so the first term is
bounded by \(2^{-839}\) and the second by \(2^{-2662}\).
Their sum is below \(2^{-838}\). The conductor cap is
what opens the earlier span. The parity count separately
improves the leading coefficient by two, and the exact
joint key lemma eliminates specific pairs completely.
The first and repeat lattice charges are still below
their original \(2^{-80}\) caps throughout this span.

## 4. Adjacent tests and retained floors

The endpoint ledger uses the predecessor's conservative
\(2^{-80}\) allowance for each of the three analytic terms.
All other carried charges, first moments, score, and the
joint prefix numerator are held fixed. The only rounding
of the latter is the predecessor's directed rational upper
decimal endpoint. Inside the \(q=14\) block, each second
charge is a sum or maximum of nonnegative inverse-power
terms or fixed constants. Each first lower bound increases
and its upper bound decreases with \(B\). The bound
\(r_*\) on the ratio of the actual weighted to unweighted
first moments increases, since the directed deficit in
\(1-\Delta/m_0^-\) decreases and \(m_0^-\) increases.
The comparison lower margin
\(D_{\rm lo}-Z_{\rm hi}\max(0,1-r_*^2)\) therefore increases,
and so does the direct support lower bound. The repeat
coefficient is constant in this block. Each cut uses its
own actual upper endpoint and derives its own \(B\).
At \(B\ge24977\) use the pinned half-lines.

The strict comparison envelope changes sign at
\(17667,17668\), from at most \(-8.140739664\cdot10^{-9}\)
to at least \(2.29812579\cdot10^{-10}\).
The direct room at 86.8% changes sign at \(21245,21246\),
from at most \(-1.194867593\cdot10^{-9}\) to at least
\(6.047452124\cdot10^{-9}\). These signs concern the
directed ledger. At \(B=21246\) the true finite quotient
comparison already has lower margin
\(2.0520348408318\cdot10^{-5}\).

| Real-\(X\) threshold | Support within class 8 exceeds |
|---:|---:|
| \(2^{17668}\) | 85.37681836% |
| \(2^{21246}\) | 86.80023171% |
| \(2^{24977}\) | 87.57666436% |
| \(2^{50772}\) | 89.00191780% |
| \(2^{55669}\) | 89.08913625% |
| \(2^{116355}\) | 89.51562092% |
| \(2^{182299}\) | 89.74272762% |

Both cuts have strict actual finite quotient improvement on
these ranges. The support percentages refer to their literal
class-8 integer census. All conclusions are class-specific.
