# All-depth local genus contract for protected determinant-31 trace pairs

Uses #944. The actual global class and +10 norm are not decided by these congruence images. The finite script verifies genuine 31-adic controls against the actual protected index; the genus statement is a separate proof.

**The determinant-31 genus can reject a prescribed coordinate residue, but it gives no additional local obstruction to the unconditioned \(+10\) target on the frozen Pell orbit.** The two integral trace classes have identical finite congruence images. At literal \(k=6721\), there are 32 possible raw coordinate pairs modulo \(31\). Exactly 16 are excluded by the genus, and the other 16 lift to determinant-31 completions at every \(31\)-adic depth. This sharpens what can be done with partial coordinate information. The unrestricted \(+10\) status at \(k=6721\) remains open.

### All-depth genus criterion

Let \(H=9+50Z^2\) and \(D=(t+10)/10=50Z^4+18Z^2+1\). Given a local representation \(D=x^2+y^2\), set \(U=5(x+y)\) and \(V=5(x-y)\). Then
\[
U^2+V^2=H^2-31,\qquad
G=\begin{pmatrix}H+U&V\\V&H-U\end{pmatrix}.
\]
The two integral trace classes are represented by \(Q_0=x^2+xy+8y^2\) and \(Q_1=2x^2+xy+4y^2\), with Gram matrices using twice the quadratic form. Indeed, reducing a positive binary form of discriminant \(-31\) gives leading coefficient at most \(\sqrt{31/3}<4\), leaving \((1,\pm1,8)\) and \((2,\pm1,4)\). The signs of the middle coefficient can be allowed by reversing orientation, or by allowing both signs of \(V\).

- **Odd \(p\ne31\).** A quadratic form of this discriminant with integral Gram determinant \(31\) is diagonalizable using a unit first value \(a\) and a determinant-one basis. The Gram matrix then has diagonal entries \(2a,31/(2a)\). The form \(Q_0\) represents every \(p\)-adic unit, since it is the norm in the split or unramified quadratic algebra. Surjectivity on residue-field units followed by a simple-root lift gives the integral statement. The same argument applies to \(Q_1\), using \(Q_0(2x,y)=2Q_1(x,y)\). Thus the prescribed Gram matrix fits both classes.
- **At \(2\).** For even \(Z\), \(D\equiv1\pmod8\), and a local pair \(x,y\) has opposite parity. Both diagonals of \(G\) are even and \(V\) is odd. A binary form of discriminant \(-31\) with a unit first coefficient factors over \(\mathbb Z_2\) into two linear forms with unit determinant. In such a basis the roots are distinct modulo \(2\), since the middle coefficient is odd and the last coefficient is even by the discriminant modulo \(8\). The factor maps for two forms have determinants whose squares are both \(-31\). Ordering the factors to match these determinants gives an isometry of determinant one.
- **At \(31\).** For \(H\) a unit, reduce \(G/2\) modulo \(31\). This is rank one. Let \(a\) be a nonzero diagonal value. A completion in either trace class exists over \(\mathbb Z_{31}\) **if and only if \(a\) is a square modulo \(31\)**. Both reduced forms have square unit values at \(31\), since their rank-one reductions represent the square classes of \(1\) and \(2\), respectively, and \(2\) is square modulo \(31\). Conversely, a square unit \(a\) lifts as a value in either form. Determinant-one diagonalization then matches both diagonal entries exactly.

Consequently, \(Q_0\) and \(Q_1\) are isometric with determinant one at every prime. Reducing those isometries and applying CRT makes the **entire oriented Gram images** identical modulo every positive integer. Finite congruences in Gram entries cannot distinguish the principal class from the nonprincipal class up to reversal.

For the actual Pell recurrence, \(Z\equiv0\pmod{31}\) throughout the frozen progression, so \(H\equiv9\). A square-genus branch always exists. Take \(V=0\) and \(U=\sqrt{H^2-31}\) with \(U\equiv H\pmod{31}\). At \(5\), the sum-of-two-squares equation for \(D\) always has a local solution because the Gaussian algebra splits, and the factor \(5\) in \(U,V\) enforces the trace congruences. At \(2\), \(D\equiv1\pmod8\) supplies a local solution. Thus at every prime the existence of some local determinant-31 completion is equivalent to local solvability of the original norm on this progression. A future computation can use the genus to reject an independently pinned **wrong branch** at \(31\). A Pell index alone leaves a good branch available.

### Literal \(k=6721\) controls

The 32 pairs modulo \(31\) can be parametrized by lines \([r:s]\in\mathbb P^1(\mathbb F_{31})\). The associated rank-one matrix \(G/2\) is
\[
\frac{H}{r^2+s^2}\begin{pmatrix}r^2&rs\\rs&s^2\end{pmatrix}.
\]
The norm character of \(r+is\) descends to a nontrivial character on \(\mathbb F_{31^2}^{\times}/\mathbb F_{31}^{\times}\), so the branches split \(16/16\). Each has a simple lift of the raw equation because at least one of \(U,V\) is nonzero modulo \(31\).

I checked the good branch \((U,V)=(9,0)\bmod31\) and the bad branch \((3,17)\bmod31\) at the literal index through \(31^6\). The bad branch still satisfies the raw norm congruence at every depth, but its diagonal unit is \(6\bmod31\), a nonsquare. It cannot be the reduction of an integer determinant-31 completion.

