**The seven-positive recipe cannot regain \(+4\) or add \(+2,+9,+10,+25\) through a fixed algebraic cover with infinitely many literal rational lifts while three unshielded CRT rows stay fixed.** This remains true when the three shield residues are changed. I constructed a second integral seed with shield tuple \((1,20,142)\), the only tuple surviving a necessary direct \(+4\) test at the three shield primes. It preserves all 47 gates and the exact \(e=73\) residue, but the unshielded row at 103 still blocks \(+4\) as a uniform identity.

### Two levels of obstruction

Write \(T_\lambda:Y^2=1+\lambda Z^2\), with \(\lambda=(a^2-1)/z^2\) from the seed \(a^2+b^2=1+5z^2\). For the **exact original shield tuple** \(\lambda\equiv(1,17,97)\) at \(11,31,179\), the following five tests use just those primes. In each row \(Y^2=1+\lambda Z^2\bmod p\) has a unit root, and the last entry is nonzero and divisible by \(p\).

| Offset \(e\) | \(p\) | Trial \(Z\) | \(Y\bmod p\) | \(t(Z)+e\bmod p^2\) |
|---:|---:|---:|---:|---:|
| 4 | 179 | 7 | 10 | 23807 |
| 2 | 31 | 1 | 7 | 682 |
| 9 | 11 | 5 | 2 | 110 |
| 10 | 179 | 83 | 57 | 2864 |
| 25 | 11 | 2 | 7 | 33 |

Hensel lifting on the conic, followed by rational approximation in a conic chart, supplies valuation-one points. Their neighborhoods contain infinitely many rational points, so any finitely many poles of a proposed identity can be avoided. This excludes all five norms in \(\mathbb Q(T_\lambda)\) for **every** seed with that exact tuple, independently of its other CRT data.

For **all cover degrees**, use three different rows already present in the CRT recipe. Their effective coefficients are \(\lambda\equiv12,26,132\) at \(23,103,163\), respectively. These residues depend on the retained local \(z,a^2\) data and are independent of the choices at \(11,31,179\).

| Offset \(e\) | \(p\) | \(\lambda\bmod p\) | Trial \(Z\) | \(Y\bmod p\) | \(t(Z)+e\bmod p^2\) |
|---:|---:|---:|---:|---:|---:|
| 4 | 103 | 26 | 14 | 87 | 9167 |
| 25 | 103 | 26 | 50 | 76 | 6798 |
| 2 | 163 | 132 | 61 | 124 | 1141 |
| 9 | 23 | 12 | 5 | 5 | 138 |
| 10 | 23 | 12 | 1 | 17 | 161 |

Each torus in this second table is split at its listed prime, with group order \(p(p-1)\) modulo \(p^2\) and 2-part exactly 2. For **any integral base phase** \(A\), one of \(U/A\) and \(-U/A\) lies in the odd-order subgroup, where \(U\) is the lifted test point. The sign preserves \(t\), and the selected ratio is a \(2^j\)-th power for every \(j\). Thus every translated \(2\)-power chart still has a valuation-one witness.

For completeness, a fixed cover with infinitely many literal rational lifts reduces to such a power chart. The preimage of the affine torus is finite over it, so its affine generators satisfy monic equations over the torus coordinate ring after inverting finitely many constant denominators. Rational lifts of integral Pell points are therefore \(S\)-integral. Siegel’s theorem forces genus zero and at most two geometric points at infinity. There is one over each omitted torus point, each with multiplicity equal to the cover degree. Normalizing a coordinate at a literal lift gives \(u=A v^d\); quadratic conjugation exchanges the two omitted points and sends \(v\) to \(v^{-1}\). For \(d=2^j m\) with \(m\) odd, the extension norm down to the \(2^j\)-power chart sends a Gaussian norm identity for \(G\) to one for \(G^m\). Dividing out the square \(G^{m-1}\) gives one for \(G\). This proves the all-degree obstruction. [Siegel’s theorem and its integral-point setting](https://www.numdam.org/articles/10.1007/BF02698777/)

### A changed seed that passes the necessary \(+4\) shield test

For a direct \(+4\) identity, there is a useful necessary square condition independent of the unshielded rows. Let
\[
v=\frac{-9+\sqrt{61}}{50},\qquad K=\mathbb Q(\sqrt{61}),\qquad E=K(\sqrt v).
\]
A simple zero of \(t(Z)+4\) has \(Z^2=v\) and residue field \(E\) on the \(Z\)-line. The field \(E\) does not contain \(i\): this would require \(-v\) square in \(K\), whereas its norm is \(1/125\). On \(T_\lambda\) the residue extension adjoins \(\sqrt{1+\lambda v}\), with no ramification because \(1+\lambda v\ne0\). An odd-order zero of a Gaussian norm requires its residue field to contain \(i\). Hence \(-(1+\lambda v)\) must be square in \(E\). As \(0<\lambda\le5\), it is negative at the real embedding with \(v=(-9+\sqrt{61})/50\), so it cannot be square in \(K\). The remaining square class gives
\[
-1/v-\lambda\in K^{\times2}.
\]

In particular \(\lambda^2-45\lambda+125\) must be a rational square. At the split prime 179 both reductions of \(-1/v-\lambda\) must separately be squares. Combining these tests with the old \(Z\bmod p\) residues, the relation \(5-\lambda=\sigma^2\), and the four root-absence conditions leaves:

| \(p\) | Unit residues permitting the shield and seed square conditions | Surviving necessary \(+4\) residue |
|---:|---|---:|
| 11 | \(1,5\) | 1 |
| 31 | \(8,17,20,22\) | 20 |
| 179 | \(5,37,43,60,67,76,78,97,107,114,123,142,171\) | 142 |

The replay constructs the alternate seed by the same integral lift of \(a^2+b^2=1+5z^2\), using these three changed local rows. Its progression is \(Y_n+W_n\sqrt D=(a+\sqrt D)^n\), \(D=a^2-1\), \(Z_n=zW_n\), with \(n=1+Lk\) for the period \(L\) in the code. It retains seven positive offsets because \(Y_n^2+(bW_n)^2=1+5Z_n^2\) gives the \(+16\) factor. It retains all 47 negatives and \(2t+73\equiv17108403\bmod4259^2\).

Thus changing only the shield rows cannot regain a uniform ninth or eighth identity. For \(+4\), a candidate within this line of construction would also have to change the effective row at 103. The theorem leaves isolated integer representations and seeds with changed unshielded rows open.



## Replay

Run `python unshielded_veto.py`. The all-degree result assumes specified unchanged rows and infinitely many literal rational lifts.
