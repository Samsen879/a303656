**Uniform rational root comparisons cannot produce a proper saturated divisor of the literal \(W_0\).** This holds for the native Pell coordinates, even after adjoining \(i\). More generally, adjoining algebraic constants and comparing two fixed roots of the quartic still cannot split \(W_0\) when the specialization is defined with unit denominators. A comparison can split the modulus if the root choice varies by prime power. The literal control below demonstrates exactly that distinction.

### What the native coordinate field supplies

Write \(s=\sqrt{71}\) and use the formal zero-fiber coordinates
\[
y^2=u=-44-5s,\qquad z^2=v=\frac{-45-5s}{250},\qquad w^2=10.
\]
They specialize at the original \(b=0\) by sending \(s\) to \(-(Y^2+44)/5\) and \(y,z\) to the literal \(Y,Z\) modulo \(W_0\). This follows from \(125(t+2)=(Y^2+44)^2-1775\). The native root
\[
X=(y+5zw)^2
\]
has inverse \((y-5zw)^2\) and trace \(T_-=-178-20s\). The quartic is
\[
P(X)=X^2g(X+X^{-1}),\qquad g(T)=T^2+356T+3284.
\]

The field \(\mathbb Q(s,y,z,w,i)\) contains **only \(X,X^{-1}\)** among its roots. To verify the missing branch, note that \(N(u)=161\) and \(N(v)=1/250\) over \(\mathbb Q(s)/\mathbb Q\). These norms have independent rational squareclasses \(161\) and \(10\). Taking norms in any squareclass relation first eliminates the exponents of \(u,v\). The remaining rational classes \(10,-1,161\) are independent over \(\mathbb Q(s)\), since the only rational squareclasses that become square there are \(1,71\). Thus \(\sqrt{161}\) is absent. But the discriminants of the two trace branches satisfy
\[
(T_-^2-4)(T_+^2-4)=80^2\cdot1610.
\]
The first discriminant is already a square and \(\sqrt{10}\) is present. A root on the second branch would therefore introduce \(\sqrt{161}\).

### Why adjoining a root still does not give a gcd split

The literal \(W_0\) is coprime to \(2\cdot5\cdot7\cdot23\cdot71\). The quartic has simple reduction away from these primes, as follows from \(\operatorname{disc}(g)=1600\cdot71\) and \(g(2)g(-2)=4000\cdot2576\).

Suppose two rational expressions in a single number field are certified roots of \(P\) by identities, and both specialize modulo \(W_0\) with unit denominators. If they are the same formal root, their comparison gcd returns \(W_0\). If they are distinct roots \(r_1,r_2\), monic division gives
\[
P'(r_1)=(r_1-r_2)Q(r_1)
\]
in the ring where the expressions are defined. After specialization \(P'(r_1)\) is a unit by simple reduction. Hence \(r_1-r_2\) is a unit and the comparison gcd returns \(1\). Any finite combination of these comparison gcds still gives only the trivial blocks.

This argument applies to identities in the coordinate field because the defining monic quadratic relations give a torsion-free coordinate ring, so identities descend after clearing denominators. A denominator that **fails** to be a unit is a separate source of factor information. For a fixed nonzero denominator in the coordinate ring, every prime at which it fails divides its field norm, by the multiplication determinant. The proof does not rule out extracting a factor that way or finding a genuinely prime-dependent root.

### Exact literal control

On the two **already removed** full powers \(B=73^2\,1319^2=9271186369\), the standalone `check.py` gives the following roots, in the basis \(1,\sqrt{10}\):

```text
native X       (4623213474, 8266544760)
inverse X      (4623213474, 1004641609)
mixed root     (4623213474, 6152594408)
```

The mixed root equals \(X\bmod73^2\) and \(X^{-1}\bmod1319^2\). Comparing coefficient differences returns \(B\) for \(X\) against itself, \(1\) against its inverse, and \(5329=73^2\) against the mixed root. Comparing the inverse with the mixed root returns \(1739761=1319^2\). All roots and derivative units were checked directly. Both recovered blocks are \(1\bmod4\), and neither is a factor of the residual \(W_0\).

The original 47 negative gates passed again, including \(2t+73\equiv4017\cdot4259\bmod4259^2\). The saturated \(3\bmod4\) divisor of \(W_0\) remains unidentified.

Run `python -I -S check.py`. The literal mixed-root control uses the removed factors only. No claim that a prime-dependent root or nonunit denominator of W0 already exists.
