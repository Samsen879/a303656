# Two obstructions to consuming reciprocal step energy in the original window

Use the unselected Gap-24 model with \(H=CX^{2/3}\), \(h=H/X\), \(M\asymp X^{1/6}\), \(L=1+\log X\), the original split-anchor dyad and admissible real \(J\subset[X/3,X]\). Keep macroscopic canonical half-origins \(s\), the original top \(\rho=(Q,u)\), and physical bottom \(2s+j\rho\) of determinant 6 with \(\rho\). All examples retain both real endpoint atoms, the original phases \(73,181\bmod216\), and the adverse residue \(3\bmod5\). They lie in the genuinely transverse large-primitive part.

For a fixed source matrix \(M_i=(\rho_i,s_i)\), write
\[
 T_{ij}=\det(M_j-M_i),\qquad U_j=\operatorname{adj}(M_i)M_j.
\]
The nonzero-step reciprocal theorem applies inside \(T_{ij}=T_{ik}\ne0\). Below, the first pair satisfies this equality and still has full window overlap at a step of size \(\asymp X\). The second pair has full overlap on the original triangle and has **no** same-\(T\) source in the original phase-\(73\) translate block \(j_i\equiv0\bmod4\). These statements identify two distinct losses in a proposed passage to the unweighted triangle. Neither is a lower bound on the full transverse triangle at critical scale.

## 1. The exact physical kernel and its far-step loss

With the bulk condition automatic on the high tops, the coefficient of a fixed pair in the same-phase triangular start integral is exactly
\[
 c_jc_k w_jw_k (M-|n_j-n_k|)_+
   [\,\min(V,m_j,m_k)-\max(U,m_j-H,m_k-H)\,]_+ ,
 \tag{1}
\]
where \(n_j,n_k\) are their actual quotient cells of width \(h\) and \(c=1,1,-3\) is the original residue coefficient. If the supports are contained in \(J\), the last factor is \((H-|m_j-m_k|)_+\). This is a function of the two physical norms and the two cell positions; it has no orientation derivative. Reversal \(j\leftrightarrow k\) leaves the signed product and all endpoint terms invariant. Thus pairing the two step orientations is an even pairing, including when \(c_j c_k<0\).

Here is a native family showing that on the **same nonzero \(T\)** domain one cannot majorize (1) by its original cap \(MH|c_jc_k|w_jw_k\) times \(O(X^\varepsilon/(1+\|U_k-U_j\|))\). The loss survives a near/far cutoff in step size whenever the far part is justified only by a smaller geometric overlap.

Take the Gaussian factors
\[
 f=(2603746,206145),\quad g=(16469267997557746,2239820447519889),
 \quad e=(297751,114046),
\]
and the three equal-norm directions \(h_1=fge,\ h_2=\overline fge,\ h_3=f\overline ge\). They are primitive, have distinct positive-wedge slopes, and satisfy
\[
 h_i\equiv6(1,1)+(6k_i-1)(659,656)\pmod {6480},
 \qquad (k_1,k_2,k_3)=(405,0,432).
\]
Their base tops \(\rho_{i,0}\equiv(659,656)\bmod6480\) are chosen by the exact determinant equation \(\det(\rho_{i,0},h_i)=18\), with the least nonnegative first-coordinate correction in the standard Bézout solution described in the replay. Put \(s_{i,0}=(h_i+\rho_{i,0})/6\), and take
\[
 \rho_i=\rho_{i,0}+6t_i h_i,\quad s_i=s_{i,0}+t_i h_i,\quad
 (z_i,w_i)=2s_i+216\rho_i,\quad t_i=1080n_i .
\]
These are the native marks \((73,0),(181,0),(181,3)\). All have \(\rho_i/s_i=6-h_i/s_i\), are primitive on the indicated classes, and the origin is the canonical macroscopic one for large positive \(t_i\). The exact determinant value from source 1 to target \(j\) is
\[
 T_{1j}=A_j+c_j'(n_j-n_1),\qquad
 A_j=\det(\rho_{j,0}-\rho_{1,0},h_j-h_1)/6,\quad
 c_j'=1080\det(h_1,h_j).
\]
Here \(c_j'\) is an integer pencil coefficient, not the residue sign in (1). For the stated constants \(\gcd(c_2',c_3')\mid A_3-A_2\). Choose fixed offsets \(n_2-n_1,n_3-n_1\) by that linear equation, as in the replay. The common determinant is nonzero. Also the affine top displacement of each of the three pairs has constant term and slope with nonzero determinant. Its coordinate gcd is therefore bounded by a fixed nonzero integer. The pairs are genuinely transverse and their primitive top displacements have size \(\asymp\sqrt X\).

On each pencil every sufficiently large split prime outside a fixed exceptional set gives actual anchor roots. In fact for \(a=6\), \(j=216\), \(D_h=\|h_i\|^2\), \(C_a=a^2+(aj+2)^2\), the two polynomials \(D_h m,D_h(m+24)\) in \(s\cdot h_i\) have discriminants \(-4(2D_h\mp3C_a)^2\). For the finite fixture the source anchor \(41\) has the affine case \(D_h=0\bmod41\) with a nonzero slope; the two distinct partner anchors \(53,61\) have simple roots. For arbitrary large \(X\) use three good primes in the actual dyad. After the fixed offsets, the three actual root choices impose three separate congruences on \(n_1\). The common leading norm leaves length \(\asymp H/\sqrt X\gg X^{3b}\) in the parameter, so CRT places all three norms and mates strictly inside the same centered slice of the original real window. The fixed offsets change their first norms by \(O(\sqrt X)\), which does not change the \(H\) scale of their mutual overlap.

The true target quotients differ by \(O(1/X)\) because the leading \(1/t_i\) terms agree up to fixed offsets. They are distinct: in the native Gaussian quotient \(\rho/s=\theta-3i/\|s\|^2\), equality of the real parts and \(|m_j-m_k|=O(\sqrt X)\) at the same translate would give complex separation \(o(1/X)\), by the exact norm function in \(\theta,\|s\|^2\). Distinct primitive Gaussian fractions at these heights have separation \(\ge1/X\), and equality would force the same top in the wedge. Thus for each \(X\) a fixed grid origin chosen between the two quotient values puts them in adjacent cells of width \(h\). This is a permitted reindexing of the absolute quotient grid before the time integral, with no change to any genuine norm or physical cutoff. The original band also contains the pair independent of that grid choice.

Take the common start \(Z\) in the interior of a literal admissible \(J\), with room for both endpoints; the exact replay uses an integer \(Z\). The last factor in (1) is \(H-O(\sqrt X)\), and the other factor is \(M-1\). The sign of the product is negative. Both original hit weights are positive. But the matrix step satisfies
\[
 \|U_3-U_2\|\ \ge\ |\det(\rho_1,\rho_3-\rho_2)|\asymp X
\]
since \(\det(h_1,h_3-h_2)\ne0\). The unweighted-to-reciprocal ratio for this exact term thus grows by order \(X\). In particular large matrix step does not force a physical endpoint edge, even when both partners really lie in the same nonzero \(T\) fiber. The two ordered orientations in that fiber have the same adverse sign.

## 2. A native parity hole in same-trace lifting

There is an independent obstruction if a proposed lift tries to cover every original partner-product term by inserting a source with equal \(T\). Write \(m_0=1080,\ R=(659,656),\ S=(1,1)\). Every determinant-3 origin over a native top has \(s_i\equiv S+k_iR\bmod m_0\) for one \(k_i\), by invertibility of \(659\) modulo \(1080\). For the original even translate \(j_i\),
\[
 m_i\equiv5+4(k_i+j_i/2)\pmod8.
 \tag{2}
\]
This uses \(Q\) odd, \(u\equiv0\bmod8\), \(z=2s_x+j_iQ,\ w=2s_y+j_i u\), and \(m=A+z^2+w^2-12\). In particular for \(j_i\equiv0\bmod4\), phase \(73\) requires \(k_i\) odd and phase \(181\) requires \(k_i\) even.

Take two phase-\(181\) partners of the same \(k\bmod1080\), both with \(j=216\), and put \(A=(\rho_3-\rho_2)/m_0,\ B=(s_3-s_2)/m_0\). If \(A_u\) is odd, then for **every** original phase-\(73\) source with translate \(j_i\equiv0\bmod4\),
\[
 (T_{i3}-T_{i2})/m_0
 \equiv-\det(A,s_i)-\det(\rho_i,B)
 \equiv (k-k_i)A_u
 \equiv 1\pmod2 .
 \tag{3}
\]
For the middle equality subtract the determinant-3 relation between the two partners, divided by \(m_0\), and use their native top class. Thus the same-\(T\) incidence set is empty in that source block. Equation (3) concerns the full original source class in that block, not a selection of sources of convenient sign.

A true native pair with this condition uses \(a=7\), directions
\[
 h_2=(1145447779244,609221869055),\qquad
 h_3=(-1002126712756,-823980553345),
\]
primitive of the same norm, both in the class \(7(1,1)+(7\cdot432-1)R\bmod7560\). Choose \(\rho_{\nu,0}\equiv R\bmod7560\) with determinant \(21\) against \(h_\nu\), and \(s_{\nu,0}=(h_\nu+\rho_{\nu,0})/7\) as above. Use \(\rho_\nu=\rho_{\nu,0}+7t_\nu h_\nu,\ s_\nu=s_{\nu,0}+t_\nu h_\nu\), with \(t_2>0,\ t_3<0\), multiples of \(1080\). Their true bottom is \(2s+216\rho\). Both remain in phase \(181\) and adverse residue \(3\bmod5\). Each actual split-root progression can prescribe the parity of \(t_\nu/1080\) independently since its anchor is odd. Because both \(h_{\nu,u}\) are odd, that parity can force \(A_u\) odd. The opposite signs make the quotients straddle 7 in adjacent cells of the grid based at 7. The slopes give macroscopic transverse separation. A phase-\(73\) source on the same \(a=7,j=216\) chart, with \(h=(227093,52271)\) and \(k=405\), can share the exact window. It is subject to (3), as are all other phase-\(73\) sources in its translate block.

These rows can also be required to have large primitive displacement. Each anchor/parity progression in the centered physical slice has length \(\gg H/(q\sqrt X)\). With a first row fixed from one direction, a displacement gcd divides the nonzero integer determinant of the partner base-minus-first top against the partner direction. This integer has polynomial size. On a partner progression, two values with the same divisor \(g>X^{1/5}\) in both coordinates would be spaced by \(\gg g/q\) indices, which exceeds the length of the centered slice. Thus at most \(O_\varepsilon(X^\varepsilon)\) indices per previous row have \(g>X^{1/5}\). Avoid them in succession while keeping the literal anchor roots and parity, so the genuine transverse top differences have primitive length \(\gg X^{3/10}\). All these signed products use the original Brun weights; the two adverse rows contribute a positive product to (1). The proof only uses a sub-sum of the unselected model.

## Scope and replay

These two controls concern different attempted interfaces. Large oriented steps can retain the full physical kernel even on the actual nonzero same-\(T\) domain. In the indicated native translate block, a separate transverse term of the original triangle has zero coverage by equal-\(T\) lifting. Neither statement rules out a source-averaged estimate using additional arithmetic or cancellation other than step reversal. They show why the existing reciprocal estimate cannot by itself be applied to the absolute original triangle or its signed pairwise kernel. The full transverse triangle remains open; no claim is made about the independent R8-04 signed spectrum or every-\(H\) Boolean.

Place the pinned fixture in the named sibling directory `a303656-gap24-log-scale-transfer-audit/verify.py`, then run `python3 -I -B verify.py`. The standard-library replay checks the native Bézout and CRT data, actual weights and split anchors, full physical overlap with a macroscopic oriented step, the parity exclusion, and both exact endpoints in each control.

- [Actual same-\(T\) reciprocal energy and its scope](https://github.com/Samsen879/a303656/blob/f79ae84aff64ff58531e2cdfd8412f999d9f1daf/analysis/a303656-gap24-oriented-trace-energy/PROOF.md), SHA-256 62b1d5ca10c5781805119960692e6a9b61fd6ac9692a234782bedc5cd6eacd97.
- [Original native rational Brun fixture](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/verify.py), SHA-256 0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d.
