# Reflect literal rank-7 anchors and derive the exact factor-extraction gate

Two integral reflected coordinates give exact mixed anchor relations on the literal C. A primitive lift with denominator D≡1 mod4 would extract two saturated 3 mod4 blocks; the original D=3 lifts have only the trivial root. Norm-one conic rotation can switch only a pre-encoded saturated block. No actual factor or norm for C/T; portable controls replayed.

**The literal rank-7 \(C\) and genus-16 \(T\) remain UNKNOWN.** An integral reflection gave two new, explicitly oriented anchors on the literal \(C\). Both satisfy an exact class relation with the original anchor and the ideal above \(3\). The same construction gives a factor-extraction criterion and pinpoints what a rational parametrization would need to supply to use it.

### The literal relations

Write \(c=2370\), \(N=C-c^2\), and use the known primitive representation \(N=a^2+b^2\). Reflect \(v=(a,b,c)\) in the normal \(h=(1,-1,1)\). The reflected vector is integral because \(3\mid v\cdot h\). Its second and third coordinates \(d\) are divisible by \(4\). For each of these two choices, set \(B=C-d^2\). Projection onto \(v^\perp\) gives explicit primitive integers \(X,Y\) with
\[
X^2+CY^2=9NB.
\]
The checker verifies that \(N,B,9\) are pairwise coprime, \(Y\) is a unit at all three moduli, \(X/Y\bmod N\) is the original anchor root, and \(X/Y\bmod9=5\) in both cases.

Let \(g\) be the original anchor class, \(j_d\) the class defined by \(X/Y\bmod B\), and \(h_3\) the ideal class oriented by root \(1\bmod3\) of \(-C\). The oriented ideal of norm \(9\) in these relations is \(\bar h_3^2\), since \(5\equiv-1\bmod3\). Thus **\(g j_d=h_3^2\)** for both reflected axes. The two new anchors represent the same class.

### Which lifts force a factor

Suppose \(C\equiv1\bmod8\), \(c\equiv2\bmod4\), \(d\equiv0\bmod4\), and \(N,B\) are positive, coprime, and prime to \(C\). For a primitive lift
\[
x^2+Cy^2=NB D^2,\qquad \gcd(D,2NBC)=1,
\]
put \(w=x/(cdD)\bmod C\). Then \(w^2=1\bmod C\) and
\[
\left(\frac wC\right)=-\left(\frac{-1}{D}\right).
\]
In particular, **\(D\equiv1\bmod4\) forces a saturated divisor \(\gcd(w+1,C)\equiv3\bmod4\)**. Its complementary divisor is also \(3\bmod4\). This certifies an odd inert valuation somewhere in each block without factoring either block. For example, a fourth-power class relation for either mixed anchor product would supply such a lift: choose a primitive ideal representative of norm \(q\) coprime to \(2NBC\) for the fourth root, and take \(D=q^2\).

For the symbol calculation, write \(M=NB\equiv5\bmod8\). Exactly one of \(x,y\) has \(2\)-adic valuation \(1\). Applying reciprocity to their odd parts, using the norm equation and \(x\equiv r y\bmod M\), gives
\[
\left(\frac{x}{C}\right)=-\left(\frac rM\right)
=\left(\frac cN\right)\left(\frac dB\right).
\]
For the second equality, the root \(r\) is \(c\) or \(d\) times a root of \(-1\) at the corresponding modulus. The two roots of \(-1\) contribute symbols \(-1\) at \(N\equiv5\bmod8\) and \(+1\) at \(B\equiv1\bmod8\). Reciprocity also gives \((c/N)(c/C)=-1\) and \((d/B)(d/C)=1\). Every prime dividing \(D\) splits for \(-C\) by primitivity, so \((D/C)=(-1/D)\). These identities give the stated sign.

**The exact parametrization boundary.** Both literal reflection lifts have \(D=3\) and \(w=-1\bmod C\). Any other rational point on the same norm conic with denominator prime to \(C\) differs from a reflection point by a norm-one multiplier
\[
\frac{u+v\sqrt{-C}}{u-v\sqrt{-C}},\qquad \gcd(u,v)=1.
\]
At \(p^e\Vert C\), this multiplier has \(p\)-integral coefficients because both points do and their common norm is prime to \(C\). If \(p\mid u\), then \(v\) is a unit. The imaginary coefficient \(2uv/(u^2+Cv^2)\) can be integral only if \(v_p(u)\ge e\). Indeed, writing \(a=v_p(u)>0\), the denominator has valuation \(2a\) when \(2a<e\), at least \(e\) when \(2a=e\), and exactly \(e\) when \(2a>e\). Consequently the sign flips occur exactly on the saturated block \(\gcd(u,C)\). A slope with unit numerator leaves the original root unchanged. A slope producing an odd inert certificate already carries a saturated \(3\bmod4\) divisor in its numerator.

The controls exercise both outcomes. For \(C=33\), \((c,d,x,y,D)=(2,4,19,2,1)\) extracts \(3\cdot11\), with \(v_3(33)=1\). A rotation using the known block \(3\) changes the denominator class to \(3\bmod4\) and gives a trivial root. For the true norm \(41=4^2+5^2\), the same reflection construction gives a primitive lift with \(D=3\) and a trivial root. The literal computations yielded only the trivial root.

### Standalone Python verifier

Run `python3 -I -B check.py` in this directory.
