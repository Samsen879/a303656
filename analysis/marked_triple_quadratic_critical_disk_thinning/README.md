**A two-child determinant extends the complementary-chart thinning to deeper levels.** It applies outside two explicitly defined \(5\)-adic critical disks. Combining it with the earlier cubic determinant gives the following upper bound on distinct ordinary-height targets across all six cofactors and all positive pole depths:
\[
\boxed{\displaystyle \frac{T/g}{3600}\,5^{-\nu/40}.}
\]
The bound applies to \(|k|>g^3/(1000T^2)\). It neither produces a target nor proves the complementary chart empty.

### Two critical disks and a three-point determinant

Write \(S=T/g\), \(A=1+s^2\), and \(\kappa=k/625\). The complementary real bounds give \(|s|<S/100\) and \(|\kappa|<126g/S\). They also give \(m<\nu-5\). The actual quotient condition \(v_5(F)=\nu-m\) therefore forces \(v_5(k)=4\) and
\[
\delta/625+(T-A)\kappa+625A\kappa^2\equiv0
\pmod{5^{\nu-m-4}}.
\]
Let \(f(s)\) be the unique \(5\)-adic root on each phase \(s\equiv2,3\bmod5\). Expand \(f(s+x)=\sum_i c_i(s)x^i\). Its coefficients are integral by the unit derivative in \(\kappa\). The reduction \(-3/(3-s^2)\) gives
\[
c_2(s)\equiv0\pmod5,\qquad
c_3(s)\equiv
\begin{cases}
2,&s\equiv2,\\
3,&s\equiv3.
\end{cases}
\]
The derivative of \(c_2\) is \(3c_3\), a unit on both phases. Thus each phase has a unique simple zero \(s_*\) of \(c_2\), and
\[
v_5(c_2(s))=v_5(s-s_*).
\]
The two centers are \(14332\) and \(1293\bmod 5^6\).

Put \(e_1=\lfloor\nu/10\rfloor+1\). Set aside the two disks \(s\equiv s_*\bmod5^{e_1}\) and the depths \(m\ge e_1\). For the remaining candidates consider levels
\[
b_0=\lceil\nu/3\rceil+1,\qquad b_1=\lfloor9\nu/25\rfloor.
\]
Suppose three candidates in one class modulo \(5^b\), with \(b_0\le b<b_1\), occupy three distinct children. Write \(s_i=s_0+5^b u_i\) and \(e=v_5(c_2(s_0))<e_1<b\). In the determinant with rows \((1,s_i,\kappa_i)\), the second column contributes \(5^b\). After subtracting the constant and linear terms from the last column, its leading term is \(5^{2b}c_2(s_0)u_i^2\). The cubic and higher terms have greater valuation. The actual quotient supplies precision \(\nu-m-4>2b+e\), so the determinant has valuation exactly \(3b+e\) by the Vandermonde in the three distinct \(u_i\bmod5\).

Its ordinary absolute value, however, is less than
\[
6(S/100)(126g/S)<8g<5^{3b}.
\]
This is a contradiction. Each occupied class outside the disks therefore has **at most two occupied children**, through level \(b_1\). The earlier cubic argument stopped at approximately \(0.325\nu\). The new argument reaches \(0.36\nu\) and has a smaller branching bound.

### Count on the same quotient and physical marks

Use the previous exact slope projections \(L_r/M_r\) from the six literal marked rings and any extra non-\(5\) divisor of \(r\). A slope was projected only from a local pair \((s,k)\) satisfying the actual quotient read. The verified sum is
\[
\sum_r L_r/M_r=94178/53562339027,\qquad M_r<5^{30}.
\]
The native scale satisfies \(S>5^{30}5^{b_1}\). For example, \(1000(K+U)>999C\) and \(3^{999}>2\cdot5^{680}\) give this from \(T>3^{K+U}/(2G)\).

With \(e_0=\lfloor\nu/50\rfloor+1\), count slopes in three groups:

| Group | Upper bound for one cofactor, divided by \((L_r/M_r)S\) |
|---|---:|
| \(m<e_0\), outside the critical disks | \(2(3/5)^{a_1-a_0}(2/5)^{b_1-b_0}\) |
| \(e_0\le m<e_1\), outside the critical disks | \(4\,5^{-\nu/50}(2/5)^{b_1-b_0}\) |
| Critical disks or \(m\ge e_1\) | \(5\,5^{-\nu/10}\) |

Here \(a_0=\lceil7\nu/24\rceil\) and \(a_1=\lfloor13\nu/40\rfloor\) are the earlier cubic levels. In the first group, the levels between the cubic and quadratic ranges have unrestricted branching. In the second group, the two roots of \(s^2\equiv-1\bmod5^{e_0}\) restrict the starting classes. The last group is covered by four classes modulo \(5^{e_1}\), two critical disks and two square roots of \(-1\). In every group, the final count intersects the surviving \(5\)-adic classes with the literal non-\(5\) slope classes by CRT. It does not multiply independent counts of \(s\) and \(k\).

Since \(3^{10}<5^7\), \(2^{16}<5^7\), and \(b_1-b_0\ge 2\nu/75-3\), the three row bounds sum to less than \(155\,5^{-\nu/40}\). For a surviving slope, its actual depth fixes the full cancellation congruence and at most one \(k\) in the real interval. The same \(q=F/p\) then determines the target. Reflection permits counting positive cofactors only. Finally \(155\sum_r L_r/M_r<1/3600\).

### Replay of the new step


Run `python -I -S check.py`. The new two-child levels and direct critical-disk allowance improve the candidate upper bound from #897; no remaining original candidate evaluated.
