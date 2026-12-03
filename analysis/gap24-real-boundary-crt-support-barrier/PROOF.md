# Boundary cells and a CRT completion obstruction at the critical gap-24 cut

Use the original primitive determinant-six top \((Q,u)\equiv(659,656)\bmod1080\), the high-top range \(A=Q^2+u^2\in[X/10^6,X/1000]\), \(0<u<Q\), and \(Qw-uz=6\). Work separately with phase \(73\) or \(181\bmod216\) and \(m=3\bmod5\). The two represented legs are \(v_0=(Q-w,u+z)\) and \(v_{24}=(Q+w,u-z)\), of norms \(m,m+24\). The label \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), belongs to its true hit branch \(\delta\in\{0,24\}\). Keep distinct private anchors \(q,q'\), so each misses both norms on the other address. Take nonzero marked vectors modulo their respective anchors and, when required, \(q,q'\) coprime to both pivots. The original weight \(w_i\) is the complete marked Brun coefficient on the positive hit pool, with \(c/L\le w_i\ll(1+\log L)/L\), \(L=1+\log X\).

Set \(H=C X^{2/3}\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge(\log\log X)X^{17/20}\), and \(\mu=\mathbb E_J F_3\asymp H/L^2\). The physical hit support is \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\), \(a_{0,i}=A_i+36/A_i-12\). Use both atoms of this half-open interval. On the high-top chart the bulk condition is automatic at the stated starts for large \(X\). The phase variables are \(d_q=\det(v_i,v_j)\bmod q\) and \(d_{q'}=\det(v_i,v_j)\bmod q'\), using the actual marked legs. Both are nonzero on the retained private pairs. [Sharp private-anchor phase sum](https://github.com/Samsen879/a303656/blob/53ca9da64bcec9bb263952403434f74821ebdacf/analysis/gap24-private-anchor-phase-packets/PROOF.md) · [Actual first mass](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

**Results.** Cubes of side \(B\), aligned with \(1080qq'\) and with \(B\ll X^{1/6-\eta}\) for fixed \(\eta>0\), may be snapped at both physical cuts at cost \(O(\mu^2(1+\log L)B X^{-1/6})\) in the averaged weighted overlap. This removes the geometric partial cells while retaining all exact rows and all weights in the interior bookkeeping. There remains an algebraic obstruction. For \(B\le X^{5b-\rho}\), a mass-matched replacement of each interior cube by its complete private-anchor CRT states disagrees with almost all of that cube's native mass in total variation. At fixed pivot the phase marginals themselves have this obstruction for \(B\le X^{1/8+3b/2-\rho}\), with \(0<\rho<3b/2\). These are bounds and obstructions for specific completion procedures. A signed bound across cells at the full overlap scale remains open.

## 1. Pay the two literal geometric cell boundaries

For each ordered source/partner label type, use a half-open lattice tiling in the four original partner coordinates \((Q',u',z',w')\) by cubes of integer side \(B\), a positive multiple of \(1080qq'\). The grid origin may be any fixed integer translate for that type. Side lengths can vary between types; below \(B_*\) is an upper bound for all of them. Define the representative \(\widetilde m_C\) by the original polynomial \((Q'-w')^2+(u'+z')^2\) evaluated at the lower corner of \(C\). Only cubes containing a possible native high-top address need be considered. On cubes that can contribute to either the sharp or the snapped window, the polynomial varies by at most
\[
 D=C_0\sqrt X\,B_*.
 \tag{1}
\]
Here \(C_0\) is a fixed chart constant. If the native or corner mass is at a relevant level, the coordinates of a native partner are \(O(\sqrt X)\) by \(m=A+|B_{\rm bot}|^2-12\), with \(B_{\rm bot}=(-w,z)\); movement within the cube is \(O(B_*)\). Equivalently the same bound for the represented norm length follows first by Lipschitz continuity of the represented vector and then by squaring. Thus (1) covers even those cubes that are only snapped in. The bulk cut can be kept on the original rows.

For each real \(Z\) use the cube decision \(Z<\widetilde m_C\le Z+H\) in place of the partner's \(Z<m'\le Z+H\). A disagreement implies that the actual \(m'\) is within \(D\) of \(Z\) or \(Z+H\). More generally all cubes whose representative lies within \(D\) of a time edge can be removed at the same cost with \(2D\) in place of \(D\). Outside them every native row in the cube has the same real cut bit, including a cube wholly on the excluded side. Endpoints of the short covering intervals may be enlarged by one for the upper count. This does not change the sharp membership used in either sum.

For clarity, the true anchor bound at this smaller width \(O(D)\) is valid pointwise in \(Z\). For a single partner anchor \(q'\), each actual address injects into the two ordered signed norm representations. Split into the two true branches and divide the marked leg by the split prime, bounding \(f(q'n)\le2f(n)\) for \(f=r_2/4\). Apply the same fixed-resultant first-power short count as for width \(H\), now to \(n,q'n\pm24\) on a real interval of length \(\asymp D/q'\) and position \(\asymp X/q'\). Its original hypotheses hold: the product is primitive with fixed resultant 24 and coefficient height \(O(q')\), and \(D/q'\gg(X/q')^{1/2}\) because \(B_*\gg qq'\). Thus the count is \(O(D/q')\) uniformly in the anchor and location. The sieve exponent is zero for the two weights \(f,f\), exactly as in the pinned survivor bound. [Fixed-resultant short count](https://github.com/Samsen879/a303656/blob/c700edb53518c0878a865a13f8664a6e3f2a58a5/analysis/gap24_log_smoothing_one_prime_survivor/PROOF.md)

Restoring weight \(O((1+\log L)/L)\) and summing \(\sum_{q'}q'^{-1}\ll L^{-1}\) bounds the conditional lost partner mass at every real \(Z\) by \(O(D(1+\log L)/L^2)\). It holds after arbitrary further masks, and for any signed test of modulus at most one. Multiply by each \(w_i{\bf1}_{I_i}(Z)\) and integrate only over the actual start interval. The averaged error is
\[
 \ll \mu^2(1+\log L)\frac D H
 \ll \mu^2(1+\log L)B_* X^{-1/6}.
 \tag{2}
\]
The uniform conditional count is pointwise; the overlap estimate uses the actual averaged first mass. This proves a quantitative remainder for the real boundary of the cubes. No cancellation or distribution of the rows within a retained cube is asserted in (2).

## 2. Complete residue mass is missing even in interior cubes

Let \(P=qq'\), \(E=1080\). At a fixed first label, partner anchor and branch, interior cube and actual residue modulo \(E\), record the original integer rows of that group on their residue states modulo \(P\). Keep any further empirical masks. One can also freeze the exact values of all optional Brun variables outside \(q,q'\) by stratifying; only groups with actual positive mass are used. Let \(\alpha\) be the resulting positive measure on residue states, of mass \(M\).

Consider the following candidate for absolute completion. Replace that empirical group by the full CRT states at the two primes from the private-anchor identity, with the original local weight at each state, normalized to mass \(M\). Denote this measure by \(\widetilde\alpha\). This replacement can condition on the other optional digits of its own empirical group, or mix any such normalized distributions from actual groups in that cube. It retains the old \(q,q'\nmid Q'\) masks if desired. Its complete state size without pivot holes is
\[
 (q-2)(q-1)^2\cdot 2(q'-1)^2\asymp q^3q'^2 .
 \tag{3}
\]
Indeed the complete count at each nonzero phase is \((q-2)(q-1)\) and \(2(q'-1)\), respectively. The two local pivot holes remove only \(O(1/q+1/q')\) of the states. CRT with the actual fixed \(E\)-residue leaves (3) unchanged. These are congruence states, allowing both coordinates of each mate vector in the private-anchor balance. [Complete private-anchor counts](https://github.com/Samsen879/a303656/blob/53ca9da64bcec9bb263952403434f74821ebdacf/analysis/gap24-private-anchor-phase-packets/PROOF.md)

The weights in this model are diffuse even with the full Brun cross-dependencies. To verify this take a physical row of the empirical group as a seed. With the other digits fixed, changing the two local top norms changes the anchor factor at \(q'\) by \(O(1/q')\) and the optional variable at \(q\) by \(O(1/q)\). The original polynomial \(P_{q'}\) excludes the variable at \(q'\), is squarefree in the others, and has coefficients bounded by one. Its absolute value and the derivative obtained by dropping one variable are bounded by
\(\prod_{p\le X^\beta}(1+8/(3p))\ll L^3\). The bound follows by expanding the product, since each optional digit lies in \([0,8/(3p)]\). Thus every complete-state local weight in that group differs from the actual seed weight by \(O(L^3 X^{-b})\). The seed weight is \(\gg1/L\), so the complete weights remain positive and have uniform ratio \(1+O(L^4 X^{-b})\). This changes every per-state probability by at most that relative factor, without factorizing the original polynomial in the two digits. [Bounded signed coefficients and full optional variables](https://github.com/Samsen879/a303656/blob/c153f64423634d488cee8471364a8e9346dd98a5/analysis/gap24_graded_affine_start_mean/PROOF.md)

For each fixed actual \(Q'\) in the cube, the \(u',z'\) coordinates lie in intervals of width \(B_*\), with \(u'z'\equiv-6\bmod Q'\). Since \(Q'\equiv659\bmod1080\), this is a unit inverse; each such pair determines \(w'\). The pinned rectangular inverse bound gives
\[
 O_\epsilon\bigl(X^\epsilon(1+B_*^{4/3}X^{-1/6})\bigr)
\]
possibilities per \(Q'\) because \(Q'\asymp\sqrt X\). Its side hypotheses hold on equal-length boxes. In particular for \(B_*\le X^{1/8}\), there are \(O_\epsilon(X^\epsilon)\) per fixed pivot and \(O_\epsilon(B_*X^\epsilon)\) in the whole cube. This upper bound already drops all anchor and weight restrictions. [Rectangular unit-inverse estimate](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md#1-a-physical-partner-bound-for-every-start)

Thus for \(B_*\le X^{5b-\rho}\) with \(0<\rho<3b\) the empirical support comprises at most \(O_\epsilon(B_*X^\epsilon)\) complete residues, whereas the model has \(\gg X^{5b}\) states with comparable weights. Here \(5b<1/8\). For the support \(S\) of \(\alpha\),
\[
 \|\alpha-\widetilde\alpha\|_{\rm TV}
 \ \ge\ \alpha(S)-\widetilde\alpha(S)
 \ \ge\ (1-O_\epsilon(X^{-\rho+\epsilon}))M .
 \tag{4}
\]
This holds for any grid translation and arbitrary additional empirical masks. Whole-cell cancellation cannot bound this error by charging only the geometric boundary. In an interior cube the missing states are principally due to the exact integer determinant relation, whose congruence reduction admits many more states. This is a same-scale obstruction to absolute CRT replacement. It is compatible with a cancellation argument that uses the arithmetic correlation of the missing states between cubes.

## 3. Obstruction on the phase marginals with the pivot frozen

One can try completing after freezing the actual \(Q'\); then the exact signed complete identity of the full cube is no longer automatic. Even for this alternative, an absolute comparison of phase marginals fails on every occupied cell of width \(B_*\le X^{1/8+3b/2-\rho}\), \(0<\rho<3b/2\), when the pivots are coprime to the anchors. At either prime keep the fixed literal \(Q'\). Write \(w'=(6+u'z')/Q'\) in the residue field.

At \(q\) there are \(\gg q^2\) states with privacy and nonzero phase. In fact for all but at most two \(u'\) the two norm polynomials in \(z'\) have nonzero leading coefficient, and their zero tests omit at most four \(z'\). For the marked determinant phase the coefficient of \(z'\) is, up to sign, \(v_{i,1}+(u'/Q')v_{i,2}\). This can vanish at at most one \(u'\), because the source vector is nonzero isotropic at \(q\). Consequently removing phase zero omits \(O(q)\) states, and each particular phase has \(O(q)\) states for that fixed pivot. At \(q'\) there are \(\gg q'\) states for the partner hit branch with nonzero marked leg. For all but at most two \(u'\), the two split linear factors in \(z'\) have nonzero coefficients. Their roots are distinct except where the marked vector itself is zero, which requires \(Q'^2+u'^2=6\) or \(-6\bmod q'\), according to the allocated branch. Thus discarding at most four \(u'\) leaves the two nonzero roots. At a given nonzero phase, the marked vector is already fixed on each isotropic line because the source is nonisotropic at \(q'\). The imposed pivot fixes its mate's first coordinate, leaving at most two mates. Each phase therefore has at most four states.

The normalized pivot-frozen CRT distribution has probability \(O(1/(qq'))\) at any phase pair, by these counts and the same weight estimate as in Section 2. The native phase support in that cell and pivot has at most \(O_\epsilon(X^\epsilon(1+B_*^{4/3}X^{-1/6}))\) entries by the rectangular inverse bound. Its mass-matched phase total variation is at least
\[
                  (1-O_\epsilon(X^{-2b+\epsilon}+X^{-4\rho/3+\epsilon}))M .
 \tag{5}
\]
This obstruction is witnessed by the indicator of each cell's actual phase support, centered by its mass under the complete model. A single centered product shared by all cells is a different test.

Both obstructions can occur on a sector of size at least \((1-o(1))\mu^2\) in the averaged mass. Start with \(\mathbb E_J F_3^2\ge\mu^2\). Equal anchors cost \(o(\mu^2)\) by the single-anchor pointwise bound \(O(H(1+\log L)/(qL))\) and summing the first means. For nonprivate distinct pairs, fixing the source anchor \(q\) imposes the two true split anchors \(q,q'\) on the partner. The original divided-form survivor count is \(O(H/(q q'))\). After summing partner anchors and weights the conditional cost is \(O(\mu(1+\log L)/q)\), and reversing the roles handles the other nonprivate direction. The own-vector degeneracies were already paid in the private-anchor proof. All four pivot-sharing restrictions were paid by positive same-start products in the common-pivot count. Removing the geometric boundary costs \(o(\mu^2)\) by (2). One may also delete any already paid \(o(\mu^2)\) sharp sectors at their stated hypotheses. Therefore integrating (4) or (5) against the actual first support and label weight gives an absolute completion discrepancy at least \((1-o(1))\mu^2\) for these replacements. [Short survivor counts](https://github.com/Samsen879/a303656/blob/ac0d2d706367cb8e181bb64ebb42244d54df0749/analysis/gap24_log_smoothing_two_prime_survivors/PROOF.md) · [Positive pivot-sharing budgets](https://github.com/Samsen879/a303656/blob/879ae7b229c4e38abbaaadb4b91383475042ea5d/analysis/gap24_critical_common_pivot_and_anchor_tail/PROOF.md#covariance-sectors-at-h)

## 4. Native controls and scope

The replay uses the bounded-conductor, private \(41,29\) native ray fixtures from the preceding phase proof in both phases. It places an aligned cube with lower corner \((Q'-1,u',z',w')\) on an actual address of each ordered orientation. That representative has larger norm than the true address. The replay checks a discrepancy at the included lower start atom in one orientation and at the excluded upper start atom in the reverse orientation, while the other source is active. It also gives an interior start where the cube agrees with both cuts, but a legal complete residue state with exactly the same top cannot lift to any exact determinant row inside that cube. The same phase tests are evaluated directly at the two fixed prime pivots.

The new geometric error holds for signed sharp weights in the original critical window. The interior obstruction locates a limitation of aligned complete-state replacement, including an abundance of absent physical states away from either time boundary. The full \((215/112)\mu^2\) comparison still requires a signed estimate across the interior cells. Pointwise statements above are conditional counts or cell identities; the whole-window error and obstruction use the real-start average.

Local source pins.

- Private-anchor phases. 9d4d713ed7f6c5ff7fd349486b1345096dbbe5b7c12377cfe7792179efa22faa
- Physical row complement. cd9b412dbe2b4069fa67c5a1ab2727f22db6e3d9ab01eaebdcb747bd1d89c755
- Common pivot tail. 083712148c1d25c378e3f1a51af275ddfbf863131ea4f90a26cf0eb33f48f3cd

The deterministic replay uses only the Python standard library.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
