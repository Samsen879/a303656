# Clipped first-moment geometry on the original class-8 cuts

Use the same frozen positive phase weights \(v_x<2\) and original
labels \((c,d)\), with \(s=3^c+5^d\), as in the
[pinned signed-endpoint proof](sources/SIGNED_ENDPOINT_PROOF.md).
The class is \(8\bmod60\). The physical cuts are
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), each with exact width
\(W=U-L\). All eligible labels \(s\le U\) are counted with
multiplicity \(N\). They keep their genuine preperiod marks and
original tags, including tags 28 and 52 at numerical shift 28.
Only the direct weighted first-moment lower bound is tightened.
The finite weighted-versus-unweighted comparison, weighted second
moment and Rankin split use the pinned calculations.

## 1. A clipping inequality for the literal availability

Let \(g_\lambda\ge0\) be a weight for each label in any finite
raw set \(\mathcal R\), \(|\mathcal R|=M\), with nonnegative shifts. Let
\(\mathcal E=\{\lambda\in\mathcal R:0\le s_\lambda\le U\}\)
have \(N>0\) labels. On an arbitrary integer cut
\(0\le L<U\), the first-moment smooth availability is
\[
 A_{L,U}(s)=\frac{(U-s)_+-(L-s)_+}{W}.
\]
For eligible \(s\) it is \(1-(s-L)_+/W\). The exact inequality
\((s-L)_+/W\le s/U\) follows from \(sL\le UL\) if \(s>L\),
and is immediate otherwise. Thus
\[
 \begin{split}
 \frac1N\sum_{\mathcal E}g_\lambda A_{L,U}(s_\lambda)
 &\ge \frac1N\sum_{\mathcal E}g_\lambda(1-s_\lambda/U)\\
 &\ge \frac1M\sum_{\mathcal R}g_\lambda(1-s_\lambda/U)_+\\
 &\ge \frac1M\sum_{\mathcal R}g_\lambda(1-s_\lambda/U).
 \end{split}
\]
The middle step uses \(N\le M\) and a nonnegative numerator.
The last step replaces the clipped term by its affine lower
bound, including all deleted terms. This pays deletion and
availability together, keeping the literal \(W\) on the
left. On the initial cut the first step is equality.

The sign condition in the middle step matters. Take \(U=2\)
with one eligible label \(s=1\) carrying \(g=-1\) and another
label \(s=3\) carrying \(g=0\). The eligible initial average
is \(-1/2\) and the raw affine average is \(-1/4\).
The claimed lower bound would fail with this signed weight.

## 2. The raw geometric cost with the true phase cycles

Put \(B=\lfloor\log_2 U\rfloor\),
\(C=\lfloor\log_3 U\rfloor,\ D=\lfloor\log_5 U\rfloor\).
Use \(\mathcal R=[0,C]\times[0,D]\) on the original labels and
\(M=(C+1)(D+1)\). The nonnegative density is
\[
 g(c,d)=v_{x(c,d)}\rho(8-3^c-5^d),
\]
where \(\rho\) is the fraction of coordinate residues modulo
60 with the given squared norm. After the true head \(c=0\)
there is a period of 4, and after the head \(d=0\) a period
of 2. All fifteen representative entries use the actual
mark. The limiting cycle mean is \(f=7/480\). The signed
raw linear and product lower allowances from the pinned
phase proof still apply. The second term in the raw affine
average is the raw weighted shift sum divided by \(U\).

For each fixed \(c\), let \(r_c\) be the average of \(g(c,d)\)
on the two positive \(d\)-cycle states. Let \(e_3\) be the
maximum positive head-plus-remainder numerator across all
five \(c\)-records and both \(d\)-remainders. Then the actual
finite average in \(d\) is at most \(r_c+e_3/(D+1)\), including
the preperiod of the other axis. The shift sum in the
\(3\)-coordinate satisfies
\[
 \frac{\sum_{c,d}3^c g(c,d)}{UM}
 \le\frac1{C+1}\left[
     T_3+\frac{r_0}{U}+\frac{3e_3}{2(D+1)}
   \right],
 \quad
 T_3=\max_{t\bmod4}\frac{\sum_{j=0}^3 3^{-j}r_{t-j}}
                                    {1-3^{-4}}.
\]
In \(T_3\), the subscript is read on the four positive cycle
states. To see the bound, extract \(3^C/U\le1\) from the
sum over \(c\ge1\) at its exact terminal phase. Extend the
remaining nonnegative geometric series by full backwards
periods. The \(c=0\) term contributes \(r_0/U\); the
opposing remainder cost uses \(\sum_{c=0}^C3^c/U\le3/2\).
The same argument for base 5 gives \(T_5\) with period 2,
column means, head term and \(5e_5/4\).

The two base head terms together cost at most \(4/U\)
because \(g<2\). At the present scales they are at most
\(2^{-80}\). The inherited estimates \(C\ge3B/5,\ D\ge2B/5\)
then give the following combined cost for the raw affine
subtraction:
\[
 \frac{(5/3)T_3+(5/2)T_5}{B}
 +\frac{25}{6B^2}\left(\tfrac32e_3+\tfrac54e_5\right)
 +2^{-80}.
\]
The terminal constants use maxima over distinct ordered
phase rotations. Replacing these by the overall cycle
average is unsafe. With base 3 and a two-state profile
\((1,0)\), the maximum is \(9/8\), whereas multiplying
the cycle average by \(3/2\) gives \(3/4\).

Together with the raw signed lower errors this bounds the
smooth first moment with \(W\) and \(N\) exactly as on the
original cut. Multiply \(f\) by the pinned lower angle for
\(\pi/8\), the nonnegative losses by its upper angle, and
include the pinned \(2^{-80}\) first lattice remainder.
The literal zero atoms and lattice endpoints are already
covered by that remainder. The replay uses the maximum of
this lower estimate and the old directed bound.

The native controls use \(X=723/4\) with literal cuts
\((0,180]\) and \((180,361]\). They compute each affine
and clipped term directly, retain both labels of shift 28,
check the strict dyadic inequality, and test the two finite
geometric coordinate sums with actual head and cycle
lengths. The signed and phase-average counterexamples above
are tested separately.

## 3. Exact support and comparison under the carried tails

The physical weighted second upper bound \(V_{\rm hi}\)
is the same as in the pinned signed-endpoint proof.
In particular on \(18\le q\le20\) the split is still
\(2^{255}\) with far sum \(2^{-27}\), and all direct
projected-prefix, repeat, order and analytic allowances
use the same coefficients. Write \(m_*^-\) for the new
first lower. The exact class count is at most \(W/60+1\).
With \(W\ge U/2\) the directed support bound is
\[
 60(m_*^-)^2\big/[(1+2^{-40})V_{\rm hi}].
\]
The signed endpoint comparator still evaluates the original
finite quotient with its own pinned first ratio.
Its directed margin is byte-for-byte the same at the
checked bit lengths. This isolates the effect of changing
the direct support numerator.

All new first losses are nonnegative inverse powers of \(B\)
and fixed tiny constants. Their maximum lower bound with
the old one is nondecreasing. The second upper bound is
nonincreasing inside each block as in the pinned proof.
The replay tests adjacent integers inside \(q=18\), then
checks each later block start before the pinned higher
ranges. Each physical cut uses its own upper endpoint.
For real \(X\ge2^{B_*}\) both literal upper endpoints are
at least \(2^{B_*}\). Immediately below that value the
initial cut has \(B=B_*-1\).

A second diagnostic keeps the limiting weighted second
cap and the typed near allowance at the \(q=18\) floor,
waives every other finite second charge, and grants the
direct first moment its pinned upper value. Failure even
in this diagnostic measures the current near-tail
obstruction to lowering the certificate through a first
lower improvement alone. It concerns the directed
budget at that floor.

## 4. Directed results

The exact terminal profile upper values are
\(T_3<0.031897437185226792\) and \(T_5<0.024396393870820995\).
At the new passing bit length the direct first lower increases
by more than \(2.23885999717\cdot10^{-7}\).
The old support room at this same bit length is between
\(-1.77248418432\cdot10^{-7}\) and
\(-1.77248418431\cdot10^{-7}\).

| \(B\) | Directed weighted room at 86.8% | Directed finite comparison margin |
|---:|---:|---:|
| 378559 | \([-4.662240,-4.662239]\,10^{-12}\) | \([1.6239384554543,1.6239384554544]\,10^{-5}\) |
| 378560 | \([2.166137,2.166138]\,10^{-12}\) | \([1.6239424296217,1.6239424296218]\,10^{-5}\) |

The support lower bracket at \(B=378560\) is
\([0.868000000829389952,0.868000000829389953]\).
The near harmonic charge at the passing bit length is at most
\(2.021791577121\cdot10^{-6}\), about 82% of the finite
second-moment allowances. The next charges are the prefix
\(2.99205373569\cdot10^{-7}\) and signed order surplus
\(1.20296678743\cdot10^{-7}\). At the \(q=18\) floor
\(B=262144\), the near term alone is approximately
\(2.92011490571\cdot10^{-6}\). Even granting the certified first
upper and charging only the near allowance on top of the
limiting second cap leaves room in
\([-0.000000077988723528,-0.000000077988723527]\).
The full improved ledger at that floor is short by
\(1.15477767835\cdot10^{-6}\).

The exact first joint certificate with these bounds is for
every real \(X\ge2^{378560}\). Both original integer cuts
have **more than 86.8% witness support within \(8\bmod60\)**
and their actual finite weighted quotients strictly exceed
their unweighted quotients. The adjacent failure describes the
fixed envelope. The checks recover the previous support
threshold \(404539/404540\) under the old numerator and
confirm that the direct weighted second charges and finite
comparison are unchanged.

