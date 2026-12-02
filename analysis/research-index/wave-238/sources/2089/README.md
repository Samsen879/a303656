# Exact finite-place rank-seven difference test and scalar implication

**Every finite-place obstruction to the literal \(T\) is now confined to odd inert prime divisors of \(C\).** At each such prime \(p\), there is an exact test:
\[
T\in(1-\sigma)\operatorname{Jac}(H_-)(\mathbb Q_p(i))
\quad\Longleftrightarrow\quad
v_p(C)\ \text{is even and}\ 
\left(\frac{J(0)G'(t)}p\right)=+1.
\]
This classifies the local test without factoring the full discriminant. It does **not** certify that the unresolved \(C\) passes it.

A global consequence is that **global \(T\) membership already implies that \(C\) is a sum of two integer squares**. Thus the scalar two-square condition in the original fixed-\(J\) rational-function criterion follows from its Picard condition. Neither condition has been established for the literal target.

### Why the primes dividing \(C\) have this exact test

Put \(z=X-t\), \(g(z)=G(t+z)\), and \(F=gJ\). The literal computation gives
\[
\gcd\!\left(C,\,
2\cdot3\cdot7\cdot863\cdot J(0)\operatorname{lc}(J)
\operatorname{disc}(g)\operatorname{disc}(J)\operatorname{Res}(g,J)
\right)=1.
\]
Consequently, at every \(p\mid C\), the only special-fiber collision of \(H_-:y^2=-zF(z)\) is between \(B\) at \(z=0\) and a simple \(g\)-root of depth \(e=v_p(C)\). Indeed \(g(0)=441\cdot39929\,C\), and at an inert \(p\mid C\) the fixed multiplier is a unit. The tangent square class is \(-J(0)g'(0)\).

Over the unramified quadratic extension at an inert \(p\), this node splits. Its thickness is \(2e\), because the two branch sections are separated by valuation \(e\); centering them gives the local equation \(uv=\text{unit}\cdot p^{2e}\). Resolution yields a cycle of length \(2e\) and component group \(\mathbb Z/2e\). The infinities meet the main component, while \(B\) meets the midpoint of the cycle. Hence the component class of \(T=[B-I_+]\) is \(e\bmod 2e\). [Raynaud’s component-group description](https://arxiv.org/abs/2009.10284)

- If the node is split over \(\mathbb F_p\), conjugation acts trivially on the cycle. The difference map has zero component image, and \(T\) fails.
- If the node is nonsplit over \(\mathbb F_p\), conjugation reverses the cycle. The component image consists of the even classes, so \(T\) passes exactly when \(e\) is even. This is sufficient: choose a component preimage over \(\mathbb F_{p^2}\), solve the remaining connected-fiber difference by Lang’s theorem, and halve the anti-invariant error in the formal kernel.

For an inert \(p\), \(-1\) is nonsquare, so the nonsplit case is precisely \(\left(\frac{J(0)G'(t)}p\right)=+1\).

### Why the other finite places give no obstruction

The earlier exact preimages cover \(2,3,7\). At split primes the two completions are exchanged, so an anti-invariant pair is a difference.

For an odd inert \(p\nmid 3\cdot7 C\), the constant \(F(0)\) is a unit. The only possible exception to unit leading coefficient is \(863\). The replay proves this without factoring the leading coefficient: the two Gaussian coordinates of \(\operatorname{lc}(J)=K^2\) have gcd \(4\cdot863\). At 863 the reciprocal monic odd model has good reduction. Its reduction has one simple zero at the reciprocal origin and otherwise distinct roots, as certified by the degree-32 squarefree reduction of \(F\). Connected reduction and the formal kernel then give the local difference.

At every other such inert prime, \(K\) and \(F(0)\) are units. On every horizontal residue field of \(H_-\), the norm test for \(-z\) is immediate:

- For positive \(p\)-adic depth of \(z\), \(F(z)\) is a unit and \(y^2=-zF(z)\) forces even depth. Units are norms from the unramified quadratic extension.
- At depth zero, \(-z\) is a unit.
- At negative depth, the leading term \(-K^2z^{34}\) forces \(-1\) to be square in the residue field of the \(p\)-adic valuation.
- At \(B\), regularize using \(-z/y^2=1/F(z)\), and at infinity the residue field already contains \(i\).

The horizontal norm principle for the rank-three conic makes \(-z\) a Gaussian norm on the local function field, giving an actual local Picard difference. This argument also covers collisions in \(gJ\) away from \(z=0\), regardless of their discriminant factors. [Colliot-Thélène–Parimala–Suresh, Remark 3.8](https://doi.org/10.4171/CMH/276)

### Consequences and remaining arithmetic

A global difference for \(T\) localizes at every inert \(p\mid C\). The midpoint test then forces every such prime to occur in \(C\) with even valuation. By the two-square theorem this implies \(C=x^2+y^2\) over the integers. The original fixed-\(J\) theorem required both this scalar condition and global \(T\) membership, so its rational-function representation is now equivalent to global \(T\) membership alone. This does not give a degree-16 polynomial representation. [Original fixed-quotient criterion, #1642](https://github.com/Samsen879/a303656/pull/1642/files)

The literal Jacobi symbol \(\left(\frac{J(0)G'(t)}C\right)=-1\) does not resolve the remaining test. If all finite local tests pass, its negative sign must come from at least one **split** prime of odd valuation with nonsquare tangent coefficient \(J(0)G'(t)\). I obtained no certified inert prime of \(C\) of odd valuation or with the obstructing character. **Literal \(C\) and global \(T\) remain UNKNOWN.**


### Independent replay

Run `python3 -I -B verify.py` with SymPy. This reconstructs the literal 832-bit C, all coprimality gates with the discriminant and resultants, both primitive Gaussian constant certificates, the reciprocal good-reduction case at 863 and the Jacobi sign. The horizontal rank-three theorem applies to the actual function field and the at-C component criterion uses the actual local Jacobian. This is a necessary simplification of the global criterion, not a factorization of C or a claim of all finite places passing.
