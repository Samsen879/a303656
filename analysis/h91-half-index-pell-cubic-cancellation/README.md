# Cancel the cubic H91 offset with a half-index Pell curve

**The half-index Pell model cancels the cubic error exactly and reaches a slope displacement of order \(Z^{-1/2}\), beyond the affine \(Z^{-2/3}\) scale.** It gives a primitive Gaussian-supported exclusion at every target in an explicit protected suborbit. The same construction has a forced common factor in \(p,q\), so its *reduced* denominator is of order \(\sqrt Z\). It does not extend the \(q_{\rm red}\asymp Z\) census.

### Half-index cancellation

Write \((U,V)\) for the frozen Pell pair at exponent \(R+Mk\). Then
\[
U^2-250V^2=1,\qquad Z=2UV.
\]
For \(t_0=53/12\) and \(g=24/7\), take
\[
\begin{gathered}
a=2977540,\quad b=595508,\quad s=780987795287,\\
A=-120435875/72,\qquad \lambda=-9686810/3,\\
X=gZ+aV,\qquad Y_*=bU+s,\qquad
D=(X+Y_*)^2+(X-Y_*)^2,\\
t=t_0+\frac{A}{2U+\lambda}.
\end{gathered}
\]
Here \(Y_*\) is a Gaussian coordinate parameter. The Pell coordinate is \(U\).

For \(f(t)=200/(t^2-11)\), write \(f_i=f^{(i)}(t_0)/i!\). The coefficients satisfy
\[
4ga=f_1A,\qquad
2a^2+500b^2=f_2A^2-f_1A\lambda,\qquad
2000bs=f_3A^3-2f_2A^2\lambda+f_1A\lambda^2.
\]
The last equation is the new mechanism. The would-be cubic error is a multiple of \(V^3/Z\), and
\[
\frac{V^3}{Z}=\frac{U-1/U}{500}.
\]
The cross term \(4bsU\) from the fixed transverse Gaussian shift therefore cancels its growing part. In particular \(Z|t-t_0|\asymp\sqrt Z\), with a bounded error in \(D\).

For the exact bound, put \(w=2U+\lambda\) and \(N=(t_0w+A)^2-11w^2\). Substitution of \(V^2=(U^2-1)/250\) gives
\[
J(U)=ND-(200Z^2+36)w^2
\]
as a polynomial of degree two. Its coefficient absolute sum is less than \(2\cdot10^{38}\), and \(N>30U^2\) for \(U\ge10^9\). Thus the distance from \(D\) to the rational center is less than \(10^{38}\).

### Protected support and the denominator obstruction

Let \(V_{144}\) be the Pell coordinate at exponent \(144\), and set \(L=V_{144}/864>10^{1000}\). The frozen half-index and step are divisible by \(144\), so \(V_{144}\mid V\). An integer pair representing \(t\) is
\[
(p,q)=\frac{V}{V_{144}}\bigl(864(t_0w+A),\,864w\bigr).
\]
It has \(0<q<Z/L\) and \(4<p/q<5\). The interval radius \(Z/q\) exceeds \(L\), so the exact square-gap certificate applies to the bounded \(D\)-error. It applies to this unreduced pair as well.

The moving common factor \(V/V_{144}\) is unavoidable in this unshifted half-index model. The gcd of the two remaining linear forms divides the nonzero constant \(12\cdot864A\). Hence \(q_{\rm red}\asymp U\asymp\sqrt Z\). This identifies the limitation of the model without extending it to mixed or shifted half-index parametrizations.

On the suborbit pinned below, \(D\equiv2\pmod{40}\), the Gaussian pair is primitive, and \(F/100\) has unit-square residues \(1,1,5,7\) modulo \(8,5,11,29\), where \(F=D(200Z^2+36+11D)-16\). To check primitivity, any odd common prime other than \(7\) must divide one of \(s-b,\ s+b,\ 48s-7ab\). Indeed, \(X=V(48U/7+a)\). If the prime divides \(V\), then \(U\equiv\pm1\); otherwise eliminate \(U\) between \(X\) and \(Y_*\). The replay checks every prime in this finite list, including \(7\) separately.

I reran the nine positive identities and 47 negative blocks. The new suborbit inherits \(e73\). The finite negative control below uses the exact Pell exponent \(144\), separate from the protected suborbit. Its Gaussian pair is primitive, it passes the same four local tests, and direct integer arithmetic confirms that \(F\) is nonsquare. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

This gives one protected exclusion per target at the larger slope displacement. A bounded-gcd model at \(q_{\rm red}\asymp Z\), a growing count in that regime, and a tenth integer-coordinate positive remain open.
