# Give exact lift counts for a simple or quadratic p-adic residue disk

For odd \(p\), a quadratic critical point gives the exact square-map counts on any disk where its quadratic term dominates every higher term by at least one factor of \(p\). The coordinate change on such a disk preserves every residue level. This is what makes the normal form useful for counting lifts.

### Local normal-form theorem

Let \(D=a+p^r\mathbb Z_p\), put \(x=a+p^r z\), and suppose \(f\) has a convergent Taylor expansion on \(D\). Either of the following hypotheses gives a bijective isometric change of coordinate \(z\mapsto w\) on \(\mathbb Z_p\):

| Hypothesis on the disk | Normal form |
|---|---|
| \(f(a+p^r z)=b+C(z+pR(z))\) | \(f=b+Cw\) |
| \(f(a+p^r z)=b+Cz^2U(z)\), with \(U\in1+p\mathbb Z_p\langle z\rangle\) | \(f=b+Cw^2\) |

Here \(C\ne0\), \(b,C\in\mathbb Z_p\), and \(R\) is a restricted integral power series, meaning its coefficients tend to zero. For a Taylor expansion \(f(a+x)=b+\sum a_nx^n\) at a quadratic critical point, the second hypothesis follows from \(a_1=0\), \(a_2\ne0\), and
\[
v_p(a_n)+nr\ \ge\ v_p(a_2)+2r+1\qquad(n\ge3).
\]
Then \(C=a_2p^{2r}\).

In the simple case, take \(w=z+pR(z)\). In the quadratic case, take the unique \(V(z)\equiv1\bmod p\) with \(V(z)^2=U(z)\) and set \(w=zV(z)\). The difference \(U(z)-U(z')\) lies in \(p(z-z')\mathbb Z_p\), and \(V(z)+V(z')\) is a unit, so \(V(z)-V(z')\) lies in the same ideal. Consequently,
\[
zV(z)-z'V(z')=(z-z')V(z)+z'\bigl(V(z)-V(z')\bigr)
\]
has exactly the valuation of \(z-z'\). Both coordinate changes therefore induce injections, hence bijections, modulo every \(p^m\). They preserve normalized Haar measure and are bijective on the full disk by passage to the inverse limit.

### Exact finite-level counts

Put \(s=v_p(C)\). To count **original source residues** \(x\bmod p^k\), assume \(s\ge r\). This holds in particular when \(f\) is congruence-preserving on the disk. There are \(p^{\max(k-r,0)}\) source residues in total.

- If \(k\le s\), every source residue maps to \(b\bmod p^k\).
- If \(k>s\), first require \(t\equiv b\bmod p^s\). Put \(m=k-s\) and \(\delta=(t-b)/C\bmod p^m\). The number of source residues is \(p^{s-r}\) times the number of normal-coordinate solutions modulo \(p^m\).

The simple normal form has one normal-coordinate solution. For the quadratic form, the exact count is
\[
\#\{w\bmod p^m:w^2=\delta\}=
\begin{cases}
p^{\lfloor m/2\rfloor},&\delta=0\bmod p^m,\\
2p^n,&v_p(\delta)=2n<m\ \text{and the unit part is square mod }p,\\
0,&\text{otherwise}.
\end{cases}
\]
In the nonzero case, writing \(w=p^n z\) leaves two simple unit roots modulo \(p^{m-2n}\), each with \(p^n\) free top digits. The factor \(p^{s-r}\) accounts for the extra source digits in passing from \(w\bmod p^{k-s}\) back to \(x\bmod p^k\).

### Pushforwards and mixtures

Give each source disk conditional Haar mass \(1\). The simple branch has density \(p^s\) on \(b+C\mathbb Z_p\). The quadratic branch has density \(2p^{s+n}\) on the part of its image where \((t-b)/C\) has valuation \(2n\) and square unit part. The critical value \(b\) has zero mass. The quadratic image has additive Haar measure
\[
p^{-s}\frac{p}{2(p+1)}.
\]

For a finite mixture of disjoint source disks, multiply each pushforward by its source weight and sum. Under uniform **target** sampling, the pass probability is the measure of the **union** of their images. Overlapping branches add their densities and preimage counts, while a target in their overlap contributes once to the pass probability. In the \(11\)-adic conic example, each of the two singular branches has \(s=2\), and both have the same image of measure \(1/264\).

### Why the disk hypothesis matters

The map \(f(x)=px^2+x^4\) has an isolated quadratic critical point at \(0\) on \(\mathbb Z_p\). Indeed, \(f'(x)=2x(p+2x^2)\), and \(x^2=-p/2\) would have odd valuation. Yet the quadratic term alone predicts an image in \(p\mathbb Z_p\), whereas \(f(1)=p+1\). On the smaller disk \(p\mathbb Z_p\), the exact expansion is \(f(pz)=p^3z^2(1+pz^2)\), and the theorem applies. This gives a concrete check for using the square model on an actual residue disk.

Replay: `python3 -I -S -B verify.py`. Two complete synthetic disk maps replay at p=3,11 through five levels. This is a reusable local lemma; an application to a native address must separately prove the coefficient and transport hypotheses.
