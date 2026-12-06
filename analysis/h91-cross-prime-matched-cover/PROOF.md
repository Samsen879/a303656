On the literal even clock, **both primes in an order-one/\(p\) cover must lie outside the prime factors of \(H\)**. The larger prime must therefore pass a genuine Pell Wieferich test. The smaller prime’s zero digit specifies an exact phase at the larger prime, and the test below retains the actual anchor coset. I did not obtain a contradiction for all primes outside \(H\).

### The matched phase

Write \(\beta=B^2\), \(\omega=\beta^H\), \(a=A^{2j}\), and \(w_0=a\beta^n\). Let \(P\) be the reciprocal quartic and \(F(T)=T^2+356T+49284\), so \(P(w)/w^2=F(w+w^{-1})=10000Q\).

Suppose \(p\) passes the smaller-prime guards: \(\ell_p=1\), \(s_p=v_p(\omega-1)\) is odd, and \(v_p(Q(0))\ge s_p\). Let \(\rho_p\) be the simple root of \(P\) matched to **\(w_0\bmod p\)**. With \(N_p=(p-(10/p))/2\), define \(e_p\bmod p\) by
\[
\boxed{
\frac{\rho_p^{N_p}-a^{N_p}}{p^{s_p}}
\equiv e_p\,\frac{\beta^{N_p}-1}{p^{s_p}}\pmod p .
}
\]
Both quotients lie on the trace-zero line, and the second is nonzero. Indeed, \(p\nmid H\), and \(\operatorname{ord}_p(\beta)\) divides both \(H\) and \(N_p\), so \(v_p(\beta^{N_p}-1)=s_p\). Norm one gives the trace-zero property after division. Expanding \(\beta^{kN_p}\) through the next digit shows that the unique allowed clock label is \(z_p\equiv H^{-1}(e_p-n)\bmod p\).

Now suppose \(\ell_q=p\), and work modulo \(q^{s_q}\), where \(s_q=v_q(\omega^p-1)\). Define
\[
\zeta_q=\omega^{\,H^{-1}\bmod p},\qquad b_q=\beta/\zeta_q .
\]
Then \(\zeta_q\) has order \(p\), \(b_q^H=1\), and the **actual pinned phase** is
\[
\boxed{w(z_p)=a\,b_q^n\,\zeta_q^{e_p}\pmod{q^{s_q}}.}
\]
The smaller prime fixes the \(p\)-part of the exponent. The prime-to-\(p\) part \(a b_q^n\) still comes from the original anchor. Evaluate \(F(w+w^{-1})\) there. The pair covers exactly when this phase has odd depth strictly between zero and \(s_q\). At or above the cap, the larger prime still has an even valuation available on that class.

### An exact test for all larger partners of a fixed \(p\)

The integer
\[
C_p=\frac{Y(B^{Hp})}{pY(B^H)}
\]
has a direct support interpretation. The ratio before dividing by \(p\) is \((B^H)^{1-p}\Phi_p(\omega)\). It has \(p\)-valuation exactly one by lifting \(\omega\equiv1\bmod p\). At every good \(q\ne p\), it is divisible by \(q\) exactly when \(\ell_q=p\), and then \(v_q(C_p)=s_q\).

Use the representative \(0\le z_p<p\) and clear the denominator in the **matched** evaluation by setting
\[
R_p=31^{4j}F\bigl(w(z_p)+w(z_p)^{-1}\bigr),\qquad
g=\gcd(C_p,R_p),\qquad h=\gcd(g,C_p/g).
\]
A good larger prime \(q\equiv3\bmod4\) completes a cover exactly when \(q\mid h\) and \(v_q(g)\) is odd. The second gcd enforces strict depth. This is a single exact common-support test for each eligible \(p\). Its general evaluation remains open, and the bit length of \(C_p\) grows on the scale of \(pH\).

### Literal-clock checks

The factors of \(H\) are covered by the replay. The marked primes \(199,6367,1523\) have constant depth two and tame order one. The only other eligible stock prime is \(4799\), with tame order \(2399\) and lift depth two. Its possible smaller partner \(2399\) has tame order \(109\), so that pair fails the order-one guard. For any remaining larger prime \(q\), strict odd depth requires
\[
B^{\,q-(10/q)}\equiv1\pmod{q^2},
\]
because \(q\nmid Hp\).

The true-clock pair \(83,331\) has the required tame orders \((1,83)\). At \(331\), a spectral root has \(83\)-rd power \(1\), while the literal anchor has \(83\)-rd power \(-1\). The other spectral trace has no norm-one root there. This certifies an actual coset mismatch. The smaller anchor is also a nonhit at \(83\), so this control certifies the need for the presence guards and does not instantiate the matched-depth case.

Run `python3 -B verify.py` for the exact native controls.

The unresolved compatibility question is whether the strict-depth gcd can contain an eligible odd-valuation prime after a genuine smaller-prime zero digit has been matched.

This refines the distinct order-one/p branch in [#2942](https://github.com/Samsen879/a303656/pull/2942).
