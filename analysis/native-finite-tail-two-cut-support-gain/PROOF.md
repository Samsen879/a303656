# Native divisor-tail bound and finite support comparison for class 8

The frozen score is evaluated on the two original cuts
\((0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\)
at \(X=2^{2048}+3/4\). Write \(W=U-L\), and let \(N\) count the
original exponent labels \(\lambda=(c,d)\) of
\(s_\lambda=3^c+5^d\le U\). Their original phase \(x(\lambda)\)
is determined by \(c\bmod4,d\bmod2\); the two labels of shift \(28\)
remain separate. Let \(r(k)\) be the canonical two-square count,
\(r(0)=1\) and \(r(k)=0\) for \(k<0\), and use
\[
 A(n)=\frac1N\sum_\lambda r(n-s_\lambda),\qquad
 A_v(n)=\frac1N\sum_\lambda v_{x(\lambda)}r(n-s_\lambda).
\]
Here \(v\) is the pinned positive rational weight vector.
The three scores are
\[
 S_D(x,y)=1-v_xv_y,\quad S_Z(x,y)=-1,\quad
 S_V(x,y)=-v_xv_y=S_D(x,y)+S_Z(x,y).
\]
They give the square drop, the negative unweighted second moment,
and the negative weighted second moment. Every class moment here
is divided by the full physical denominator \(W\).

This certificate uses the pinned unequal-shift expansion and the
unchanged prefix at \(R=4096\). A tail term with divisor \(r>R\)
has a positive coefficient \(a_r=c_\tau/r\) and nonnegative
kernel \(K_\tau(s,t)\) depending on its type and actual endpoint
residues modulo 120. Its type \(\tau=(b,i,k)\) has
\(b=0,4\), \(i=0,2\), \(k=0,2\), recording
\(v_2(r)=0\) or at least 4,
\(v_3(r)=0\) or at least 2, and
\(v_5(r)=0\) or at least 2, respectively.
Use \(c_\tau=1/16\) for \(b=0\) and \(3/8\) otherwise.
The adverse kernel \(L_\tau\) is \((-SK_\tau)_+\);
compatibility conditions from the pinned expansion apply.
When bounding this nonnegative loss, the exact integer
availability divided by \(W\) is at most 1. Equal numerical
shifts are excluded from the divisor expansion and are charged
in the physical repeat allowance.

## Exact types and productive native fibers up to \(T\)

Set \(T=2^{62}\); this balances the linear-in-\(\log T\)
near charge with the \(T^{-1/2}\) far charge at the stated cuts.
For each \(\tau\) put \(f=2^b3^i5^k\), and let \(B\) be the
product of the primes among \(2,3,5\) whose type entry is zero.
The divisors of this exact type are \(r=fq\) with \((q,B)=1\).
Put \(\delta_B=\prod_{p\mid B}(1-1/p)\). Inclusion-exclusion
gives, at real \(x\),
\[
 \#\{1\le q\le x:(q,B)=1\}
   =\delta_B x+O_\mathrm{abs}(2^{\omega(B)}),
\]
where the notation means absolute discrepancy at most the
displayed number. Partial summation on \((R/f,T/f]\) gives
the explicit harmonic cap
\[
 \mathcal H_\tau
 =\frac{\delta_B}{f}\frac7{10}(62-12)
   +\frac{2^{1+\omega(B)}}R
 \ \ge\sum_{\substack{R<r\le T\\\mathrm{type}(r)=\tau}}\frac1r .
\]
The endpoint and integral errors sum to at most
\(2\cdot2^{\omega(B)}/(R/f)\) before division by \(f\).
The logarithm bound uses \(\log 2 < 7/10\), since the first
four terms of the exponential at \(7/10\) already exceed 2.

Call a label nontransient if both exponents are positive.
For a fixed target shift \(t\) and a type-\(\tau\) modulus,
any matching first label has \(s\equiv t\bmod f\).
For a residue \(z\bmod f\), put \(E_{\rm all}(z)\) equal to
the number of \(d\)-fibers containing a label of that residue,
divided by \(N\). Put \(E_{\rm good}(z)\) for the same
quantity using only nontransient labels, and \(E_x(z)\) when
the nontransient label is also required to have phase \(x\).
These are integer fiber counts with the full native denominator.
The union of fibers is counted once for \(E_{\rm good}\).

Write \(\ell=\operatorname{ord}_{r/3^{v_3(r)}}(3)\), with order
one at modulus one. On any \(d\)-fiber the congruence
\(3^c+5^d\equiv t\bmod r\) restricts \(c\) to at most one
class modulo \(\ell\), by first projecting off the 3-part.
The number of solutions in an interval of \(c\)'s is at
most the length divided by \(\ell\) plus one. Only a
productive forced-residue fiber needs the plus one.
On a fixed phase, the step-4 progression in \(c\) costs
at most four times its length divided by \(\ell\), plus
the same one. Thus the total nontransient collision mass
is at most \(1/\ell+E_{\rm good}(z)\), and its phase-\(x\)
mass is at most \(4f_x/\ell+E_x(z)\), where \(f_x\) is
the exact finite nontransient phase mass divided by \(N\).
For all labels the total mass is at most
\(1/\ell+E_{\rm all}(z)\).

For a nontransient target phase \(y\), use the inherited
top-three loss entries \(L_1,L_2,L_3\), with \(a_1,a_2\)
the phases of the first two, found using the actual score.
The elementary shared-cap inequality, for phase masses
\(q_x\) of total at most \(Q\) and individual caps \(C_x\), is
\[
 \sum_x L_xq_x\le L_3 Q+(L_1-L_3)C_{a_1}+(L_2-L_3)C_{a_2}.
\]
Indeed every coefficient below \(L_3\) can be charged at
\(L_3\) in the common total term.
The finite completion charge at residue \(z=t\bmod f\) is
therefore
\[
 L_3 E_{\rm good}(z)+(L_1-L_3)E_{a_1}(z)
                         +(L_2-L_3)E_{a_2}(z).
\]
Average it over the actual nontransient target counts.
For target transient endpoints use the actual residue and
original phase. Their maximum loss toward any eligible
endpoint, in each of the two orders, is multiplied by
\(E_{\rm all}(z)\); then sum over their finite masses.
This gives \(H_\tau(S)\), the finite harmonic coefficient.
Counting both orders in this transient bound can charge
a pair of transients twice, which is safe for the upper bound.

Only the terms multiplied by \(1/\ell\) remain. Use the
inherited decomposition \(f_x\le 1/8+(f_x-1/8)_+\);
the common total gives the old limiting top-two
coefficient and the surplus, while the transient
maximum gives the old order correction. In detail the
limiting contribution of one target phase is
\((L_1+L_2)/16\).
The surplus is the sum over \(y\) of
\((f_y-1/8)_+(L_1+L_2)/2\) and
\(4f_y\sum_{a\in\{a_1,a_2\}}(L_a-L_3)(f_a-1/8)_+\),
plus the transient maxima times their masses.
This is precisely the pinned order part for this score.
The order envelopes, grouped by \((b,i)\), are still used
with the larger of the two \(5\)-type coefficients and cover
the entire allowed range. Using them on this truncated
nonnegative part is safe. Denote the limiting piece by
\(\Lambda(S)\) and the finite order correction by \(O(S)\).
The near harmonic contribution is bounded separately by
\(\sum_\tau c_\tau H_\tau(S)\mathcal H_\tau\).

To produce the finite fiber counts, record actual shift
residues modulo \(3600=\operatorname{lcm}(120,16,9,25)\).
For each \(d\) walk its eligible prefix of \(c\)'s and
insert the resulting \((x,s\bmod3600)\) into that fiber's
set. In each \(f\)-projection take unions for the total caps
and phase-specific sets for the tag caps. Exact multiplicities
of labels, including both labels of equal shifts, go separately
into the endpoint histograms. No limiting joint law is used
for these corrections. As a native negative control, shifts
\(28\) and \(628=3+5^4\) have the same phase and actual mark
modulo 120 but do not collide modulo 16. The shift \(268=3^5+25\)
does collide with \(28\) modulo 16. The corresponding adverse
type-\((4,0,0)\) kernel on these phase marks is positive.

## Reciprocal-divisor bound for \(r>T\)

For a nonzero native gap \(h=|s-t|\le2^{2049}\) and \(r>T\),
\[
 \frac1r\le T^{-1/2}r^{-1/2}.
\]
For the primes outside \(2,3,5\),
\[
 \prod_{\substack{p\mid h\\p\ge7}}(1-p^{-1/2})^{-1}<715000.
\]
In fact among those primes the product of the first 230
is at most \(2^{2049}\) and becomes larger on adjoining 1481.
The \(j\)-th smallest prime of any support is at least the
\(j\)-th prime in this list, and the individual factors
decrease as the prime increases. The replay multiplies the
full rational upper product using, for \(M=2^{32}\),
\[
 p^{-1/2}<
 \frac{1+\lfloor\sqrt{M^2/p}\rfloor}{M}.
\]
It verifies the adjacent squares and tests the prime list
by trial division. This is a finite gap bound.

For the special primes \(p=2,3,5\), a zero type entry selects
only their exponent 0, contributing a factor 1. A positive
entry \(e_0\) allows exponents at least \(e_0\), with total mass
at most \(p^{-e_0/2}/(1-p^{-1/2})\). Write \(G_\tau\) for
the product of those special factors, using the same directed
root bounds. In addition any pair that can contribute to this
type must collide modulo its forced factor \(f\). Let
\[
 C_\tau(S)=N^{-2}\sum_{\lambda,\nu:\ s_\lambda\equiv s_\nu\ (f)}
             L_\tau(s_\lambda,s_\nu).
\]
The marks in this product are actual finite label counts,
including their phases, from the histograms above.
The majorant is applied to unequal gaps. Adding equal numerical
shifts only to the nonnegative averaging factor \(C_\tau(S)\)
can increase that cap. The large tail allowance is at most
\[
 715000\,T^{-1/2}\sum_\tau c_\tau G_\tau C_\tau(S).
\]
The code uses the smaller directed rational product that it
computes before comparing with 715000. Unlike an unweighted
divisor-count bound, this price includes exact type factors,
actual forced residue compatibility and the signed support
of the kernel.

## The actual finite weighted comparators

Write \(P_D,P_Z\) for the pinned, directed lower finite prefix
endpoints for the two scores. The direct negative weighted
score has prefix at least \(P_D+P_Z\) by linearity.
Use the direct physical diagonal allowance for \(S_V\);
this is the grouped allowance from the exact label
multiplicities in the diagonal proof. The analytic unequal-shift
budget for \(S_Z\) is at most three times the pinned square-drop
budget, since the signed-square-drop absolute mass exceeds
\(1/3\), while that of \(S_Z\) is 1.
For \(S_V\) the analogous factor is at most \(3\max(v)^2\).
These ratios apply to the same uniform per-pair cap and leave
\(W,N\) unchanged.

Let \(B_{v,0}\) be the sum of the negated finite prefix lower
endpoint, the limiting order term \(\Lambda(S_V)\), the direct
weighted repeat budget, and the weighted analytic budget.
Then
\[
 B_v=B_{v,0}+O(S_V)+H_{\mathrm{near}}(S_V)+H_{\mathrm{far}}(S_V)
\]
is a finite upper bound for the weighted second moment.
The replay also forms \(D_{\mathrm{lo}}\) and \(Z_{\mathrm{hi}}\)
directly with the \(D,Z\) prefix, repeat and analytic allowances
and their own tail bounds. A legacy unweighted asymptotic cap
is not used as a finite upper bound for \(Z\).

The positive weight vector ensures that \(A_v>0\) and \(A>0\)
have the same support. The weighted first-moment interval
\([m_v^-,m_v^+]\), and the unweighted interval
\([m_0^-,m_0^+]\), use the exact physical endpoint counts
and the pinned first-moment lattice allowance. For each
actual residue and phase, the norm count main length at a
cutoff \(C\) is \(C n_C-\sum_{s\le C}s\). Subtract at the
two fixed cuts and use the residue circle density with
canonical angular factor \(\pi/8\). The two-cut error
uses the same pinned bound proportional to
\(2\cdot60^2\rho_{\max}(\lceil\sqrt U\rceil/3+12)\max v/W\).
In the unweighted case use weights 1.

Two distinct tests are certified.

- For actual finite moments, the weighted Cauchy–Schwarz quotient
  exceeds the unweighted quotient if
  \(D>Z(1-(m_v/m_0)^2)\).
  The replay proves this on each cut using the sufficient
  inequality
  \(D_{\mathrm{lo}}>Z_{\mathrm{hi}}\max(0,1-(m_v^-/m_0^+)^2)\).
  A positive drop with different first moments does not alone
  suffice. The rational example \(Z=1/10,\ D=1/100,\ m_v=9/100,\
  m_0=1/10\) tests that failure.
- The previous coarse asymptotic class comparator is
  \(m_\infty^2/U_J\) on the full denominator,
  with \(U_J=0.002315202\) and \(m_\infty=7\pi/3840\).
  Compare the finite lower support bound \((m_v^-)^2/B_v\)
  to its upper-directed version \((m_\infty^+)^2/U_J\).
  In moment units the available room for the extra tail is
  \(U_J(m_v^-/m_\infty^+)^2-B_{v,0}\); subtract the three
  finite tail pieces to get the residual. The resulting lower
  bound within the class uses \(W/\#\{n\in(L,U]:n\equiv8\bmod60\}\)
  exactly. The stronger published comparator with denominator
  \(U_J-0.000031255556441\) is checked separately.

The replay reports the actual first moments, the limiting,
finite-order, harmonic and far tail pieces for all three
scores, and the prefix, physical repeat and analytic costs.
Both original finite cuts clear the coarse comparator and
the finite relative-quotient test. The stronger published
square-drop floor remains above these certified lower bounds.
These results concern two specified cuts at one fixed \(X\).
They leave a uniform finite onset open.

## Ledger on the two cuts

The table follows the direct negative weighted score. First moments
are enclosed intervals. The prefix is used as its exact directed
lower endpoint. Tail, repeat and analytic quantities are upper
allowances. Rounded table entries are directed as indicated.

| Weighted route item | Initial cut | Dyadic cut |
|---|---:|---:|
| First moment \(m_v\) | \([0.00571570301475968,0.00571570301475969]\) | \([0.00573029918824558,0.00573029918824559]\) |
| Signed finite prefix lower endpoint | \(-0.00200738920650780\) | \(-0.00201713603441640\) |
| Limiting signed order allowance | \(<0.000249609694\) | \(<0.000249609694\) |
| Finite order correction | \(<1.175170\cdot10^{-6}\) | \(<1.175166\cdot10^{-6}\) |
| Typed native harmonic allowance | \(<3.941472\cdot10^{-5}\) | \(<3.941456\cdot10^{-5}\) |
| Far reciprocal-divisor allowance | \(<2.040544\cdot10^{-6}\) | \(<2.040538\cdot10^{-6}\) |
| Direct weighted repeat allowance | \(\le2.67619406488\cdot10^{-6}\) | \(\le2.68458198015\cdot10^{-6}\) |
| Weighted unequal-shift analytic allowance | \(<9.135\cdot10^{-14}\) | \(<3.605\cdot10^{-13}\) |
| Total weighted second moment cap | \(<0.00230230552524768\) | \(<0.00231206056666986\) |
| Room left versus the coarse comparator, in moment units | \(>3.88308114\cdot10^{-6}\) | \(>5.92169294\cdot10^{-6}\) |
| Certified lower support within class 8 | \(>85.13881566\%\) | \(>85.21315382\%\) |

The new extra tail is below \(6.436\cdot10^{-6}\) for the square drop
and \(4.264\cdot10^{-5}\) for the direct weighted moment on both cuts.
The replay compares each to its own prior finite tail allowance.
It records the full denominator as well as the actual within-class
denominator. The coarse comparator corresponds to about \(84.99546\%\)
within the class at these cuts. The stronger published comparator
corresponds to about \(86.15862\%\).

## Controls and offline replay

The replay directly sums exact harmonic types on small
intervals. It checks the positive native mod-141941
collision from shifts \(8,567772\) with physical
availability, and compares an explicit finite sum of
unequal-divisor tails beyond 64 to the far formula.
It also checks the positive mod-16 mark examples and both
original phase labels of shift \(28\).
The full finite proof uses power rows and moderate residue
histograms only, with exact rational arithmetic.

Run **python3 -B verify.py** with Python 3.10 or later
and compare with **ROOT_REPLAY.txt**. The parent replay
pins used for the prefix, physical repeat and analytic
numbers are listed in **SOURCES.md**.
