**The centered first insertion has a sharp common-cover diagonal bound, and that bound is linear in the number of primes.** This holds with the full \(h_v\) weights in either original phase. The finite residue variance is only of order \(\sum 1/p\), but that saving does not survive the passage to an operator-norm diagonal. A single positive, positivity-preserving contraction on the common cover attains half the diagonal bound for all the primes at once.

This gives a barrier for the specified diagonal method. It does not bound the signed radial operator on the literal critical annulus, and I did not certify a growing paid range.

### Exact physical first insertion

Keep \(Z<m\le Z+H\), \(\alpha\in\{73,181\}\bmod216\), and the actual mass \(S_\alpha=\sum h_v(m)h_v(m+24)\) in that window and phase. For each split \(p>v\) write
\[
C_{\alpha,p}
=I^{(1)}_{p,0}+I^{(1)}_{p,24}-\frac{2S_\alpha}{p+1}.
\]
The \(I^{(1)}_{p,\sigma}\) use the stripped weight \(h_v((m+\sigma)/p)h_v(m+24-\sigma)\) on \(p\mid m+\sigma\).

For \(m=a^2+b^2\), \(m+24=c^2+d^2\), form
\[
M=\begin{pmatrix}c+a&d+b\\ b-d&c-a\end{pmatrix}.
\]
It has determinant \(24\) and squared Frobenius norm \(4m+48\). Let \(L_p\) be the pair of isotropic lines in \(\mathbf P^1(\mathbf F_p)\). In the permutation representation \(\pi_p\) with counting measure, put
\[
e_p=1_{L_p}-\frac{2}{p+1}\mathbf1,\qquad
f_p(M)=\frac12\langle e_p,\pi_p(M)e_p\rangle.
\]
The two same-sign line maps test the two Gaussian factors of \(m\). The crossed maps test those of \(m+24\). Multiplication by a Gaussian prime above \(p\) gives the stripped representation bijection. Conjugating either Gaussian vector shows that its two orientations have equal total weight in the same physical window. This is valid also when both coordinates of that vector are divisible by \(p\).

Consequently, with \(w(M)\) the product of the two small-prime weight factors in \(h_v\),
\[
C_{\alpha,p}=\frac1{16}
 \sum_{\substack{M\ \mathrm{literal}\\Z<m(M)\le Z+H\\m(M)\equiv\alpha\ (216)}}
 w(M) f_p(M).
\tag{1}
\]
The constant in \(f_p\) is \(-2/(p+1)\) per tuple, so (1) centers at the actual \(S_\alpha\).

### Common-cover diagonal and its sharpness

Fix \(K=216\prod_{q\le v,\ q\equiv1(4)}q\). Let \(\mathcal P\) be any finite set of split primes above \(v\). The cover at \(K\prod_{p\in\mathcal P}p\) of the principal cover at \(K\) has deck group
\[
G=\prod_{p\in\mathcal P}\mathrm{SL}_2(\mathbf F_p).
\]
Here we use the unique lift congruent to \(I\bmod K\) for elements of the projective principal group. The reduction is onto by CRT and elementary matrices.

Decompose the determinant matrices into the 60 row-HNF orbits and then into coarse projective cosets at level \(K\). Retain every coset in the chosen phase, with its exact weight \(w_c\). The anchors are the points \(A_ci\) on the coarse cover, with \(A_c\) a matrix representative. Fold coincident anchors into distinct points \(z_j=A_ji\) and set \(b_j=\sum_{c\mapsto j}w_c\). This folding preserves the right vector \(\pi_p(A_j)e_p\) after the corresponding deck translation. Indeed, if \(A_ci=\gamma A_ji\) with \(\gamma\) in the coarse principal group, then \(A_j^{-1}\gamma^{-1}A_c\) is a rational rotation fixing \(i\). Its denominators divide \(24\), and its reduction preserves each isotropic line. In this determinant-\(24\) case it is one of the four integral rotations, since \(x^2+y^2=24^2\) has only the axis solutions. Hence each projective cluster has exactly two cosets, paired by right multiplication by the quarter-turn. This preserves the phase, parity and weight. In particular
\[
\sum_j b_j^2=2\sum_c w_c^2.
\]

Choose nonnegative, \(L^2\)-unit bumps \(\beta_0,\beta_j\) at lifts of \(i,z_j\), with disjoint translates. The coarse group is torsion-free. The left point is distinct from the right anchors, since an integral determinant-\(24\) matrix taking \(i\) to \(i\) would give \(x^2+y^2=24\). A common small radius works even as \(\mathcal P\) grows, since up to the full modular group there are only the finite HNF anchor points and \(i\).

Write \(R(g)\) for deck translation. For an operator \(T\) commuting with every \(R(g)\), consider the exact smoothed pairing
\[
\mathcal B(T)=\sum_{p\in\mathcal P}\sum_j b_j
  \sum_{g\in G} f_p(gA_j)\,\langle\beta_0,T R(g)\beta_j\rangle .
\]
With point evaluations and the literal annulus kernel this equals \(8\sum_{p\in\mathcal P}C_{\alpha,p}\). The factor \(8\) is from the \(16\) in (1) and the two SL signs per projective matrix. The annulus uses the original half-open endpoints since \(2\cosh d(i,Mi)=m/6+2\).

For the smoothed pairing the sharp bounds are
\[
\begin{aligned}
\sup_{\substack{T R(g)=R(g)T\\\|T\|\le1}}|\mathcal B(T)|
 &= \left(\sum_j b_j^2\right)^{1/2}
       \sum_{p\in\mathcal P}\frac{p-1}{p+1},\\
\sup_{\substack{T R(g)=R(g)T\\0\le T\le I}}|\mathcal B(T)|
 &=\frac12\left(\sum_j b_j^2\right)^{1/2}
       \sum_{p\in\mathcal P}\frac{p-1}{p+1}.
\end{aligned}
\tag{2}
\]

**Upper bound.** The projective-line action is two-transitive, so its mean-zero representation is irreducible of dimension \(p\). The representations for distinct primes are inequivalent on \(G\). By Schur orthogonality, the sum of the deck operators weighted by \(f_p(gA_j)\) acts only in the \(p\)-representation, as \(|G|/(2p)\) times the rank-one operator with left vector \(e_p\) and right vector \(\pi_p(A_j)e_p\), tensored with the identity on its multiplicity space. The disjoint translates of each bump form a copy of the regular representation. Contracting a unit bump against a vector \(e\) in that \(p\)-representation gives squared norm exactly \(p\|e\|^2/|G|\) in the multiplicity space. This also follows by taking the coefficient at the identity in the rank-one line projector.

Different right anchors give orthogonal multiplicity vectors, so their squared norms add with weights \(b_j^2\). The left and right vectors are orthogonal as well. The two diagonal factors cancel \(|G|/p\) exactly, leaving \(\|e_p\|^2/2=(p-1)/(p+1)\). This proves the first upper bound. For \(0\le T\le I\), use \(T-I/2\) between the orthogonal vectors and \(\|T-I/2\|\le1/2\).

**Common extremizer.** For each \(j\), choose a single \(s_j\in G\) sending \(A_jL_p\) to \(L_p\) for every \(p\in\mathcal P\). Two-transitivity and CRT give this simultaneously. Put \(B=(\sum b_j^2)^{1/2}\). The operator
\[
T_0 R(g)\beta_j=(b_j/B)R(gs_j^{-1})\beta_0
\]
extended by zero on the orthogonal complement of the right bump spans, commutes with the deck action. It is a coisometry onto the left bump span. In \(\mathcal B(T_0)\), each right anchor picks out \(g=s_j\), which maximizes every \(f_p\) concurrently. This attains the first bound. If \(P_0=T_0T_0^*\), then \((P_0+T_0^*T_0+T_0+T_0^*)/2\) is an orthogonal projection that attains the second. It is positivity-preserving because the bumps and the transport coefficients are nonnegative.

In contrast, at any fixed coarse coset the finite uniform residue variance is
\[
\mathbb E_G\left|\sum_{p\in\mathcal P}f_p(gA_c)\right|^2
 =\sum_{p\in\mathcal P}\frac{(p-1)^2}{p(p+1)^2}.
\]
Thus on a dyadic prime block the local variance is of order \(1/\log P\), while the exact diagonal coefficient in (2), after removing the common coarse norm, is of order \(P/\log P\). The sharpness example uses no prime-dependent choice of operator. The missing input is a bound on the **signed radial pairing** between the two multiplicity vectors, beyond their diagonal norms and deck symmetry. In particular, this leaves \(v<p\le \exp(\sqrt{\log X})\) unpaid at fixed critical length factor.


### Independent replay and scope

`python3 -B verify.py` checks the finite operator projection and the simultaneous CRT extremizing transports on two actual phase controls. The extremizer is permitted in the specified abstract class; it is not the actual signed radial annulus kernel. No growing physical prime range or new H/log X bound is claimed.
