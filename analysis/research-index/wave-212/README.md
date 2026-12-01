# A303656 independent audit · Wave 212

| PR | Audit result | Scope |
|---|---|---|
| [#2019](https://github.com/Samsen879/a303656/pull/2019) | The nonrational affine-ray proof and finite residual-order argument pass. | Eventual same-kernel spacing for every fixed finite rational upper slope. |
| [#2022](https://github.com/Samsen879/a303656/pull/2022) | Both embeddings, uniform constants and exact endpoints support \(N(R)=800(6R+5)^2\). | Integral \(R\ge1\), or use the ceiling of a rational upper slope. |
| [#2018](https://github.com/Samsen879/a303656/pull/2018) | Three new literal five-row targets and the full focused join replay. | The 125,106,783-record focused family was rebuilt. The separate 28-chamber aggregates are upstream evidence. |
| [#2024](https://github.com/Samsen879/a303656/pull/2024) | All-prime denominator theorem, positivity and the numerator norm restriction pass. | Monic separable rational support coprime to \(H\) with an actual rational ordinate. |

## #2019 · Nonrationality on every exceptional ray

The determinant \(G\) must be integral for a repeated squarefree kernel. The pure restriction \(f(u)=F(u,0)\) is nonrational, since the radical in \(Q+\sqrt P\) changes sign under conjugation and \(P=Q^2+17600u^2\) is squarefree. A nonzero pure coefficient above order \(2R\) therefore exists. Retaining sufficiently high total degree and clearing denominators makes trace subtraction integral. Off finitely many affine exceptions, the large separated absolute exponents make the first term dominate, and the remainder is smaller than the selected pure-exponent scale. Every exceptional line is a bounded-value equation for one exponent or a signed difference of two exponents.

On a ray \(n=n_0+rk,\ \ell=\ell_0+pk\), put \(s=r+p\) and \(x=q^{-k}\). The substituted polynomials \(P(\xi x^r),P(\zeta x^s)\) have simple roots because \(P(0)=1\), \(P\) has simple roots, and the monomial substitutions are unramified away from zero in characteristic zero. The second has \(4p\) more roots, leaving at least \(4p\) odd-multiplicity roots in the product. Its radical is nonrational and has a nonzero coefficient in the determinant.

With \(M=2(r+s)\), the determinant's rational terms and the trace terms have Laurent exponents in \([-M,M]\). The radical multiplier has exponents in \([-M,0]\). After scaling by \(x^M\), the rational part has degree at most \(2M\), the radical multiplier at most \(M\), and the radicand degree is \(2M\). Their norm is nonzero of degree at most \(4M\) and both scaled factors are regular at zero. The resulting nonzero decaying residual therefore has first order at most \(4M-M=6(r+s)\). Noninteger limits are separated exactly in the quadratic field. Integer limits leave this finite first nonzero order, giving a terminating cutoff on each ray. Independent modular polynomial controls reproduce both substituted degrees, squarefreeness and the gcd degrees.

## #2022 · Uniform quadratic cutoff

The equation \(w+w^2=4400z^2/Q(z)^2\) gives \(w\) integral coefficient by coefficient; the remaining inverses in \(F\) have constant term one. Rationalizing \(u^4(f-T_d)\) for \(d=2R\) gives a polynomial part of degree at most \(d+4\) and a coefficient of \(\sqrt P\) of degree at most two. Its norm is nonzero of degree at most \(2d+8\), giving a pure term \(2R<i_*\le4R+4\). With \(L=6R+5\), the Taylor error has at least two extra powers of \(q^{-n}\) beyond the selected term. Cauchy's estimate summed over total degrees yields the stated \(q^{2L+1}\) coefficient budget and \(q^{2L+3}q^{-(L+1-2R)n}\) remainder. Off the affine exceptions the \(K=2L+3\) gap gives dominance and strict magnitude below one.

Vertical and exterior-slope lines have \(n\le3L\), since the endpoint slopes \(1,R\) are integral and a nonzero integer linear form at the closer endpoint has magnitude at least one after division by \(n\). On the remaining rays, \(0\le n_0<r\), \(1\le r\le p\le2L\), and \(\ell_0=(p/r)n_0+\delta\), with \(|\delta|<3L/r\). With \(B=2+\lceil3L/(rp)\rceil\), both \(rB,pB\le9L\). Conjugation reverses the \(q\)-powers of the offsets and preserves \(x\). The margins \(rB-|n_0|>1\), \(pB-|\ell_0|>1\) put both embeddings in the analytic bidisk on \(|x|=q^{-B}\).

For a growing or constant ray term \(e'=ir+(j-2)p\le0\), we have \(j\le1\), \(|e'|\le2p\) and \(|e_0|\le2p+6L/r\le10L\). Thus the trace sum is bounded by \(q^{30L+1}\) on the circle, and \(|h|^{-2}\le q^{28L}\) bounds the determinant. Both residual embeddings are bounded by \(q^{31L}\). The principal parts cancel coefficientwise, with algebraic integers for all remaining coefficients. For \(A=31L\), Cauchy gives \(|c_j|,|\bar c_j|\le q^{A+Bj}\). The nonzero integer norm of \(c_0-k\) for a nearest integer \(k\) gives distance \(>q^{-(A+1)}\) in the noninteger case. In the integer case the first nonzero \(c_j\) has \(|c_j|\ge q^{-(A+Bj)}\), and the geometric tail divided by that leading term is at most \(q^{2A+B(2j+1)-k}/(1-q^{-(k-B)})\) at ray parameter \(k\). With \(j\le J=6(2r+p)\), the common ray threshold suffices for both sign and magnitude. Its three contributions to the \(n\)-budget are at most \(124L^2\), \(648L^2+9L\), and \(8L\), giving \(772L^2+17L<800L^2\).

The independent checks test \(N(R)-1\), \(N(R)\), and \(N(R+1)-1\) and recover all three modular original-\(W\) controls. The exact frozen-start \(R_*(E)\) is
\[
38064086244995605107100075179016755675899734915695057634442350170323411311214565369411825974148012621126149320494 .
\]
Both direct replays ran the byte-identical protected 9/47/e73 input. The new spacing bound concerns repeated kernels. A tenth positive remains open.

## #2018 · Three literal witnesses and the rebuilt focused join

An independent place-value decoder reconstructs eight original controls and both focused records. The three new positive controls change both axes from all four previous witnesses, including reciprocals. Exact height, both original norm identities, both heads, all 49 physical reads and all 42 inert reads pass.

| \(U\bmod2^{32}\) | Exact \(n/H\) enclosure | Physical rows |
|---:|---|---|
| 3574642075 | \([1.3264,1.3265)\) | 73, 1181, 29, 53, 956353 |
| 2964039003 | \([1.1426,1.1427)\) | 73, 1181, 29, 53, 956353 |
| 749130907 | \([1.8963,1.8964)\) | 73, 1181, 29, 53, 956353 |

A fresh C++17 build ran the complete focused query over all five specified 32-factor chambers and the full interior-phase plus catalog. It reproduced 125,106,783 projected minus records and 134 joins, with stdout equal to the pinned receipt byte for byte. None retains all six required base rows. The two five-base-row records are plus addresses 34662954333 and 36465101474 for the same target, 318189851. Their exact plus factors multiply to \(S\). The target passes \(1181,29,5501,53,956353\), misses 73 and fails inert 11. The controls output is also byte-identical. The three separate 28-chamber searches were outside this rebuild.

The search retains both signs at each indexed row and evaluates the remaining reads jointly on the complementary products. Necessary separate quadratic height windows yield outward log intervals. The bucket cutoff subtracts the full right-half interval width before pruning, preserving compatible overlaps. The exclusion applies to the focused family.

## #2024 · Global denominator and numerator restrictions

By multiplicativity of the Gauss norm, \(v_p(D)\) is the sum of the absolute negative depths over the roots. An outer local component contributes \(f|v_F(\alpha)|\). At an inert prime where \(J_6\) is a unit, the outer ordinate has square class \(-1\), forcing even residue degree. The independent factor check isolates 863 as the sole inert prime dividing \(J_6\). Its valuation is two, and the shifted fifth-degree coefficient is a unit. For \(0<a<2\), the fifth-degree term dominates and the ordinate valuation is \(-33a\), forcing even normalized depth. At \(a=2\) the contribution is even directly. For \(a>2\) the leading term dominates and again forces even residue degree. Separate rational controls check all three cases. Thus every inert denominator exponent is even.

For \(P(t)=DS(t)\), the outer valuations cancel the denominator. An integral root at \(t\) has even distance valuation at inert primes outside \(G(t)J(0)\). At 3 and 7 the depth breakpoints \(2,8/3,8\) have even normalized distances at the ties. The literal valuation and unit checks give even distance or even residue degree on each of the open intervals. Real roots must be below \(t\) because \(G(x)>0,\ J(x-t)>0\) for \(x>t\), and conjugate complex factors contribute positively. This proves \(P(t)>0\) and the two-square restriction after removing the common prime support with \(M\).

The finite-panel controls were independently rebuilt by CRT, with signed words checked by resultants. Both pass at \(23,31,47\). Their exact denominators are \(1416199141317636315306772561\) and \(4248597423952908945920317683\). The second has \(v_3(D)=1\) and consequently no global rational ordinate. Original \(T,C\) remain open.

## Sealed replay

    python3 -I -B check.py --full

The manifest covers source identities and raw streams. The polynomial checks use SymPy and the focused join uses g++ with C++17. Historical #367, #356, #693 and #765–774 scopes and the genuine global #1529/#1629 records are unchanged. The #1966 analytical gap-tail and endpoint estimates remain pending.
