For the \(d_r=1\) branch, the **entire block of rational and quadratic cyclotomic source traces is free of residual support**. The exclusion uses one 125,924-bit Pell coefficient dictated by the source index. The rest of the branch has an exact half-period trace test for a fixed veto.

### The small-trace block

Keep the literal even-clock anchor \((j,n_*)\), and write \(U=B^2\). For a residual prime \(r\) with \(d_r=1\), put
\[
m=\operatorname{ord}_r(U)\mid D,\qquad
a=\operatorname{ord}_r(U^{n_*})=\frac{m}{\gcd(m,n_*)}.
\]
A characteristic-zero root of unity of order \(a\) has trace of degree at most two precisely for
\[
a\in\{1,2,3,4,5,6,8,10,12\}.
\]
Their least common multiple is \(120\). The literal indices give
\[
\gcd(D,n_*)=80,\qquad C=\gcd(D,120n_*)=4800.
\]
Thus \(m\mid C\) covers all the low-trace orders, and in fact the entire block \(a\mid120\).

Write \(B^C=X_C+Y_C\sqrt{10}\). For residual primes, \(m\mid C\) is equivalent to \(r\mid Y_C\), since \((B^C)^2-1=(20Y_C^2,2X_CY_C)\) in pair coordinates. Modulo \(Y_C\), \(B^C\) acts by a scalar whose square is one. We can therefore reduce \(n_*\) modulo \(C\) when reading the quartic.

For the raw pair \(x+5b\sqrt{10}\), write \(d=31^{2j}\) and \(V_*=d^2Q_*\). The trace formula
\[
625V_*=x^4+88dx^2+3036d^2
\]
avoids division in the covering modulus. The exact computation gives
\[
\operatorname{bits}(Y_C)=125924,\qquad
\gcd(Y_C,625V_*)=125.
\]
Only the already harmless prime \(5\) remains in this gcd. Since \(C\mid D\), every residual prime in this block stays a unit at **every** point of the even subfamily. The replay took **6.25 seconds** and about **8.3 MiB peak RSS** on this executor.

### Exact depth test for the remaining \(d_r=1\) candidates

Let \(\lambda=19+6\sqrt{10}\), so \(U=\lambda^{10}\). Put \(\chi=(10/r)\), \(L_r=r-\chi\), and \(f=v_r(Q_*)\). For a residual candidate in this branch, a fixed veto occurs exactly when
\[
\boxed{f>0\text{ is odd},\qquad
D_{L_r/2}(38)\equiv2\chi\pmod{r^{\,2f+2}},}
\]
where \(D_0=2,\ D_1=T,\ D_{k+1}=TD_k-D_{k-1}\).

The literal clock factorization makes \(r\nmid DM\) for any such candidate. Among its factors, \(7\) splits in \(\mathbb Q(\sqrt{11})\), the primes \(1\bmod4\) cannot give a residual odd valuation, and the previously marked primes are settled. The remaining factor \(4799\) has \(B^{2D}\equiv(134,3852)\bmod4799\), outside \(d_r=1\).

To see the exact depth, write \(s=v_r(Y(B^{DM}))\). Both \(\lambda^{L_r}\) and \(B^{2DM}\) are powers of the primitive principal unit by \(r\)-units, so their depth is \(s\). Also \(\lambda^{L_r/2}\equiv\chi\bmod r\), since \(3+\sqrt{10}\) has norm \(-1\). Squaring preserves depth. After applying that sign, the norm-one identity gives valuation \(2s\) for the trace minus two. Hence the displayed congruence says exactly \(f<s\), the strict gap required for a fixed odd valuation. This reduces the depth check at a given candidate to a modular trace with exponent at most \((r+1)/2\).

The replay passed. Orders \(m\mid D\) with \(m\nmid4800\) remain outside the common-support exclusion. The retained marks and the residual two-square criterion are unchanged. The global norm and rational-witness questions remain open.

Run `python3 -B verify.py`. The residual subfamily is fixed in [#2920](https://github.com/Samsen879/a303656/pull/2920).
