# Joint index-five and index-seven Kummer tests on the frozen determinant orbit

The fixed \(5\)- and \(7\)-index tests **can both exclude the frozen orbit on the same positive-density class of primes**. At the genuine witness \(p=3486631751\), the enlarged coset has two determinant roots, and neither survives either refinement. Two other frozen primes show that neither refinement subsumes the other. A fourth prime gives an actual orbit root at \(k=349846\). [Frozen Pell evaluator](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## Exact fixed-prime controls

Write \(B=2M\), \(a=\varepsilon^{2R}\), and \(g=\varepsilon^B\). For a split Pell prime let \(G_p\) be the norm-one group, of size \(n=p-1\), and put \(d=\gcd(n,B)\). The enlarged coset is \(aG_p^d\). If \(35d\mid n\) and \(\varepsilon\in G_p^{35}\), then
\[
a\langle g\rangle\subseteq aG_p^{35d}
 =aG_p^{5d}\cap aG_p^{7d}.
\]
The intersection must be tested on the **same determinant root**.

All four primes below are \(3\bmod4\), split in the Pell field, and satisfy \(\varepsilon\in G_p^{35}\). At each of them the actual order is exactly \(n/(35d)\), so the joint refinement equals the actual orbit at these specific primes.

| Prime | \(d\) | Actual order | Roots in \(aG_p^d\) | In \(aG_p^{5d}\) | In \(aG_p^{7d}\) | In \(aG_p^{35d}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 3486631751 | 350 | 284623 | 2 | 0 | 0 | 0 |
| 5995137751 | 1050 | 163133 | 1 | 1 | 0 | 0 |
| 11773756751 | 350 | 961123 | 1 | 1 | 1 | 1 |
| 69555585751 | 1050 | 1892669 | 1 | 0 | 1 | 0 |

At \(11773756751\), direct evaluation at \(k=349846\) gives the determinant root \((U,Z)=(8417645476,5589830248)\). The two asymmetric rows certify nonredundancy of the index-five and index-seven tests.

## Common-base disjointness and joint Frobenius

For a fixed \(d\), use the finite scheme \(X_d\) of norm-one points \(x\) satisfying \(W(Z(ax^d))=0\). Take a common Galois base field \(F\) containing the Pell field, the needed cyclotomic data, and all geometric coordinates of \(X_d\). Over \(F\), the refinement at \(\ell=5,7\) is obtained by adjoining \(\ell\)-th roots of \(\varepsilon\) and of those coordinates. Since \(F\) contains \(\mu_{35}\), these are Galois extensions of degrees powers of \(5\) and \(7\). They are linearly disjoint **over \(F\)**. Thus the relative Kummer extensions introduce no further shared field. The common base can still couple Frobenius conditions, so this does not justify multiplying marginal densities.

For a positive-density statement, use each witness directly in the full compositum. Impose \(p\equiv p_0\bmod\operatorname{lcm}(4,35B)\) to fix \(d\) and \(35d\mid p-1\), and impose splitting in the Pell field. The fifth- and seventh-power conditions and the root counts are then fixed-point counts on finite schemes. All four witness primes have good reduction for these schemes: they avoid the power-map degrees and the exceptional primes from the determinant polynomial. Thus the Frobenius class of each witness certifies joint compatibility, and Chebotarev transfers its **finite-test signature** to a positive-density prime class. The negative signatures exclude actual membership throughout their classes. The positive signature establishes actual membership at the displayed witness, where the exact order was checked. [Chebotarev theorem statement, Thorner–Zaman §1.1](https://arxiv.org/pdf/1803.02823)

## Pinned replay

I ran this check against the [frozen verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane). It verifies primality, exact orders, and all determinant roots using \(Z^2=(-9\pm2\sqrt{-11})/50\).


`verify.py` checks four genuine frozen prime controls. Joint finite-test density does not establish actual native orbit density.
