**The native small-\(k\) interval contains at most two ordinary-height targets across all positive pole depths combined.** The interval is \(|k|\le g^3/(1000T^2)\), with \(g=5^\nu\). Cofactors \(2,12,14,22\) are excluded throughout it. For each of \(46,104\), the real bound gives at most one even slope, that slope fixes the depth, and the cancellation congruence fixes at most one \(k\). Every surviving depth satisfies \(m<3C/8\). The theorem leaves the two slopes unevaluated and makes no claim outside the small-\(k\) interval.

### Exact guards at any positive depth

Use the original chart
\[
p=rg,\quad A=1+s^2,\quad c=(T-A)/2,\quad
F=\delta+Tk+k(k-1)A,\quad q=F/p,
\]
with \(V=(q-p)/2,\ Y=p+V-ks,\ X=c-sY\). The physical guards are \(T-A\) even and \(2r\mid F\). They make \(c\) integral and leave \(5\) as the only possible denominator prime of \(q/2\).

Suppose \(q/2=E/5^m\) has exact positive denominator \(5^m\), so \(5\nmid E\) and \(m\le\nu\). Write \(Y=y_0+E/5^m\), with \(y_0\in\mathbb Z\). Integrality of \(X^2+Y^2=c^2-2csY+AY^2\) first forces \(v_5(A)\ge m\), by comparing the two terms with denominators. This makes \(s\) a unit and, since \(T\equiv4\bmod5\), also makes \(c\) a unit. If \(v_5(A)>m\), the cross term has an uncancelled denominator \(5^m\). Thus the exact conditions are
\[
v_5(A)=m,\qquad B E\equiv2cs\pmod{5^m},\qquad B=A/5^m.
\]
They are sufficient as well. Equivalently, for a fixed slope, the pole and cancellation together impose
\[
F\equiv4r c s B^{-1}5^{\nu-m}\pmod{5^\nu},
\]
where the inverse is taken modulo \(5^m\). Since \(F'(k)\equiv T\equiv4\bmod5\), this gives exactly one \(k\bmod g\) before the remaining guards and marks.

The three norms differ by the exact integral shifts \(\delta,T\). For any of the three pairs, write its Gaussian coordinate as \((u+iv)/5^m\). The numerator has norm divisible by \(5^{2m}\), with \(v\) a unit modulo \(5\) and \(u\equiv-sv\bmod5\). If \(s\equiv2\sigma\bmod5\), exactly the Gaussian prime \(2-\sigma i\) divides the numerator. Its valuation is therefore at least \(2m\). Multiplication by \((2+\sigma i)^{2m}/5^m\) gives integer coordinates with the same norm. This checks the rotation at the actual depth.

### Why the real contraction is uniform

Put \(R=\sqrt{H/G}\), \(B_k=g^3/(1000T^2)\), \(d=k(k-1)\), and \(V_0=(\delta-p^2)/(2p)\). By reflection take \(p>0\). The zero mark at \(103\) forces \(V=X+k=0\bmod103\), hence \(F=p^2\bmod103\). The native values are
\[
(\delta,T)\equiv(94,29)\pmod{103},\qquad
p^2\bmod103\in\{68,79,36,91,25,17\}.
\]
These exclude both \(k=0\) and \(k=1\), so \(d\ge2\) at **every** depth. This replaces the depth-one lower bound on \(|k|\) in the earlier contraction.

For \(W_0=X+k\), the exact quotient identity is
\[
2pW_0=p(T+2k-1)
-s\{\delta+(ks-p)((k-1)s-p)+Tk+d\}.
\]
The product in braces is at least \(-p^2/(4d)\). On \(|k|\le B_k\), the native bounds \(R<70g,\ \delta>4800g^2,\ T>10^4g\), and \(p\le104g\) make the braces bigger than \(3447g^2\). Since \(|W_0|\le R\), this gives \(|s|<T/(30g)\). The same bounds give
\[
|V-V_0|\le \frac{TB_k}{2g}<g,\qquad
\left|(k-\tfrac12)A-s(V-V_0)\right|
\le \left(\frac3{2000}+\frac1{60000}\right)g<g.
\]
For the first four cofactors \(V_0>71g\), which contradicts \(|V|\le R\). For the last two, \(W_0=T/2-(p+V_0)s+(k-\tfrac12)A-s(V-V_0)\) and \(p+V_0>75g\) imply
\[
\left|s-\frac{pT}{p^2+\delta}\right|<\frac{71}{75}<1.
\]
The physical parity guard and native odd \(T\) give even \(s\), hence at most one slope per cofactor. Its depth is fixed by \(v_5(A)=m\), and the centered lift gives at most one \(k\) because \(B_k<g/2\). All six original marks and the final norm bound still apply to that same pair.

Finally,
\[
5^m\le A<(T/g)^2<4\cdot5^{32}(9/5)^C<5^{3C/8}.
\]
Thus \(m\ge3C/8\) is excluded throughout the small-\(k\) interval. The last inequality is checked below by integer powers.

### Depth-two control and replay

A small actual \(3,5\) control has labels \(3^9+5^9,\ 1+5^7,\ 3^3+5^3\), scale \(G=2\), \(p=50,\ s=-18,\ k=-87\), and exact depth \(m=2\). The common target is \(3113314\), strictly in its ordinary window. Changing \(k\) to \(-67\) keeps the slope parity, exact denominator and non-\(5\) guard, but fails cancellation and gives a normalized norm with denominator \(5\).


Run `python -I -S check.py`. This strengthens #873 from depth one to all positive depths in the same exact small-k interval. It does not evaluate either original slope or cover larger k.
