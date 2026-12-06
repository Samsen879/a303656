I obtained an exact transfer for a growing set of low primes in one fixed Gaussian ray class. It applies to both mod-\(216\) phases, keeps the actual mass in the center, and eliminates the entire odd part under an involution of the \(p\)-neighbor cover. The part lifted from the original cover becomes a common base-window discrepancy with an explicit coefficient, plus a summable error.

The full centered bound remains open at \(H\asymp X^{2/3}\). The two terms still requiring control are the common base-window discrepancy and the even part on the \(p\)-neighbor covers.

### Transfer on the actual critical window

Fix \(v\ge5\), \(K=216\prod_{q\le v,\ q\equiv1(4)}q\), and either \(\alpha=73\) or \(181\bmod216\). Let \(X/3\le Z\le X\) and \(X^{2/3}\le H\le X\). As before, \(S_\alpha\) is the actual \(h_v(m)h_v(m+24)\) mass in \((Z,Z+H]\) in that phase, and
\[
C_{\alpha,p}=I^{(1)}_{p,0}+I^{(1)}_{p,24}-\frac{2S_\alpha}{p+1}.
\]
Let \(M_\alpha(H)\) denote the constant-spectrum contribution to the same base mass at level \(K\). Put \(\ell=\log\log X\) and \(\delta=X^{-1/3}\ell^{-2}\).

For **any subset** \(\mathcal P\) of the primes in
\[
\ell^8<p\le e^{\sqrt{\log X}},\qquad
p=N(\pi),\quad \pi\in\mathbb Z[i],\quad \pi\equiv1\bmod24K,
\]
the following holds for all sufficiently large X (depending on v), uniformly in \(Z,H\) and in either phase:
\[
\boxed{\displaystyle
\sum_{p\in\mathcal P} C_{\alpha,p}
=
\left(\sum_{p\in\mathcal P}\frac{2}{p+1}\right)
  (S_\alpha-M_\alpha(H))
+\sum_{p\in\mathcal P} E^+_{\alpha,p}(\delta)
+O_v\!\left(\frac{X^{2/3}}{\log\log X}\right).
}
\tag{1}
\]
Here \(E^+_{\alpha,p}(\delta)\) is the smoothed radial pairing on the orthogonal complement of the two degeneracy images, restricted to the even eigenspace of edge reversal. Its precise definition is below. For fixed \(v\), the full ray range has harmonic mass of order \(v\)-dependent constant times \(\ell\). This follows by applying the prime ideal theorem to the identity ray class and discarding degree-two primes. The result makes no uniform prime-density claim for growing \(K\). [Lagarias–Odlyzko, Chebotarev density theorem](https://websites.umich.edu/lagarias/PUBLICATIONS/papers.html)

### Exact orbital identity and odd cancellation

Work projectively, with \(\Lambda\) the principal group at \(K\). Write the physical determinant matrices as \(\gamma A\), where \(A\) runs through the retained coarse cosets in the phase, \(w_A\) is their exact small-prime weight, and \(\gamma\in\Lambda\). The spectral or orbital sum over these coarse cosets has the physical normalization \(1/8\), from two SL signs and \(r_0=r_2/4\) on each side.

Let \(L_p\) be the two isotropic lines modulo \(p\). Fix a line \(\ell_0\) and write \(\Lambda'\subset\Lambda\) for its stabilizer modulo \(p\). For \(\eta\in L_p,\ \lambda\in A L_p\), choose \(g_\eta,g_\lambda\in\Lambda\) carrying \(\ell_0\) to those lines. On \(\Lambda'\backslash\mathbb H\) set \(x_\eta=g_\eta^{-1}i,\ y_\lambda=g_\lambda^{-1}Ai\). If \(K_{\Gamma,k}\) is the periodized kernel of a radial function \(k\), the centered first insertion per coarse coset is exactly
\[
\frac12\sum_{\eta,\lambda}K_{\Lambda',k}(x_\eta,y_\lambda)
-\frac{2}{p+1}K_{\Lambda,k}(i,Ai).
\tag{2}
\]
Indeed, the event \(\gamma\lambda=\eta\) is the coset \(g_\eta\Lambda'g_\lambda^{-1}\). The sum of the four events, divided by two, gives the first insertion by Gaussian conjugation on each side. The same argument works for the literal kernel, with radial cutoffs \(2\cosh R_1=Z/6+2\) and \(2\cosh R_2=(Z+H)/6+2\). In particular the subtraction in (2) uses the same window and the same weights.

Choose an integral \(W\) of determinant \(p\), congruent to \(I\bmod K\), with kernel and image both \(\ell_0\bmod p\). One can start with a determinant-\(p\) neighbor of kernel \(\ell_0\) and move its image using an element of \(\Lambda\). Conjugation by \(W\) normalizes \(\Lambda'\). For a matrix preserving \(\ell_0\), the numerator of \(W\gamma W^{-1}\) is divisible by \(p\), and the conjugate still preserves \(\operatorname{im} W=\ell_0\). Also \(W^2/p\in\Lambda'\). Thus \(W\) defines an isometric involution.

The two degeneracy maps are \(z\mapsto z\) and \(z\mapsto Wz\), with values on the base cover. For a fixed anchor \(z=Ai\), the two matrices
\[
B=A R_{\pi}A^{-1},\qquad A R_{\bar\pi}A^{-1},
\]
where \(R_\pi\) denotes Gaussian multiplication, are integral, congruent to \(I\bmod K\), and fix \(z\). The ray condition clears the denominator \(24\) in the conjugation. The two matrices have the opposite kernel and image lines in \(A L_p\).

If \(g_\lambda\ell_0=\ker B\), then \(Wg_\lambda^{-1}=\gamma B\) with \(\gamma\in\Lambda\). To verify integrality of the quotient, two determinant-\(p\) matrices with the same kernel give an integral left quotient by the adjugate formula. Moreover \(\gamma^{-1}\ell_0=\operatorname{im}B\). Hence \(W\) swaps the two displayed lifts of \(z\), and both degeneracy maps send both lifts to \(z\). This holds at the left point with \(A=I\) as well. Every odd eigenvector under \(W\) therefore has zero sum over the two lifts at either endpoint.

### The transferred coefficient and the endpoint error

Use probability-normalized inner products on the two covers. Write \(J_1,J_2\) for the two isometric pullbacks, and \(\Theta_p=J_1^*J_2\) for the normalized self-adjoint \(p\)-neighbor average. Self-adjointness follows by reversing the correspondence. The part orthogonal to \(J_1\) in the sum of the two degeneracy images is generated by
\[
J_2-J_1\Theta_p,\qquad
(J_2-J_1\Theta_p)^*(J_2-J_1\Theta_p)=1-\Theta_p^2.
\]
The \(J_1\) kernel cancels the second term in (2), since the neighbor cover has volume \(p+1\) times the base volume. At either pair of special lifts, the sum of evaluations of \((J_2-J_1\Theta_p)u\) is \(2(1-\theta)u(z)\) for a base eigenvector of \(\Theta_p\)-eigenvalue \(\theta\). Thus its exact transfer multiplier on the nonconstant base spectrum is
\[
\frac{1}{2(p+1)}\frac{4(1-\theta)^2}{1-\theta^2}
=\frac{2}{p+1}\frac{1-\theta}{1+\theta}.
\tag{3}
\]
These are spherical Hecke averages at \(p\nmid K\), with \(p\equiv1\bmod K\), so no diamond factor enters. The finite-place Kim–Sarnak bound gives \(|\theta|\ll p^{-25/64}\) on the cuspidal spectrum. The unitary Eisenstein parameters give \(|\theta|\le 2\sqrt p/(p+1)\). The constant is already removed. Consequently (3) differs from \(2/(p+1)\) by \(O(p^{-1-25/64})\). [Kim–Sarnak, Appendix 2](https://doi.org/10.1090/S0894-0347-02-00410-1), [Sarnak, *Spectra of Hyperbolic Surfaces*](https://web.math.princeton.edu/sarnak/baltimore.pdf)

Define \(E^+_{\alpha,p}(\delta)\) by using only the even projection of the orthogonal complement of \(J_1L^2+J_2L^2\) in the first kernel of (2), smoothing the annulus with the normalized radius-\(\delta\) disk, and summing with the original weights and physical factor \(1/8\). The odd projection vanishes by the exact lift swap. The fixed-cover point-evaluation bound and the disk transforms give the absolute spectral budget
\[
O_v\!\left(X^{1/2}\delta^{-1/2}+X^{39/64}\log(2X)\right)
\]
for the smoothed base annulus. For real parameters in a dyadic band at \(T\), the point-evaluation product costs \(O_v(T^2)\), and a smoothed endpoint multiplier is \(O(X^{1/2}T^{-3/2}\min(1,(\delta T)^{-3/2}))\). The bounded and exceptional parameters give the second term. Multiplying this budget by \(\sum_{p>\ell^8}p^{-1-25/64}\ll \ell^{-25/8}\) makes the transferred error \(o_v(X^{2/3}/\ell)\). This estimate treats the two endpoints separately. [Petridis–Risager, §5](https://arxiv.org/pdf/1408.5743)

Finally, the smoothed and literal counts differ only on two strips of \(m\)-length \(O(X\delta)\). For a first insertion, substitute \(m+\sigma=pa\) and apply Nair–Tenenbaum to \(a,\ pa+24-2\sigma\) on each strip, giving \(O_v(X\delta/p)\). The discriminant is \(576\); the transformed length is \(X^{2/3-o(1)}\), since \(p\le e^{\sqrt{\log X}}\). The base mass on either strip is \(O_v(X\delta)\). Positivity permits using these bounds with or without the phase restriction. Summing the boundary charges gives \(O_v(X\delta\ell)=O_v(X^{2/3}/\ell)\), including the cost of replacing the smoothed base mass by the literal \(S_\alpha\). The constant-spectrum mass is unchanged by normalized convolution. This proves (1). [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

At fixed critical length factor with \(S_\alpha\gg_v H\), the error in (1) is \(o(S_\alpha)\). The common discrepancy is paid by the usual fixed-cover estimate if \(H\ge X^{2/3}\log\log X\), or on a critical window satisfying \(S_\alpha-M_\alpha(H)\ll S_\alpha/\log\log X\). An upper bound on the even pairing is still required in either case.


### Independent finite replay and scope

`python3 -B verify.py` checks the exact arithmetic lift swap at the ray prime, for all 60 row-HNF anchors, the original left anchor and two actual geometric phase points. This supports the arithmetic part of the transfer argument. Odd cancellation does not bound the even newspace, and the whole centered sum at fixed critical length and H/log X conclusion remain open. The estimates keep v fixed.
