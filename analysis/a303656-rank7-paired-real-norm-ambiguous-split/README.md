# Paired real quadratic norm witnesses recover exact ambiguous splits

**The literal rank-7 cofactor \(C\) remains UNKNOWN.** I proved a construction that turns two primitive real quadratic norm witnesses into a non-dyadic ambiguous form. It recovers the same saturated factor split by either ideal composition or a single integer gcd. The two controls give opposite signs.

### Construction

Let \(n>4\), \(n\equiv1\pmod8\). Suppose two integer pairs satisfy
\[
b_i^2-2a_i^2=-n,\qquad a_i>0,\qquad \gcd(a_i,n)=1,\qquad i=1,2.
\]
Set \(d=\gcd(n,b_1a_2-b_2a_1)\). Then \(d\) is saturated. If \(1<d<n\), the two pairs construct a non-dyadic ambiguous form of discriminant \(-4n\), with saturated split exactly \(\{d,n/d\}\). Its signed character is \((-1)^{(d-1)/2}\).

Indeed, \(b_i/a_i\bmod n\) are roots of \(2\). At each \(p^e\parallel n\), two roots either agree modulo \(p^e\) or differ already modulo \(p\), since their difference times their sum is zero modulo \(p^e\) and \(p\) is odd. This proves saturation.

For the class-group construction, write \(w=\sqrt{-n}\), \(T=(2,1+w)\), and \(I_i=(a_i,b_i+w)\). Both \(a_i,b_i\) are odd, and \(\gcd(a_i,2b_i)=1\). The identity \((b_i+w)^2-2b_i(b_i+w)=-2a_i^2\) gives \(I_i^2=(a_i^2,b_i+w)\). Intersecting with \(T\) gives \(TI_i^2=(b_i+w)\), so both classes square to \([T]\).

To verify that the quotient class gives the **same** split as the gcd, put \(g=I_1\overline I_2\) and \(A=a_1a_2\). Then \(g^2=(\gamma)\), with
\[
\gamma=\frac{(b_1+w)(b_2-w)}2,\qquad x=\operatorname{Re}\gamma.
\]
Write \(g=\alpha L\) with \(L=T^\epsilon(e,w)\) an ambiguous ideal of saturated divisor \(e\), and \(D=N(L)=2^\epsilon e\). Since \(L^2=(D)\), one has \(\gamma=\sigma D\alpha^2\) for \(\sigma=\pm1\). Writing \(\alpha=u+vw\) gives
\[
A+\sigma x=2Du^2,\qquad A-\sigma x=2Dn v^2.
\]
Also \(D\alpha\in L\), since \(gL\subseteq L\). At odd \(p\mid e\), this makes \(u\) \(p\)-integral, so \(x\equiv-\sigma A\pmod p\). At \(p\mid n/e\), \(D\) is a unit, hence \(v\) is integral and \(x\equiv\sigma A\pmod p\). On the other hand, the two roots of \(2\) agree at \(p\) exactly when \(x\equiv A\pmod p\), since \(2x=b_1b_2+n\). Thus the gcd reads off one side of the ambiguous split.

### Literal test and controls

| \(n\) | Witnesses \((a,b)\) | Reduced quotient form | Result |
|---:|---|---|---|
| \(161\) | \((9,1),(11,9)\) | \([7,0,23]\) | Negative sign, \(v_7(161)=1\) |
| \(697\) | \((19,5),(23,19)\) | \([29,24,29]\) | Positive sign, \(697=16^2+21^2\) |

For literal \(C\), the seven stages of the base-2 chain \(x_j=2^{2^j(C-1)/64}\bmod C\), \(0\le j\le6\), each gave gcd \(1\) with \(C\) for **all three** of \(x_j-1,\ x_j+1,\ x_j^2-2\). The nearby anchor \(M=C-2370^2\equiv5\pmod8\) also cannot supply a solution of \(b^2-2a^2=\pm M\), since residues \(3\) and \(5\bmod8\) are absent from that form.

The missing input for this route is **two roots of \(2\bmod C\) that differ by more than a global sign**, or the equivalent pair of primitive real norm witnesses. The equivalence follows because \(\mathbb Z[\sqrt2]\) is norm-Euclidean. A root \(r\) gives the ideal \((C,\sqrt2-r)\) of norm \(C\), whose generator has norm \(\pm C\). The unit \(1+\sqrt2\) adjusts the sign, and the resulting coefficient of \(\sqrt2\) is coprime to \(C\) because the ideal contains \(\sqrt2-r\). This bridge needs no full relation lattice. Even if it produces a proper split, the sign must still be evaluated.


Run `python -I -B verify.py`. Root reproduced both signed controls and all native chain outputs. No literal root, factor, or norm conclusion.
