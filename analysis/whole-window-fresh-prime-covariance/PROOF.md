The uniform-law shortcut fails even after preserving the **entire frozen low-address distribution**. At the retained inert prime \(p=81944351\), the conditional modular representation law assigns \(p\mid n\) probability \(1/p+1/p^2\) on every positive-mass low address. The corresponding physical signed-variance gap is **greater than \(2^{-56}\)** for every real \(X\ge 2^{79\,000\,000}\) under the weighted-law conditions below.

There is also an exact signed calculation for a component of the actual mixed term. For the mod-3 projection \(D_3\) of \(J-H\), replacing \(Y_X\) by \(1\) introduces a first-order error in \(1/L_3\), while the true projected mixed term is positive and of order \(1/L_3^2\).

### A fresh retained-prime obstruction

The prime \(p=81944351\) is inert, exceeds \(Z=2^{26}\), and has \(\operatorname{ord}_p3=24461\). It is retained by the frozen cuts, so \(p\mid Q_I\) and \(p\mid Q\). It is coprime to the augmented low period \(q_0\) through \(Z\). Both \(3\) and \(5\) are quadratic residues modulo \(p\), while \(-1\) is a nonresidue. Hence every literal shift \(\sigma=3^u+5^v\) is nonzero modulo \(p\), including repeated labels. [Frozen conductor and cutoff certificate](pinned/EXTRA_BASE3_BAND.md)

The inert norm kernel at every nonzero residue modulo \(p\) is \(1+1/p\). CRT therefore gives the exact identity
\[
J_{q_0p}(n_0,0)=(1+1/p)J_{q_0}(n_0).
\]
It holds term by term for each shift in the original multiset. Conditional on a positive-mass low address, the representation law consequently gives the event \(p\mid n\) probability \(a=(p+1)/p^2\). A law that copies the low-address marginal and uses a uniform fresh coordinate gives probability \(b=1/p\). For the bounded signed test \(f(n)=\mathbf1_{p\mid n}-1/p\), the exact modular variance gap is
\[
a(1-a)-b(1-b)=\frac{p^2-2p-1}{p^4}.
\]

This persists in the physical window. Let \(0\le w\le1\) have period \(q_0\), and suppose \(\mathcal A_N(Y_Xw)\ge2^{-100}\), where \(N=\lfloor2X\rfloor-\lfloor X\rfloor\). Apply the frozen signed lattice transfer to \(w\) and \(w\mathbf1_{p\mid n}\) at period \(q_0p\). Its log-period bound is \(52\,000\,027\), its even factor is 64, and \(\eta=2^{-300}\) gives error below \(2^{-285}\) after the integer-denominator conversion. Thus the physical probability under the law proportional to \(Y_Xw\) differs from \(a\) by at most \(2^{-184}\). Its variance for \(f\) exceeds the low-marginal-preserving uniform surrogate by more than \(1/(4p^2)>2^{-56}\). The case \(w=1\) satisfies the mass condition. [Signed lattice transfer](pinned/SIGNED_NEAR_LINEAR.md) · [Frozen low period](pinned/SIGNED_BONFERRONI_TRANSFER.md)

### Sign of an actual mixed component

Write \(t=1/L_3(X)\) and \(e=(L_5(X)\bmod2)/L_5(X)\) for the literal lengths. The mod-3 projection of \(H\) is \(H_3=(4/3,5/6,5/6)\). The only base-3 transient is the occurrence of \(3^0\), and the base-5 axis has its literal parity imbalance \(e\). The exact projection \(D_3=J_3-H_3\) is therefore
\[
D_3=\frac12\bigl(-t(1-e),\ t-e+te,\ e(1-2t)\bigr).
\]
In particular,
\[
\mathbb E_3(H_3D_3)=-\frac{t(1-e)}{12},\qquad
\mathbb E_3(J_3D_3)=-\frac{t(1-e)}{12}+\mathbb E_3D_3^2.
\]
Since \(L_3\le2L_5\), we have \(e\le2t\) and \(\|D_3\|_\infty\le2t\). For \(L_3\ge200\), these identities give \(\mathbb E_3(J_3D_3)\le-t/16\).

Here the physical transfer can be elementary. Tiling each shifted disk by the residue lattice modulo 3 gives error at most \((30/\sqrt X+19/X)\|F\|_\infty\) for a period-3 test \(F\). The main term is the difference of the disk areas at \(2X-\sigma\) and \(X-\sigma\), and \(|N-X|\le1/2\) pays the conversion. For the full periodic \(H\), the primitive coefficient progression bound gives error at most \(6\tau(Q)(2+\log Q)\|F\|_\infty/N\). It is below \(X^{-3/4}\|F\|_\infty\) on this half-line. [Full-modulus coefficient bounds](pinned/DENOMINATOR_PAIRS.md)

Taking \(F=D_3\) gives the two uniform inequalities
\[
\boxed{\displaystyle
\mathcal A_N((Y_X-1)D_3)\le-\frac{t}{20},\qquad
\mathcal A_N((Y_X-H)D_3)\ge\frac{t^2}{50}.}
\]
For the second inequality, the exact modular main term is \(\mathbb E_3D_3^2\ge t^2/48\), and the combined finite error is at most \(100t/\sqrt X<t^2/1200\). The same transfer with a period-3 weight \(0\le w\le1\) gives main term \(\mathbb E_3(wD_3^2)\) and the same error bound. These results concern the actual projected component and the fresh-coordinate test above. The full nonlinear test \(g_\star\) retains its existing covariance payment.


