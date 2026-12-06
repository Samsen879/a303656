# Show Smith factors do not determine higher p-adic carry fibers

The same Smith factors \(1,p\) can give different higher-carry distributions after joint elimination. In the family below, changing a single mixed coefficient changes one literal \(p=11\) fiber from **58,564 triples of conditions satisfied by original coordinate quadruples to zero**.

### A two-parameter family

For odd \(p\), take \(\lambda,\mu\in\mathbb Z_p\). On \(x,y,z_1,z_2\equiv0\bmod p\), impose \(F_1=F_2=0\bmod p^4\), where
\[
F_1=z_1-x-z_1^2-pz_1z_2,\qquad
F_2=z_2-y-\lambda z_1z_2-\mu z_2^2.
\]
The joint pivot derivative in \(z_1,z_2\) is the identity modulo \(p\), so the pivots can be solved uniquely for each \(x,y\) on this branch. For counting, one can equivalently choose \(z_1,z_2\) and reconstruct \(x,y\) uniquely.

Use the two outputs
\[
G_1=z_1-x,\qquad G_2=z_1-x+p(z_2-y).
\]
Their pivot derivative has rows \((1,0)\) and \((1,p)\). Subtracting the first row from the second is an exact Smith row operation, valid for every \(\lambda,\mu\). Read the resulting rows at the specified precisions:
\[
G_1\equiv p^2r\pmod{p^3},\qquad
G_2-G_1\equiv p^3s\pmod{p^4}.
\]
Writing \(a=z_1/p\bmod p\), \(b=z_2/p\bmod p\), the original equations give the joint carry law
\[
\boxed{r=a^2,\qquad s=\lambda ab+\mu b^2.}
\]
The mixed term in the second read comes from the eliminated equation \(F_2\). Both output rows are linear in the original coordinates.

### Exact distribution

For \(\mu\ne0\bmod p\), the number of field pairs \((a,b)\) producing \((r,s)\) is
\[
\bigl(1+\chi(r)\bigr)\bigl(1+\chi(\lambda^2r+4\mu s)\bigr),
\]
where \(\chi(0)=0\). Indeed, there are \(1+\chi(r)\) choices of \(a\). For each one, the equation \(\mu b^2+\lambda ab=s\) has discriminant \(\lambda^2r+4\mu s\). For \(\mu=0\), each eligible \(a\) gives one \(b\) if \(\lambda a\ne0\). If \(\lambda a=0\), it gives \(p\) choices when \(s=0\) and none otherwise.

Each field pair has **\(p^4\)** original lifts modulo \(p^4\). After fixing \(z_1/p,z_2/p\bmod p\), two digits remain free in each pivot, and \(F_1,F_2\) determine \(x,y\). Thus the displayed field counts multiplied by \(p^4\) are the exact original-coordinate counts.

### Literal check at \(p=11\)

Fix \(\mu=1\) and read \((r,s)=(1,3)\).

- With \(\lambda=0\), \(a=\pm1\) and \(b=\pm5\) give four field pairs, hence **58,564** original quadruples. One is \((x,y,z_1,z_2)=(-6765,-2970,11,55)\). Both pivot equations vanish exactly, \(G_1=6776\equiv121\bmod1331\), and \(G_2-G_1=33275\equiv3993\bmod14641\).
- With \(\lambda=1\), the second discriminant is \(1+4\cdot3=13\equiv2\bmod11\), a nonsquare. The count is **0**.

The Smith factors and source precisions agree in both cases. The changed mixed coefficient accounts for the difference at the specified finite read.

The checker independently enumerates every field coefficient pair at p=11 and verifies the original quadruple; `python3 -I -S -B verify.py`.
