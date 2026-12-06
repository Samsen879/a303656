# Derive a prime-power Gaussian resultant test for one Xi factor

Combines exact binomial resultants and a linear phase check, with true moderate-height coordinate controls at two exponents. Literal query 3^46189−5 gives no residual factor and no sixth row. Root replayed all exact controls.

I obtained a **one-sided Gaussian resultant test** for the fixed \(\Xi\). It gives an exact factor query for a proposed binomial and rules out whole coefficient families at ordinary height, with the other Gaussian factor unrestricted. The literal query \(3^{46189}-5\) returned no factor in either stripped residual. No new eligible factor or sixth row was found. The five verified rows stand.

### Exact factor query

Put \(x=3^{323}\), \(z=13+4i\), and \(W_\sigma=z x^{108}+\sigma\bar z\). Given a Gaussian binomial \(a x^{143}+c\), form the three constants
\[
\begin{aligned}
R_\sigma&=z^{143}(-c)^{108}-a^{108}(-\sigma\bar z)^{143},\\
A_\sigma&=(-c)^{37}z^{49},\\
B_\sigma&=a^{37}(-\sigma\bar z)^{49}.
\end{aligned}
\]
If \(Q_\sigma\) is the oriented residual block of \(W_\sigma\), then for coprime Gaussian coefficients \(a,c\),
\[
\boxed{\gcd_{\mathbb Z[i]}(Q_\sigma,a x^{143}+c)
=\gcd_{\mathbb Z[i]}(Q_\sigma,R_\sigma,xA_\sigma-B_\sigma)}
\]
up to a unit. This is a prime-power identity. It uses the exponent \(143\) only in constants, and uses \(x\) linearly in the phase check.

To prove it, work modulo any Gaussian prime power in \(\gcd(Q_\sigma,R_\sigma)\). The residual is coprime to \(z\bar z\), and coprimality of \(a,c\) makes both coefficients units there. Write \(\beta=-c/a\), \(\gamma=-\sigma\bar z/z\). The resultant imposes \(\beta^{108}=\gamma^{143}\). The two equations \(X^{143}=\beta\), \(X^{108}=\gamma\) then have the unique common unit solution \(X=\beta^{-37}\gamma^{49}\), since \(-37\cdot143+49\cdot108=1\). The linear phase check tests this solution against the literal \(x\).

The changed-exponent control shows why the phase check is necessary. The known oriented prime above \(353\) divides both versions of \(W_-\) at \(n=323\) and \(n=2611\), where \(x=3^n\). With \(a=1,c=-252\), the resultant hits that prime at both exponents. The phase check retains it at \(323\) and rejects it at \(2611\). At both exponents the replay independently verifies two complete integer norm coordinates and ordinary height for a genuine allocation. Those allocations have \(U\equiv0\bmod3\) and do not qualify as new witnesses.

### One-factor exclusion at native height

Let \(Y\) be either factor in a genuine allocation \(\Xi=\bar g f\) satisfying ordinary height and \(U\equiv2\bmod3\). Write \(Y=3^sY_0\), where \(3\nmid Y_0\). The head and literal content of \(\Xi\) force \(s\in\{0,22608\}\). The height bounds give
\[
 |Y_0|\ge \frac{3^{46189}}{832\,3^s}.
\]

Suppose \(dY=a x^{143}+c\), where \(d>0\) is **any** integer. Since \(Y_0\mid W_+W_-\), splitting its valuations between the two oriented factors gives \(Y_0\mid R_+R_-\). This implication needs no coprimality of \(a,c\). For nonzero coefficients the resultants cannot vanish: equality of the two term valuations at the Gaussian prime \(2+i\) would require \(143\equiv0\bmod108\). If exactly one coefficient is zero, the remaining term is nonzero.

The bound \(|R_\sigma|\le2\cdot14^{143}\max(|a|,|c|)^{108}\) now gives these exclusions:

| \(3\)-content \(s\) | Either or both oriented blocks | \(Y_0\) contained in one oriented block |
|---:|---:|---:|
| \(0\) | \(|a|,|c|\le2^{330}\) | \(|a|,|c|\le2^{660}\) |
| \(22608\) | \(|a|,|c|\le2^{167}\) | \(|a|,|c|\le2^{334}\) |

These are exclusions for the stated binomial form. They do not assume a representation for the complementary factor or a bound on \(d\).

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
exclusion bounds 0 330 660
exclusion bounds 22608 167 334
literal 5-query 1 (1, 1)
literal 5-query -1 (1, 1)
genuine height phase control 323 (353, 353) 0 27
genuine height phase control 2611 (353, 1) 0 27
```
