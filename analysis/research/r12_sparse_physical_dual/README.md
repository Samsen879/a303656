# Sparse dual certificates on physical residue sets

A degree obstruction on physical residues needs **at most \(r+1\) evaluation points**, where \(r\) is the minimum number of generators of the feature-row module over \(\mathbb Z/p^k\mathbb Z\). The bound preserves the strongest possible \(p\)-adic pairing with the target. It is sharp for an original two-square norm row. At one working precision, degree three fails and **exactly five points** are needed to prove it. The same norm gives examples requiring arbitrarily many points at fixed \(p=3\).

### A sparse dual certificate with exact valuation

Let \(R=\mathbb Z/p^k\mathbb Z\). For a finite set \(S\) of physical points, let \(A\) have one row per point and one column per feature function \(F_i(x)x^\beta\) allowed by the multiplier degree cutoff. Let \(b\) be the target vector. Define
\[
r=\dim_{\mathbf F_p}\bigl(M/pM\bigr),\qquad
M=\operatorname{span}_R\{A_x:x\in S\},
\]
and let \(\tau\) be the first exponent for which \(p^\tau b\in\operatorname{im}A\), with \(\tau=k\) allowed.

For every \(h<\tau\), there is a dual vector \(w\), supported on at most \(r+1\) physical points, such that
\[
w^{\mathsf T}A=0,\qquad
v_p(w^{\mathsf T}p^h b)=k-\tau+h .
\]
This valuation is optimal among all annihilating vectors. In Smith coordinates, a diagonal entry \(p^a\) forces its corresponding dual weight to be divisible by \(p^{k-a}\). Applying this to the transformed target gives the minimum valuation \(k-\tau\) for \(w^{\mathsf T}b\).

To compress a witness, choose \(r\) actual rows \(E\) generating \(M\). Such a choice follows by selecting a basis modulo \(pM\) and using nilpotence of \(p\). For each \(x\notin E\), express \(A_x\) as a combination of the rows in \(E\). The difference gives an annihilating vector supported on \(E\cup\{x\}\). These vectors, together with the annihilators supported on \(E\), generate every annihilator. Among the components of a witness achieving valuation \(k-\tau\), at least one component must attain that same valuation. This proves the support bound and gives a search using only \(E\) and one extra point at a time.

On a full \(d\)-dimensional residue grid, there is also a smaller candidate set of points to search. If all features and the target have degree at most \(D_0\), use the Newton nodes
\[
\mathcal N=\left\{\alpha\in\mathbb Z_{\ge0}^d:
|\alpha|\le D_0,\quad \sum_i v_p(\alpha_i!)<k\right\}.
\]
A mixed finite difference of order \(\alpha\) is divisible by \(\prod_i\alpha_i!\). In the Newton expansion, all terms outside \(\mathcal N\) therefore vanish modulo \(p^k\), and each remaining difference uses only earlier nodes in \(\mathcal N\). The augmented evaluation rows on these nodes span the rows on the full grid. Consequently the support bound becomes \(\min(r+1,|\mathcal N|)\), with
\[
|\mathcal N|\le
\min\!\left\{\binom{D_0+d}{d},\ p^d\binom{k-1+d}{d}\right\}.
\]
This is a bound for residue functions. The discarded Newton terms can have nonzero formal polynomial coefficients.

### Sharp two-square norm example

Fix the parent \(x_0\equiv1,\ X\equiv0\pmod3\), and impose the gauge \(x_0=1\). Use the original-shape norm row
\[
F=(3x_0+3X)^2+(3X)^2.
\]
At \(X=3U\), it is \(9f(U)\), where \(f(U)=(1+3U)^2+(3U)^2\). Work modulo \(3^8\), so the normalized precision is \(3^6=729\).

For degree at most three, the first attainable nonzero original constant on physical residues is **\(27\)**. The obstruction to \(9\) uses \(U=0,1,2,3,4\), or original coordinates \(X=0,3,6,9,12\), with weights
\[
w=(1,29,609,149,184).
\]
They annihilate \(F(U)U^j\) for \(j=0,1,2,3\) modulo \(3^8\) and pair with the original target \(9\) to give \(2187=3^7\). This has the optimal valuation \(8-3+2=7\).

**Four points never suffice.** The normalized inverse of \(f\) exists as a polynomial modulo \(729\). Divide it by the monic product of \(U-u\) over any set of at most four tested residues. The remainder has degree at most three and agrees with the inverse at those points, even when the points coincide modulo \(3\). Thus every four-point subsystem admits a fit. The feature-row module has \(r=4\), and the five-point bound is attained.

The minimum degree for target \(9\) is **four on residues and five coefficientwise**. At the degree-three cutoff, the least attainable powers of 3 are \(27\) and \(81\). In the original parent, the norm row has three roots modulo \(9\) and zero modulo \(27\).

### Why the support can grow at fixed \(p\)

The same normalized norm has inverse series
\[
f(U)^{-1}=\sum_{j\ge0}\gamma_j(3U)^j,\qquad
\gamma_0=1,\quad \gamma_1=-2,\quad
\gamma_j=-2\gamma_{j-1}-2\gamma_{j-2}.
\]
Here \(\gamma_{j+4}=-4\gamma_j\), so \(\gamma_m\) is a \(3\)-adic unit whenever \(m\not\equiv3\pmod4\). For such \(m\ge1\), take normalized precision \(k=m+v_3(m!)+1\). The \(m\)-th finite difference of the inverse has exact valuation \(m+v_3(m!)\). Higher differences vanish at precision \(3^k\). Thus the inverse has minimum physical degree \(m\). At cutoff \(m-1\), every \(m\)-point subsystem fits by monic remainder, and the \(m\)-th difference supplies an obstruction on \(m+1\) points. This grows as \((2/3+o(1))k\).


This is a finite-module tool extending the coefficient/evaluation distinction in #265 and the physical obstruction in #274. The norm row is a sharpness control, not a native B2328 parent or a new representation of the original target. Run `python replay.py` for independent checks.
