A prime-power lift gives a uniform sixth-moment bound for an explicit part of the literal \(J-H\) discrepancy. At \(s=98\), its \(L^6\) norm is **less than \(10^{-5}\sqrt{\bar\Phi_Q}\)**. This covers mixed conductors with a frozen-seed cofactor and a growing prime power when both native exponent orbits lift. An exact \(7^2\cdot43\) control shows why the two lift conditions matter. The remaining conductors still block the whole-window \(s=98\) certificate.

### The two-orbit lift

Keep the actual prefix lengths
\[
L_a=1+\left\lfloor\frac{\log(X/4)}{\log a}\right\rfloor,\qquad a=3,5,
\]
and write \(N=L_3L_5\). For a divisor \(q\mid Q\), let \(P_q\) be projection onto the target residue modulo \(q\), and let \(T_q=\sum_{d\mid q}\mu(q/d)P_d\) select the frequencies of exact conductor \(q\). All norms use uniform probability on the target grid. Write \(q=mp^j\) with \((m,p)=1\), and let \(k_a(q)\) be the length of the eventual orbit of \(a^n\bmod q\).

Suppose \(p\nmid 15\) and both bases satisfy
\[
k_a(q)=p\,k_a(q/p).
\]
Then at each primitive frequency modulo \(q\), **both complete-orbit transforms vanish**. Indeed, each orbit address modulo \(q/p\) has all \(p\) lifts modulo \(q\). On the \(p\)-coordinate this follows by stepping by \(k_a(q/p)\), whose multiplier has order \(p\) in the top kernel. The coordinate modulo \(m\) stays fixed. Summing a primitive character over these lifts gives zero, including when the eventual orbit has a zero coordinate at \(3\).

Let \(\delta_{a,q}\) be the literal prefix measure minus the eventual orbit measure for base \(a\), on modulus \(q\). It follows that
\[
T_q(J-H)=T_q\bigl(\nu_q*\delta_{3,q}*\delta_{5,q}\bigr).
\]
This removes both terms linear in a single prefix discrepancy. It uses the shared exponent of each base across the CRT coordinates.

There is also an exact endpoint formula. If \(e_a\) is the transient length, \(L_a\ge e_a\), and \(r_a=(L_a-e_a)\bmod k_a(q)\), then
\[
L_a^2\sum_x|\delta_{a,q}(x)|^2
=e_a+\frac{e_a^2}{k_a(q)}
 +r_a\!\left(1-\frac{r_a}{k_a(q)}\right).
\]
The transient contributes \(e_a\). On the cycle the count difference is the indicator of the last \(r_a\) addresses minus \((e_a+r_a)/k_a(q)\). Thus the formula includes the actual incomplete orbit at either exponent endpoint.

### Summing the conductors at \(s=98\)

Set \(D=216\cdot3220063\) and \(Z=2^{94}\), the existing reference cutoff. Let \(F\) sum \(T_q(J-H)\) over these two families:

- \(q=mp^j\), \(m\mid D\), \(p\nmid15D\), \(2\le j\), \(p^j\le Z\), with both orbit lengths lifting at the top.
- \(q=m2^j\), \(m\) an odd divisor of \(D\), \(4\le j\), \(2^j\le Z\). Both lifts are automatic here. The odd-coordinate orders for either base have \(2\)-adic valuation at most one, and both orders modulo \(2^j\) equal \(2^{j-2}\).

For a cofactor \(m\mid D\), put \(e=v_3(m)\) and
\[
w(m)=\sqrt{\bigl(k_3(m)+4e+4e^2\bigr)k_5(m)}.
\]
The primitive multiplier of \(\nu_q\) has magnitude \(g(q)/q\), where \(g=1,0,2\) according as \(q\) is odd, \(q\equiv2\bmod4\), or \(4\mid q\). This follows by differencing the quadratic Gauss sum. Plancherel, the exact prefix formula, and \(k_a(mp^j)\le k_a(m)p^j\) give
\[
\|T_{mp^j}(J-H)\|_\infty \le \frac{g(mp^j)w(m)p^j}{4N}.
\]
Integer upper sums for \(\sum_{m\mid D}g(m)w(m)\) and \(\sum_{m\mid D,\ m\ {\rm odd}}w(m)\) are respectively \(S=67252\) and \(B=13206\).

For each odd \(p\), group all its terms into \(F_p\). The geometric sum over \(j\) gives \(\|F_p\|_\infty\le b=(3/2)SZ/(4N)\). Conditional on a target residue modulo \(D\), these groups are independent and centered. The independence is of **target CRT coordinates**, and centering follows because every frequency in the group is primitive on its \(p\)-coordinate. In the sixth-power expansion only index patterns \(6,\ 4+2,\ 3+3,\ 2+2+2\) survive. For \(M\) groups their total is bounded by \(41M^3b^6\). Since \(M\le\sqrt Z\), the odd groups cost at most \(2bZ^{1/4}\) in \(L^6\). The dyadic group costs at most \(BZ/N\) by the geometric sum. Consequently, for every real \(X\ge2^{2^{98}}\),
\[
\|F\|_6
\le \frac{3SZ^{5/4}}{4N}+\frac{BZ}{N}
<10^{-5}\sqrt{\bar\Phi_Q}.
\]
The last comparison uses \(L_3\ge9\log X/10\), \(L_5\ge3\log X/5\), and the existing \(s=98\) variance allowance. The estimate is on the residue grid. The physical transfer still uses the original \(X<n\le2X\) endpoints and the existing endpoint allowance. See #2057 for finite-window definitions and #2113 for the exact gate diagnostics.

### Exact controls

At \(X=10^6\), the actual lengths are \(12,8\). For \(q=7\cdot13^2\), the orbit lengths lift from \(6,12\) to \(78,156\). The full top-\(13\) layer \(1-P_{q/13}\) of \(J-H\) equals the product of prefix discrepancies convolved with the kernel. Its minimum is \(-4/273\). For \(q=43\cdot7^2\), both lengths stay \(42\) across the top lift. The top-\(7\) layer of \(H\) has minimum \(-1/294\), and the corresponding layer of \(J-H\) differs from the product of prefix discrepancies.

Run `python3 verify.py` for the exact arithmetic and physical controls.

Writing \(R=J-H-F\), a sufficient remaining estimate is \(\|(-R)_+\|_6\le(1-10^{-5})\sqrt{\bar\Phi_Q}\), or a direct localized estimate for \(R\) on the true active hinge. The proof above leaves squarefree conductors, failed lifts, and cofactors outside the frozen seed in \(R\). It does not establish a new onset or exception bound.
