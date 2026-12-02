# Retain a collision fibre on the weighted prefix deviations

Use the frozen positive label weights \(v_x\), the original
exponents \((c,d)\) with shift \(3^c+5^d\), and class \(8\bmod60\).
The literal cuts are \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
For each \((L,U]\), set \(W=U-L\), let \(N\) count every eligible
label, and take \(B=\lfloor\log_2 U\rfloor\). Original tags are
retained, including the two tags of shift 28. This calculation
changes only the direct weighted prefix's degrees two through
four. It carries the signed comparison, typed harmonic tail,
first moments, analytic allowance, repeats, and all later floors.

## 1. A deviation on one collision fibre

Fix a prefix divisor \(r\), and let \(M=\operatorname{lcm}(120,r)\).
On an axis of base \(b=3\) or \(5\), write \(h,p\) for its head and
period at \(M\), and \(h_r,\ell\) for its head and period at \(r\).
The state at exponent \(e\) keeps both its actual mark and its
label phase. The periods carry the base-3 phase modulo 4
and the base-5 phase modulo 2 because 5 and 3 divide M. Let \(\nu\) be its uniform law over the \(p\) stable
states, and let \(\mu_n\) be the actual raw exponent law on
\(0,\ldots,n-1\), compressed by the head and ordered cycle.
Here \(n=1+\lfloor\log_b U\rfloor\), so all relevant heads
are complete in the claimed range. Write \(\Delta=\mu_n-\nu\).

Put \(j=(n-h)\bmod p\). Each head state has deviation \(1/n\).
Each stable state's deviation is
\[
 \frac1n\left({\bf1}_{h\le e<h+j}-\frac{h+j}{p}\right).
\]
The absolute value times \(n\) is at most \((p+h-1)/p\)
since \(h\ge1\). The stable projection of the \(p\) states to
\(r\) has exactly \(p/\ell\) preimages of any attained residue.
Thus the absolute deviation mass over a single projected residue
\(z\) obeys
\[
 \sum_{e:\ b^e\equiv z\ (r)}|\Delta(e)|
   \le \frac{T_b(r)}{n},\qquad
 T_b(r)=
 \begin{cases}
   \max\{1,(p+h-1)/\ell\},&h_r>0,\\
   1+(p+h-1)/\ell,&h_r=0.
 \end{cases}
\]
When \(h_r>0\), \(h=h_r\), and the \(h\) head states have
distinct \(b\)-adic valuations below \(h_r\). They cannot lie on
the stable projected residues of valuation at least \(h_r\).
When \(h_r=0\), \(h=1\) and the exponent-zero head can project
onto a stable residue. The additive head contribution is then
necessary. The stable law itself has mass at most \(1/\ell\)
on any such fibre.

This argument extends to any eventually periodic axis and
any congruence fixing one projected coordinate given the others.
For a general projection, the number of head preimages can
replace the head count one in this bound. Use absolute masses
on the unreduced states. A signed sum after projection can
cancel even when the actual local kernel does not.

## 2. Condition on one axis in every tensor term

The raw pair contraction at \(r\) is a four-factor expectation
with axes \((3,5,3,5)\). Its integrand is the weighted local
kernel with the indicator
\(3^c+5^d\equiv3^e+5^g\pmod r\).
The local kernel is nonnegative and at most \(2\max_x v_x^2\)
after weighting. Expand each \(\mu\) as \(\nu+\Delta\).
For a term using the deviation axes indexed by \(I\), fixing
the other three exponents forces one allowable projected
residue on whichever axis is chosen for conditioning.

The pinned \(\ell^1\) bound for a deviation axis is
\(\|\Delta_i\|_1\le G_i/B\), with
\(G_i=2\beta_i(h_i+p_i/4)\),
\(\beta_3=5/3,\ \beta_5=5/2\).
Indeed the head contributes at most \(2h_i/n_i\) and the
ordered remainder contributes at most \(p_i/(2n_i)\).
The length inequalities \(n_i^{-1}\le\beta_i/B\) hold at the
stated scales. Put \(F_i=\beta_iT_{b_i}(r)\).
After the common kernel bound, the coefficient of \(B^{-|I|}\)
can be taken to be
\[
 \min\left\{
 \frac{\prod_{i\in I}G_i}{\max_{j\notin I}\ell_j},
 \quad
 \min_{j\in I} F_j \prod_{i\in I\setminus\{j\}}G_i
 \right\}.
\]
Use 1 as the denominator in the first entry if all four axes
are deviations. The first entry is the inherited conditioning
on a stable axis. The second instead integrates a chosen
deviation axis on its required residue using Section 1, and
uses absolute total mass on all other deviation axes. This
also applies to all-four-deviation terms. The choice is made
separately for every divisor and every subset.

Sum the directed coefficients with the original weights
\(a_r>0\) through \(r=4096\). No divisor family is added. This
replaces the degree-two, three and four coefficients; the
exact inherited linear payment is kept. All new coefficients
are nonnegative. The triangle inequality costs no signed
cancellation on the weighted kernel.

## 3. Physical support and what the controls exclude

The finite prefix energy uses the actual integer
availability for an unequal pair of shifts \(s,t\):
\[
 \frac{(U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+}{W}.
\]
On the nonnegative weighted kernel this factor is bounded
by one, and the eligible square can be included in the raw
rectangle. Normalizing that rectangle introduces only the
pinned factor \((1+5/B)^2\). All label pairs retain their
original multiplicity. Numerical repeats retain the separate
allowance. Thus if \(A_k\) and \(A'_k\) denote old and new
coefficients for \(k=2,3,4\), the direct prefix saving is
exactly the following difference of upper allowances:
\[
 (1+5/B)^2\,2\max_x v_x^2
    \sum_{k=2}^4 \frac{A_k-A'_k}{B^k}.
\]
The factor on the limiting energy itself is unchanged. This
cost can be subtracted from the old second upper bound with
every first and comparison term carried.

A native countercontrol uses base 5, \(r=7\), \(M=840\)
and \(n=6\). The only two deviation atoms over residue 1
are \(+1/6\) at exponent 0 and \(-1/6\) at exponent 6.
Their signed projection is zero, but their absolute mass is
\(1/3\). With source exponent \(c=1\) and target shift 32,
the two source marks modulo 120 are 4 and 28. Their local
kernel numerators are 8 and 18. The resulting signed
contraction is nonzero with a common positive weight,
so replacing the fibre charge by the absolute value of the
projected signed sum would fail. A companion nonunit control
uses the distinct base-3 head residues 1 and 3 modulo 9.

The replay checks every tensor subset of degrees two
through four at several small native divisors on each of
\((0,180]\) and \((180,361]\). Quartic terms are genuinely
nonzero there. It also checks the inherited retained-square
comparison, the end singleton and both tags of shift 28.

## 4. Uniformity of the new range

The preceding joint-pair certificate supplies the analytic
allowance on \(16384\le B\le24976\) and the coarser signed
comparison. Use the new prefix on that span. Its directed
second costs are polynomials in \(1/B\) with nonnegative
coefficients or constant allowances, including the new
raw-prefix coefficients and retention. The other finite
charges and the increasing first lower bound are carried
on the same \(q=14\) block. Thus the new direct support
lower bound is nondecreasing there. At \(B\ge24977\) its
comparison and stronger support floors are inherited.
Each original cut retains its own \(W,N,U\) and \(B\)
through this bridge. The support fraction is relative to
the actual class-8 integers in that cut.


## 5. Directed results

At the old joint passing bit length \(B=21246\), the
direct prefix was the largest finite direct second-moment
charge. It was in
\([0.000037064599679572,0.000037064599679573]\),
followed by the typed harmonic allowance in
\([0.000036240169816347,0.000036240169816348]\).
For comparison in the same second-budget units, the weighted
first-moment cost is at most 0.000001670528923923. This uses
60 times the difference of the squares of the limiting first
upper bound and the finite first lower bound, divided by
the target 0.868 and the pinned census factor \(1+2^{-40}\).
The new prefix charge including its retained-mass
correction is in
\([0.000010381957053456,0.000010381957053457]\).
The typed harmonic charge is carried exactly.

| Tensor degree | Old coefficient, approximately | New coefficient, approximately | Strictly improved divisor-subsets |
|---:|---:|---:|---:|
| 2 | \(1001.687570874\) | \(522.500552190\) | 453 |
| 3 | \(709359.058878295\) | \(637159.024516013\) | 908 |
| 4 | \(9.731047045663\cdot10^{11}\) | \(1.300243665214\cdot10^9\) | 1505 |

At \(B=17668\), even the fourth-degree-only substitution
gives directed direct-support room above
\(7.824691880505\cdot10^{-6}\) against the 86.8% target.
Applying the new coefficients at all three degrees yields
the following exact directed bounds.

| \(B\) | Direct support lower, rounded down | Comparison margin interval |
|---:|---:|---:|
| 16384 | 87.15493516% | \([-0.000012690241353022,-0.000012690241353021]\) |
| 17667 | 87.37463324% | \([-0.000000008140739665,-0.000000008140739664]\) |
| 17668 | 87.37479070% | \([0.000000000229812579,0.000000000229812580]\) |

The direct support bound therefore exceeds 87.15493516%
on both original cuts for every real \(X\ge2^{16384}\).
Both cuts have support exceeding 87.37479070% and strict
finite weighted quotient improvement for every real
\(X\ge2^{17668}\). The adjacent failure at \(B=17667\)
is a failure of the carried comparison lower-bound
envelope. The classification and normalization stay
fixed. The independently pinned later floors from
\(2^{24977},2^{50772},2^{55669},2^{116355},2^{182299}\)
remain 87.57666436%, 89.00191780%, 89.08913625%,
89.51562092% and 89.74272762%, respectively, all strict
on their respective intervals.
