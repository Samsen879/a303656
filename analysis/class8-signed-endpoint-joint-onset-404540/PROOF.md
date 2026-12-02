# Signed endpoint restriction for the class-8 finite comparison

Use the frozen positive phase score of the
[projected-prefix proof](sources/PROJECTED_PROOF.md), the class
\(8\bmod60\), and the original literal cuts
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
The denominator is the exact integer width \(W=U-L\).
The \(N\) eligible labels \((c,d)\) have shifts \(s=3^c+5^d\le U\).
All genuine preperiod marks and original tags are kept, including
the two tags 28 and 52 of numerical shift 28, and the actual shift 6
with tag 86. The direct positive weighted-energy and support
calculation is exactly the pinned one.

## 1. Restrict a signed quadratic kernel by its adverse parts

Let \(\mu\) be the raw rectangle law, \(\nu\) its conditioning on
eligibility \(E\), and \(\kappa=\mu(E)=N/M\), where \(M\) is the
actual raw rectangle label count. For the signed mixed score
\(S_{xy}=1-v_xv_y\), let \(F_r\) denote its exact divisor-\(r\)
kernel with the collision indicator, before the positive scalar
weight \(a_r\). Its positive and negative parts are \(F_r^+\)
and \(F_r^-\), both nonnegative. The kernel is symmetric on
the original labelled even shifts. The exact identity is
\[
 \int F_r A\,d\nu^2
 =\kappa^{-2}\left[
      \int F_r\,d\mu^2-\int(1-{\bf1}_{E^2}A)F_r\,d\mu^2\right] .
\]
Here \(A={\bf1}_{s\ne t}A_{\rm int}\) on eligible pairs. At
\(z=\max(s,t)\) the integer multiplier is
\[
 A_{\rm int}=\frac{(U-z+1)_+-(L-z+1)_+}{W}.
\]
It is between zero and one, including the single integer at
\(z=U\). Its deficiency is at most \(z/U\). Indeed the
deficiency is \((z-1-L)_+/W\), and
\((y-L)_+/W\le y/U\) for \(0\le y\le U\) with \(y=z-1\).
The smooth-to-integer difference remains inside the inherited
analytic budget. Equal numerical shifts also retain their
separate physical repeat term.

Suppose \(P_r,N_r\) bound the raw opposing row of the positive
and negative kernels, uniformly in the fixed labelled endpoint.
In the exact identity, expansion of the normalization on the
first term costs at most \((\kappa^{-2}-1)N_r\), since the raw
signed contraction is at least \(-N_r\). The deleted endpoint
loss uses only the positive term, and by the union bound it
costs at most \(2(1-\kappa)P_r\) before normalization.
On the eligible square, \(z/U\le(s+t)/U\). The integer
availability loss is thus at most
\(2\kappa\overline s P_r/U\) before normalization, where
\(\overline s\) is the actual eligible mean shift.
The equal-shift subtraction after normalization costs at most
\(2S_+Q_{\rm eq}/N^2\), with \(S_+=\max_{x,y}(S_{xy})_+\)
and \(Q_{\rm eq}\) the actual ordered equal-shift count.

Use \(B=\lfloor\log_2 U\rfloor\).
The native estimates give \(\kappa^{-1}\le1+5/B\)
and \(Q_{\rm eq}/N^2\le8/B^2\).
The geometric sums give
\[
 \frac{\overline s}{U}\le
 \frac{\tfrac32(D+1)+\tfrac54(C+1)}{N}\le \frac6B
\]
with \(C=\lfloor\log_3 U\rfloor,\ D=\lfloor\log_5 U\rfloor\).
For the last inequality use \(N\ge CD\), \(C\ge3B/5\),
\(D\ge2B/5\); the resulting bound is
\(45/(8B)+275/(24B^2)\le6/B\) for \(B\ge40\).
These bounds give the three directed mixed prefix costs
\[
 ((1+5/B)^2-1)N_r,\qquad
 (1+5/B)^2\frac{22}{B}P_r,\qquad
 \frac{16 S_+}{B^2}.
\]
The replay splits \(22=10+12\) to show deletion and
availability individually.

This is a signed identity and separate adverse estimates.
For a two-label uniform law retaining only one label,
set the kernel to \(-1\) on that square and zero elsewhere.
The retained contraction is \(-1\), whereas the raw contraction
is \(-1/4\). Dropping the negative normalization term fails.
Putting \(+1\) on the deleted square makes the total raw
contraction zero while the retained contraction is still
negative. This also rules out a positive-kernel restriction
applied to the signed contraction.

## 2. Bound the positive and negative rows with marked projections

For a fixed modulus \(r\), let \(\pi\) be the opposing label law
formed by the two complete cycles modulo
\(\operatorname{lcm}(120,r)\). Its tags \(y\) have mass \(1/8\).
For \(b=3,5\) let \(\ell_b\) be the eventual projected period
modulo \(r\). After fixing the opposing phase, the base-3
projected orbit has length \(\ell_3/\gcd(4,\ell_3)\) and
base 5 has length \(\ell_5/\gcd(2,\ell_5)\). Each is uniform.
Indeed the joint periods are multiples of the projected
period and the phase period, and a fixed exponent residue
modulo 4 or 2 covers each compatible projected exponent
equally. Conditional on the phase and either opposing axis,
the collision fixes one projected value of the other axis.
Therefore for any fixed target residue the opposing joint
phase-and-collision mass is at most
\[
 m_r=\min\left\{\frac{\gcd(4,\ell_3)}{8\ell_3},
                 \frac{\gcd(2,\ell_5)}{8\ell_5}\right\}.
\]
This is one conditional projection bound for each available
axis and takes their minimum.

For each divisor type and each possible fixed endpoint record
\((x,s\bmod120)\), take the actual signed kernel row against
the eight opposing complete-phase records. The kernel entries
include the type compatibility indicator. Multiply the maximum
row sum of the positive or negative parts by \(m_r\).
The finite raw opposing law has total variation from \(\pi\)
at most \((G_3+G_5)/(2B)\), where the \(G_i\) are the exact
clock costs from the pinned expansion, including preperiods.
Since either sign part lies between 0 and \(2S_\pm\),
add \(S_\pm(G_3+G_5)/B\) to the corresponding cycle cap.
These are \(P_r,N_r\). The verifier sums them with the original
\(a_r\) through 4096. There are fifteen actual candidate
records before merging identical records, from representative
\(0\le c\le4,\ 0\le d\le2\).
The native tests compare the exact signed raw and physical
prefix contractions on \((0,180]\) and \((180,361]\),
including actual marks, the literal \(W\), and repeats.

The raw signed linear coefficient remains the pinned projected
row-range bound. Its higher remainder is the pinned
projected-prefix bound. Only the former generic mixed removal
and availability estimates are replaced. The unchanged
sign-negative direct weighted and unweighted energy terms
retain their pinned treatment.

## 3. Couple the first moments before taking the ratio

Write \(m_0,m_v\) for the actual finite first moments with
unweighted and weighted counts and denominator \(W\). In their
difference use one actual marked label table
\[
 g(c,d)=(1-v_{x(c,d)})\rho(8-3^c-5^d),
\]
where \(\rho\) is the norm residue fraction modulo 60.
Its complete-cycle mean is exactly zero by the pinned centering.
With the genuine preperiod and terminal remainder, each axis
law has the form \(\nu+\Delta/n\), as in the phase proof.
The verifier maximizes the signed linear and product numerators
of the full raw rectangle table, using the \(5\)-by-\(3\)
records. The deletion term is bounded by \(5\,\mathrm{osc}(g)/B\).
The first-moment smooth availability deficiency coincides with
\((s-L)_+/W\le s/U\). For an upper bound on \(m_0-m_v\)
only the negative part of \(g\) enters this cost. The two
geometric sums with its actual conditional cycle row means
and largest genuine preperiod-plus-remainder excess give the
same geometric formula as the pinned positive first moment.
The directed upper angle for \(\pi/8\) and two carried
first lattice remainders give \(\Delta^+\ge0\), an upper
bound on the finite difference. It retains the correlation
between tag and actual mark.

If \(m_0^->0\) is the pinned unweighted first lower bound,
\[
 \frac{m_v}{m_0}\ge1-\frac{\Delta^+}{m_0^-}.
\]
Use the maximum of this ratio bound and the inherited bound
\(m_v^-/m_0^+\). Let it be \(r_*\).
With \(D_{\rm lo}\le Z-V\) and \(Z_{\rm hi}\ge Z\), where
\(Z,V\) are the actual unweighted and weighted second moments,
it suffices to prove
\[
 D_{\rm lo}-Z_{\rm hi}\max(0,1-r_*^2)>0.
\]
The exact criterion follows by cross multiplication of the two
finite quotients \(m_v^2/V\) and \(m_0^2/Z\).
The native replay computes both true quotients by canonical
square counting and checks the equivalent inequality.

## 4. Lower bit-length validation and the two-cut range

For isolated comparison diagnostics the fixed divisor split
and projected-prefix coefficients can also be evaluated at
\(q=17\), \(2^{17}\le B<2^{18}\). The same gap cap holds and
all arithmetic label inequalities hold at \(B\ge40\).
Using \(\lceil(B+1)^{1/4}\rceil\le32\) and
\(B+9<2^{19}\), the first term in the inherited unequal-shift
analytic allowance has positive exponent contribution
at most \(54+5\cdot19+104\cdot32=3477\le B/32\),
in addition to its \(-B/16\) exponent. The other positive
contribution \(53+19\) is also at most \(B/32\).
Thus both terms are at most \(2^{-B/32}\) and their sum is
below \(2^{-80}\). The first and repeat lattice terms are as
before and below \(2^{-80}\). At \(q\ge18\) the pinned proof
applies. The repeat factor still uses \(1+\lfloor q/2\rfloor\)
on each block.

Inside each block every new error above is a polynomial in
\(1/B\) with nonnegative coefficients, or a sum of such
polynomials. The negative availability table maxima are
fixed constants. Both directed ratio bounds increase, the
upper unweighted second decreases, and the drop lower
increases. Hence the comparison improves monotonically
within each block. The replay checks all later block starts
and uses the inherited positive higher ranges.
The projected absolute support calculation remains exact,
including its adjacent controls at \(B=404539,404540\).
Each cut selects its own literal \(U\) and bit length.
A real threshold \(X\ge2^{B_*}\) implies the required
bit length on both cuts. Immediately below it the initial
cut has \(B=B_*-1\).

## 5. Directed finite results

At the former support-only boundary \(B=404540\), the old
generic mixed deletion and availability allowances were about
\(2.57733421\cdot10^{-5}\) and \(1.56284625\cdot10^{-5}\).
The new positive-row bounds reduce them to less than
\(2.83989052\cdot10^{-8}\) and \(3.40786863\cdot10^{-8}\).
The separate negative normalization charge is below
\(5.46084564\cdot10^{-8}\). The retained raw signed linear
charge is at most \(1.349068735038\cdot10^{-5}\), and its
projected higher part at most \(1.5838529868\cdot10^{-8}\).
The coupled first difference upper is less than
\(8.388882129\cdot10^{-8}\).

At this same integer, the old comparison margin was
\(-2.4439986471667\cdot10^{-5}\) to directed precision.
Coupling only the first moments leaves it near
\(-2.4079264058951\cdot10^{-5}\).
The signed endpoint restriction alone raises it above
\(1.6844732080562\cdot10^{-5}\). Using both raises it to the
bracket \([0.000017205454493277,0.000017205454493278]\).
This isolates the gain from the signed restriction.

The exact adjacent controls are as follows.

| \(B\) | Directed comparison margin | Directed room at 86.8% |
|---:|---:|---:|
| 182298 | \([-1.07071196,-1.07071195]\,10^{-10}\) | \([-3.192055222690,-3.192055222689]\,10^{-6}\) |
| 182299 | \([6.5214903,6.5214904]\,10^{-11}\) | \([-3.192022871328,-3.192022871327]\,10^{-6}\) |
| 404539 | \([1.7205419702893,1.7205419702894]\,10^{-5}\) | \([-4.747649,-4.747648]\,10^{-12}\) |
| 404540 | \([1.7205454493277,1.7205454493278]\,10^{-5}\) | \([1.631716,1.631717]\,10^{-12}\) |

The comparison alone holds on the two-cut half-line
\(X\ge2^{182299}\) in this envelope. The joint support and
comparison certificate holds for every real \(X\ge2^{404540}\).
It proves more than **86.8% witness support within \(8\bmod60\)**
and strict improvement of the actual finite weighted quotient
on each original integer cut. The adjacent negative tests describe
the respective limits of this fixed certificate.

