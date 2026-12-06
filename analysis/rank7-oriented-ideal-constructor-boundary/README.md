# Exact limits of oriented ideal and quaternion-slice constructors for the literal residual

This follows [#1178](https://github.com/Samsen879/a303656/pull/1178), which supplies the prime discriminant used here. Throughout the direction lemma a norm-one direction means (e\cdot e=1) in the indicated residue ring, not just invertible norm. The N-dependent quaternion claim is applied to odd N and a primitive integer triple. The norm-C and partial norm-D ideal statements are over the literal real quadratic order with discriminant M=C−2370². They do not decide the two-square status of C.

**For literal \(C\), even an unoriented ideal of norm \(C\) would already give integer two-square coordinates.** The reduction below takes an arbitrary ideal basis as input and extracts the orientation and coordinates without factoring. Thus hiding the root inside an ideal presentation does not bypass the missing arithmetic.

Let \(u=2370\), \(M=C-u^2\), and \(\omega=(1+\sqrt M)/2\). Write any integral ideal of norm \(C\) in column Hermite normal form
\[
I=\langle a,\ d+b\omega\rangle_{\mathbb Z},\qquad
a,b>0,\quad 0\le d<a,\quad ab=C.
\]
Stability under multiplication by \(\omega\) forces \(b\mid a,d\). Put \(c=a/b\), \(h=d/b\), and \(k=(M-1)/4\). Then \(C=b^2c\) and
\[
J=I/(b)=\langle c,h+\omega\rangle_{\mathbb Z},\qquad
h(h+1)\equiv k\pmod c.
\]
Indeed, \(\omega^2=\omega+k\), so \(\omega(h+\omega)-(h+1)(h+\omega)=k-h(h+1)\). These divisibility checks are also sufficient for the proposed HNF lattice to be an ideal.

In \(\mathcal O/J\), \(\sqrt M\equiv-2h-1\). Since \(M\equiv-u^2\bmod c\) and \(\gcd(u,c)=1\), the orientation is
\[
r=(-2h-1)u^{-1}\bmod c,\qquad r^2\equiv-1\bmod c.
\]
The Gaussian gcd of \(c\) and \(r+i\) has norm exactly \(c\). Their ideal is the kernel of \(i\mapsto-r\) in \(\mathbb Z[i]\to\mathbb Z/c\mathbb Z\), hence has index \(c\). Scaling the gcd’s coordinates by \(b\) gives a representation of \(C\).

Conversely, from \(C=X^2+Y^2\), take \(b=\gcd(X,Y)\), \(c=C/b^2\) and \(r=-(X/b)(Y/b)^{-1}\bmod c\). The inverse exists by primitivity. Take \(h\equiv-(1+ur)/2\bmod c\) to recover the ideal basis. The case \(c=1\) is the rational ideal \((b)\). This proves the equivalence even when the proposed ideal arrives in an arbitrary basis and must first be put in HNF.

A certified factorization would construct the ideal directly. Put half of each even inert valuation into \(b\), then choose and lift roots at the split prime powers and join them by CRT. Any odd inert valuation certifies failure. I obtained neither a literal ideal nor an odd inert valuation for \(C\). The three-class comparison at \(5\) remains an extra test for the **selected symmetric line**, and the raw two-square status of \(C\) remains **UNKNOWN**.

The replay checks a primitive positive, a positive with an inert square that prevents a root modulo the full target, and a negative with \(N\equiv1\bmod4\).

The exact [HNF replay](hnf.py) checks both positive controls and the negative 21 control.

**The original three-square witness gives an exact partial-orientation test, but its three coordinate directions all return the trivial block on literal \(C\).** I proved a boundary for this method that also covers arbitrary norm-one directions. The two-square status of \(C\) remains **UNKNOWN**.

### What the witness can certify

Let \(N=x^2+y^2+z^2\) be odd with \(\gcd(x,y,z)=1\), and put \(G=\gcd(N,x)\). Modulo \(G\), \(y^2+z^2=0\) and both \(y,z\) are units. Thus
\[
r=zy^{-1}\pmod G,\qquad r^2\equiv-1\pmod G.
\]
This is strictly weaker than a full Gaussian representation. Saturate \(G\) inside \(N\) to obtain the largest divisor \(D\mid N\) supported on the primes of \(G\). The root lifts to \(D\) by Newton steps without factoring. For \(D>1\), it gives the partial oriented ideal
\[
\bigl(D,\sqrt{C-2370^2}-2370r\bigr)
\]
when \(N=C\). A proper \(D\) leaves the complement \(C/D\) open.

There is an exact reason a quaternion construction using the same witness and direction yields no additional support. In the Hamilton quaternion algebra over \(\mathbb Z/N\mathbb Z\), put \(v=xi+yj+zk\). Then \(v^2=0\), and primitivity gives a pure quaternion \(t\) with \(vt+tv=1\). Hence the right ideal \(v\mathcal H\) is exactly the kernel of left multiplication by \(v\). In the Gaussian slice \(a+bi\), the kernel equations are
\[
xa=xb=0,\qquad ya+zb=za-yb=0.
\]
They give precisely
\[
v\mathcal H\cap(\mathbb Z/N\mathbb Z)[i]
=\frac{N}{G}\,\bigl\{s(1+ri):s\in\mathbb Z/G\mathbb Z\bigr\}.
\]
So any construction ending in this particular intersection sees exactly \(G\) before saturation.

For an arbitrary norm-one direction \(e\), replace \(G\) by \(\gcd(N,v\cdot e)\). The boundary is exact: for each divisor \(d\mid N\), a norm-one direction perpendicular to \(v\bmod d\) exists **if and only if** \(-1\) has a square root modulo \(d\). To see this, choose \(f\) with \(v\cdot f=1\), then replace it by \(f-(f\cdot f)v/2\) so \(f\cdot f=0\). The vector \(n=v\times f\) has norm \(-1\), and \(v,f,n\) form a basis modulo \(d\). Every perpendicular direction is \(av+bn\) and has norm \(-b^2\). Thus a supplied direction can expose a proper block without a global Gaussian witness. Requiring a direction perpendicular modulo the full primitive core is equivalent to supplying its missing root.

### Literal replay and controls

The same partial block \(5\), with the same orientation \(r=3\), occurs for \(65=5^2+2^2+6^2=1^2+8^2\) and for \(35=5^2+1^2+3^2\), which fails at \(7\) with valuation one. The third control verifies saturation from \(5\) to \(25\).

The exact [quaternion slice replay](slice.py) produces three trivial blocks for literal C. The norm-one direction lemma is bidirectional: in the displayed orthogonal basis, if \(r^2=-1\) then \(e=rn\) has norm one and is perpendicular to \(v\). Modulo a proper divisor this need not imply a full Gaussian representation. Neither replay claims an actual nontrivial divisor of literal C. Run both using `python3 -I -S -B`.
