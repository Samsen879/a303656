# Reduce rank-7 factor extraction to the inert conductor-7 fourth-root form

A primitive fourth power of Q7=(7u−y)²+Cy² yields a proper saturated divisor via two integer gcds. The relaxed rational conic square criterion already needs encoded block information. No literal fourth root, C factor, or T decision. Exact controls replayed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I reduced the conductor-\(65\) fourth-root test to a **single inert conductor \(7\)** with explicit form
\[
Q_7(u,y)=(7u-y)^2+Cy^2.
\]
A primitive fourth-power value of this form, with its root coprime to \(14C\), gives a proper saturated factor by two integer gcds. I also proved that relaxing the fourth power to a square with the required character at \(7\) does not bypass the missing factor: in a rational parametrization, the slope numerator must already contain the saturated block. No literal witness was found.

### Conductor \(7\) and direct factor recovery

The literal \(C\equiv1\bmod56\), so \(7\) is inert in \(\mathbb Z[\theta]\), where \(\theta^2=-C\). The conductor kernel is \(\mathbb F_{49}^{\times}/\mathbb F_7^\times\), cyclic of order \(8\). The class of \(2-\theta\) generates it because its norm is \(5\bmod7\), a nonsquare. Its square is the class of \(1+\theta\), since \((2-\theta)^2\equiv3(1+\theta)\bmod7\). This kernel square is represented by the reduced form \((49,-7,C+1)\) in half-middle-coefficient notation.

A fourth root of that class is equivalent to a primitive representation \(Q_7(u,y)=a^4\) with \(\gcd(a,14C)=1\). In one direction, choose an oriented ideal representative of the root of norm \(a\) coprime to \(14C\). Its fourth power is primitive of norm \(a^4\). In the other direction, extend the primitive vector \((u,y)\) to a unimodular basis. The resulting equivalent form has leading coefficient \(a^4\), and its oriented root modulo \(a^4\) comes from the corresponding ideal of norm \(a\).

The factor extraction is elementary and works with a weaker input. Suppose
\[
z^2+Cy^2=S^2,\qquad z\equiv\pm y\bmod7,\qquad
\gcd(S,14C)=\gcd(z,y)=1,\qquad (S/7)=+1.
\]
For the fourth-power certificate take \(S=a^2\), \(z=7u-y\). Modulo \(7\), \(z/S\equiv\pm2\), so **both** \(S-z\) and \(S+z\) are nonsquares modulo \(7\). Their product is \(Cy^2\), and their gcd divides \(2\). After dividing both by \(2\) if necessary, the two coprime terms are their saturated \(C\)-blocks times squares. Both blocks have Legendre symbol \(-1\) at \(7\), since \(2\) is a square there. Thus
\[
\gcd(S-z,C),\qquad \gcd(S+z,C)
\]
are proper complementary factors. For \(S=a^2\) they are both \(1\bmod4\). A split can expose an odd inert factor, but the block residues alone do not settle the norm.

### Why the relaxed conic does not supply a free witness

Every rational point on the relaxed conic comes from normalizing
\[
(u^2+Cv^2,\ u^2-Cv^2,\ 2uv),\qquad \gcd(u,v)=1.
\]
For a normalized point with \(\gcd(S,C)=1\), the divisor \(d=\gcd(u,C)\) must be saturated. At \(p^e\Vert C\), if \(0<v_p(u)<e\), the common content has valuation at most \(v_p(u)\), while \(u^2+Cv^2\) has strictly larger valuation. This would leave \(p\mid S\). The odd part of the content is therefore exactly \(d\).

The orientation \(z\equiv\pm y\bmod7\) forces \(u/v\equiv2,3,4,\) or \(5\bmod7\). In each case \(u^2+Cv^2\) is a nonsquare at \(7\). Hence the normalized \(S\) is a square there **exactly when \((d/7)=-1\)**. Conversely, a known saturated block with this symbol constructs a relaxed witness: take \(u=d\) and choose \(v\) odd, coprime to \(C\), and congruent to \(d/2\bmod7\). The normalization divides by \(2d\). Thus the relaxed certificate is equivalent to the existence of a saturated block with that quadratic character. On the literal input the natural parameter \((u,v)=(2,1)\) gives \((C+4,4-C,4)\), with the required orientation and the wrong character.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
