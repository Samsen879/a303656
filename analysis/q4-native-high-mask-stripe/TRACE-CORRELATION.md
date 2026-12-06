# Q4 d=65. Exact determinant completion for the two nearby order-zero traces

## Native correlation and result

The private factors of the crossed order-zero endpoint trace correlation reduce to one explicitly shifted Kloosterman sum, on the product of the two actual private periods, in the signed determinant variable. Its exact additive transform is flat on the shifted unit set and zero on its complement. With the hard neighborhoods and original endpoint-weighted time Gram inserted, the zero Fourier mode of the three hard frequency masks recombines the full shared factors into a true same-time signed inverse correlation on the original time block. The geometric coefficient in this term can be made independent of the shared residues with a relative \(O(T/P^2)\) error at the natural geometric scale. On the squarefree-private subslice, two arithmetic differencing steps give a signed saving \(X^{-3/320+\epsilon}\) for the actual weighted same-time term. The nonzero mask modes still prevent a nontrivial bound at the near-pair scale for the full correlation.

Use [Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d), verified read-only. Keep both phase classes, exact unequal 59-adic shifted powers, fixed-angle, fixed-CRT retained hard h interval, original hard q prefix, both literal physical endpoints, true rounded-affine masks and original 53/77 shift. Choose the two actual nearby aliases of TRANSPORT.md on the same original progression, step \(d_r\) and integer time \(z\), with intersecting hard block as there. They have disjoint private periods \(Q=q_+q_-\), \(Q'=q'_+q'_-\) and common complete shared period \(s=p^2\), retaining its unequal translated powers \(p^2/p\). The proof also works for a fixed common \(p^a\) with the earlier high-unit-slope and injectivity assumptions, or \(s=1\). Require the actual endpoint frequencies \(h_L=Lk_0\), \(h_R=L(k_{\rm last}+D)\) to be units on the private factors they use, as in the nearby construction. The true periods are \(S=sQ,\ S'=sQ'\), with the full shared period \(s\) retained explicitly in each factor.

Write \(G(z)=a(z)b_{h_L}(z)\overline{a'(z)b'_{h_R}(z)}\), where the coefficients are the exact order-zero moving-cut coefficients from ORDER-ZERO.md. In particular the right coefficient includes the true forward phase and its minus sign, with the amplitude at the last retained \(k\). The old hard masks, both signed difference-arc ends, \(53/77\), and the actual vertical radicals are contained in these factors. This is the exact weight in the crossed time Gram of TRANSPORT.md. In the product the common carrier cancels by conjugation in the time factor; it remains in the two actual frequency windows. On the literal hard support \(|G(z)|\ll\omega^4\).

On an original neighborhood \(I\) for the first alias and its actual counterpart \(I'\) for the second, use integer lifts \(t,t'\) of their original grid points about the same real carrier \(\gamma_i=d_r(53/77-\alpha_i)\). These are consecutive integer intervals. Let \({\cal P}\) be the actual pairs in \(I\times I'\) with \(|t/S-t'/S'|\le c/T\) for the stated fixed small physical resolution constant \(c\). Exact equality can be omitted on the native pair, which has none in these windows. The correlation treated here is exactly
\[
 {\mathfrak R}_i=
 \sum_{(t,t')\in{\cal P}}
 C_{h_L}(t)\overline{C'_{h_R}(t')}
 \sum_{z\ {\rm hard}}G(z)e\!\left(-z(t/S-t'/S')\right).
\]
This is a bilinear correlation of the two completed aliases with their actual endpoint weights, not the single original order-zero sum. The formulas work separately on either neighborhood and add for their union, since cross-neighborhood pairs cannot satisfy the physical resolution cut on these controls. The choice of \(z=0\) is the same for both aliases and is an actual native reference row. A different common origin gives its exact corresponding unit phase in the displayed correlation.

## A single private Kloosterman on the determinant

Put \(B=Q't-Qt'\), \(D_\times=QQ'\) and write \(e_m(x)=\exp(2\pi i x/m)\). On its own private lattice the signed graph of the first alias is \(F_Q(z)=B_1/(z+\beta_1)\), with \(B_1\) a unit and \(\beta_1\) the actual two affine shifts joined by CRT. The primed alias has \(F_{Q'}'(z)=B_2/(z+\beta_2)\) likewise. Define \(\beta\bmod D_\times\) by the two shifts, \(a_0=\bar s\bmod D_\times\), and \(c_0\bmod D_\times\) by
\[
 c_0\equiv Q'\bar s\,h_L B_1\pmod Q,\qquad
 c_0\equiv- Q\bar s\,h_R B_2\pmod{Q'} .
\]
The signed coefficients of each pair, including the minus leg, are built into \(B_1,B_2\). The additional minus in \(c_0\) comes from cross-alias conjugation. All inverse coefficients and changes of variable are on the full original moduli. In particular \(c_0\) is a unit.

By CRT on the time periods, split each completed coefficient into its private factor and original shared factor \(C^{(0)}_h(t\bmod s)\) or \(C'^{(0)}_h(t'\bmod s)\). The private product is precisely
\[
 C^{\rm priv}_{h_L}(t)\overline{C'^{\rm priv}_{h_R}(t')}
 =e_{D_\times}(-a_0 B\beta)\,K_{D_\times}(a_0 B,c_0),
 \qquad K_D(A,C)=\sum_{x\bmod D}^{*}e_D(Ax+C\bar x).
\]
Indeed \(t\equiv \overline{Q'}B\bmod Q\) and \(t'\equiv-\overline Q B\bmod Q'\); after shifting each private time by its own \(\beta_i\), these are exactly the CRT arguments of the displayed Kloosterman sum. The signs of the two affine shifts combine into the displayed phase. The exact zero and one-private subtractions from SIGNED-DUAL.md leave these harmonic factors unchanged since neither retained harmonic is a whole private multiple. No shared factor has been divided out.

## The exact dual formula with all hard frequency masks

Fix the genuine shared residues \(\tau=t\bmod s,\ \tau'=t'\bmod s\). Take \(B_0\equiv Q'\tau-Q\tau'\bmod s\) in \([0,s)\) and write \(B=B_0+s u\). The correlation for this residue pair has its actual full shared multiplier
\[
 {\cal S}_{\tau,\tau'}=C^{(0)}_{h_L}(\tau)\overline{C'^{(0)}_{h_R}(\tau')}.
\]
The variable \(u\bmod D_\times\) determines t and t' by the two displayed private congruences together with their respective shared residues. There is at most one lift in either actual neighborhood. Let \(\chi_{\tau,\tau'}(u)\) be the exact indicator that these two lifts exist and \(B_0+su\) is in the prescribed near interval. Represent u there using its literal lift. The recomputed determinant differs from \(B_0+su\) by a multiple of \(sD_\times\), and both are \(o(D_\times)\) in absolute value on these windows, so they are equal. Thus this is a bijective parametrization of the true pairs within this shared slice. The two t masks are affine pullbacks of the original consecutive integer intervals on their respective CRT grids, and the remaining mask is the literal short determinant interval. Nothing is averaged in this identification.

On this progression the private kernel is
\[
 {\cal L}(u)= e_{D_\times}(-(u+a_0B_0)\beta)
               K_{D_\times}(u+a_0B_0,c_0).
\]
Its complete additive transform with a minus sign in the Fourier character is exactly
\[
 \sum_{u\bmod D_\times}{\cal L}(u)e_{D_\times}(-mu)
 = D_\times\,1_{(\beta+m,D_\times)=1}\,
     e_{D_\times}\big(a_0B_0 m+c_0\overline{\beta+m}\big).
\]
Expansion of the signed Kloosterman sum forces \(x-\beta=m\); there is one value or a unit veto. This full-lattice flatness survives both shared classes whenever their actual multiplier is nonzero. It cannot by itself provide a cancellation in absolute completion. The same identity gives an exact dual formula for any given pair-dependent weight on this parametrization, including a product of the two original harmonic Fourier coefficients at t and t'.

For the time Gram in \({\mathfrak R}_i\), write \(\widehat\chi\) for the normalized finite Fourier transform of the three exact masks. Since
\[
 e(-zB/(sD_\times))=e(-zB_0/(sD_\times))\,e_{D_\times}(-zu),
\]
the complete transform is evaluated at \(m=z-\ell\). The identity
\[
 e_{D_\times}(a_0B_0z)\,e(-zB_0/(sD_\times))
   =e_s(-(\bar Q\,\tau-\overline{Q'}\,\tau')z)
\]
follows from \(s a_0=1\bmod D_\times\) and the defining congruence of \(B_0\). Thus the exact contribution of this shared residue pair is
\[
 D_\times{\cal S}_{\tau,\tau'}\!
 \sum_{z\ {\rm hard}}G(z)e_s(-(\bar Q\tau-\overline{Q'}\tau')z)
 \sum_{\ell\bmod D_\times}\widehat\chi_{\tau,\tau'}(\ell)\,
    1_{(\beta+z-\ell,D_\times)=1}
    e_{D_\times}\big(-a_0B_0\ell+c_0\overline{\beta+z-\ell}\big).
\]
This is a finite signed formula for the requested two-alias correlation with both physical endpoint weights and both neighborhoods intact. All shared CRT phases appear before any bound. It remains valid for either exact 59-adic layer.

## What the exact mask mean contributes

Let \(\mathcal V_i\) be the Euclidean area in the true integer lift coordinates of the rectangle \(I\times I'\) intersected with the near stripe. Use half-open endpoints to compute the area; the original integer endpoint convention is kept in the count. Since \(\widehat\chi(0)=N_{\tau,\tau'}/D_\times\), with \(N_{\tau,\tau'}\) the pair count, the zero mask Fourier coefficient retains an arithmetic inverse phase at the actual time \(z\):
\[
 1_{(\beta+z,D_\times)=1}
  e_{D_\times}(c_0\overline{\beta+z}).
\]
It is nonzero at the native reference \(z=0\) where all four private unit tests pass. The nonzero coefficient is not caused by an exact t-frequency coincidence. There are none on the chosen grids. On other actual z with the unit tests the same formula keeps its true phase; it is not a positive lower bound on their sum.

For each shared residue pair,
\[
 N_{\tau,\tau'}=\mathcal V_i/s^2+O(1+(|I|+|I'|)/s).
\]
To see this, tile the plane by squares of side s centred on the corresponding congruence grid. Only boundary squares can contribute a discrepancy. The intersection polygon has boundedly many edges and perimeter \(O(|I|+|I'|)\). This count has main size \(\mathcal V_i\asymp S S' A/T^2\). Replacing just the geometric count by its common main coefficient and summing the original shared factors in the exact \(\ell=0\) formula gives
\[
 {\mathfrak R}_{i,\ell=0}
    =\mathcal V_i
       \sum_{z\ {\rm hard}} G(z) f_{h_L}(z)\overline{f'_{h_R}(z)}
       + O\big(\omega^4 T(1+|I|+|I'|)\big).
\]
Here \(f_h(z)=1_{\rm original\ units}\,e_S(hF(z))\), and \(f'_h\) is its primed analogue, with their full shifted powers. The signed reconstruction is exact in the main coefficient. Fourier inversion on the full shared lattice gives \(\sum_\tau C^{(0)}_{h_L}(\tau)e_s(-\bar Q\tau z)=s f^{(0)}_{h_L}(z)\) and its conjugate for the right factor. The private part is exactly \(e_{D_\times}(c_0\overline{\beta+z})\) on the common private unit domain. Thus the true phases recombine, and no auxiliary shared congruence condition or endpoint weight has replaced the original. The displayed error uses only the uniform polygon-count discrepancy and bounded fixed shared factors; relative to \(\omega^4 T\mathcal V_i\) it costs \(O(T/P^2)=O(X^{-3/8})\). It does not assert that the signed main term has this size.

## A signed same-time saving on the squarefree-private subslice

Assume all four pairwise coprime private factors \(q_+,q_-,q'_+,q'_-\asymp P\) are squarefree. This is a genuine subset of nearby pairs by the squarefree sieve in TRANSPORT.md. The finite native replay uses exact composite periods for the reduction and does not assert that its huge private factors are squarefree.

First consider the private arithmetic sum in time z with a real linear twist and any hard interval contained in the original block. This includes the shifted inverse phase from every \(\ell\) in the exact dual formula, with its original unit masks. On each fixed shared time class \(z\bmod s\), change to the integer coordinate along that class. Denote it by x. The four private moduli, \(m_1,\ldots,m_4\), remain squarefree, pairwise coprime and comparable to \(P\); each local function is
\[
 f_i(x)=1_{(x+\beta_i,m_i)=1}e_{m_i}(c_i\overline{x+\beta_i}),
 \qquad (c_i,m_i)=1.
\]
The shared phase is fixed on the class; no shared power has been dropped. The \(x\)-shifts \(\beta_i\) may be arbitrary, including an actual dual shift \(-\ell\).

Take \(H_0\asymp T/P\) below a fixed sufficiently small multiple of \(T/\max m_i\). Use exact averaging over shifts \(h m_1\), \(0\le h<H_0\), exploiting the period of \(f_1\); extend the hard interval by zero for this identity. Cauchy in x removes \(f_1\), whose modulus is at most one. Expanding and pairing opposite differences gives
\[
 \frac{|S_{\rm time}|^2}{T^2}
     \ll H_0^{-1}+\frac1{H_0}\sum_{0<h<H_0}\frac{|S_h|}{T}.
\]
Here \(S_h\) is the signed first difference of factors 2, 3, 4 on the intersection of the exact hard intervals. The initial additive twist contributes only a constant phase to each first difference. Square this bound using Cauchy in h. For each \(S_h\) repeat the periodic shift argument with \(j m_2\); the first difference of \(f_2\) is \(m_2\)-periodic and is removed by Cauchy. This gives
\[
 \frac{|S_{\rm time}|^4}{T^4}
   \ll H_0^{-2}+H_0^{-1}
       +\frac1{H_0^2}\sum_{0<h,j<H_0}\frac{|S_{h,j}|}{T}.
\]
These are exact hard cuts at each step: the surviving support is the intersection of four translated intervals, itself an interval or empty. The estimate is uniform in its literal end.

For a prime \(\ell_p\mid m_3m_4\) the two differencing displacements are \(d_1=h m_1\), \(d_2=j m_2\). At a prime where \(h j\ne0\), the local phase, after translation, is a nonzero constant times
\[
 \frac1{x+d_1+d_2}-\frac1{x+d_1}-\frac1{x+d_2}+\frac1x,
\]
with the original four unit gates. It has at least one simple pole: the only coincidences for nonzero displacements are \(d_1=d_2\) or \(d_1=-d_2\), and merged residues of the same sign are \(\pm2\) times a unit at these odd primes. Thus the classical rational additive Weil bound gives \(O(\sqrt{\ell_p})\) on a complete local sum after any linear twist. At bad primes dividing \(hj\) use the trivial bound with the actual unit gates. CRT and ordinary completion of the true intersection interval give
\[
 |S_{h,j}|\ll_\epsilon P X^\epsilon
                    \sqrt{(hj,m_3m_4)}.
\]
There is no lowering of prime powers in this argument; it is restricted to squarefree private factors, and the full fixed shared power was already retained by its own time class. The normalized h,j average of the gcd factor is \(O_\epsilon(X^\epsilon)\): use \(\sqrt{(h j,m)}\le \sqrt{(h,m)(j,m)}\) and count nonzero multiples of each divisor \(d\) by \(H_0/d\). It follows for every real linear twist that
\[
 |S_{\rm time}|\ll_\epsilon T X^\epsilon(P/T)^{1/4}
        \asymp T X^{-17/320+\epsilon}.
\]

To insert the true weight \(G(z)\), use the real phase expansion of NATURAL-TAG.md and ORDER-ZERO.md. At either endpoint harmonic its coefficient differs from the exact reference unit phase times its signed main amplitude by \(O(\omega^2[(S\delta)^{-1}+(B_h\delta)^{-1}+K/U])\), uniformly on the hard block. The product of the two weights retains their signs. Expanding the two real hard n ends and the two time edges in each leg, keep every actual linear carrier as a twist. After the signed \(\theta\) integral with its central tag, the remaining smooth amplitudes on the scaled time have bounded first derivative. The reciprocal endpoint phases have derivative \(O(A)\) in \(z/T\), since their offsets are \(O(PW)\) and \(|Q_i(z)|\asymp U\). Thus a smooth extension for Fourier representation only, restricted back to the original hard interval, has real Fourier \(\ell^1\) cost \(O(\sqrt A)\) by splitting the \(L^2\) and first derivative bounds at frequency \(A\). The original rounded endpoints are recovered with \(O(P/U+1/W)\) pointwise error. These errors, and the order-zero harmonic errors just stated, are \(o(X^{-3/320})\) in normalized weights. This is a bound on the actual deterministic time amplitude with both physical endpoints, not an arithmetic RMS bound or a new time cutoff.

Applying the uniform twisted time estimate to that representation proves
\[
 \left|\sum_{z\ {\rm hard}}G(z) f_{h_L}(z)
                   \overline{f'_{h_R}(z)}\right|
 \ll_\epsilon \omega^4 T X^{-3/320+\epsilon},
\]
since \(\sqrt A=X^{14/320}\). Thus the **literal zero mask mode**, after the earlier geometric count error, saves \(X^{-3/320+\epsilon}\) over \(\omega^4 T\mathcal V_i\). It applies separately to both actual neighborhoods, and therefore to their union.

The same weighted time estimate works uniformly for a specified nonzero dual shift \(\ell\) at fixed shared residues. The three-mask Fourier \(\ell^1\) norm is \(O(\log^3(2D_\times))\): the two interval pullbacks are affine permutations of their own private grids, and the determinant interval is a true consecutive interval in u. As a result the bound for the full correlation obtained by absolute summation of these mode coefficients is \(O_\epsilon(\omega^4 T D_\times X^{-3/320+\epsilon})\). This is stronger than bounding the flat determinant transform without a time saving, but does not beat the native near-pair absolute scale \(O_\epsilon(\omega^4 TP^2\mathcal V_i X^\epsilon)\), since \(D_\times/(P^2\mathcal V_i)\asymp T^2/(P^2 A)=X^{27/80}\). The necessary additional estimate is cancellation in the nonzero mask modes with their true coefficients (or equivalent arithmetic cancellation on the actual near pairs); the zero-mode payment does not solve it. No lower bound or full natural-width bound for the original order-zero aggregate or the signed near sum follows.

## Replay

Run python3 -IB check_trace_correlation.py and python3 -IB check_differences.py in this directory. The main replay reuses the pinned native transport fixtures and verifies the exact signed private CRT merge, shared-residue congruences, native near modes with nonzero full shared factor, the determinant dual phase at actual hard times, and an exact unit-veto control. The finite transform identity is checked by exact polynomial arithmetic on a small composite modulus. The separate differencing check exhausts the local pole collision cases and the exact exponent arithmetic; the saving on squarefree periods is analytic. The analytic reduction retains the true large-period masks; the miniature identity check does not replace the native moduli.
