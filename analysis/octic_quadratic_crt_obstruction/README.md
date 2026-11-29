**No rational quadratic polynomial cover can add an offset in \(0,\ldots,29\) to the fixed octic while meeting its certified CRT class.** This includes fractional vertices at 5. Nine good-reduction primes cover the 24 offsets prime to 5. The only remaining new offset, 15, has \(v_3(t+15)=1\) throughout the class.

The CRT condition matters. For offset 17 at 139, the local field-square test leaves exactly two vertices, 56 and 83. Both fail once the literal residue \(b\equiv0\bmod139\) is imposed.

### Exact tower reduction

Keep the fixed denominator \(D\) and class \(b\equiv B\bmod S\) from the five-positive construction. For \(5\nmid o\), write
\[
F_o(b)=(b^2+D^2+1)^4-4D^2(b^2+D^2+1)^2+\frac{4D^4o}{5},
\qquad t+o=\frac5{4D^4}F_o(b).
\]
Since \(D\equiv2\bmod5\), the reciprocal of \(5F_o\) is Eisenstein at 5. Thus \(F_o\) is irreducible even over \(\mathbb Q(i)\), which embeds into \(\mathbb Q_5\).

For a root \(\theta\), put \(K=\mathbb Q(\theta)\), \(H=\mathbb Q(\theta^2)\), and \(\zeta=(\theta^2+D^2+1)/(2D)\). The degrees in
\[
K\supset H=\mathbb Q(\zeta)\supset\mathbb Q(\zeta^2)\supset\mathbb Q
\]
are all two. For \(q(x)=\alpha(x-r)^2+c\), the exact condition for a rational-function norm identity at offset \(o\) is
\[
(c-\theta)/\alpha\in K^{\times2}.
\]
Indeed, the quadratic preimage must adjoin \(i\) to \(K\) for the simple factor above \(\theta\) to split into Gaussian conjugates. The scalar and leading factors are already Gaussian norms.

Writing the square root as \(u+v\theta\) gives the following equivalent test in \(H\):
\[
\exists s\in H,\qquad s^2=c^2-\theta^2,\qquad (c+s)/(2\alpha)\in H^{\times2}.
\]
In the forward direction take \(s=\alpha(u^2-\theta^2v^2)\). In the reverse direction take \(u^2=(c+s)/(2\alpha)\) and \(v=-1/(2\alpha u)\). The first square test also forces \(C^2-4D^2\zeta^2\) to be square in \(\mathbb Q(\zeta^2)\) and \(F_o(c)\) to be square in \(\mathbb Q\), where \(C=c^2+D^2+1\).

### Good-reduction test with the literal CRT row

At each prime in the replay, \(p\equiv3\bmod4\) and \(F_o\bmod p\) is squarefree with rational roots. Suppose one rational input \(x_0\) has \(q(x_0)\in B+S\mathbb Z\).

1. **The vertex \(c\) must be \(p\)-integral.** If it had a pole, integrality of \(q(x_0)\) would make \(-c/\alpha\) a square in \(\mathbb Q_p\), by the principal-unit factor in \(q(x_0)-c\). Use a simple rational root of \(F_o\bmod p\) to embed \(K\) into \(\mathbb Q_p\). Then \(1-\theta/c\) is also a square, making \((c-\theta)/\alpha\) a negative square in \(\mathbb Q_p\), a contradiction.
2. For each monic irreducible factor \(g\) of \(F_o\bmod p\) with \(g(c)\ne0\), its root lifts to an unramified extension of degree \(\deg g\). A unit difference there forces \(v_p(\alpha)\) even. Writing \(\alpha=p^{2j}u\), the residue norm gives
   \[
   \left(\frac{g(c)}p\right)=\left(\frac up\right)^{\deg g}.
   \]
   Thus quadratic factors must all evaluate to squares, and the nonzero linear evaluations must have a common character.
3. Since \(p\mid S\), when \(B\not\equiv c\bmod p\), the equation \(q(x_0)-c=\alpha(x_0-r)^2\) makes the Legendre symbol of \(B-c\) equal to that common character.

The table below verifies the factorizations and excludes every residue of \(c\). At 139, the two survivors for offset 17 before step 3 have common characters \(-1,+1\), respectively. The CRT row gives \(+1,-1\), excluding both. For offset 15, the CRT class has \(z\equiv1\bmod81\), hence \(t+15\equiv15\bmod81\).

The theorem concerns a single quadratic polynomial substitution that meets the certified integer class. It leaves higher even degrees, rational maps with denominators, isolated sixth norms, and the frozen Pell problem open. The replay retains all five identities, all 47 negative requirements, and exact \(e=73\).


### Replay

Run `python replay.py`. This obstruction requires the fixed octic and the literal certified class; it is not a theorem about arbitrary higher-degree or rational covers or accidental sixth integer norms.
