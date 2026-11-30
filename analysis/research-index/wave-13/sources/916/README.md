# Prove a fixed-polynomial probe obstruction at rank seven

Scope: fixed polynomial gcd probes, or fixed numerator-denominator polynomial lists after clearing a valid recipe. No implication for input-dependent preprocessing or algorithms exploiting side information. Run `python3 -I -S -B verify.py`.

**A fixed list of polynomial gcd probes from the ternary witnesses cannot guarantee detection of an odd inert valuation.** This holds even when both of the original reflection formulas give integral witnesses and the target is \(17\bmod24\), as the literal \(C\) is. On \(C\) itself, the three coordinate probes, three pairwise dot products, and the determinant of the three witnesses all give gcd \(1\). **\(C\) remains UNKNOWN.**

### Fixed-probe obstruction

Let \(Q(x,y,z)=x^2+y^2+z^2\), and fix any finite list \(f_i\in\mathbb Z[x,y,z]\). There are infinitely many integer triples \(v\) such that \(n=Q(v)\equiv17\bmod24\), both reflections with normals \((1,-1,\pm1)\) are integral, and \(n\) has an odd inert valuation, yet
\[
\gcd(n,f_i(v))=
\begin{cases}
n,&Q\mid f_i,\\
1,&Q\nmid f_i.
\end{cases}
\]
Thus every probe gives only a trivial gcd on these genuine negative targets.

**Proof.** Discard the probes divisible by \(Q\), for which the conclusion is immediate. Choose a sufficiently large prime \(p\equiv3\bmod4\). On the cone \(Q=0\bmod p\), choose \((x_0,y_0,z_0)\) with \(x_0\ne0\) and all \(f_i(\pm x_0,y_0,z_0)\ne0\). Such a point exists for every sufficiently large \(p\). For each probe and each sign, choose a homogeneous part that is nonzero on the conic. Outside finitely many primes this remains nonzero. The smooth projective conic has \(p+1\) points, and each chosen part excludes at most twice its degree in projective directions. On an allowed direction the full probes are nonzero polynomials in the scaling parameter, excluding only a bounded number of scales.

Fix \(y\equiv y_0,\ z\equiv z_0\bmod p\), with \(y,z\equiv0\bmod4\) and \(y\equiv1,\ z\equiv0\bmod3\). Set \(h=y^2+z^2\). Each resultant
\[
\operatorname{Res}_X\bigl(X^2+h,\ f_i(X,y,z)\bigr)
\]
is nonzero and prime to \(p\), by the choice of both roots modulo \(p\). At every odd prime other than \(p\) dividing these resultants, choose \(x\) so that \(x^2+h\ne0\) modulo that prime. The requirements at 2 and 3 are met by taking \(x\) odd and \(x\equiv1\bmod3\). At \(p\), lift \(x_0\) modulo \(p^2\) so that \(v_p(x^2+h)=1\), using \(2x_0\ne0\bmod p\). CRT supplies infinitely many such \(x\). The resultant identity excludes every nontrivial gcd, while \(v_p(n)=1\) proves the negative norm status. The congruences also ensure \(n\equiv17\bmod24\) and \(3\mid x-y\pm z\). 

The theorem applies to fixed rational-coordinate recipes after clearing denominators, and to fixed number-field norm polynomials. The two reflected witnesses are linear in the original triple, so they fit the same scope. These probes take polynomial time in the input bit length. The theorem does **not** cover input-dependent exponents, new root extraction, or arbitrary factorization algorithms.

### Literal audit and matched controls

The seven gcds below, in order, are those of the three original coordinates, three dot products between distinct witnesses, and the determinant of the three witness rows.

| Target | Ternary seed | Seven gcds | Exact status |
|---:|---|---|---|
| \(28241\) | \((1,4,168)\) | all \(1\) | \(v_{31}=1\), negative |
| \(89643041\) | \((1,4,9468)\) | all \(1\) | \(496^2+9455^2\), positive |
| Literal \(C\) | reconstructed with third coordinate \(2370\) | all \(1\) | UNKNOWN |

Both controls use the same reflection formulas and agree in their seed coordinates modulo \(31\). No factor search on \(C\) was performed. A decision through this route would need arithmetic information beyond the fixed probes audited here.

