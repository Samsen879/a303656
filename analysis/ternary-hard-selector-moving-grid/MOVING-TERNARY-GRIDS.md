# Moving completion grids in a hard ternary interval

There is a signed obstruction to carrying over the common-grid estimate when the grid moves with the displacement. The same toy model gives a repair for large motion when the residue incidence survives recentering. Both statements concern the synthetic model below.

## A repair in terms of the actual mode

Use the branch notation of [the weighted shift-set lemma](ABSTRACT-TERNARY-SHIFT.md). In each active coordinate replace the frequency center \(a_i/n_i\) by \(a_i/n_i+\gamma_i(h_i)\). Write
\[
  \gamma_i(h_i)=\gamma_i^0+k_i(h_i)/n_i+\varepsilon_i(h_i)
       \pmod 1,\qquad |\varepsilon_i(h_i)|\le 1/(2n_i),
\]
where \(\gamma_i^0\) is fixed and \(k_i(h_i)\) is an integer obtained by rounding relative to \(\gamma_i^0\). The actual integer label is \(b_i=a_i+k_i(h_i)\bmod n_i\). At fixed \(h_i\), its admissible labels still lie in one class modulo \(q_i\). Assume that for each fixed \(b_i\), the admitted \(h_i\) lie in at most \(K_i\) classes modulo \(q_i\), after the reindexing.

Then the moving-grid majorant satisfies the common-grid estimate (1) of the weighted shift-set lemma with the additional factor \(O_d(\prod_i K_i)\), uniformly in the original hard intervals. The axis estimate (2) has factor \(O(K_i)\). In particular \(K_i=1\) preserves the common-grid powers even for large motion. A sufficient small-motion condition is \(\|\gamma_i(h_i)-\gamma_i^0\|\le C/T\) for fixed \(C\); alternatively, this condition works directly without relabeling.

Indeed for \(D\in\{B,T\}\), \(E_D(t)=\min(C_1D,\|t\|^{-1})\) satisfies
\[
 E_D(t+v)\le (1+C_1D\|v\|)E_D(t)
\]
by the circle triangle inequality. This costs a bounded factor for each rounding remainder since \(B\le T\asymp n_i\). The fixed-\(b\) lattice count now has at most \(\prod_i K_i\) boxes of residue classes modulo \(D_iq_i\), by coprime CRT. The alternate count at fixed displacement is unchanged because relabeling preserves a single class in that direction. Thus the first bound \(P+U_{\mathrm{iso}}\) becomes \(K(P+U_{\mathrm{iso}})\) while the second bound \(V\) is unchanged. For \(K\ge1\),
\(\min(K(P+U_{\mathrm{iso}}),V)\le K(P+\min(U_{\mathrm{iso}},V))\).
The argument on one active axis uses \(E_B\) and is the same. This proves the stated repair, with no approximation to a hard selector. For motion within \(C/T\) the direct kernel comparison with the fixed reference centers also gives a bounded factor.

## Synthetic signed model and exact support

Use \(P=5^k\), \(X=P^{80}\), \(n=T=P^{64}\), \(q=P^{32}\) and the same even period \(m=2(P^{30}+1)\) in all three coordinates. Thus \((m,n)=1\). Take \(B=P^{57}\), \(I_i=[0,T-1]\cap\mathbb Z\), \(\sigma=(1,1,-1)\), \(H_0=T/m\), \(L_0=B/m\), \(u=n^{1/4}=\sqrt q\) and \(\eta=n^{-1/8}\). Put \(e(t)=\exp(2\pi i t)\) and let
\[
 f_\rho(x)=\eta\,e\!\left(\frac{\rho x^2}{2mn}+\frac{x^2}{200T^2}\right),
 \qquad
 S_\rho(J)=
 \sum_{\substack{x_i\in I_i\\x_1+x_2-x_3\in J}}\prod_{i=1}^3 f_\rho(x_i),
 \qquad J=(0,B]\cap\mathbb Z .
\]
Use the reference chirp \(g(x)=\eta e(x^2/(2mn))\) for completion. For an integer midpoint \(x\) and displacement \(mh\), its exact paired correlation is \(\eta^2 e(hx/n)\). Its unnormalized Fourier coefficient modulo \(n\) is \(n\eta^2=\sqrt n\,u\) at \(a=h\bmod n\) and zero elsewhere. Thus it has \(D_i=1\) and the valid branch gate \(a_i\equiv h_i\bmod q\), with the usual one-class property in both directions. The deformation from \(g\) to \(f_\rho\) adds the exact grid motion
\[
 \gamma_\rho(h)=(\rho-1)h/n+mh/(100T^2).
\]
For \(0<|mh|\le T\) this motion is genuinely off the \(1/n\) lattice. Its rounding remainder has size at most \(1/(100T)\), and the relabeled mode is \(b=\rho h\bmod n\). At fixed \(b\bmod q\), the number of possible classes under the relabeled gate is either zero or exactly \((\rho,q)\). In particular \(\rho=0\) collapses to one physical class with \(q\) displacement classes, and \(\rho=3\) preserves the one-class bound. The small nonzero rounding remainder is present in both cases.

Here is the hard-window identity used throughout. For \(\delta_i=mh_i\), \(s=\sum_i\sigma_i\delta_i\), both shifted tuples about an integer midpoint are admitted exactly on
\[
 x_i\in(I_i-\delta_i/2)\cap(I_i+\delta_i/2),\qquad
 \sum_i\sigma_i x_i\in(J-s/2)\cap(J+s/2).
\]
All shifts in this display are integers because \(m\) is even. The \(J\)-intersection is taken with its literal inclusivity before any Fourier integral, so every endpoint atom is accounted for.

## Quantified obstruction and contrasting repair

For \(\rho=0\), all phases in \(S_0\) have arguments in \([0,3/200]\) in cycle units. For \(0\le j\le B<T\), the exact number of triples with \(\sum_i\sigma_i x_i=j\) is
\[
 N_j=T^2-\frac{j(j+1)}2-\frac{(T-1-j)(T-j)}2.
\]
The two subtractions are the triangular counts for \(x_1+x_2<j\) and \(x_1+x_2>T-1+j\). In the stated scales \(N_j\asymp T^2\) uniformly. Taking real parts of the original phases gives
\[
 \Re S_0(J)\gg \eta^3T^2B=T^{13/8}B,\qquad
 \frac{\Re S_0(J)}{T^{7/4}\sqrt B}\gg X^{41/160}.
\]
The signed ratio is for a genuine sum of functions \(f_0\) and holds with a nonzero off-lattice remainder. No unweighted majorant is being used as a lower bound for this signed sum.

The failure is also visible independently on the moving branch majorant. A subfamily of \(\asymp H_0^2L_0\) real displacement triples has all coordinates nonzero, \(|mh_i|\le T/8\) and \(|s|\le B/8\). To count it, choose the first two positive \(mh_i\) in \([T/64,T/32]\) and the third within \(B/8\) of their sum. For each such triple keep its single admitted mode \(a_i=h_i\bmod n\). The translated modes for \(\rho=0\) lie \(O(1/T)\) from zero. In a \(\theta\)-interval of length \(\asymp 1/T\) about zero the three \(n^{-1}E_T\) factors are bounded below by constants and \(E_B\gg B\). The normalized majorant is therefore \(\gg u^3 B/T=X^{41/80}\). On a common grid the same branch parameters at these scales have the bound \(O((1+\log T)^4)\) by (1) of the shift-set lemma.

For \(\rho=3\), the reindexing repair instead gives the common-grid upper bound
\[
 |S_3(J)|\ll_\epsilon X^\epsilon T^{7/4}\sqrt B
             \asymp X^{-1/160+\epsilon}(mn)^{3/2}.
\]
For completeness, average over the shifts \(\delta_i=mh_i\) with \(0\le \delta_i\le cT\) and \(|\sum_i\sigma_i\delta_i|\le cB\), for fixed small \(c>0\). Their count is \(N\asymp H_0^2L_0\), by the same slab count, and each difference has multiplicity at most \(N\). Cauchy on the union of the translated finite hard regions costs \(O(T^2B)\) support points. For an active support of size \(d\), the absolute correlation sum divided by \(N\) is
\[
 O_\epsilon\left(
 X^\epsilon T^{3-d}T^{d/2}\frac{H_0^{d-1}L_0}{H_0^2L_0}
 \right)
 =O_\epsilon(X^\epsilon m^{3-d}T^{d/2}).
\]
For \(d=2,3\) this uses the repaired joint estimate with \(K_i=1\) and complete coefficient factor \(\sqrt n\); for \(d=1\) the active hard interval has length at most \(B\) and the repaired axis estimate applies. Inactive factors are bounded by 1. The zero displacement after normalization costs \(O(m^3)\). Since \(m\ll\sqrt T\), the normalized total is \(O_\epsilon(X^\epsilon T^{3/2})\). Combining with the support gives the displayed bound. The constants in these upper bounds are uniform for the closed or open variants at either end of \(J\).

For both \(\rho\)'s the exact changes from \((0,B]\) to \([0,B]\), and from \((0,B)\) to \((0,B]\), are the respective weighted sums on \(j=0,B\). For \(\rho=0\) each difference has positive real part \(\asymp\eta^3 T^2\). Their relative size is \(O(B^{-1})\) of the signed obstruction, and either convention retains the obstruction. For \(\rho=3\) the endpoint identities still hold with their original oscillatory phases.

## Exact local replay

Run `python3 -IB check_moving_ternary_grids.py` in this directory. It uses a finite instance with shorter box sides than \(T=n\). It checks the exact Fourier coefficient, physical/off-grid labels, collapse and repaired CRT incidence, both translated hard intersections and both weighted endpoint atoms. Phase exponents are rational and the checks use integer histograms or exact fractions. The asymptotic inequalities are proved above.
