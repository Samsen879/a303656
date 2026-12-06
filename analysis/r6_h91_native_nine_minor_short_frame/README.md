# Original H91 B: exact basis-invariant nine-minor short frame

### Full-\(B\) reduction

Take the verified weighted lattice basis \(v_1=(a,b),v_2=(c,d)\) and its signed sum \(v_3=v_1+v_2\). Their endpoint bit lengths are \((402,396),(396,400),(402,400)\). The determinant of the basis is \(-S\). Set \(U_i=D_{a_i}(T)-T_{b_i}\) and \(M=\mathrm N(U_1)\).

Every trace \(x^iy^j+x^{-i}y^{-j}\) is an integral polynomial in the traces of \(x,y,xy\), by the second-order trace recurrence in each index. Applying the same polynomial to the two sides of the lattice relation shows that \((U_1,U_2,U_3)\) is invariant under integral rebasing. It therefore equals the canonical full-\(B\) three-trace ideal, including at 2 and 5. By the established P5 index formula,
\[
10000H_B=
\gcd\!\left(
\{\mathrm N(U_i)\}_{i=1}^3,\,
\{\det(U_i,U_j),\,\det(U_i,TU_j)\}_{i<j}
\right).
\]
These nine determinants suffice because multiplication by \(T\) has trace \(-356\) and determinant \(49284\). One determinant is \(M\) itself. The other eight can be computed as residues modulo \(M\). The literal bound \(2^{405}<\log_2 M<2^{406}\) explains why this exact reduction still stops short of an evaluated gcd.

For both archived period envelopes \(A\), I verified \(\gcd(A,M)=48929=113\cdot433\). Both factors are physical order-one aliases. At that modulus \(\mathrm N(U_3)\equiv24946\), a unit, so the short-rank test removes the entire intersection. The same computation gives \(v_2(M)=v_5(M)=4\) and removes 113 and 433 from the short index.



## Rebase and support checks

For a Laurent pair x,y, define τ(i,j)=x^i y^j+x^-i y^-j. The formulas τ(1,0), τ(0,1), τ(1,1), τ(1,-1)=τ(1,0)τ(0,1)−τ(1,1), and the two ordinary second-order trace recurrences express every τ(i,j) integrally for signed indices. Expanding along any two lattice basis vectors therefore proves containment in both directions for its three trace differences, without localization at 2 or 5. The canonical basis is (B,0),(c_B,g); the weighted lattice has determinant exactly -S after orienting the second vector. The short frame's index is the established native three-trace index, not a claim that the final nine-minor gcd has been evaluated.

The root replay rebuilds the actual integer weighted basis, checks both literal period envelope gcds and the 2-/5-adic depths. It also verifies both bit inequalities: roots of F have magnitude above 220, so the larger reciprocal root at either complex embedding has magnitude above 128 and less than 256; the original real beta has trace scale below 2^54. Exact endpoint comparisons give the nonzero lower and upper bounds. The inherited envelope source is [#2400](https://github.com/Samsen879/a303656/pull/2400). Run python3 verify.py. Full H_B remains UNKNOWN.