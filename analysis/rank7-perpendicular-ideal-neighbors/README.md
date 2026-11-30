# Exact 3-neighbor ideal identities for the literal perpendicular lattices

Depends on the factor-free witness-recovery interface from #919. The two transported class identities and exact reflection recovery are not independent norm tests and do not decide the original C. Run `python3 -I -S -B verify.py`.

**The three reduced forms are related by opposite squares of a prime ideal above \(3\).** This is an exact composition identity for the literal \(C\). It shows how to transfer a square direction between the forms, but produces no square direction by itself. \(C\) remains **UNKNOWN**.

### Exact class relation

Set \(\omega^2=-C\) and \(\mathcal O=\mathbb Z[\omega]\). Orient a basis \(a,b\) of the original perpendicular lattice \(L=v^\perp\cap\mathbb Z^3\) so that \(a\times b=v\). If its Gram entries are \(A,B,H\), identify \(L\) with
\[
I=(A,B+\omega),\qquad
a\mapsto A,\quad b\mapsto B+\omega.
\]
Here \(AH-B^2=C\), and the squared length of a lattice vector is the field norm of its image divided by \(A\). The replay checks primitivity of each form, so the ideals in use are invertible.

For \(n_\pm=(1,-1,\pm1)\), let \(R_\pm\) be the reflection in \(n_\pm^\perp\), and let \(L_\pm\) be the perpendicular lattices at \(R_\pm v\). Pull \(L_\pm\) back by \(R_\pm\) before comparing orientations, and denote the resulting ideals by \(J_\pm\). Then
\[
\boxed{
3J_+=\mathfrak p^2 I,\qquad
3J_-=\overline{\mathfrak p}^{\,2} I,\qquad
\mathfrak p=(3,\omega-1).
}
\]
Thus \([J_+]=[I][\mathfrak p]^2\) and \([J_-]=[I][\mathfrak p]^{-2}\). Orienting each reflected form by its own reflected normal, instead of transporting orientation, conjugates its class.

The reason is local at \(3\). For \(x\in L\), \(R_\pm x\) is integral exactly when \(x\cdot n_\pm\equiv0\bmod3\). This cuts out the isotropic line spanned by \(n_\pm\) in \(L/3L\). The two lines are distinct because \(C\equiv2\bmod3\) and \(v\equiv(2,2,0)\bmod3\). Under the ideal identification, multiplication by \(\omega\) is \(x\mapsto v\times x\). Its eigenvalues on the two lines are \(-1,+1\), respectively. The intersection therefore shrinks one split component at \(3\) by a factor of \(3\). Equal covolumes force the opposite component to expand by the same factor. At every other prime the lattices agree. This gives the two ideal identities.

Concretely, the lifted roots for the two squared ideals are \(4,-4\bmod9\). The corresponding small form representatives are
\[
\left(9,\ \pm8,\ \frac{C+16}{9}\right)
\]
in the convention \(aX^2+bXY+cY^2\). This is a class relation, not a square-direction witness. In fact \(\mathfrak p^j\) is nonprincipal for \(1\le j\le524\). A generator would have norm \(3^j<C\), forcing its \(\omega\)-coordinate to vanish. An integer generator divisible by \(3\) has support at both primes above \(3\), which is incompatible with \(\mathfrak p^j\).

### What transfers

If \(x\in L\) has square norm \(r^2\), then \(3R_\pm x\in L_\pm\) has square norm \((3r)^2\). The reverse transfer is identical. Hence all three forms have the same square-direction obstruction, with an explicit integral transfer costing a factor of at most \(3\) in length. Their distinct ideal classes do not give three independent norm tests.

As a primitive positive control, \(v=(1,4,24)\) has norm \(593=8^2+23^2\), and \((168,456,-83)\) is perpendicular with norm \(493^2\). The same neighbor construction works for \(v=(1,4,12)\), whose norm \(161=7\cdot23\) has no square direction because of its odd inert valuations.

### Standalone replay

The replay checks equality of the two integer ideal lattices by generator membership and index, using the actual reduced bases.

