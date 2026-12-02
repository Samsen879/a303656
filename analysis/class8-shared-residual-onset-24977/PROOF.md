# Shared exponent remainders in the signed class-8 prefix

Use the frozen positive weights, the original labels \((c,d)\) of
\(3^c+5^d\), and represented integers congruent to 8 modulo 60. For
each of the two cuts take its literal \((L,U]=(0,\lfloor X\rfloor]\)
or \((\lfloor X\rfloor,\lfloor2X\rfloor]\), with denominator
\(W=U-L\), eligible-label count \(N\), and
\(B=\lfloor\log_2 U\rfloor\). The comparison is between the
two finite Cauchy–Schwarz quotients computed from the weighted
and unweighted witness counts for this same cut. The direct
weighted support calculation is separate. In the small native
controls the representation count is
\(r(k)=\#\{(a,b)\in\mathbb Z^2:0\le a\le b,\ a^2+b^2=k\}\),
including \(r(0)=1\). The positive score keeps the same
support as the unweighted sum of these counts. The support
percentage uses the number of actual class-8 integers in the
cut, at most \(W/60+1\). For either cut \(W\ge U/2\), so the
pinned multiplier \(60/(1+2^{-40})\) applies to the support
quotient normalized by \(W\).

The common-order result and its later support floors are pinned.
The sole change to its comparison coefficients is the raw linear
prefix for \(1<r\le4096\). The head and ordered remainder of each
clock are evaluated against the frozen signed kernel before any
adverse maximum. The existing exact \(r=1\) payment, higher product
terms, signed endpoint restriction and normalization, physical repeat
terms, both first moment bounds, and three far and near tail charges
are carried.

## 1. Ordered conditional remainders

At each supported divisor \(r\), let \(a_r>0\) be its original
divisor weight and let \(M=\operatorname{lcm}(120,r)\).
A nonzero weight already requires \(v_2(r)=0\) or \(v_2(r)\ge4\).
Also discard \(v_3(r)=1\) or \(v_5(r)=1\), as in the original
divisor expansion. For an axis of base \(b=3\) or \(5\) let
\(G_{b,r}(e)\) be the conditional mean on this axis at exponent
\(e\) of the signed kernel
\[
 (1-v_xv_y)K_\tau(8;s\bmod120,t\bmod120)\mathbf1_{r\mid s-t}.
\]
Here \(x,y\) are the original tags, \(s,t\) are the two numeric
shifts, and the other three exponent axes each have their
uniform complete cycle distribution at \(M\). Incompatible
entries have kernel zero. Conditional means keep the actual
mark of the conditioned source even if its label tag differs
from its mark. The kernel is symmetric in the two shifts:
for the dyadic factor the mark differences modulo 4 or 8
determine which case applies, and the selected residues are
unchanged on interchange. The two odd local factors are also
symmetric. The frozen score is symmetric and this proves the
same conditional row for the other label orientation.

Write \(h,p\) for the genuine head length and cycle period
of the axis, and \(\mu=p^{-1}\sum_{e=h}^{h+p-1}G_{b,r}(e)\).
The exact adverse one-axis numerator, for the full rectangle
endpoint of exponent length \(n=1+\lfloor\log_b U\rfloor\),
is
\[
 n\mu-\sum_{e=0}^{n-1}G_{b,r}(e)
   =(h+j)\mu-\sum_{e=0}^{h+j-1}G_{b,r}(e),
 \qquad j=(n-h)\bmod p .
\]
Full cycles cancel in this identity. At the scales used below
\(n\ge h\) for every clock in the finite prefix. In particular
\(h_b\le \max(v_b(120),\lfloor\log_b4096\rfloor)\), while
\(n_3\ge3B/5\) and \(n_5\ge2B/5\).
The corresponding mixed comparison loss is this signed
quantity divided by \(n\) and multiplied by \(a_r\). The
coefficient doubles for the two label orientations.

## 2. An exact shared-residue bound

For each axis encode the directed loss at index
\(u=(h+j)\bmod p=n\bmod p\). Add arrays with the same
\(p\) entry by entry to obtain \(H_p(u)\). For any positive
integer \(m\) and all actual common lengths \(n\),
\[
 \sum_p H_p(n\bmod p)\le
 \max_{z\bmod m}\sum_p\max_{u\bmod p:\,
    u\equiv z\ (\bmod\gcd(p,m))}H_p(u).
\]
The proof takes \(z=n\bmod m\) in every term, with no
sign assumption on any individual row or loss. This also shows
the bound is no higher than maximizing separately over periods,
which is no higher than maximizing separately over divisors.
The replay uses \(m=120\). Separate treatment of the two
bases avoids imposing an unproved relation on their lengths.
After summing signed losses, replace a negative upper cap by
zero. The resulting nonnegative caps can be divided by \(n_b\) and bounded using the two elementary
length lower bounds. The resulting combined coefficient is
\(10/3\) times the base-3 cap plus \(5\) times the base-5
cap, divided by \(B\).

## 3. Directed computation and controls

Use the pinned joint counter at each \(r\) for the two
integrated target axes. It counts residues modulo \(r\)
jointly with the true stable tag. The extra modulus 8 has
period at most 2 in both bases. It does not extend the
cycles already carrying tags at modulus 15, whose respective
lengths are divisible by 4 and 2. On the source side the
integrated base-5 axis is grouped by its exponent modulo 2,
or the integrated base-3 axis by its exponent modulo 4.
Within each such group its mark modulo 120 is constant.
Therefore the row over sum residues is correlated exactly
with the source-axis histogram. The conditioned axis is
enumerated starting at exponent zero, including its actual
mark at each head exponent.

For integer signed entries \(A_t\) and nonnegative counts
\(B_t\), the packed integer product of coefficient arrays
\(A_t-\min A\) and \(B_{-t\bmod r}\) gives the desired
cyclic correlation after reducing coefficient indices modulo
\(r\) and restoring \(\min A\sum_t B_t\).
Its radix is a power of 256 strictly larger than
\(\max_t(A_t-\min A)\sum_t B_t\), so coefficient
digits cannot carry into one another. All divisions and
comparisons used for the allowance are directed rational
arithmetic.

For speed the exact signed score \(S\) is replaced by
\(\widehat S=\lfloor2^{32}S\rfloor/2^{32}\).
The kernel is nonnegative and at most 2. Thus the true
mean and the true rows each lie between their rounded
counterpart and that counterpart plus \(2/2^{32}\).
A directed upper loss is
\[
 (h+j)\widehat\mu-\sum_{e<h+j}\widehat G(e)
     +2(h+j)/2^{32}.
\]
This uses the lower row value in the subtracted sum and the
upper mean in the positive term. After multiplication by
\(a_r\) each entry is rounded upward to a multiple of
\(2^{-44}\). Signed terms can still be negative when
the arrays are added.

The replay contrasts per-divisor, same-period and shared-residue
bounds. It independently computes conditional numerators by
literal loops on both cuts at \(X=723/4\), checks the one
integer available at the top endpoint, and reconstructs a
strict shared-period conflict using the original unrounded
rational weight. The fixture includes the actual mark 6 with
tag 86. Neither cut identifies the two labels of shift 28,
whose tags are 28 and 52. The independent quotient control
directly builds both weighted and unweighted original witness
counts at this same small \(X\). The weighted minus unweighted
quotient is positive on \((0,180]\) and negative on \((180,361]\).
Those signs exhibit why a common small scaled window or
an unqualified all-scales comparison would be invalid.

## 4. Uniform finite pricing

The packed contraction is applied only to the raw rectangle
linear comparison term. The other terms restore normalized
eligibility and the exact physical factor
\[
 \frac{(U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+}{W}
\]
on unequal shifts. Equal shifts remain in the existing
repeat budget. In particular the nonnegative retained-square
argument for the direct weighted second moment is never
applied to the signed score.

The next analytic block can be used without changing the
absolute unequal-shift allowance \(2^{-80}\) for
\(24977\le B<32768\). The inherited two contributions are
\[
 2^{54}(B+9)^5 2^{-B/16+104\lceil(B+1)^{1/4}\rceil},
 \qquad 2^{53}(B+9)2^{-B/6}.
\]
For \(24977\le B\le28560\) the ceiling is at most 13 and
\(B+9<2^{15}\). The first term is at most
\(2^{1481-B/16}\le2^{-80-1/16}\).
The second is below \(2^{-85}\). The rational check
\((32/31)^{16}<2\) pays their sum below \(2^{-80}\).
For \(28561\le B<32768\) the ceiling is at most 14,
\(B+9<2^{16}\), and the first term is below
\(2^{1590-B/16}\le2^{-81}\).
The first and repeat lattice terms
\(2^{19}2^{-B/2}\) and \(2^{29}2^{-B/6}\) are each
below \(2^{-80}\) at the start. The inherited geometric,
phase and integral endpoint inequalities already hold for
these \(B\). The carried far-tail cap proved for gaps
below \(2^{2^{21}}\) remains valid on this earlier block.
The exponent-1481 upper payment at \(B=24976\) spends
the full unequal-shift allowance on its first term alone.
This identifies the adjacent boundary of this displayed
coarse analytic payment.

Within each fixed dyadic \(B\) block the retained corrections
have nonnegative inverse-power coefficients. The repeat terms
use their block constant \(1+\lfloor q/2\rfloor\) for
\(q=\lfloor\log_2 B\rfloor\). Each directed second charge
decreases and each first lower bound increases as \(B\)
increases in its block. The comparator uses
\(D_{\rm lo}-Z_{\rm hi}\max(0,1-r_*^2)\), with the same
directed actual first-moment ratio bound \(r_*\).
A decreasing first deficit and increasing positive denominator
in that ratio preserve the monotonicity. At block boundaries
the replay checks the new minimum and uses the pinned higher
half-lines. Each physical upper endpoint sets its own bit
length. Thus for any real \(X\ge2^{24977}\) both cuts are
within the priced range. The claim is local to class 8, with
the full physical denominator and the unchanged frozen score.


## 5. Exact ablation and finite result

The replay uses all 1505 active divisors in \(1<r\le4096\).
There are 590 distinct base-3 periods and 684 distinct
base-5 periods. The following are outward intervals for the
coefficient of \(1/B\).

| Treatment of the signed \(r>1\) linear prefix | Directed interval |
|---|---:|
| Pinned undirected clock bound | \([2.415175853341965674,2.415175853341965675]\) |
| Exact ordered remainder by divisor, separate maxima | \([0.000266773777942338,0.000266773777942339]\) |
| Add remainders at each common period, then maximize | \([0.000152537908491012,0.000152537908491013]\) |
| Also impose a common exponent-length residue modulo 120 | \([0.000018649700450623,0.000018649700450624]\) |

For the unrounded native pair \(r=7,13\) the base-3 cycle
period is 12 in both cases. The maximizing \(n\bmod12\)
sets are \(\{2,6,10\}\) and \(\{4\}\). The gain from aligning
the pair is in
\([0.000000295143606235,0.000000295143606236]\)
before axis scaling. The full improvement is mainly from
evaluating the signed rows before maximizing. Aligning the
periods and the common residue gives a further strict saving.

At the old passing width \(B=50772\) the old \(r>1\) payment
was approximately \(4.7569051\cdot10^{-5}\).
The new payment there is below \(3.68\cdot10^{-10}\).
At the first newly priced \(B=24977\) the exact comparison
margin from the old ledger is in
\([-0.000065686313985256,-0.000065686313985255]\).
The new margin is in
\([0.000031008933788356,0.000031008933788357]\).
The first and direct weighted second budgets are numerically
identical between the two ledgers at each tested endpoint.
The direct support calculation already clears the target at
the new start. The finite quotient comparison was the
binding constraint on the joint claim.

For each real \(X\) at or above the indicated threshold,
both literal cuts have strict weighted-versus-unweighted
finite quotient improvement and the displayed support
fraction among their class-8 integers.

| Threshold | Support exceeds |
|---:|---:|
| \(2^{24977}\) | 87.57666436% |
| \(2^{50772}\) | 89.00191780% |
| \(2^{55669}\) | 89.08913625% |
| \(2^{116355}\) | 89.51562092% |
| \(2^{182299}\) | 89.74272762% |

The original comparison sign change at \(B=50771,50772\)
is reproduced before inserting the new prefix payment.
The earlier endpoint \(B=24976\) marks the boundary of
the coarse analytic allowance checked in Section 4.
The certificate does not establish an optimal onset.
