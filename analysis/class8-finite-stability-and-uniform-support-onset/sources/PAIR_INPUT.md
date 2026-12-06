# Effective unequal-shift error on the original A303656 integer cuts

Fix \(X\) and use \((L,U]=(0,\lfloor X\rfloor]\) or
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with physical width \(W=U-L>0\).
For each eligible original label \(\lambda=(c,d)\) put \(s_\lambda=3^c+5^d\). Let
\(r(k)=\#\{(x,y)\in\mathbb Z^2:0\le x\le y,\ x^2+y^2=k\}\), including \(r(0)=1\).
Write \(r(k)=0\) for \(k<0\). Two ordered labels with unequal shifts give numerical
shifts \(s<t\) and even gap \(h=t-s\). Sorting the two shifts leaves both label
orders in the sum. In particular, both labels of shift \(28\) stay present.

Let \(C_I(s,t;j)\) be the sum of \(r(n-s)r(n-t)\) over \(L<n\le U,\ n\equiv j\bmod60\).
Define the exact availability \(D_I(t)=(U-t+1)_+-(L-t+1)_+\) and
\(Z=1+(U-t)_++h\). The coefficient \(F_{60}(s,t,j)\) is the pinned coefficient in
the included mod-60 proof. For \(0<\epsilon\le1\) the ledger below proves

\[
 |C_I(s,t;j)-D_I(t)F_{60}(s,t,j)|\le C_\epsilon\,Z^{15/16+\epsilon}.
\]

An explicit, deliberately coarse choice, independent of the gap valuations and the
residue, is
\[
\begin{gathered}
 b=\lceil4/\epsilon\rceil,\quad A_\epsilon=(2b)^{2^b},\quad
 R_\epsilon=5+194400(1+4/\epsilon)^2 A_\epsilon^2,\quad L_* =8\cdot16\cdot2880,\\
 C_\epsilon=
 16\left[L_*(660R_\epsilon A_\epsilon^2+1452A_\epsilon)+32A_\epsilon\right]
 +8+A_\epsilon.
\end{gathered}
\]
The individually factored bounds below avoid this divisor envelope.
The subtraction, coefficient and constants all apply on the stated cuts, with no
short-gap restriction. For \(t>U\) the pair count and its integer main term are zero.
The accompanying code computes the factored ledger for tractable finite pairs.

## 1. Exact components and cutoffs

Use the pinned norm-doubling bijection \(r(2k)=r(k)\). For \(v_2(h)=1\), use the
direct mod-60 odd-matrix count. For \(v_2(h)\ge2\), let \(P_k\) be the portion with
\(2^k\mid n-t\) and odd modulus \(15\). The exact class counts for the offsets
\(j-t\bmod4=0,1,2,3\) are \(P_2,P_0-P_1,P_1-P_2,0\), respectively. The cuts for
\(P_k\) are \((L-t)/2^k,(U-t)/2^k\), with shifts \(-h/2^k,0\) and represented residue
\(2^{-k}(j-t)\bmod15\). If the new gap is odd, double both norms, cut endpoints and
residue. At the doubled even gap, a contributing pair cannot have both norms odd
since odd represented norms are \(1\bmod4\). Thus doubling is onto. This produces
at most two signed even-gap components \((s',t',L',U',j',m)\), with \(m=15\) or the
direct \(m=60\). No endpoint is rounded in these reductions.

In a nonempty component \(U'\ge t'\) put \(H=(t'-s')/2>0\). For a canonical vector
pair \(u,v\), its difference and sum have either both coordinates even or both odd.
The precise charts, with \(M=(a,b;c,d)\), are
\[
\begin{array}{c|c|c|c|c}
 &u-v&u+v&J=\det M&\|M\|_F^2\\\hline
 E&(2a,2b)&(2d,-2c)&H/2& n-s'-H\\
 O&(a+b,a-b)&(d-c,d+c)&H&2(n-s'-H).
\end{array}
\]
Chart \(E\) exists only for even \(H\). In \(O\) the rows have one odd entry each,
with the same support when \(H\) is even and opposite support when \(H\) is odd.
Use the upper radius \(T^2=\kappa(U'-t'+H)\), with \(\kappa=1,2\) in \(E,O\).
Use \(\ell=1+\mathbf1_{L'\ge t'}\) for the number of prefixes. A prefix with upper
endpoint below \(t'\) is empty. At a prefix ending exactly at \(t'\) the zero atom
is still tested as an integer point.

Use up to eight signed row and column sectors to move the unique maximum to
a positive top-left pivot \(a=gA\), with \(b=gB\), \(\gcd(A,B)=1\) and
\(\delta=J/g=Ad-Bc\). The admissible \(g\)'s divide \(J\) and are odd in \(O\).
Each class of \((A,B;c,d)\) modulo \(15\) has nonzero top row at each prime and
prescribed determinant. There are \(p(p^2-1)\) choices at prime \(p\)
regardless of \(\delta\bmod p\), hence at most \(D_{15}=2880\) joint classes per \(g\)
and sector. Use at most \(D_c=16D_{15}\) for the refined mod-60 chart \(O\) and
\(D_c=D_{15}\) otherwise. The factor \(L_c=8D_c\) bounds the entire regular
sector and class sum without assuming which sectors attain the wedges.

## 2. Factored absolute ledger

In normalized signed coordinates \(x=b/a,\ y=c/a\), put \(d/a=xy+J/a^2\).
The regular pivots have \(A>1\). At each such pivot the wedge-cover proof gives
disjoint inner and outer covers made of at most \(K+B_K\) rectangles, with area
gap at most \(G_K\), where
\[
 B_K=\min(K^2,100K+64),\qquad G_K=4B_K/K^2.
\]
The graph-completion bound is for the stated individual rectangle endpoints.
Write \(D=\gcd(A,15)\), \(E=15/D\). The conductor \(Q\) is \(DA\) for \(E\)
or an odd pivot in \(O\), \(2DA\) for an even pivot in unrefined \(O\), and \(4DA\)
for an even pivot in refined \(O\). The prescribed unit pin has modulus \(D\)
or \(4D\) in the last case. With the multiplier \(k\) of the completed graph,
\[
 e\le60,\quad A\le Q\le60A,\quad
 \gcd(A,k)=\gcd(A,J/g),\quad \gcd(k,Q)\le (Q/A)\gcd(A,J/g).
\]
These relations retain degenerate multipliers, including a zero multiplier modulo \(Q\).
The explicit per-rectangle bound, including real endpoint replacement, is
\[
 E_{\rm rect}(g,A)=5g+3240g\,\tau(Q)^2(1+\log Q)^2
                        A^{3/4}\gcd(A,J/g)^{1/4}.
\]
Summing this over \(2\le A\le T/g\), then over \(g\), and multiplying by
\(\ell L_c(K+B_K)\) pays every regular rectangle completion.
Alternatively use \(E_{\rm rect}\le R_\epsilon g A^{3/4+\epsilon}\gcd(A,J/g)^{1/4}\)
from the completion pin. Inserting
\(\gcd(A,\delta)^{1/4}\le\sum_{d\mid A,\ d\mid\delta}d^{1/4}\) and bounding the
number of multiples by \(T/(gd)\) gives the explicit total
\[
 \ell L_c(K+B_K)R_\epsilon T^{7/4+\epsilon}
 \sum_{g\mid J}g^{-3/4-\epsilon}\sum_{d\mid J/g}d^{-3/4}.
\]
For this upper bound one can keep all divisors, also in \(O\). The factored
calculator restricts to admissible divisors, uses \(1+\operatorname{bitlen}Q\)
for the logarithmic factor, and rounds the fourth root upward.

The regular density per unit area in each prescribed class is
\[
 P_g\varphi(q),\qquad P_g=\frac{g\gamma\theta}{E^2D\varphi(D)}.
\]
Here \(\gamma=1\) in \(E\) and \(1/4\) in \(O\). The extra factor \(\theta=1/4\)
is used only in refined \(O\), otherwise \(\theta=1\).
The function \(\varphi(q)\) is \(\varphi(A)\) in \(E\) and \(\varphi(2A)\) in \(O\).
In \(O\), \(P_g\le g/4\); in \(E\), \(P_g\le g\).
Thus \(P_g\varphi(q)\le gA\) in both. Using
\(\sum_{A\le T/g}gA\le T^2/g\), the entire geometric bracketing charge is
\[
 \ell L_c G_K T^2\sum_g 1/g.
\]
The signed sum for the physical interval can be taken after charging both prefixes.

For a prefix let \(f(a)\) be the area of the exact wedge region in \((x,y)\).
For an interval subtract the lower area from the upper. The result lies in
\([0,4]\) and has variation at most \(8\) for a prefix and \(16\) for a difference.
The totient proof gives prefix discrepancy \(B_1(u)=u(2H_{\lfloor u\rfloor}+1)\)
for both totient arguments, with \(H_0=0\), because \(\varphi(1)=\varphi(2)=1\).
Abel summation, with the exact pointwise endpoint values for the discrete part,
costs at most
\[
 L_c c_I\sum_g g B_1(T/g), \qquad c_I=12\ (\ell=1),\quad 20\ (\ell=2).
\]
Keep every admissible \(g\) here, including \(g>T\). Such a divisor has no lattice
pivot but has a contribution to the smooth main coefficient. The subunit
totient bound still holds at \(T/g<1\). The calculator rounds \(T\) upward in
the discrete sums and in \(B_1\).

Averaging the full totient prefix temporarily includes \(A=1\).
The exact separate allowance for deleting that arithmetic density is
\(32\gamma\sum_{g\le T}g\), over admissible divisors of \(J\). This is across
sectors and uses the sum of the actual mod-15 and mod-4 class factors from the
boundary pin. It is charged once. The omitted actual records, across both
charts of the component, have cap
\[
 \mathbf1_{L'<t'\le U',\ t'\equiv j'\ (m)}
       \bigl(1+\lfloor\sqrt{(t'-s')/2}\rfloor\bigr)
 +\operatorname{pp}(H)+\operatorname{pp}(t'-s'),
\]
where \(\operatorname{pp}(a)=\#\{d\mid a:d^2<a\}\).
The first term is the zero-vector tie, the second pays the nonzero diagonal
records, and the third pays the nonzero axis records. All counted occurrences
are canonical, and a tie is paid once across the sectors.
After summing the used components with absolute errors, add the availability
charge \(F_{60}(s,t,j)\mathbf1_{L<t\le U}\). This follows by comparing
\(D_I(t)\) with \((U-t)_+-(L-t)_+\).

## 3. Identification of the smooth term

Here are the geometric normalization and local mass checks that close the
ledger. They also ensure there is no additional area-to-main-term discrepancy.

First, the real linear map from \(M\) to \((u,v)\) has absolute Jacobian 4 in \(E\)
and 1 in \(O\). On level \(z=\det M>0\), put \(m_0=\|v\|^2\). The relation
\(\|u\|^2-\|v\|^2=4z\) in \(E\) and \(2z\) in \(O\) gives squared-radius
Jacobian 4 and 2, respectively. After integration over each canonical angle
of length \(\pi/4\), the polar measure in the two squared radii is
\(\pi^2/64\) times Lebesgue measure. The cutoff leaves intervals for \(m_0\) of
length \((T^2-2z)_+\) in \(E\) and \((T^2-2z)_+/2\) in \(O\).
Thus the slab density for the two wedges in either chart is
\[
 \frac{\pi^2}{64}(T^2-2z)_+.
\]

For the identity at the actual prescribed determinant \(J>0\), the
positive-pivot substitution \(M=(a,ax;ay,axy+z/a)\) has absolute
Jacobian \(a\) in \((a,x,y,z)\). For \(z\) close to \(J\),
\(a^2\ge z/2\ge J/4\) on the largest-entry sector, while \(a\le T\)
and \(|x|,|y|\le1\). At fixed \(z=J\), each wedge, norm-cut and maximum-tie
boundary in this chart is contained in the zero set of a nonzero polynomial
after clearing \(a^2\). For a wedge form
\(\alpha+\beta x+\gamma y+\delta(xy+J/a^2)\), a nonzero original linear form
makes this polynomial nonzero. The squared-norm equation and the max-entry
equations have nonzero coefficients of their squared or product terms.
These zero sets have Lebesgue measure zero by one-variable polynomial root
bounds and Fubini. Dominated convergence now makes the sum of sector
integrals \(\sum\int a f(a)\,da\) continuous at \(J\); almost-everywhere
equality from the change of variables extends to \(J\). This proves the
identity for the exact real cut, including a cut where the available length
vanishes. Subtract the two area integrals for two prefixes.

Next, use the totient input's linear leading density \(\alpha\) for the
weight \(\varphi(FA)\) in its residue. On division by \(E^2D\varphi(D)\),
the result is \(1/(\zeta(2)D_{15})\) in \(E\) and
\(4/(3\zeta(2)D_{15})\) in \(O\). Refinement divides the latter by 4
from the \(A\bmod4\) progression and another 4 from \(\theta\).
Changing the reduced pivot \(A\) to \(a=gA\) then yields the factor
\(1/g\) after the \(g\) in \(P_g\).

For each \(p=3,5\) let \(e=v_p(J)=v_p(t'-s')\).
Write \(i=v_p(g)\). For \(i=0\) every actual nonzero top row with
correct determinant admits one reduced row. For \(0<i<e\), an
actual zero top row and nonzero bottom row admit \(p-1\) reduced
nonzero tops proportional to the bottom, and the zero matrix admits
\(p^2-1\) reduced tops. At \(i=e>0\), a nonzero bottom admits \(p\)
reduced tops with the prescribed nonzero determinant, while a zero bottom
admits none. This description does not depend on the unit part of \(g\).
Consequently each compatible nonzero actual class has weight one after summing
\(p^{-i}\), since \((p-1)\sum_{i=1}^{e-1}p^{-i}+p^{1-e}=1\) for a zero
top and nonzero bottom. The zero matrix, when available, has weight
\((p^2-1)\sum_{i=1}^{e-1}p^{-i}\). The number of actual classes with the
two norm residues is \(N_p(j'-s')N_p(j'-t')\), using the invertible
chart map modulo \(p\). Thus the local factor is
\[
 W_p(s',t',j')=
 \frac{N_p(j'-s')N_p(j'-t')+
    \mathbf1_{j'\equiv s'\equiv t'\ (p)}
      \left[-1+(p^2-1)\sum_{i=1}^{e-1}p^{-i}\right]}{p(p^2-1)}.
\]
Here \(N_p(x)=4\) for nonzero \(x\), \(N_3(0)=1\), and \(N_5(0)=9\).
Its sum over \(j'\bmod p\) is \(\sum_{i=0}^{e}p^{-i}\), since for every
prescribed reduced determinant there are \(p(p^2-1)\) reduced classes.
The classes at \(3,5\) and the valuations of divisors factor by CRT and the
unique divisor factorization; the unit-independence checked above is needed
for this step.

For the additional mod-4 refinement \(J=H\) is odd. Fix \(g\) and the
odd class. In each row-support pattern of the reduced matrix there are eight
mod-4 classes. The two even entries have two independent choices each; one
odd entry has two choices and the other is forced. Exactly half in either
pattern have each of \(\|M\|^2\equiv2,6\bmod8\), since the two even entries
supply independent square residues \(0,4\). Multiplication by odd \(g\)
on the top row preserves these square residues. The two classes
\(n-t'\equiv0,2\bmod4\) each get eight of sixteen classes, simultaneously
with the selected odd class. Their half shares are valid for every \(g\)
and sector.

Combining the averages, \(\pi^2/\zeta(2)=6\) and the slab identities gives
the mod-15 coefficient \(3/32\) in \(E\), multiplied by the reciprocal
divisor sum of \(J=H/2\) with the factors \(3,5\) removed, times \(W_3W_5\).
For \(O\) the coefficient is \(1/16\), times the reciprocal divisor sum of
\(J=H\) with \(2,3,5\) removed, times \(W_3W_5\). In refined \(O\) multiply
by the appropriate mod-4 share. For unrestricted dyadic offsets, the
mod-15 scalar after accounting for the dyadic divisors in \(E\) is
\(1/16\) at \(v_2(h)=1\) and \(1/4-3/(8\cdot2^{v_2(h)})\) at larger
valuations. At odd gap the doubling calculation yields \(1/8\).
For \(v_2(h)\ge2\) use \(P_2,P_0-P_1,P_1-P_2,0\) with the actual length
scalings. Odd-prime norm residues scale by units under these operations,
so each \(W_p\) remains the same. These substitutions give exactly
the pinned mod-60 table times \(W_3W_5\) and the reciprocal divisor sum
of the gap with \(2,3,5\) removed. The calculator uses this equivalent
formula, and its geometric replay reconstructs the table independently
from the two reduced matrix counts.

## 4. Uniform envelope and frozen-score budget

For the closed form choose \(K=\lceil T^{1/8}\rceil\) in each chart.
Since \(J\ge1\) and \(T^2\ge2J\), \(T\ge1\). We have
\(K+B_K\le165K\le330T^{1/8}\), \(G_K\le656/K\) and
\(2H_{\lfloor T\rfloor}+1\le7T^{1/2}\).
The completion pin proves the elementary
\(\tau(n)\le A_\epsilon n^{1/b}\) by treating primes below and above \(2^b\).
In particular \(\tau(J)\le A_\epsilon T^{2/b}\) and \(4/b\le\epsilon\).
Both completion divisor sums, with their negative powers dropped, cost
at most \(\tau(J)^2\). The area sum costs at most \(\tau(J)\).
For the totient sum use
\(g B_1(T/g)\le T(2H_{\lfloor T\rfloor}+1)\) for every \(g\).
The four charges per chart, in units of \(T^{15/8+2\epsilon}\), are bounded by
\[
 \begin{array}{c|c}
 \text{completion}&660L_c R_\epsilon A_\epsilon^2\\
 \text{area}&1312L_c A_\epsilon\\
 \text{totient}&140L_c A_\epsilon\\
 \text{arithmetic deletion}&32A_\epsilon .
 \end{array}
\]
The transformed length and gap never exceed their original counterparts,
including the cases where a divided odd gap is doubled. Thus \(T^2\le2Z\),
and \(2^{15/16+\epsilon}\le4\). There are at most four charts over the
signed components. The omitted actual records across those components cost
at most \(2+6\sqrt h\le8Z^{15/16+\epsilon}\).
The nonnegative local masses sum to their corresponding divisor factors,
so \(F_{60}\le \tau(h)/4\le A_\epsilon Z^{15/16+\epsilon}\).
These inequalities give the stated \(C_\epsilon\) without an
unpriced analytic constant in the unequal-shift pair estimate.

For the pinned rational eight-phase score \(S_{xy}=1-v_xv_y\), put
\(B=\max|S_{xy}|\) and take \(N=\#\{\lambda:s_\lambda\le U\}\).
The exact positive allowance for any of the factored pair caps \(E_I\) is
\[
 \mathcal E_I=\frac{1}{W N^2}
 \sum_{\lambda,\nu:\ s_\lambda\ne s_\nu}
 |S_{x_\lambda x_\nu}|E_I(\min(s_\lambda,s_\nu),\max(s_\lambda,s_\nu);8).
\]
Using the uniform envelope directly as the per-pair cap yields a total
allowance of at most \(B C_\epsilon(1+U)^{15/16+\epsilon}/W\).
One can also take the smaller of the factored and uniform caps on each pair.
The sum uses both original label orders, their actual tags, and exact
integer availability. The already pinned finite prefix, terminal-strip,
repeated-shift and signed divisor-tail terms are separate from this
unequal-shift allowance.

For the existing illustration \(X=2^{2048}+3/4\) the widths are \(2^{2048}\)
and \(2^{2048}+1\). The bundled frozen score gives \(B>1\).
At \(\epsilon=1/32\) the offered explicit envelope satisfies
\(C_\epsilon\ge A_\epsilon\ge2^{128}\), while
\((1+U)^{31/32}/W\ge2^{-65}\) on each physical cut.
So the displayed uniform allowance exceeds \(2^{63}\) at that scale,
where the published square-drop margin is about \(3.13\cdot10^{-5}\).
This compares a computed upper allowance with the margin and leaves
the true residual and the factored allowance at that scale undetermined.
The previously certified active harmonic allowance alone is still larger
than the margin there. There is no finite support onset from this ledger.

The scope is the ordinary canonical unequal-shift correlation and its
contribution to the one frozen physical-window score. To replay on Python
3.10+ use **python3 -B verify.py** and compare with **ROOT_REPLAY.txt**.
See **SOURCES.md** for the exact inputs and included proof extracts.
