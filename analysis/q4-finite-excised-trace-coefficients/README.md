# Exact finite-excised coefficient arithmetic (conditional trace interpretation)

The replay unconditionally checks the finite-field polynomial identities, first valuation contributions, and nonvanishing of the two displayed mod-2 residues in both degree-126 coefficient fields. Their interpretation as normalized Frobenius traces of the original free lattices assumes the stated origin and collision geometry; this note does not independently certify that geometry or the correction at infinity. It does not evaluate the complementary signed determinant.

### Effective descent and the trace-one scalar

The change \(u\mapsto540u,\ y\mapsto-y-4,\ x_{\alpha,j,d}\mapsto540x_{\alpha,j,4-d}\) multiplies the whole Artin–Schreier phase by \(540\) and lifts to the cover by scaling its Artin–Schreier variable. Combining inverse geometric pullback with \(\gamma(\zeta)=\zeta^{540}\) gives the order-four semilinear operator \(S\) on the chosen character.

For \(O=\mathbb Z_2[\zeta_{1009}]\) at either prime over \(2\),
\[
\omega=\zeta+\zeta^{540}+\zeta^{1008}+\zeta^{469},\qquad
O_0=O^\gamma=\mathbb Z_2[\omega].
\]
The replay checks that \(\omega\bmod2\) is a unit and has degree \(126\) at both primes. Thus \(\theta=\zeta/\omega\) has relative trace exactly one, and \(x\mapsto\sum_{j=0}^3S^j(\theta x)\) is an integral projector onto \(S\)-fixed vectors.

Effectivity also follows directly from \(O\otimes_{O_0}O\simeq\prod_{j=0}^3O\). Write the identity-component idempotent as \(\sum_i a_i\otimes b_i\), so \(\sum_i a_i\gamma^j(b_i)=\delta_{j0}\). For any semilinear module \(M\), the inverse to \(O\otimes_{O_0}M^S\to M\) is
\[
x\longmapsto\sum_i a_i\otimes\sum_{j=0}^3 S^j(b_i x).
\]
The idempotent identities verify both composites, including on torsion modules.

On the quotient \(t=\lambda^2u^4\), \(\lambda=1,11\), étale descent gives \(N_{\lambda,0}\otimes_{O_0}O\simeq\pi_{\lambda,*}N_\lambda\). The four coefficient factors of \(O\otimes_{O_0}O\) match the four geometric sheets. Finite pushforward on the projective completions identifies the integral localization maps at zero and at the nonzero collisions. Saturation commutes with this finite flat extension. The descended torsion retains its Frobenius action, and scalar extension preserves the normalized lengths separately in degrees \(146\) and \(148\). [Module descent](https://stacks.math.columbia.edu/tag/023N), [étale sheaf descent](https://stacks.math.columbia.edu/tag/0GEX), [finite pushforward](https://grothendiecksga.com/read/sga4/en/VIII-5.html).

### The post-excision trace formula

Here the geometric inputs are the previously established origin spectrum and the two primitive contributions at each nonzero double collision. The arithmetic below uses their full first traces.

Write \(p=1009\) and
\[
K(a)=\sum_{x\ne0}\zeta^{x+a/x},\qquad P(t)=K(303t)K(606t).
\]
For the effective address \(\beta=\lambda u^2\ne0\), let \(n_z=\#\{(i,d):a_i\beta+d=z\}\) and \(J_\beta(y)=\prod_{z:y+z\ne0}P(y+z)^{n_z}\). In the post-excision trace, the coefficient of \(J_\beta(y)\) is \(p^{-73}(p+1)^{n_{-y}}\). For a double collision, the main marked-point coefficient \(1+3p+2p^2\) loses \(p+p^2\) from the two primitive terms, leaving \((p+1)^2\). For a singleton the coefficient is \(1+p\).

At zero set
\[
\begin{aligned}
I&=\sum_{y\notin-D}\prod_{d\in D}P(y+d)^{18},&
H&=\sum_{d\in D}\prod_{e\ne d}P(e-d)^{18},\\
c_j&=17\binom{36}{18+j}-18\binom{35}{18+j},&
m&=\left(\binom{18}{9}-\binom{18}{8}\right)^8,\\
B&=\sum_{k=0}^{18}\left(\binom{36}{k}-\binom{36}{k-1}\right)p^k
-\sum_{j=1}^{18}(c_j-c_{j+1})p^{19-j}.
\end{aligned}
\]
The origin main contributes \((1+p)m/p\) and the first tail correction subtracts \(m/p\). In the global trace all horizontal-infinity constants cancel by \(\sum_{u\in\mathbf F_p}\zeta^u=0\). Thus the unsigned trace after the two finite excisions is
\[
\tau_\lambda=-m+p^{-73}\left[
 I+BH+\sum_{u\ne0}\zeta^u\sum_y(p+1)^{n_{-y}}J_{\lambda u^2}(y)
\right].
\]

Pairing \(x\) with \(a/x\) gives \(K(a)\in2O\) at nonsquare input. The literal census gives minimum guaranteed valuations \(31\) for \(A\) and \(34\) for \(11A\) in the nonzero-\(u\) sum. The four terms attaining \(31\) have \((\beta,y)=(200,1005),(406,0),(603,1005),(809,0)\). Also \(B\equiv8\bmod16\) and \(m\equiv256\bmod512\), so the common trace modulo two is \(I\bmod2\). The replay computes that residue and the leading difference bit. Both are units at both primes. The recorded node traces, if also excised, leave these results intact: their \(A\)-contribution starts at bit \(33\), and the \(11A\) swaps have trace zero.


