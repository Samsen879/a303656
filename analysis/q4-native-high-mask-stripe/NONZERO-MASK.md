# Q4 d=65. Signed payment on a nonzero determinant-mask band

## Result and native scope

In the exact two-alias \(QQ'\) correlation, the sum of the nonzero hard-mask Fourier modes
\[
                     1\le|\ell|\le X^{19/20}
\]
is \(O_\epsilon(\omega^4 T^2 \mathcal V_i X^{-17/320+\epsilon})\) on the squarefree-private nearby-alias slice. Here \(\mathcal V_i\) is the genuine geometric area of the original near-pair stripe in neighborhood \(i\). The gain comes from summing the shifted arithmetic trace in \(\ell\) with its signed polygon Fourier weights. The physical weight stays at the actual \(z\). It applies separately to both original neighborhoods and hence to their union. The zero mode is excluded. The variable-range estimate below also gives a power gain up to \(X^{23/20}\) relative to the near-pair absolute scale. Higher mask modes and the full original order-zero and near sums remain open.

Use [Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d), verified read-only. The scope is that of TRACE-CORRELATION.md: two actual nearby aliases with disjoint private periods \(Q,Q'\asymp P^2\), each a product of two squarefree private factors \(\asymp P\); a fixed full common shared period \(s=p^a\) (or 1), as in the original unequal translated slice; the original shifted unequal 59-adic layers, actual \(h_L=Lk_0\) and \(h_R=L(k_{\rm last}+D)\), signed order-zero endpoint weights and fixed-angle, fixed-CRT h interval. Keep the original hard q prefix, both literal physical endpoints, true rounded-affine masks, and 53/77. The squarefree nearby subslice exists by the simultaneous sieve of TRANSPORT.md. The finite replay verifies the exact identities on the actual composite-period native fixtures and does not assert those fixtures are squarefree.

Use \(T\asymp X^{4/5}\), \(P=X^{3/16}\sqrt T\), \(A=P/\sqrt X\), \(S=sQ\), \(S'=sQ'\), \(D_\times=QQ'\). The exact hard time weight is \(G(z)=a(z)b_{h_L}(z)\overline{a'(z)b'_{h_R}(z)}\), as in TRACE-CORRELATION.md. In particular the right amplitude is at the last retained h' but its signed phase is the forward-right one. On the actual hard support \(|G(z)|\ll\omega^4\) and there are \(O(T)\) z. No other regularity of \(G\) is used in this increment.

## Recombining the shared phases at a nonzero shift

Use one true pair of integer-lift frequency intervals \(I,I'\) of lengths \(J,J'\asymp P^2 A/T\), centred at their original 53/77 carrier in neighborhood \(i\). Let \(b_{\rm near}=c/T\) be the specified true near-pair cut. Set \(d(x,y)=x/S-y/S'\), and let \(\Omega_i\) be the real polygon cut out by the two lift intervals (use half-open endpoints) and \(|d(x,y)|\le b_{\rm near}\). All original integer endpoints stay in the discrete masks. On these native pairs there is no exact frequency coincidence; even discarding an equality line is a boundary convention for the calculation below. Define
\[
 V_i(\ell)=\int_{\Omega_i}e(-\ell d(x,y))\,dx\,dy,\qquad
 \mathcal V_i=V_i(0)\asymp P^4 A/T^2 .
\]

For the genuine shared residues \(\tau=t\bmod s,\ \tau'=t'\bmod s\), write \(B_0\equiv Q'\tau-Q\tau'\pmod{s}\), \(0\le B_0<s\). The actual determinant is \(B=Q't-Qt'=B_0+s u\) and \(u\) is the lifted single variable of TRACE-CORRELATION.md. For the normalized hard-mask Fourier coefficient there is the exact identity
\[
 D_\times \widehat\chi_{\tau,\tau'}(\ell)
  =e\!\left(\ell B_0/(sD_\times)\right)
   \sum_{\substack{(t,t')\text{ in the actual hard pair set}\\
                    t\equiv\tau,\ t'\equiv\tau'\ (s)}}
               e(-\ell d(t,t')) .
\]
The sum equals
\[
 \frac{V_i(\ell)}{s^2}
 +O\!\left(J+J'+1+\mathcal V_i\,|\ell|(1/S+1/S')\right).
\]
This is a uniform quadrature on the actual integer lifts. Tile the plane by squares of side \(s\) centred at this congruence grid. Boundary squares contribute \(O_s(J+J'+1)\) since the polygon has boundedly many edges and perimeter \(O(J+J')\). In interior squares the supremum of the phase variation is \(O_s(|\ell|(1/S+1/S'))\); the number of these squares is at most area divided by \(s^2\). This charges the entire discrepancy, with all exact interval choices and all shared residue classes retained. In particular the error is \(O(J(1+|\ell|/T))\) since \(J'\asymp J\).

Now use the signed determinant formula of TRACE-CORRELATION.md, with \(a_0=\bar s\bmod D_\times\). Its phase contains \(e_{D_\times}(-a_0 B_0\ell)\). Multiplying by the extracted geometric factor, the exact congruence is
\[
 e_{D_\times}(-a_0 B_0\ell)e\big(\ell B_0/(sD_\times)\big)
       =e_s((\bar Q\tau-\overline{Q'}\,\tau')\ell).
\]
Indeed \(s a_0-1\) is a multiple of \(D_\times\) whose quotient is \(-\overline{D_\times}\bmod s\). Thus the full shared phase in the main coefficient is its previous signed phase evaluated at \(z-\ell\), not at \(z\). Finite Fourier inversion on the full shared period reconstructs the two original shared factors there. The original private unit indicator and inverse phase at \(\beta+z-\ell\) in the determinant formula are also exactly the private part of \(f_{h_L}(z-\ell)\overline{f'_{h_R}(z-\ell)}\).

Consequently, for any of these nonzero centered \(\ell\), after the original shared residue sum,
\[
 {\mathfrak R}_i(\ell)
  = V_i(\ell)\sum_{z\ {\rm hard}}G(z)\,
       f_{h_L}(z-\ell)\overline{f'_{h_R}(z-\ell)}
       +O\!\left(\omega^4 T J(1+|\ell|/T)\right).
\]
The proof uses the bounded fixed shared factors only in the error term. It does not freeze them or remove their possible zeros in the main term. The variable \(z-\ell\) is only the arithmetic time of the translated exponential on the full lattice; \(G\), the hard q gate, both physical endpoints and all actual hard masks remain at \(z\). This identity uses the nonzero shift and its shared phase, rather than the previously treated zero mode.

## Signed summation over the band

Write \(F(w)=f_{h_L}(w)\overline{f'_{h_R}(w)}\) and \(B=X^{19/20}\). For any interval of length at most \(H\), with \(T\ll H\le 2B\), the squarefree-private two-shift estimate of TRACE-CORRELATION.md gives
\[
 \left|\sum_{w\in I_H}F(w)e(\theta w)\right|
      \ll_\epsilon H X^\epsilon (P/H)^{1/4}
\]
uniformly in the actual interval ends, its location, and the real twist. Here the proof with length parameter \(H\) is unchanged. On each shared time class retain the actual shared factor and use period shifts of the first two private factors with \(\asymp H/P\) increments. The remaining complete local rational phase has four signed reciprocal terms and at least one simple pole except at primes dividing a shift index. The signed completion bound on the remaining interval is \(O_\epsilon(P X^\epsilon\sqrt{(h j,m_3m_4)})\) where \(m_3,m_4\) are the last two private factors. The averaged gcd bound is unchanged using counts of nonzero multiples on the actual index lengths. Each intersection remains a hard interval. The initial time interval may be shorter than H, since the extended support of these shifts still has length \(O(H)\). The indicated \(H\ll P^2\) is within the complete-modulus range of the final two factors. This uses squarefree private factors only; all fixed shared powers are retained.

Fix any actual z. On \(1\le|\ell|\le T\) the supremum and total variation of \(V_i(\ell)\) on each sign interval are \(O(\mathcal V_i)\), by differentiating under the integral using \(|d|\le c/T\). Abel summation applies the preceding arithmetic estimate in the shifted variable \(z-\ell\), without Fourier decomposing \(G(z)\). This gives \(O_\epsilon(\mathcal V_i T X^\epsilon(P/T)^{1/4})\).

For the high part use a dyadic interval \(H<|\ell|\le 2H\), \(T\le H\le B\), clipped if needed at the actual band end. Write the exact normalized lift intervals as \(\mathcal I=I^*/S,\mathcal I'=I'^*/S'\), and
\[
 V_i(\ell)=SS'\int_{-c/T}^{c/T} L_i(d)e(-\ell d)\,dd,\qquad
 L_i(d)=|\mathcal I\cap(\mathcal I'+d)|.
\]
The overlap \(L_i\) is continuous piecewise affine with a bounded number of breakpoints, values \(O(A/T)\), slopes of modulus at most one. On a single affine segment \([d_0,d_1]\) with slope \(v\), the exact integral is
\[
 \frac{L_i(d_0)e(-\ell d_0)-L_i(d_1)e(-\ell d_1)}{2\pi i\ell}
 +v\,\frac{e(-\ell d_0)-e(-\ell d_1)}{(2\pi i\ell)^2}.
\]
These are the original polygon endpoints, no smoothing. Keep their linear phases in the arbitrary real twist and use Abel on \(1/\ell,1/\ell^2\). The envelopes including their variations are \(O(SS'(A/(TH)+1/H^2))=O(\mathcal V_i T/H)\). Thus the dyadic signed contribution for each fixed z is \(O_\epsilon(\mathcal V_i T X^\epsilon(P/H)^{1/4})\). The dyadic sum converges geometrically up to this bound at \(H=T\).

Now sum over the literal hard z block with its exact \(G(z)\), using only \(|G(z)|\ll\omega^4\). The total main sum is
\[
 O_\epsilon(\omega^4 T^2\mathcal V_i X^{-17/320+\epsilon}).
\]
There is no \(A^{1/2}\) loss from time weights here, because the signed arithmetic sum was taken in \(\ell\) first and the two actual physical endpoint weights stayed at \(z\). The accumulated quadrature error is \(O(\omega^4 J(TB+B^2))\), whose ratio to \(\omega^4 T^2\mathcal V_i\) is \(O(B^2/(T P^2))=O(X^{-3/40})\). This is smaller than the displayed saving. The whole specified band therefore obeys the claimed bound, for each of the true neighborhoods and their union.

The estimates give a variable-range statement. For every \(T\le B\ll P^2\) the whole nonzero band has bound
\[
 O_\epsilon\!\left(\omega^4 T^2\mathcal V_i
         \left[X^{-17/320+\epsilon}+\frac{B^2}{TP^2}\right]\right).
\]
The stronger saving at the geometric scale persists for \(B\le X^{123/128}\), where the two displayed exponents meet. At the near-pair scale rather than the geometric scale, taking \(B=X^{23/20}\) still gives
\[
 O_\epsilon(\omega^4 T P^2\mathcal V_i\,X^{-1/20+\epsilon})
      \qquad (1\le|\ell|\le X^{23/20}).
\]
Indeed the quadrature error relative to that scale is \(B^2/P^4=X^{-1/20}\), while the signed main contribution has the smaller ratio \(X^{-137/320+\epsilon}\). Here \(B/P^2=X^{-1/40}\), so all arithmetic dyadic intervals remain shorter than the product of the two last private factors.

For comparison the unsigned near-pair scale of the crossed product is \(\omega^4 T P^2\mathcal V_i\). The proved nonzero band is \(O_\epsilon(X^{-137/320+\epsilon})\) of that scale. This comparison concerns this partial correlation, not the original single order-zero mean. The proof needs cancellation or a different decomposition on the remaining \(|\ell|>X^{23/20}\) before it can improve the full correlation.

## Replay

Run python3 -IB check_nonzero_mask.py and python3 -IB check_range.py. It runs the inherited frozen native fixtures and checks the exact shifted shared phase and private inverse on nonzero low and high harmonics in both original neighborhoods, the exact rational overlap polygon against the hard lift windows, and the full signed frequency-scale budget. The analytic bound applies to the previous squarefree-private subslice. The finite controls keep the large native periods and do not enumerate the complete correlation.
