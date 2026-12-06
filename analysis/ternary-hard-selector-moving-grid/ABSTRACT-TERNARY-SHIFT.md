# A weighted shift-set lemma and a ternary hard interval test

This is a portable version of the mechanism in [JOINT-FREQUENCY-BOUNDARY.md](../q4-joint-frequency-boundary-increment/JOINT-FREQUENCY-BOUNDARY.md). The application below is a toy signed ternary sum with a single interval selector. It does not identify that sum with an A303656 expression.

## Abstract weighted shift-set bound

Write \(e(t)=\exp(2\pi i t)\) and \(e_n(t)=e(t/n)\). Fix an integer dimension \(d\ge2\), \(1\le B\le T\), comparable positive integer periods \(m_i\asymp M\), and \(n_i\asymp T\). Write \(H_0=T/M\ge1,\ L_0=B/M\ge1\), and take signs \(\sigma_i\in\{-1,1\}\). Use a set of **nonzero active coordinates** \(h=(h_1,\ldots,h_d)\) with
\[
 0<|h_i|\ll H_0,\qquad \left|\sum_i\sigma_i m_i h_i\right|\ll B .
\]
The implicit comparability and support constants are fixed. Difference multiplicities may be at most the cardinality of the original shift set, as in an exact simultaneous Cauchy expansion. The natural normalization for this support is \(H_0^{d-1}L_0\).

A branch in coordinate \(i\) has a divisor \(D_i\mid h_i\), class modulus \(q_i\mid n_i\), \((D_i,q_i)=1\), coefficient weight \(w_i=\sqrt{D_i}u_i\), and \(0<u_i\le\sqrt{q_i}\). At fixed complete index \(a_i\bmod n_i\), at most one class mod \(q_i\) of \(h_i\) is admitted. At fixed \(h_i\), at most one class mod \(q_i\) of \(a_i\) is admitted. A fixed bounded number of classes can be split into finitely many branches. These are conditions on the same incidence, including empty cases. Let \(U_*=\prod_i u_i\) and \(q_*=\max_i q_i\). Define \(E_D(t)=\min(CD,\|t\|^{-1})\), with the finite value at zero and fixed \(C\) covering the actual interval lengths. The branch average is
\[
 \mathfrak M=
 \frac{\prod_i w_i}{H_0^{d-1}L_0}
 \int_{\mathbb R/\mathbb Z} E_B(\theta)
  \sum_{\substack{h\ {\rm in\ the\ stated\ support}\\D_i\mid h_i\ \forall i}}
  \prod_i\left(n_i^{-1}\sum_{a_i\ {\rm admitted\ at}\ h_i}
       E_T(\sigma_i\theta+a_i/n_i)\right)d\theta .
\]
Fixed centers may be translated, but the completed grid centers must be **common over the displacements**, as happens when real linear twists subtract to constants in the exact correlation. Literal interval endpoints are otherwise free.

With \(\Lambda=1+\log(2T)\) and \(C_d\) depending only on the displayed geometric constants and \(d\),
\[
 \mathfrak M\le C_d\Lambda^{d+1}
 \left[
  (1+L_0^{-1})\prod_i(1+u_i/\sqrt{H_0})
  +\frac{U_*}{H_0^{d/2}}
  +\frac{U_*}{\sqrt{H_0^{d-1} L_0 q_*}}
  +\frac{U_*}{H_0(H_0^{d-2}L_0)^{(d-2)/(2(d-1))}}
  +\frac{U_*}{L_0q_*}
 \right]. \tag{1}
\]
For one active coordinate with \(0<|h|\ll L_0\), a literal interval of length \(O(B)\), and zero residual real linear twist, the corresponding normalized completion majorant is
\[
 \ll \Lambda\bigl(1+u/\sqrt{H_0}+L_0^{-1/2}\bigr). \tag{2}
\]
These estimates do not require independence of the displacement coordinates in the slab.

### Proof

The hard-kernel estimate used in the earlier two-coordinate proof is dimension-free. For a single residue class \(a\bmod q\) on the complete modulus \(n\asymp T\), its normalized \(E_T\) grid is pointwise \(O(\Lambda)\), and its integral against \(E_B\) is \(O(\Lambda^2(1/q+B/T))\). Indeed \(E_B*E_T(x)\ll\Lambda E_B(x)\) by separating the two circle distances at \(\|x\|/2\), or using the \(B\)-supremum if \(\|x\|\le1/B\). The translated grid sum of \(E_B\) is \(O(\Lambda/q+B/T)\) after normalization, by counting the nearest points separately and the rest harmonically. Apply this weighted estimate to the largest \(q_i\) and the pointwise estimate to the others. This gives \(O_d(\Lambda^{d+1}(1/q_*+L_0/H_0))\) for each fixed-displacement grid product. The full grids cost \(O_d(\Lambda^{d+1})\).

First count at fixed complete indices. The \(h_i\) then lie in one class each modulo \(r_i=D_i q_i\), by coprime CRT. Relabel them so \(r_1\le\cdots\le r_d\). Fix the other coordinates first and count coordinate 1 in the thin interval. The count is at most a constant times
\((1+L_0/r_1)\prod_{i\ge2}(1+H_0/r_i)\).
After weighting by \(\prod_i w_i\) and dividing by \(H_0^{d-1}L_0\), the terms using \(L_0/r_1\) are bounded by \(\prod_i(1+u_i/\sqrt{H_0})\). Here \(D_i\ll H_0\) on nonzero support and \(w_i/r_i\le1\). When coordinate 1 instead uses its \(+1\) but at least one thick coordinate \(j\) uses \(H_0/r_j\), pair \(w_1w_j/r_j\le\sqrt{r_1/r_j}\le1\). The same bound with an extra \(L_0^{-1}\) applies. This leaves the isolated contribution
\[
 U_{\rm iso}=\frac{U_*\sqrt{\prod_iD_i}}{H_0^{d-1}L_0}.
\]

Next count displacements with the actual divisor restrictions but before the frequency congruences. Relabel by \(D_1\le\cdots\le D_d\) in this count. Each of the \(d-1\) fixed coordinates is a **centered nonzero multiple**, so there are \(O(H_0/D_i)\) choices with no extra \(+1\). The thin coordinate has \(O(L_0/D_1+1)\) choices. After weighting, normalizing and applying the restricted-grid estimate to each allowed pair of classes, the alternative is, up to \(O_d(\Lambda^{d+1})\),
\[
 V=U_*\left((\prod_iD_i)^{-1/2}
          +L_0^{-1}\sqrt{D_1/\prod_{i\ge2}D_i}\right)
              (L_0/H_0+1/q_*).
\]
Retain the non-isolated terms from the first count and take the minimum of \(U_{\rm iso}\) with the four positive terms of \(V\) separately. The two density terms are paid by their geometric means with \(U_{\rm iso}\), yielding \(U_*/H_0^{d/2}\) and \(U_*/\sqrt{H_0^{d-1}L_0q_*}\). The \(1/q_*\) edge term is at most \(U_*/(L_0q_*)\) outright. For the last edge put \(A=(\prod_{i\ge2}D_i)^{1/2}\); then \(\sqrt{D_1}\le A^{1/(d-1)}\). The relevant minimum is bounded by
\[
 U_*\min\left(\frac{A^{d/(d-1)}}{H_0^{d-1}L_0},
             \frac{A^{(2-d)/(d-1)}}{H_0}\right)
 \le \frac{U_*}{H_0(H_0^{d-2}L_0)^{(d-2)/(2(d-1))}} .
\]
Split at \(A^2=H_0^{d-2}L_0\). This proves (1). In particular the ternary edge loss is \(U_*/(H_0^{5/4}L_0^{1/4})\); using only \(D_1\ll H_0\) would give the weaker \(U_*/(H_0\sqrt{L_0})\).

On one axis the literal active interval has length \(O(B)\), so use the short \(E_B(a/n)\) grid. The isolated term at fixed mode is \(\sqrt D\,u/L_0\) and the rest is bounded. At fixed displacement the shorter grid and centered nonzero count give the alternative \((u/\sqrt D)(1/q+B/T)\), up to logs. Geometric means with the isolated term give \(u/\sqrt{L_0q}\le 1/\sqrt{L_0}\) and \(u/\sqrt{H_0}\). This proves (2).

## Separate application to a ternary selector

Let \(X\) grow, and take \(T\asymp X^{4/5}\), \(m_i\asymp M\asymp X^{3/8}\), \(n_i\asymp T\), \(B\asymp X^{57/80}\), \(Q_i=m_i n_i\), \((m_i,n_i)=1\), with every prime of \(n_i\) at least five. For unit \(c_i\bmod Q_i\), integer \(\beta_i\), and real \(\alpha_i\), let
\[
 f_i(x)={\bf1}_{(\beta_i-x,Q_i)=1}
      e_{Q_i}\big(c_i\overline{\beta_i-x}\big)e(\alpha_i x).
\]
On arbitrary consecutive integer intervals \(I_i\) of lengths at most \(T\) and \(J\) of length \(B\), use the literal signed sum
\[
 S_3=\sum_{\substack{x_i\in I_i\\ x_1+x_2-x_3\in J}}\prod_{i=1}^3 f_i(x_i).
\]
The reciprocal coefficients may have either sign. Endpoints can be induced by arbitrary fixed real cuts with either specified inclusivity. Then
\[
 |S_3|\ll_\epsilon X^\epsilon T^{7/4}\sqrt B
       \ll_\epsilon X^{-1/160+\epsilon}\prod_{i=1}^3\sqrt{Q_i}. \tag{4}
\]
This is a transfer for the defined toy sum only.

Split \(f_i\) by the exact CRT into its \(m_i\)-periodic factor and the \(n_i\)-factor and real twist. Use all simultaneous shifts \(h_i m_i\in[0,cT]\) with \(|h_1m_1+h_2m_2-h_3m_3|\le c B\), for fixed small \(c>0\). Their cardinality is \(\asymp H_0^2L_0\): for a lower bound choose the first two shifts in \([cT/8,cT/4]\) and then the third in a \(B\)-length interval about their sum. Average exactly and then apply Cauchy after removing the periodic factors of modulus at most 1. The enlarged support has \(O(T^2B)\) points, by fixing the first two coordinates. Each difference has multiplicity at most the original shift-set cardinality.

For each resulting difference \(\delta_i=m_i h_i\), intersect each \(I_i\) with \(I_i-\delta_i\) and put \(K=J\cap(J-\sum_i\sigma_i\delta_i)\). Linear phases subtract to the exact signed factor \(e(\sum_i\alpha_i\delta_i)\). For \(d\ge2\) active variables, fix the inactive variables (their residual factors are unit gates) and let \(C_0\) be their signed sum. On the open inactive gates the active sum equals
\[
 e\Big(\sum_i\alpha_i\delta_i\Big)
 \int_{\mathbb R/\mathbb Z}\mathscr D_{K-C_0}(-\theta)
          \prod_{\mathrm{active}\ i} A_i(\sigma_i\theta)\,d\theta ,
\]
where \(\mathscr D_V(t)=\sum_{j\in V}e(jt)\) and \(A_i(t)\) sums the residual reciprocal difference with factor \(e(tx)\) over \(I_i\cap(I_i-\delta_i)\), including both residual unit gates. If \(u=\beta_i-x\), the complete inversion of the residual difference has factors \(e_{n_i}(a u)\). Hence each \(A_i(t)\) uses the hard interval kernel at \(t-a/n_i\), with constant multiplier \(e_{n_i}(a\beta_i)\). Relabel the complete mode by its negative to use (1). The common \(E_T\) envelope holds independently of the actual intersected interval endpoints. For \(d=1\), fix the other two variables and retain the actual shorter interval cut by \(K\). There is no residual real linear twist, so (2) applies.

The full-conductor coefficient profile, proved separately below, applies to every active variable. Its actual complete amplitude factor is \(\sqrt{n_i}\), with subpower branch count and \(u_i\le n_i^{1/4}\). No factor has to be removed from a conductor. At these scales \(H_0\asymp X^{17/40}\), \(L_0\asymp X^{27/80}\), and \(u_i\ll X^{1/5}\). For \(d=3\), \(U_*/(L_0 q_*)\le\min_i u_i/L_0\) and \(U_*/\sqrt{q_*}\) is at most a product of two \(u_i\)'s. In particular the critical ternary edge of (1) satisfies
\[
 U_*/(H_0^{5/4}L_0^{1/4})\ll X^{-1/64}.
\]
The other terms of (1) and (2) are \(O(1)\). In dimension three the exponents for \(U_*/H_0^{d/2}\), \(U_*/\sqrt{H_0^{d-1}L_0q_*}\) and \(U_*/(L_0q_*)\) are at most \(-3/80,-31/160,-11/80\), respectively. In dimension two the same three exponents are at most \(-1/40,-29/160,-11/80\), and the edge is \(U_*/H_0\). Each factor \(u_i/\sqrt{H_0}\) is \(O(X^{-1/80})\).

For a fixed active support of size \(d\), the weighted displacement sum before division by the full shift-set cardinality costs
\(O_\epsilon(X^\epsilon T^{3-d} H_0^{d-1}L_0 T^{d/2})\). After division this gives the bracket \(O_\epsilon(X^\epsilon M^{3-d}T^{d/2})\). The zero displacement has bracket \(O(M^3)\). Since \(M\ll\sqrt T\), their sum is \(O_\epsilon(X^\epsilon T^{3/2})\). The support multiplier \(T^2B\) then gives (4). A sum of such toy terms with arbitrary exact outer signed weights satisfies the corresponding bound with their absolute sum only at the last step. This does not invoke a surrogate for a hard endpoint.

With \(m_i,n_i,T\) at the same scales, the bound \(X^\epsilon T^{7/4}\sqrt B\) holds throughout \(B\asymp X^b\), \(13/20\le b<29/40\), by the same exponent ledger. The lower endpoint comes from \(3/5\le[5(17/40)+(b-3/8)]/4\). The relative power saving is \(29/80-b/2>0\). This range is sufficient for the stated proof.

## Arithmetic prerequisite for the toy application

Here is the profile for an arbitrary \(n\) coprime to \(m\) with primes \(p\ge5\). Write the phase in the complete variable as
\[
 F(x)=c((x+mh)^{-1}-x^{-1})+b x
\]
on its two unit gates. The sign of \(mh\) can be either one. The local \(c\) is a unit and the local \(b\) is the Fourier index times a fixed unit after CRT. The argument below gives the same profile for the \(h\)-dependent phases of each of the three variables separately.

At \(p^k\parallel n\), let \(g=\min(v_p(h),k)\). When \(0<g<k\), sum lifts from \(p^{k-g}\) to \(p^k\). They vanish unless \(p^g\mid b\), and otherwise contribute a factor \(p^g\) and the reduced phase
\[
 -c(mh/p^g)/(x(x+mh))+(b/p^g)x\bmod p^{k-g}.
\]
Modulo \(p\) the reciprocal part is a unit times \(x^{-2}\), and its second derivative is a unit on the gate. When \(g=k\) the complete sum is a unit Ramanujan sum. For reduced exponent one use the rational additive Weil bound. Its pole orders are at most two, and there are at most two finite poles and one at infinity, so an absolute constant suffices. For higher exponents the simple stationary roots give \(O(p^{(k-g)/2})\) on the reduced modulus. Together these terms admit \(C p^{k/2}\sum_{a=0}^k p^{a/2}{\bf1}_{p^a\mid h}\). The original \(g=0\) exponent-one term obeys the same finite-field bound. The original exponent-two term costs \(O(p)\) because the first derivative has at most four roots on the gates modulo \(p\).

For \(g=0\) and \(k\ge3\), the only nonsimple stationary discs have \(x+mh=\zeta x\bmod p\) for a nontrivial cube root \(\zeta\). At \(x_\zeta=mh/(\zeta-1)\) and \(b_\zeta=c(\zeta-1)^3/(mh)^2\) one has \(F''(x_\zeta)=0\). On the disc \(x=x_\zeta+y,\ y\in p\mathbb Z_p\),
\[
 F'(x)=b-b_\zeta+y^2 V(y),\qquad V(0)\in\mathbb Z_p^\times .
\]
The reciprocal Taylor series make \(V\) integral on the disc. The map \(y\mapsto y\sqrt{V(y)/V(0)}\) with root \(1\bmod p\) is congruence-preserving and bijective on every finite reduction of the disc. The difference between the square root values has at least the valuation of the difference of the inputs, and the extra factor \(y\in p\mathbb Z_p\) then proves the isometry. Thus the number \(R_\nu\) of derivative roots on the disc modulo \(p^\nu\) is at most
\[
 2\sum_{s=1}^\nu p^{s/2}{\bf1}_{b\equiv b_\zeta\bmod p^s}.
\]
Indeed if \(v_p(b-b_\zeta)\ge\nu\) the square equation has at most \(p^{\lfloor\nu/2\rfloor}\) roots. If the valuation is \(2a<\nu\) there are either zero or \(2p^a\) roots for \(a\ge1\), according to the unit square test. All other cases are empty on the disc.

For exponent \(2j\), summing the last \(j\) digits enforces \(F'(x)=0\bmod p^j\) and yields a factor \(p^j\). For exponent \(2j+1\), summing the last \(j\) digits first enforces \(F'(x)=0\bmod p^j\). The middle digit gives a Gauss sum of size \(\sqrt p\) at a simple root. On a nonsimple disc the middle digit instead enforces \(F'(x)=0\bmod p^{j+1}\), since its quadratic term vanishes modulo \(p^{2j+1}\). So the normalized exceptional weight is \(R_j\) in even exponent and \(p^{-1/2}R_{j+1}\) in odd exponent. The depth-\(s\) weight without its scalar factor 2 is at most \(p^{k/4}\) after this odd factor, and at most \(\sqrt{p^s}\). The exceptional gate \(b(mh)^2=c(\zeta-1)^3\bmod p^s\) allows at most two unit classes of \(h\) at fixed mode and one mode class at fixed eligible \(h\). Order the two \(h\)-roots to form separate branches. The simple roots outside these discs give the ordinary \(O(p^{k/2})\) term.

Coprime CRT now gives \(D\mid h,\ q\mid n,\ (D,q)=1\) and \(u\le\min(\sqrt q,n^{1/4})\) in each branch. The majorant is \(\sqrt n\) times the sum of the branch weights and their local scalar factors. The total scalar factors are bounded by \(\prod_{p^k\parallel n}C_1(k+1)\ll_\epsilon n^\epsilon\). For large \(p\) this follows from \(C_1(k+1)\le p^{\epsilon k}\) for all \(k\ge1\). Each remaining fixed \(p\) gives a bounded ratio. This is the only local arithmetic input required by (4). [Original full-conductor audit](../q4-growing-conductor-increment/GROWING-CONDUCTOR.md)

## Portable exact controls

The standalone replay checks finite signed CRT phases, simultaneous translation invariance, the literal three-coordinate cut and each displacement axis, the opposite-sign selector projection without cyclic wrap, and the finite complete inversion of the active profiles. An isolated slanted-displacement example separately certifies that a product-of-densities count alone misses an admitted point. The asymptotic bounds are the proofs above. The finite toy controls do not evaluate an original physical ternary quantity.

Run `python3 -IB check_abstract_ternary.py` from this directory. The replay uses only the Python standard library. The deterministic summary is 1,424 toy selector points, 311 open-gate terms, 60 simultaneous shifts, and endpoint atom masses 7 and 20. It also compares a split \(7^3\) exceptional disc with the perturbation of its twist by \(7\).
