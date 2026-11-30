# Full 5-adic square criterion for primitive directions in the native +25 plane

For the frozen H91 \(+25\) plane, I obtained an **all-depth \(5\)-adic square criterion for every primitive direction**, together with explicit root locations modulo \(625\). This eliminates entire direction classes that pass #1400’s modulo-\(25\) restriction. In particular, \((a,b)=(10,1)\) fails for every frozen index, while \((85,1)\) passes at \(5\) for every frozen index. The latter is a local positive control. [Frozen #1400 data and verifier](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Exact local criterion

Keep the frozen \(R,M\) and \(Z_k=w_{2(R+Mk)}\) unchanged. Write
\[
Q_Z(a,b)=(4Z^2+1)a^2-6Zab+(25Z^2+5)b^2.
\]
If \(5\mid b\) and \(a\) is a unit, then \(Q_Z\equiv2a^2\pmod5\), which excludes that entire projective class. Otherwise put \(u=a/b\) in \(\mathbb Z_5\) and \(f_Z(u)=Q_Z(u,1)\). Since \(Z\equiv3\pmod5\),
\[
f_Z(u)\equiv2u(u+1)\pmod5.
\]
Thus \(u\equiv1,3\) gives unit squares, \(u\equiv2\) gives a nonsquare, and \(u\equiv0,4\) gives two simple root disks.

Let \(\rho_0(k),\rho_4(k)\) be the unique \(5\)-adic roots in those disks. Their derivatives are \(2,3\) modulo \(5\), respectively. On disk \(j\), if \(u\ne\rho_j(k)\), put \(n=v_5(u-\rho_j(k))\). The factorization
\[
f_Z(u)=(u-\rho_j)\bigl((4Z^2+1)(u+\rho_j)-6Z\bigr)
\]
gives \(v_5(f_Z(u))=n\). The exact square criterion on either disk is
\[
\boxed{\quad n\ \text{even},\qquad
\frac{u-\rho_j(k)}{5^n}\equiv 2\ \text{or}\ 3\pmod5.\quad}
\]
At \(u=\rho_j(k)\) the value is zero. The criterion follows because the second factor is a nonsquare unit on each disk.

This also gives an all-depth transport between frozen indices. For two points in the same root disk, \(f_Z(u)-f_Z(v)\) is \(u-v\) times a unit. For every target in \(5\mathbb Z_5\), Hensel lifting gives a unique preimage in the disk. Consequently \(f_{Z_{k'}}^{-1}\circ f_{Z_k}\), using the same disk at both indices, preserves congruence depths and the exact normalized value \(Q_Z(a,b)/b^2\).

## Frozen fourth digits and controls

The pinned Pell evaluator gives, modulo \(625\),
\[
(U_{2R},w_{2R})=(501,533),\qquad
(U_{2M},w_{2M})=(1,575).
\]
Multiplication in the Pell ring with parameter \(250\) therefore gives \(Z_k\equiv533+575k\pmod{625}\). At \(Z=533\), the two roots modulo \(625\) are \(285,329\). At these roots, \(\partial_Z f_Z\) is \(15,0\) modulo \(25\), respectively. Substituting the increment \(575k\), the corresponding changes in \(f_Z\) are \(500k,0\) modulo \(625\). The first is canceled by shifting its root by \(375k\), since its derivative in \(u\) is \(2\bmod5\). Thus
\[
\boxed{\rho_0(k)\equiv285+375k,\qquad \rho_4(k)\equiv329\pmod{625}.}
\]

In particular, the first root is \(35\bmod125\) for every \(k\), even though its next digit moves.

- \(Q_Z(10,1)\equiv75\pmod{125}\) has valuation two and nonsquare unit \(3\). This primitive direction satisfies the earlier \(a/b\equiv10\bmod25\) restriction and is excluded for every \(k\).
- \(Q_Z(85,1)\equiv100\pmod{125}\) has valuation two and square unit \(4\), so it is a square in \(\mathbb Z_5\) for every \(k\).
- \(Q_Z(79,1)\equiv500\pmod{625}\) has valuation exactly three for every \(k\). Its residue is zero modulo \(125\), so the fourth digit is essential to this exclusion.

I replayed the frozen verifier and checked every slope modulo \(625\) for the five index residues. From the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane), run:




This settles the local test at \(5\) on the specified plane. The excluded directions cannot be integer square directions. The surviving local classes leave the literal \(+25\) integer-square question open.
The separately pinned #1400 verifier is mirrored as `base_plane_verify.py`; run `python3 -I -B verify.py` from this directory. No actual integer witness is claimed.
