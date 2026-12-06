# Q4 d=65. An exact high-mask family and its signed narrow-stripe bound

## Result and scope

The literal rounded hard masks have a family of \(\asymp T^2/A\) centred Fourier modes of size \(\gg P^2\), entirely above \(X^{23/20}\). On this family the coefficients have magnitude \(\gg\mathcal V_i/D_\times\) with the phase specified by an actual lattice pair in the original neighborhood. They give an order-one Fourier \(\ell^1\) tail. Even after summing the full shared CRT factors with their signs, and imposing their actual gates and the private unit tests, the absolute budget on the genuine first-lobe hard block is \(\gg_\epsilon\omega^4 T D_\times X^{-\epsilon}\). This budget misses the required scale by a power. The signed aggregate still needs a cancellation estimate.

The family admits an exact signed CRT reduction. On a narrower explicitly high stripe the squarefree-private two-shift estimate gives \(O_\epsilon(X^{-9/320+\epsilon})\) of the native absolute near-pair budget. The full high tail and the original signed order-zero and near sums remain open.

Use the [frozen Samsen879/a303656 commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d), verified read-only. Keep two actual nearby aliases in the fixed-angle fixed-CRT order-zero slice of TRANSPORT.md and TRACE-CORRELATION.md, with the strict original angular and hard h' gates. Both shifted 59-adic layers, the hard q prefix, both literal physical endpoints, the original rounded affine leg and tag masks, both original neighborhoods and the 53/77 shift are retained.

The periods are \(S=sQ,\ S'=sQ'\) with \(s=p^2\) fixed for the unequal translated shared powers \(p^2/p\), and \(Q,Q'\) disjoint private products, each of two factors comparable to \(P\). The same formulas allow \(s=1\), or the fixed unequal shared case with the earlier high-unit and injectivity hypotheses. Keep the nonzero private-unit harmonics \(h_L=Lk_0\) and \(h_R=L(k_{\rm last}+D)\). Put \(D_\times=QQ'\), \(T\asymp X^{4/5}\), \(P=X^{3/16}\sqrt T\), \(A=P/\sqrt X\). Both actual neighborhoods are treated separately and then added. No new time cutoff or smoothing of either neighborhood is used. The obstruction and the basic signed estimate below allow composite private periods. The stronger narrow-stripe estimate is only on the simultaneous squarefree-private subslice.

## A high family in the exact finite masks

Fix a genuine shared residue pair \(\tau,\tau'\bmod s\) whose full original arithmetic multiplier \({\cal S}_{\tau,\tau'}=C^{(0)}_{h_L}(\tau)\overline{C'^{(0)}_{h_R}(\tau')}\) is nonzero. Such classes exist by finite Fourier inversion on the full shared lattice and the nonempty original unit domain. No shared factor is inverted. At fixed \(s\) the nonzero possibilities are a finite set, of modulus bounded below by a positive constant depending on \(s\).

Use one actual neighborhood with its true integer lift intervals and near-pair mask. Denote the fixed-shared-residue pair set by \({\cal P}_{\tau,\tau'}\). For each pair write
\[
 t=\tau+s m,\quad t'=\tau'+s m',\quad
 B=Q't-Qt'=B_0+s u,\quad 0\le B_0<s.
\]
Put \(d_0=(Q'\tau-Q\tau'-B_0)/s\), so \(u=d_0+Q'm-Qm'\) exactly. Let \(E=Q'\overline{Q'}\bmod D_\times\), the idempotent equal to 1 mod \(Q\) and 0 mod \(Q'\). Use the family
\[
 {\mathscr E}=\{\ell_{r,j}=r+jE\bmod D_\times:
         1\le r\le R_*,\ 1\le j\le L_*\},\qquad
 R_*=\lfloor c_1T\rfloor,\quad L_*=\lfloor c_2T/A\rfloor,
\]
where \(c_1,c_2>0\) are sufficiently small fixed constants. The residues are \(\ell\bmod Q=r+j,\ \ell\bmod Q'=r\). Both r and j ranges are shorter than their moduli, so they parametrize distinct frequencies. A centred representative of \(\ell\) with modulus less than \(Q'-R_*\) would have to equal r, which is impossible mod Q since \(j>0\). Thus every mode is genuinely high, \(|\ell|\ge Q'-R_*\gg P^2\gg X^{23/20}\).

Choose an actual reference pair \((u_*,m_*)\) in the same hard stripe and shared classes. There are \(N_{\tau,\tau'}\asymp\mathcal V_i\asymp D_\times A/T^2\) such pairs, by the lattice count of TRACE-CORRELATION.md with fixed \(s\) and its original endpoint inclusivity. The original normalized mask Fourier coefficient has the exact phase factorization
\[
 \widehat\chi_{\tau,\tau'}(\ell_{r,j})=
 e_{D_\times}(-r u_*)\,e_Q(-j(m_*+\overline{Q'}d_0))\,
 M_{r,j},
\quad
 M_{r,j}=\frac1{D_\times}
 \sum_{(t,t')\in{\cal P}_{\tau,\tau'}}
 e_{D_\times}(-r(u-u_*))\,e_Q(-j(m-m_*)).
\]
Indeed \(e_{D_\times}(-jEu)=e_Q(-j\overline{Q'}u)\), and \(u\equiv d_0+Q'm\bmod Q\). The actual near stripe gives \(|u-u_*|\ll D_\times/T\); the literal left interval gives \(|m-m_*|\ll Q A/T\). For sufficiently small \(c_1,c_2\), every summand defining \(M_{r,j}\) is in a fixed cone about 1. Thus
\[
 \Re M_{r,j}\gg N_{\tau,\tau'}/D_\times\asymp A/T^2 .
\]
This is a coherent component of the **exact discrete** mask with its reference phase retained. It uses no polygon approximation, no smoothing of a rounded endpoint, and no phase convention that drops 53/77 from the true windows.

## The actual unit-gated obstruction to an absolute tail budget

At true hard time z, the full shifted dual unit gate is
\[
 (\beta+z-\ell,D_\times)=1
 \iff (\beta_1+z-r-j,Q)=1,\qquad(\beta_2+z-r,Q')=1 .
\]
The \(\beta_i\) are the original private affine shifts. For any z, there are \(\gg_\epsilon R_* X^{-\epsilon}\) r in the second unit set and then \(\gg_\epsilon L_* X^{-\epsilon}\) j in the first, uniformly in the residue centres. Use inclusion–exclusion over the actual distinct prime divisors: an interval of length L has \(L\varphi(q)/q+O(2^{\omega(q)})\) units, with \(\varphi(q)/q\gg_\epsilon X^{-\epsilon}\) for polynomial-size q. Both lengths are a positive power of X, so the error is smaller. This uses the actual composite modulus; the condition that a shifted residue be a unit does not lower any period.

On the earlier genuine nearby-alias first-lobe slice, the true deterministic product \(G(z)=a(z)b_{h_L}(z)\overline{a'(z)b'_{h_R}(z)}\) has modulus \(\gg\omega^4\) on \(\gg T\) hard times. Indeed \(\sum |a|^2\gg T\), \(|a|\ll1\), \(a'=E_\Delta a+O(1/N)\) by the exact nearby corner comparison, and the two endpoint harmonics have uniformly nonzero amplitude there by ORDER-ZERO.md. All the phases of \(G\) stay in the formula. At every allowed \((z,\ell)\), the complete transform used in TRACE-CORRELATION.md has magnitude \(D_\times\) and phase
\[
 e_s(-(\bar Q\tau-\overline{Q'}\tau')z)
 e_{D_\times}(-a_0B_0\ell+c_0\overline{\beta+z-\ell}),\qquad a_0=\bar s .
\]
Combining it with the displayed exact reference phase for \(\widehat\chi\) specifies the signed terms with their true \(G(z)\) and shared multiplier. Taking absolute values **only to test a proposed tail budget**, the total on this one high family is
\[
 \gg_\epsilon \omega^4 T D_\times X^{-\epsilon}.
\]
In particular the high mask \(\ell^1\) alone is \(\gg1\), or \(\gg_\epsilon X^{-\epsilon}\) even after the actual shifted unit tests at a given z. The above absolute sum is larger than the native near-pair absolute scale \(\omega^4 T P^2\mathcal V_i\) by \(X^{27/80-\epsilon}\), since \(D_\times/(P^2\mathcal V_i)\asymp T^2/(P^2 A)\). Even supplying the earlier uniform squarefree shifted-time bound \(O_\epsilon(\omega^4 T X^{-3/320+\epsilon})\) for each mode to an absolute mask-tail budget would require a tail weight of order \(X^{-21/64}\). The literal tail has no such decay. This only rules out a strategy that replaces the signed tail by an absolute coefficient budget; no lower bound for the signed arithmetic sum follows.

## The obstruction survives summation over the full shared lattice

There is an exact two-time shared phase identity specific to this high family. In the determinant character put \(\mu=u+a_0B_0\), so \(\mu=a_0 B\bmod D_\times\). In the true lift coordinates put \(d(t,t')=t/S-t'/S'\). Then, term by term,
\[
 e_{D_\times}(-\ell_{r,j}\mu)=
 e\!\left(-r d(t,t')-j t/S\right)
 e_s\!\left(r(\overline Q\,\tau-\overline{Q'}\,\tau')+j\overline Q\,\tau\right).
\]
For the \(r\) term use \(a_0/D_\times\equiv 1/(sD_\times)-\overline{D_\times}/s\bmod1\), and \(\overline{D_\times}B\equiv\overline Q\,\tau-\overline{Q'}\,\tau'\bmod s\). For the \(jE\) term \(e_{D_\times}(-jE\mu)=e_Q(-j\overline{Q'}\mu)=e_Q(-j a_0 t)\), and apply the same reciprocal identity for the inverse of \(s\bmod Q\). No inverse at a nonunit is used. Thus the original \(z\)-character of the shared multiplier couples the left factor to \(z-r-j\) and the right factor to \(z-r\). These are only arithmetic arguments. The deterministic physical weights and hard prefix stay at \(z\).

For the same hard lift polygon \(\Omega_i\) write
\[
 W_i(r,j)=\int_{\Omega_i}e\!\left(-r(x/S-y/S')-j x/S\right)\,dx\,dy.
\]
The same fixed cone about the phase of a true reference pair gives \(|W_i(r,j)|\gg\mathcal V_i\) uniformly. On a fixed shared grid, compare this integral to the exact signed count by \(s\)-squares as in NONZERO-MASK.md. The phase has gradient \(O(T/P^2)\) on this high family in the physical expression just proved. Boundary squares cost \(O_s(J+J'+1)\), with \(J,J'\asymp P^2 A/T\) the literal interval lengths. Consequently this exact grid sum is \(W_i(r,j)/s^2+O_s(\mathcal V_i T/P^2)\), including every rounded boundary choice and any equality-line exclusion. Here \(T/P^2\asymp X^{-3/8}\). The estimate is an error bound on the original discrete coefficient, with no quadrature at the high centered representative required.

After this identity, finite inversion on the complete shared \(s\)-lattice shows that the signed completed term at \(z,r,j\), **after** summing all \(\tau,\tau'\), is
\[
 \begin{split}
 G(z)\,1_{(\beta+z-\ell_{r,j},D_\times)=1}\,
 e_{D_\times}(c_0\overline{\beta+z-\ell_{r,j}})\,
 \big[ W_i(r,j)& f^{(0)}_{h_L}(z-r-j)\,
       \overline{f'^{(0)}_{h_R}(z-r)}\\
 &+O_s(\mathcal V_i T/P^2)\big].
 \end{split}
\]
The expression is zero at a private veto, with no inverse taken there. The \(f^{(0)}\) are the true shared arithmetic factors on their original unit domains, of modulus one on those domains and zero elsewhere. In particular the two times are generally distinct on the full shared lattice. No endpoint phase, arithmetic sign or shared prime power was removed.

For every actual \(z\), first impose a legal class on \(z-r\bmod s\) for the right alias. For each such \(r\), impose a legal class on \(z-r-j\bmod s\) for the left alias. Each shared domain is nonempty on this native family. Both classes have step \(s\), coprime to the corresponding private modulus, so the same interval inclusion–exclusion count gives \(\gg_{s,\epsilon}T^2 A^{-1} X^{-\epsilon}\) private-unit modes surviving all gates. On those modes the formula has modulus \(\gg |G(z)|\mathcal V_i\). Hence \(\sum_{z,\ell\in\mathscr E}|\text{term after shared sum}|\gg_\epsilon\omega^4 T D_\times X^{-\epsilon}\) also holds. This proves the obstruction even for absolute budgeting after summation over all shared classes, on either original neighborhood. The lower bound with \(\omega^4 T\) uses the long native first-lobe hard block described above. The per-time statement remains valid on any actual hard prefix; there the factor is \(\sum_{\text{hard }z}|G(z)|\). The signed estimates below apply to all such prefixes with the same upper bound.

## Signed treatment of the high CRT stripe

For each \(z\) and each genuine \((t,t')\) in the hard stripe, expand the exact \(\widehat\chi\) before taking any absolute values. The factor \(D_\times\) from the completed trace cancels its normalization. Put \(\mu=u+a_0B_0\). Apart from the actual \(G(z)\), the fixed shared factor and the full shared phase already displayed, the resulting arithmetic sum on \({\mathscr E}\) is exactly
\[
 \sum_{r\le R_*}\sum_{1\le j\le L_*}
 1_{(\beta+z-\ell_{r,j},D_\times)=1}
 e_{D_\times}\!\left(c_0\overline{\beta+z-\ell_{r,j}}-\mu\ell_{r,j}\right).
\]
Here the \(c_0\) of TRACE-CORRELATION.md still has \(+h_L\) on the first private lattice and \(-h_R\) on the second. Thus both alias endpoint signs remain. The exact time factors multiply this signed sum, rather than being replaced by the coherent real part used to test the tail norm.

For the thick stripe put \(v=r+j\). Under CRT the summand factors into the two signed unit-inverse functions of v and r with their exact linear characters. The remaining coupling is the literal \(1\le v-r\le L_*\). Expand that interval on an auxiliary circle of integer size \(>2(R_*+L_*+1)\), so there is no false cyclic wrap. Its normalized Fourier \(\ell^1\) is logarithmic. For every such real linear twist the two actual r and v intervals can be completed separately on \(Q,Q'\). The complete inverse coefficients are units; the ordinary Kloosterman bound on the full composite moduli bounds the two completed intervals by \(O_\epsilon(\sqrt{Q}X^\epsilon)\) and \(O_\epsilon(\sqrt{Q'}X^\epsilon)\). The exact signed thick stripe therefore costs \(O_\epsilon(\omega^4 T P^2\mathcal V_i X^\epsilon)\) after the actual outer sums. This reaches the near-pair scale using signed cancellation. A power saving on the thick stripe and a bound on the untouched tail still need separate estimates.

A narrower high stripe does save a power. In general the argument below gives a relative factor \(X^{\lambda-137/320+\epsilon}\) for \(1\le j\le X^\lambda\), for every fixed \(0<\lambda<137/320\). Use \(\lambda=2/5\) for the explicit stripe. It lies inside the thick stripe since \(T/A\asymp X^{57/80}\). It contains \(\asymp T X^{2/5}\) high modes with the same exact CRT representation. Fix j in the previous signed formula. The r-sum is a single shifted private inverse on the four full disjoint factors (the shift now includes \(jE\)), with the exact linear phase \(-\mu r/D_\times\). On the squarefree-private subslice the uniform two-shift estimate of TRACE-CORRELATION.md is \(O_\epsilon(T X^{-17/320+\epsilon})\) on this literal r interval. Its proof permits the arbitrary shift and this actual linear twist, and there is no deterministic endpoint Fourier loss because \(G(z)\) is outside the r sum. Keeping the fixed true shared coefficients, summing j, the actual hard z and original pair set gives
\[
 O_\epsilon\big(\omega^4 T^2\mathcal V_i\,X^{2/5-17/320+\epsilon}\big)
   =O_\epsilon\big(\omega^4 T P^2\mathcal V_i\,X^{-9/320+\epsilon}\big).
\]
This applies separately to the two original neighborhoods and to their union.

For clarity, after adding the earlier low-band theorem, the unresolved nonzero-mode term on this squarefree-private subslice is the exact sum
\[
 D_\times\!\sum_{z\ {\rm hard}} G(z)
 \sum_{\substack{|\ell|>X^{23/20}\\\ell\notin\mathscr E_{2/5}\\
                 (\beta+z-\ell,D_\times)=1}}
 e_{D_\times}(c_0\overline{\beta+z-\ell})
 \sum_{\tau,\tau'\bmod s}
 {\cal S}_{\tau,\tau'}\,\widehat\chi_{i;\tau,\tau'}(\ell)\,
 e_s\!\left(-(\overline Q\,\tau-\overline{Q'}\,\tau')z\right)
 e_{D_\times}(-a_0B_0\ell).
\]
Here \(\ell\) runs over centered representatives of the full finite private lattice, and \(\mathscr E_{2/5}\) is the paid narrow stripe. The wide stripe estimate bounds only \(\mathscr E\). Its absolute obstruction leaves the displayed signed residual open, along with the original order-zero aggregate and signed near sum.

## Replay

Run python3 -IB check_high_mask.py. The inherited native replay checks both phases, exact full shared powers, both literal endpoints, and the original hard q and frequency intervals. The new checks certify high centred frequencies on actual large periods, the exact CRT reference phase for native interval points, shifted private and shared units and separate vetoes, the exact two-time full shared identity, and the signed splitting into the two private variables. The finite replay verifies the algebra and exact exponent budget; it does not assert that the actual huge composite fixtures are squarefree or enumerate the whole high tail.
