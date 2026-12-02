# Q4 d=65. Explicit full conductor bound for the original full-width split stripe

Work in the exact simultaneous shift split \(Q=mn,\ Q'=m'n'\) of [#2667](https://github.com/Samsen879/a303656/pull/2667), with the full original \(J=[1,L_*]\cap\mathbb Z\). Keep the original fixed shared period, the two physical endpoint weights and the two separate lattice times \(z-r-j,z-r\). The private complements \(n,n'\) have only primes \(\ell\ge5\), as in the native unit gates, but there is **no bound on the number of their prime factors or on their exponents**. A disjoint stripe for this statement is the original full-width stripe with at least three squareful prime factors across the two complements and the selected shifts \(m,m'\) fixed. The result does not require changing those shifts or trimming the stripe. This is an extension of the averaging interface, using the already proved local root bounds rather than a new single-atom argument. It concerns only the stated two-endpoint stripe.

Use \(T\ge2\), \(R=|I|\le T\), \(1\le B=|J|\le T\), \(m_*=\min(m,m')\), \(H_0=T/m_*\), \(L_0=B/m_*\). For the explicit estimate below assume
\[
  H_0,L_0\ge1,\qquad n,n'\le H_0^2.
\]
These measurable inequalities hold for sufficiently large \(X\) at the original scales, where \(H_0^2\asymp X^{17/20}\) and \(n,n'\asymp X^{4/5}\). Write \(U=\max(T,n,n',R+B)\), \(\Lambda=1+\log(2U)\), and \(\lambda_n=1+U/n,\lambda_{n'}=1+U/n'\). Let \(N_{\cal H}>0\) be the **actual** number of simultaneous shifts \((a,b)\) with \(0\le am,bm'\le cT,\ |am-bm'|\le cB\), where \(0<c\le1\) is the original fixed shift constant. Keep the original integer inclusivity. For example its exact value is the sum over \(0\le a\le\lfloor cT/m\rfloor\) of
\[
 \left[\min(\lfloor cT/m'\rfloor,\lfloor(am+cB)/m'\rfloor)
       -\max(0,\lceil(am-cB)/m'\rceil)+1\right]_+ .
\]

Define the explicit arithmetic factor
\[
 {\cal D}(n)=
 \prod_{\ell^e\parallel n}
 \left(4(e+1)+8\lceil e/2\rceil
                    {\bf1}_{\,\ell\equiv1\ (3),\ e\ge3}\right).
 \tag{1}
\]
In one actual angular window put
\(K_i=\sum_{\tau,\tau'}|\mathcal S_{\tau,\tau'}|\#\mathcal P_{i;\tau,\tau'}\), the exact finite full shared multipliers and near-pair sets of HIGH-MASK.md. With
\(M=(R+\lceil T\rceil+1)(3B+2)\), the signed stripe satisfies the fully explicit bound
\[
\begin{split}
 |\mathcal C_i(J)|\ \le\ &
 K_i\sum_{z\ {\rm hard}}|G(z)|
 \bigg(M\bigg[
   \frac{RB}{N_{\cal H}}
 + \frac{4096\,H_0L_0}{N_{\cal H}}\,
          \lambda_n\lambda_{n'}\Lambda^3 \sqrt{nn'}\,
          {\cal D}(n){\cal D}(n')\\[-2pt]
 &\hspace{65pt}
 + \frac{128(R+B)L_0}{N_{\cal H}}\,
      \Lambda\big(\lambda_n\sqrt n\,{\cal D}(n)
                    +\lambda_{n'}\sqrt{n'}\,{\cal D}(n')\big)
 \bigg]\bigg)^{1/2}.
 \tag{2}
\end{split}
\]
Every constant in (2) is numerical. The finite geometry and actual endpoint weights are displayed rather than absorbed into an unspecified universal constant. There is no selector-frequency exclusion or bound on conductor growth.

At the original scales \(N_{\cal H}\asymp H_0L_0\), \(M=O(TB)\), and \(K_i=O_s(\mathcal V_i)\) by the original near-pair count. In (2) the loss from the complete arithmetic profiles is at most \(\Lambda^{3/2}({\cal D}(n){\cal D}(n'))^{1/2}\). For any \(\eta>0\),
\[
 {\cal D}(n)\le A_\eta n^\eta,\qquad
 A_\eta=\prod_{\substack{\ell\ {\rm prime}\\ \ell<16^{1/\eta}}}
                    \frac8{(1-\ell^{-\eta})^2}.
 \tag{3}
\]
In particular the full-width signed bound retains \(X^{-3/160+\epsilon}\) relative to the near-pair budget, for every \(\epsilon>0\), without an atom-count hypothesis. The literal \(53/77\) windows, two phase classes, both unequal shared layers and real endpoints \(Z,Z+CX^{2/3}\) are the original ones.

## Complete profiles and their exact branch count

Use the local reciprocal-difference bounds of [SQUAREFUL-STRIPE.md](../q4-squareful-stripe-increment/SQUAREFUL-STRIPE.md) and the exact multiplicity in [AVERAGED-CUBIC.md](../q4-squareful-average-increment/AVERAGED-CUBIC.md). Here is the constant ledger. At a squarefree prime, the ordinary rational additive Weil bound is at most \(4\sqrt\ell\) on the nonzero-displacement unit domain. There are two simple finite poles and at most a simple pole at infinity. The conductor bound over the projective line is \((\sum_{\rm poles}(1+\text{order})-2)\sqrt\ell\); if infinity is regular, removing it costs at most 1. At a reduced exponent-one branch the reciprocal term has a double pole and the same bound \(4\sqrt\ell\) works. Full-zero displacement gives the exact unit Ramanujan sum. [Weil's finite-field bound](https://doi.org/10.1073/pnas.34.5.204)

For higher powers the simple critical roots contribute at most \(4\sqrt{\ell^e}\), using the odd last-digit Gauss sum if needed. With \(\ell\mid h\) the exact lift reduction gives at most \(4\sqrt{\ell^e}\sqrt{(h,\ell^e)}\). If \(e=2\) the stationary count at precision one is at most four even at a degenerate root, so the same generic bound suffices. Expand the generic gcd factor by \(\sum_{a=0}^e\ell^{a/2}{\bf1}_{\ell^a\mid h}\); this gives \(e+1\) choices with coefficient 4.

At a split prime and \(e=2j+\delta\ge3\), each of two exceptional discs uses the depth majorant of AVERAGED-CUBIC.md. The exact quadratic root count gives the upper bound
\[
 2\sum_{s_0=1}^{j+\delta}
      \ell^{(s_0-\delta)/2}
      {\bf1}_{\,b(a)h^2=\kappa\,(\bmod \ell^{s_0})}
\]
for its contribution divided by \(\sqrt{\ell^e}\). The odd last digit is included. For a fixed mode \(a\) there are at most two classes of \(h\) per such depth and disc. For fixed eligible \(h\) there is just one class of \(a\), since the local complete twist has unit slope. To use a joint kernel bound stated for one class in either direction, one may split into two ordered root choices at fixed \(a\); each still has at most one class at fixed \(h\). Thus the extra total scalar coefficient at this prime is at most \(8\lceil e/2\rceil\). The exact complete phases and both unit gates are the usual CRT product before this bound.

Multiplying the branches gives a generic divisor \(D\mid h\) and a frequency class modulus \(q\mid n\), \((D,q)=1\), as in the joint boundary lemma. In a chosen branch \(w=\sqrt D\,u\), \(u\le\sqrt q\) and \(u\le n^{1/4}\le\sqrt{H_0}\), since every selected local depth costs at most \(\ell^{j/2}\le (\ell^e)^{1/4}\). The CRT has one class in either direction after the root splitting just described, regardless of how many factors there are. Empty cases contribute zero and the empty exceptional product is \(q=1,u=1\). The total scalar coefficients are bounded by (1). The same argument applies to \(n'\).

For (3), the factors in (1) are at most \(8(e+1)\). This is at most \(16^e\); hence primes with \(\ell^\eta\ge16\) need no extra constant after division by \(\ell^{\eta e}\). For smaller primes use \((e+1)\ell^{-\eta e}\le\sum_{j\ge0}(j+1)\ell^{-\eta j}\). This gives (3) with its explicit product. It uses every growing conductor rather than a fixed-prime set.

## Numerical joint and axis constants

Here are details for the explicit constants in (2). Use \(E_D(t)=\min(D,1/(2\|t\|))\), including \(E_D(0)=D\). It envelopes every actual finite Dirichlet factor of length at most \(D\), whatever its starting integer. The integral is \(1+\log D\) for \(D\ge1\). At most two nearest points in a complete progression need the supremum \(D\), and the remaining harmonic sum gives the pointwise grid bound
\[
 n^{-1}\sum_{a\equiv\eta(q)}E_D(\theta+a/n)
 \le 2D/n+\Lambda/q,\qquad 1\le D\le U .
\]
The circle convolution of \(E_B,E_U\) is at most \(4\Lambda E_B(x)\): in the central interval use the \(B\) supremum, and outside it split according to which of the two distances is at least \(\|x\|/2\). It follows that the normalized full-grid \(E_B\)-weighted product is at most \(4\lambda_n\lambda_{n'}\Lambda^3\). Restricting to the two eligible frequency classes at a fixed displacement instead gives at most
\[
 16\lambda_n\lambda_{n'}\Lambda^3\bigl(B/T+1/\max(q,q')\bigr).
\]
Use the larger class modulus for the convolution, and the full-grid supremum for the other side. These are bounds for the literal endpoint kernels before the real selector integral is taken.

Normalize the double displacement count by \(H_0L_0\); the actual multiplicity will replace this by \(N_{\cal H}\) at the end. For a particular fixed-index branch pair put \(r=Dq,r'=D'q'\). The support lies in \(|h|,|k|\le H_0,\ |hm-km'|\le2B\). Counting first in the variable with larger class modulus shows that the number of pairs is at most
\[
 8H_0L_0/(rr')+4H_0/\max(r,r')+4L_0/\min(r,r')+1.
\]
After weighting by \(ww'\) and normalization the isolated term is \(U_0=ww'/(H_0L_0)\). The other terms cost at most \(8+4/L_0+4(u+u')/\sqrt{H_0}\). In the reverse count, centered nonzero multiples of \(D,D'\) give at most
\(8H_0L_0/(DD')+2H_0/\max(D,D')\). There is no extra first-row term. Use the restricted kernel bound just proved and the smaller of the two bounds on the isolated contribution, exactly as in JOINT-FREQUENCY-BOUNDARY.md. With common scalar \(128\lambda_n\lambda_{n'}\Lambda^3\), the bracket is at most
\[
 8+\frac5{L_0}+4\frac{u+u'}{\sqrt{H_0}}
 +2\frac{uu'}{H_0}+\frac{uu'}{\sqrt{H_0L_0\max(q,q')}}\ \le 24.
\]
For the last inequality use \(u,u'\le\sqrt{H_0}\) and \(uu'/\sqrt{\max(q,q')}\le\min(u,u')\). The padded constant 4096 is therefore valid for each branch pair.

On an axis the active interval at each inactive integer has length at most \(B\). Use the exact \(E_B\) grid. With normalization \(L_0\), at fixed mode the count is bounded by \(4w/r+w/L_0\), times the full-grid kernel bound. At fixed displacement the normalized weighted count is at most
\(4(u/\sqrt D)(2B/n+\Lambda/q)\). Interpolate the isolated term by the geometric means as in the joint lemma. The resulting loss beyond density is \(u/\sqrt{H_0}+1/\sqrt{L_0}\) with a common scalar at most \(8\lambda_n\Lambda\), so 128 is valid. Sum over at most \(R+B\) inactive integers. The zero displacement has at most \(RB\) exact lattice points.

Now multiply the original Cauchy inequality by the actual support bound \(M\). Each displacement difference has multiplicity at most \(N_{\cal H}\), so the normalized counts above carry the factors \(H_0L_0/N_{\cal H}\), \(L_0/N_{\cal H}\), \(1/N_{\cal H}\), respectively. In the actual signed sum the original \(z-r-j,z-r\) have always been separate. Their real and shared linear phases subtract to constants under a shift, and the complete grids are common across displacements. The literal selector is \(r\in I\cap(I-km'),\ v-r\in J\cap(J-(hm-km'))\); the interval starts and full unit gates enter before any absolute value. Sum the exact shared multipliers and the signed physical endpoint factors on the original hard \(q\) prefix to get (2).

## What remains arithmetic and finite availability

One cannot turn the **positive gcd majorant** in this proof into a conductor-free constant. For example, for a squarefree divisor \(D_0\mid n\), its complete-period mean is exactly
\[
 \frac1{D_0}\sum_{h\bmod D_0}\sqrt{(h,D_0)}
      =\prod_{\ell\mid D_0}\bigl(1+\ell^{-1/2}-\ell^{-1}\bigr).
\]
For growing small-prime products this is unbounded. Even on centered nonzero ranges with \(D_0\ll H_0\), counting whole periods retains a fixed fraction of this mean. This lower test also applies with the actual shift multiplicities at the original scales. Take \(hm\in[cT/8,cT/4]\) and \(|km'-hm|\le cB/8\). Each such \(h\) has \(\gg L_0\) eligible integer \(k\)'s. For each such difference choose initial shifts \(am\in[cT/4,cT/2]\) and \(|bm'-am|\le cB/8\). Both that shift and its translate by \((h,k)\) belong to \(\mathcal H\), giving \(\gg H_0L_0\) actual representations of the difference. If \(D_0\ll H_0\) with the implied bound small relative to fixed \(c\), the \(h\) interval contains whole periods giving a fixed fraction of the displayed mean. Thus this is a limitation of dropping the arithmetic toll in the positive majorant, not a lower bound on the exact signed stripe. The explicit subpower toll (1) avoids any need to assert a universal constant for that weighted summation.

For nonemptiness beyond the one- and two-atom statements, take three admissible split primes on the original minus legs, with exact valuation constraints in the original progression. This is within the old fixed-unit gates. For any set of such admissible private primes and prescribed powers \(W_i=\ell_i^{e_i}\), denote by \(F_0=\prod_i\ell_iW_i\) the extra exact-valuation modulus. If \(F_0\ll X^\rho\), \(0\le\rho<13/160\), the sieve of the earlier split stripe applies with its main term divided by \(F_0\). Exclude these primes in selecting the two plus cofactors \(a,b\asymp X^{17/80}\), and impose the original squarefree conditions at unforced primes. For the intermediate-square cutoff \(Z_0=X^\gamma\) the rounded-count error is \(O(X^{17/40}Z_0/(\log X)^2)\), and for larger squares the unforced count is \(O(P/(Z_0\log X)+\sqrt P)\). Taking \(\rho<\gamma<13/80-\rho\) makes both negligible against \(P/(F_0(\log X)^3(\log\log X)^{C_0})\). At a forced private prime the other legs are units by the original cross-difference and unit exclusions. Thus admissible fixed triple patterns and certain growing products are available. This does not assert that every prescribed conductor profile occurs.

## Exact controls

Run `python3 -IB check_growing_conductor.py --local-only`. This is the standalone mode for the numeric branch limits, the complete-period weighted gcd identity, the exact shift cardinality and the literal hard-cut joint kernel controls. Drop the flag for the native mode with the preceding q4-joint-frequency-boundary-increment, q4-two-atom-average-increment, q4-squareful-average-increment, q4-simultaneous-stripe-increment and q4-high-mask-increment directories as siblings. It forces three private cubes in the original progression and reuses the exact joint-frequency and signed physical endpoint checks of the previous increment on both phases and both unequal shared layers. These are finite controls of the original formulas. The explicit all-conductor bound is (2), with no finite-replay assumption on the unrestricted large quotient.
