The \(d_r=761\) branch is **excluded for every cofactor \(e\mid576=2^6 3^2\)**, where \(\operatorname{ord}_r(B^2)=761e\). One primitive Pell modulus covers all 21 divisors. Its gcd with the literal even-control numerator is exactly \(1523\), the already settled even prime. This block contributes no residual prime divisor at any point of the even subfamily.

### Primitive support and exact depth

Keep the even clock \(n=n_*+DMu\), where \(n_*\) is the point \(k_*=336788\) on the previous slice, \(M=761\cdot1523^2\), and \(D=199^2\cdot6367^2S\). Set \(h=761\) and \(U=B^2\). For a residual prime \(r\), the condition \(d_r=\operatorname{ord}_r(U^D)=h\) gives
\[
\operatorname{ord}_r(U)=he,\qquad e\mid D,
\]
since \(h\nmid D\).

The depth transfer requires \(r\nmid DM\). This holds for residual candidates in this branch. The norm-one order divides \(r-(10/r)\), so \(h\mid r-(10/r)\) forces \(r\ge1521\). The cases through \(1523\) are composite or already settled. The only larger prime factors of \(DM\) are \(3797,4799,6367\), from
\[
S=2^6 3^2 5^5\cdot7\cdot11\cdot37\cdot41^2\cdot3797\cdot4799.
\]
The first is \(1\bmod4\), the second has neither \(r-1\) nor \(r+1\) divisible by \(761\), and \(6367\) already has exact valuation two.

For \(C\mid D\), set \(W=U^C\) and let \(Y(Z)\) denote the \(\sqrt{10}\)-coefficient of a unit \(Z\). The integer modulus
\[
P_C=\sum_{i=-380}^{380}W^i
=\frac{Y(W^{381})+Y(W^{380})}{Y(W)}
\]
contains every prime in the block \(e\mid C\). Indeed, \(W\) then has order \(761\) modulo \(r\), and \(P_C=W^{-380}\Phi_{761}(W)\).

More precisely, for residual \(r\) in this block,
\[
v_r(P_C)=v_r\bigl(Y(B^{DM})\bigr).
\]
The factor \(W-1\) is a unit, so the cyclotomic quotient has the depth of \(W^{761}-1\). Both \(W^{761}\) and \(B^{2DM}\) are powers of \(U^{he}\) by \(r\)-units, hence have the same principal-unit depth. Squaring \(B^{DM}\equiv\pm1\bmod r\) preserves the valuation of its second coordinate.

This gives a factor-free test for the **strict depth gap**. If \(V_*\) is the literal anchor numerator, put
\[
g_C=\gcd(P_C,V_*),\qquad T_C=\gcd(g_C,P_C/g_C).
\]
At a residual prime in the block, \(r\mid T_C\) is equivalent to \(0<v_r(V_*)<v_r(Y(B^{DM}))\). The additional condition for a fixed veto is that \(v_r(g_C)\) be odd. The known prime \(1523\) is excluded from this depth-transfer argument because it divides \(M\). Its exact even valuation comes from the original local check.

### Exact replay and boundary

The two checked moduli give:

| \(C\) | Bits of \(P_C\) | \(g_C\) | \(T_C\) |
|---:|---:|---:|---:|
| 1 | 19,939 | 1523 | 1 |
| 576 | 11,484,475 | 1523 | 1 |

The literal anchor is evaluated only modulo \(P_C\). The \(B\)-exponent reduces modulo \(2Ch\), since \(W^h=1\) in that residue ring. The even clock has squared step equal to one modulo every prime in the block, so absence from the anchor gcd also excludes appearance at later points.

The replay passed at both values of \(C\). Cofactors \(e\nmid576\) remain outside this certificate. Taking \(C=D\) gives an exact formal modulus for the entire \(d_r=761\) branch, but its size exceeds \(19760D\) bits. The retained local marks and the ordinary two-square criterion are unchanged. No global norm or rational witness follows.

Run `g++ -O3 replay.cpp -lgmpxx -lgmp -o replay`, then `./replay 1` and `./replay`. Exact residual criterion: [#2920](https://github.com/Samsen879/a303656/pull/2920).
