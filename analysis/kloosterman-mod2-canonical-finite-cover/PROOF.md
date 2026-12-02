# The mod-2 finite-cover description of the rank-two Kloosterman sheaf

Let \(p\) be odd, \(B\) an \(\mathbf F_p\)-scheme, and \(L\) a unit on \(B\). Let \(\Lambda\) be a finite commutative \(\mathbf F_2\)-algebra and \(\psi:\mathbf F_p\to\Lambda^\times\) an additive character with \(\psi(1)-1\) a unit. For the projection \(f:\mathbb G_{m,B}\to B\) and the finite étale cover \(h:(z^2=L)\to B\), there is a canonical isomorphism
\[
Rf_!\mathcal L_\psi(x+L/x)\simeq h_*\mathcal L_\psi(2z)[-1].
\]
It is compatible with arbitrary base change on \(B\) and with every change of finite characteristic‑two coefficient algebra, including nonflat changes. In particular the compact direct image is concentrated in degree one and gives a lisse free rank-two sheaf.

To prove it, factor \(f\) through \(t=x+L/x\). The equation \(x^2-tx+L=0\) gives a finite map \(\pi\) to the affine \(t\)-line. Write \(j\) for the complement of the branch locus \(t^2=4L\). On the two-sheet stalks the diagonal has cokernel given by the sum of coordinates. On a branch stalk the unit map is the identity. Hence there is a canonical exact sequence
\[
0\to\underline\Lambda\to\pi_*\underline\Lambda\to j_!\underline\Lambda\to0.
\]
Tensor with \(\mathcal L_\psi(t)\) and push compactly to \(B\). The linear Artin–Schreier sheaf is compactly acyclic because the nontrivial character projector kills the trivial deck action on the covering affine line’s top cohomology. The open–closed sequence then leaves the branch-locus pushforward in degree one. The same stalk argument works with an arbitrary finite coefficient module in place of \(\Lambda\), which gives the nonflat coefficient comparison. Extension by zero in \(\mathbb P^1_B\) and proper base change give the arbitrary base-change assertion. [SGA 4 VIII, Proposition 5.5](https://grothendiecksga.com/read/sga4/en/VIII-5.html), [Proper base change](https://stacks.math.columbia.edu/tag/095S).

The package also gives the integral coefficient bridge. For a \(2\)-adic DVR \(O\) containing a primitive \(p\)-th root, with uniformizer \(\varpi\), the compact degree-one sheaves \(K_n\) over \(O/\varpi^n\) are free of rank two and satisfy \(K_n/\varpi^m K_n=K_m\). This follows by induction from the coefficient exact sequences and concentration in degree one. Thus the theorem applies to the actual reduction over \(O/(2)\), including for ramified \(O\).

### Independent controls

- **Trace.** Over any finite extension, \(x\mapsto L/x\) pairs equal phases. The two-element orbits cancel, and the fixed points contribute \(\psi(\operatorname{Tr}(2x))\). Over \(\mathbf F_5\), the phase multisets for \(L=1,2\) are respectively \(\{0,0,2,3\}\) and \(\{2,2,3,3\}\). For \(L=2\), the integral trace \(-2(\zeta_5^2+\zeta_5^3)\) is nonzero modulo \(4\), while the nonsplit cover has trace zero.
- **Ramification.** At \(L=1,\ t=2+u\), the discriminant is \(u(4+u)\). The second factor is a square unit on the strict henselian trait, so the local cover is \(\xi^2=u\). Its closed geometric fibre is one point and its two generic sheets are exchanged. Applying the theorem on the punctured parameter trait \(L=u\) likewise gives actual swap inertia, since \(\mathcal L_\psi(2\xi)\) extends trivially on the strict henselian cover. The swap and identity have the same characteristic polynomials for all powers over a field of characteristic two, but their invariant dimensions are one and two.
