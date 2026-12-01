# Transfer original cofactor parity to the primitive numerator derivative

**The quotient \(Q(t)\) transfers its inert parity to the derivative \(P'(t)\) at the literal cofactor primes.** For a genuine support, every odd-valuation inert prime of \(C\) divides **both** \(P(t)\) and \(P'(t)\). More precisely, the valuations of \(Q(t)\) and \(P'(t)\), truncated at the valuation of \(C\), agree. This gives a test on the integer numerator \(P\) without constructing the \(G\)-field square root \(W\).

The literal gcds needed for the argument are exact. The controls below verify both branches of the truncation at the original prime \(7\). **The original \(T\) and \(C\) remain UNKNOWN.**

### The derivative comparison

Use the necessary identities
\[
P(t)=s^2,\qquad W^2+P=GQ,
\]
where \(P\in\mathbb Z[X]\), \(s\in\mathbb Z_{>0}\), and \(W\) represents the square root of \(-P(\gamma)\) in the degree-\(27\) \(G\)-field. Put \(N=G(t)=441\cdot39929\,C\). For the literal data,
\[
\gcd(C,441\cdot39929)=\gcd(C,G'(t))
=\gcd(C,\operatorname{disc}G)=1.
\]
The discriminant check uses the sparse expression
\[
|\operatorname{disc}G|
=\left|G(0)^{19}\bigl(27^{27}G(0)^7-7^7 20^{20}\bigr)\right|.
\]

Fix an inert prime \(p\mid C\), and set \(e=v_p(C)\). The simple root of \(\bar G\) at \(\bar t\) lifts to \(\gamma_p\in\mathbb Q_p\) with \(v_p(t-\gamma_p)=e\). Since \(\bar G\) is squarefree, \(W\) has \(p\)-integral coefficients. Indeed \(W(\gamma)\) is integral in each unramified component because its square is integral, and the power basis gives the full local algebra.

Write
\[
L(X)=\frac{P(X)-s^2}{X-t},\qquad L(t)=P'(t).
\]
There are two exact norm identities:
\[
s^2+W(\gamma_p)^2=(t-\gamma_p)L(\gamma_p),
\qquad
s^2+W(t)^2=G(t)Q(t).
\]
At an inert prime a sum of two squares has valuation twice the lesser coordinate valuation. Also \(W(t)\equiv W(\gamma_p)\pmod{p^e}\) and \(L(t)\equiv L(\gamma_p)\pmod{p^e}\). Consequently,
\[
\boxed{\ \min(e,v_p(Q(t)))=\min(e,v_p(P'(t)))\ },
\qquad
\boxed{\ p^e\mid P(t)\ } .
\]
To see the first equality, if \(\min(v_p(s),v_p(W(\gamma_p)))<e\), the two norms have the same exact valuation. Otherwise both norms have valuation at least \(2e\), so both quotient valuations are at least \(e\). The second condition follows because the first norm has valuation at least \(e\). Here a zero derivative is interpreted as having infinite valuation.

There is a sharper unit comparison in the unsaturated case. If \(k=v_p(P'(t))<e\), then
\[
k\equiv e\pmod2,\qquad
\frac{Q(t)}{P'(t)}\equiv G'(t)^{-1}\pmod{p^{(e-k)/2}}.
\]
Indeed the lesser coordinate valuation is \((e+k)/2\). The two norms differ by \((W(t)-W(\gamma_p))(W(t)+W(\gamma_p))\), which has valuation at least \(e+(e+k)/2\). Dividing and using \(G(t)/(t-\gamma_p)\equiv G'(t)\pmod{p^e}\) gives the comparison.

### Factor-free consequences for a candidate

For any genuine support:

- \(C/\gcd(C,P(t))\) has **only split prime divisors**.
- After removing from \(C\) all prime powers supported on \(\gcd(C,P'(t))\), the remaining integer is a two-square norm. In particular, \(\gcd(C,P'(t))=1\) would certify that \(C\) is a two-square norm.
- Put \(g=\gcd(C,P(t),P'(t))\). If \(g=1\), \(C\) is a two-square norm. If \(1<g<C\), this is an explicit proper factor of the literal \(C\). The case \(g=C\) cannot occur when \(P'(t)\ne0\) and all coefficients of \(P\) have absolute value at most \(2^{682}\), since then \(|P'(t)|\le 28t^6 2^{682}<C\).

These implications require a genuine support meeting the global square identities. A finite signed-panel pass alone cannot certify a norm or force any of these gcd outcomes.


### Replay

Run `python3 -B replay.py` with SymPy; exact replay passed. Exact inert p-adic truncation links Q(t), P'(t), and original C. Allows factor-free candidate discrimination; does not resolve C or T.
