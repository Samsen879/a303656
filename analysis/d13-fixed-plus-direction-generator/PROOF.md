# Fixed-plus generation and oriented factor ownership

Use the original integers \(B=3^{92378}\), \(g=3^{22610}\),
\(A=(B-g)/2\), \(S=(B+g)/2\), and \(D=Bg=S^2-A^2\).
Fix a true admissible receiver \(U\) with \(13\nmid U\) and a positive
literal plus axis \(d,t\) with \(dt=S\), the declared label and phase,
and its required stock equality \(ek=N\). Put \(K=26U\).
A physical completion is a positive integer pair \(a,b\) satisfying
\(ab=A\), the two directed cuts, the original \((3-2i)\) integrality,
the fixed energy, and the remaining original gates.

## A generator that does not take a direction as input

For an actual completion define \(P=b^2+t^2,\ R=169(a^2+d^2)\).
From the fixed data alone define
\[
J=t^2-169d^2=TV,\qquad
X=Kt^2-169D,\qquad Y=Kd^2-D.
\]
Here \(T=t-13d,\ V=t+13d\), so the sign in \(J\) is the original
physical sign. Direct expansion using the literal products gives
\[
P+R=K,\quad
X=(b^2+t^2)(t^2+169a^2)=P(R+J),\quad
169Y=(a^2+d^2)169(b^2+169d^2)=R(P-J).
\]
Consequently \(P\) is an integer root of \(z^2-(K+J)z+X\).
Its discriminant is also \((K-t^2-169d^2)^2-676A^2\).
These are the same two reflected quadratic roots in the norm
coordinate and in the \(b^2\) coordinate.

There is an exact way to choose the physical root before any direction
enumeration. Since \(v_{13}(A)=1\) and \(13\nmid S\), the orientation
condition \(3(b-13a)+2(t-13d)\equiv0\pmod{13}\) forces \(13\nmid b\)
and \(v_{13}(a)=1\). It also forces \(13\mid b^2+t^2\).
The unit \(U\bmod13\) and \(R=169(a^2+d^2)\) now give
\(v_{13}(P)=1,\ v_{13}(R)=2\). The other quadratic root is
\(t^2+169a^2\equiv t^2\not\equiv0\pmod{13}\).
Equivalently, for fixed data \(v_{13}(X)=1\), \(Y,J\) are 13-units,
and exactly one root modulo 13 is zero. This selects one of the two
integer roots if the discriminant is a square and the integer roots
exist. It handles 13 before the primitive inverse and retains the full
13-containing original congruence in the final check.

Recover \(b\) by the positive square root of \(P-t^2\), require \(b\mid A\),
and set \(a=A/b\). Check \(R=169(a^2+d^2)\), both original signed
endpoint cuts, the actual Gaussian coordinates, label and phase,
and \(ek=N\). Check the remaining original gates on this single pair.
This generator is complete across both original minus directions for
the promised fixed \(U,d,t\). It uses at most two integer square roots,
a constant number of exact divisions and checks, and no factorization
of \(A,X,Y\) or any norm. Failure of a check excludes the fixed-plus
slice. A varying-plus search still needs to supply its plus axes.

## Recovering the ordered split of a product address

Let \(h_+=\gcd(b,t)\), \(h_-=\gcd(a,d)\), \(\sigma=h_+h_-\).
The scales are powers of 3 and \(\sigma\mid g\) because the two
literal products have gcd \(g\). The normalized ordered moduli are
\[
n_+=P/(13h_+^2),\qquad n_-=R/(169h_-^2),\qquad Q=n_+n_-.
\]
The primitive norms of the two axes are coprime. Indeed, modulo the
primitive plus norm \(m_+=13n_+\) one has
\(b^2(a^2+d^2)=A^2-S^2=-D\). The primitive plus norm never
has a factor 3, so it is coprime to \(a^2+d^2\) and to \(m_-=n_-\).
Both \(K\) and \(39\) are units mod \(Q\). In particular the original
typed conditions imply \(n_+\mid X\) and \(n_-\mid Y\).

The possible common support is visible without factoring:
\[
d^2X-t^2Y=DJ,\qquad
\gcd(X,Y)_{3'}=\gcd(X,J)_{3'}.
\]
The subscript removes the full power of 3. To check the equality at an
odd prime away from 3, use that \(Y,J\) are units at 13. Elsewhere a
prime in either gcd makes both \(d,t\) units. For the second gcd this
follows from \(p\mid t^2-169d^2\), coprimality to 13, and the
simultaneous condition \(p\mid X\) precluding a common zero of \(d,t\).
For the first gcd it follows immediately from the nonzero constant
terms of \(X,Y\). The integer identity then compares the two minimum
valuations at every power of that prime. Both \(X,Y\) are odd and \(J\)
is even, so 2 adds nothing. A prime in the normalized overlap is also
coprime to \(K\).

Write \(C=\gcd(X,Y)_{3'}\). If \(C=1\), then for **every** 3-unit
\(Q\mid XY\), its single possible ordered split is
\[
(n_+,n_-)=(\gcd(Q,X),\gcd(Q,Y)).
\]
This proves unique ownership and does not prove physical attainability.
At the actual #2217 data \(C=1\). If \(C>1\) and an actual \(P,R\) have
been recovered, \(C\mid PR\) and \(\gcd(C,K)=1\), so
\(\gcd(C,P)\gcd(C,R)=C\) with coprime factors. This sends each entire
common prime power to its correct side. For a proposed \(Q\) with
\(\gcd(K,Q)=1\), the actual split is then forced by \(\gcd(Q,P)\)
and \(\gcd(Q,R)\), and their product must equal \(Q\). Neither rule
requires the unknown primes themselves.

There is a second factorization-free inverse when a product rather
than a direction is supplied:
\[
PR=13^3\sigma^2 Q=X-JP.
\]
The nonzero \(J\) lets one recover \(P\) by one **signed exact** division
for a supplied \(Q,\sigma\). For a fixed scale, a candidate \(Q\) must
lie on one explicit residue class modulo \(|J|/\gcd(|J|,13^3\sigma^2)\),
provided the gcd divides \(X\). A native inclusive interval
\(P_0\le P\le P_1\) cuts \(13^3\sigma^2Q\) at the sorted values
\(X-JP_0,\ X-JP_1\). Thus the sign of \(J\) never reverses the wrong
rounding boundary. The class and interval are necessary gates.

There is at most one possible scale before inversion. Cauchy and the
sum \(P+R=K\) give
\[
169B^2\le PR\le169U^2,\qquad
B^2\le 13\sigma^2Q\le U^2 .
\]
For ordinary height, \(U^2/B^2<3\). Successive powers of 3 for
\(\sigma\) separate these \(Q\) bands by a factor of 9. For a middle
plus phase the two minus endpoints give \(\sigma=3^\tau\) or
\(3^{22610-\tau}\). If those agree, the scale is still unique and the
13-adic quadratic rule still selects the physical root. After inversion
one must enforce the factorization identities, positive signed axes,
literal stock and both full reciprocal gates. This distinction matters
for arbitrary divisors of \(XY\).

## Native replay and limits

Immutable main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The source fixture is #2217 at 1d86172c73d27378b2fe492e37253ed31b9d05ba,
whose byte and blob pins are in sources.json. The pinned source verifies
the 49 actual valuation cells and the 42 inert cells. The replay
generates the original minus direction with no norm inputs, and checks
both signed Gaussian products, both heads, all inert conditions, the
same directed two endpoint windows, \(J_{\rm label}=G,\tau=22597\), and
the literal \(ek=N\). The actual normalized overlap is 1. The original
depth is 13 and the affine modulus has 146378 bits.

A swap of the two normalized moduli keeps the product and is rejected
by both typed dividend tests and by the original weighted sum. The
actual 97-nonunit transfer keeps \(d,t\) and the same stock quotient.
Its own tag 2408154075 is reconstructed at its own \(U\). Its product
fails the fixed tag 3605247835 dividend. At its own energy, 97 divides
\(Y,t,n_-\) and does not divide \(X\) or \(d\). A false unit \(d^2\)
address passes the projected product but fails the original minus
congruence. The method makes no inversion of \(t\) on that side.
A different ordinary-height headed value \(U+384\) also fails to
generate a completion for the fixed plus stock.

Standard-library cold replay, with the pinned source saved as
LITERAL_2217.py.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py LITERAL_2217.py | cmp - receipt.json
~~~
