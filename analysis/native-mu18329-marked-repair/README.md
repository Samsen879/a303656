# Exact six-mark repair at the native mu=18329 endpoint

In the fixed six-mark native construction, the marked endpoint at \(\mu=18329\) admits an exact repair for the original first early label \(h_1\). The repair preserves all six physical marks and the target’s residue modulo \(19427\). It changes the first early remainder from **odd valuation \(1\)** at \(19427\) to a **genuine sum of two integer squares**, with exact valuation \(2\) there.

The construction gives a closed-form native target of height \(n<(1+L/2)H\), with \(L=42187560771154551408\). The ordinary window \(H<n\le2H\) and the second early remainder remain unresolved.

### Exact repair

Retain the original \(H,h_1,G,Q\) and put \(\delta=(H-h_1)/G\), \(p=19427\). The starting normalized endpoint coordinates are
\[
(x_0,y_0)=4Q(52,125),\qquad 52^2+125^2=18329.
\]
Their early remainder satisfies \(x_0^2+y_0^2+\delta\equiv13773p\pmod{p^2}\). Since \(p\equiv3\bmod4\) is prime, every target preserving this residue modulo \(p^2\) has a nonnorm early remainder. Preserving just the residue modulo \(p\) leaves room to repair it.

The following integers encode a lift that preserves the six marks and that first digit:
\[
\begin{aligned}
(x,y)&=(7359532787444057600,\ 1018721500),\\
(d_0,e)&=(120695445400458539714,\ 76489859205554753064).
\end{aligned}
\]
Here \(L=4Q\cdot13716\cdot p^2\). The replay checks
\[
\gcd(d_0,e)=2,\qquad
\|(x+d_0,y+e)\|^2-\|(x,y)\|^2\equiv\delta\pmod{4L},
\qquad
(x+d_0,y+e)\equiv(p,0)\pmod{p^2}.
\]

Set \(B=4Le\). Choose \(d\equiv d_0\pmod B\) immediately below \(\sqrt{2\delta/L}\), as specified in the code. For endpoint coordinates \(X=x+La,\ Y=y+Lb\), the exact norm difference equation is
\[
\frac d2\,a+\frac e2\,b
=\frac{\delta-d^2-e^2-2(dx+ey)}{4L}.
\]
The right side is integral by the checked congruence, and the left coefficients are coprime. The code gives an explicit solution. Thus the two normalized coordinate pairs are \((X,Y)\) and \((X+d,Y+e)\). Both are genuine integer pairs. Their raw coordinates are obtained by multiplying the corresponding Gaussian integers by \(6P(1+i)\).

The early pair is congruent to \((p,0)\bmod p^2\), so its coordinate gcd has exact \(p\)-valuation \(1\), and its squared norm is \(p^2\bmod p^3\). The target retains its original residue modulo \(p\) because \(X,Y\) retain the starting coordinates modulo \(p\).

For the height bound, translate the solution along the kernel vector \(L(e/2,-d/2)\) to minimize its tangential component. With \(\rho^2=d^2+e^2\), this gives
\[
X^2+Y^2\le
\frac{(\delta-\rho^2)^2}{4\rho^2}+\frac{L^2\rho^2}{16}.
\]
The native \(\delta>2^{1000}\) and \(L,B,e<2^{150}\) give \(\delta/L\le\rho^2\le3\delta/L\) directly from the rounding rule. Consequently \(0<X^2+Y^2< L\delta/2\), yielding the claimed height. The same construction works for any sufficiently large positive difference in the checked residue class modulo \(4L\).

### Replay and scope

Run `python3 -I -S -B replay.py` (standard library only). It checks native congruences by modular exponentiation and verifies exact coordinates in a smaller positive control. The native coordinates are defined by the explicit formula, not materialized. The original frozen endpoint modulo p² is the negative control. The eventual bound is not the ordinary-height window and this does not certify a second early norm.
